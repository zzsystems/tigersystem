#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ZZ-OS [47] /zzstorybook — Tier 1 Modal (/zz32modal) Scale-to-Zero SOTA GPU Worker (v2.2).
Permissive Commercial-Safe SOTA Stack:
- Image Generation: Tongyi-MAI/Z-Image-Turbo (Apache-2.0, ungated 6B S3-DiT SOTA) on L40S GPU
  * Native ZImagePipeline + ZImageImg2ImgPipeline in diffusers>=0.36
  * 9 inference steps (~2s per 1024x768 museum-grade storybook illustration!)
  * Persistent Modal Volume cache -> ultra-fast warm starts
- Scale-to-Zero: scaledown_window=90s, timeout=300s (Zero idle burn, protects $30/mo free credit)
License: MIT
"""
from __future__ import annotations

import base64
import io

import modal

APP_NAME = "zzstorybook-sota-gpu"
MODEL_ID = "Tongyi-MAI/Z-Image-Turbo"
app = modal.App(APP_NAME)
model_cache = modal.Volume.from_name("zzstorybook-hf-cache", create_if_missing=True)

sota_image = (
    modal.Image.debian_slim(python_version="3.11")
    .pip_install(
        "torch>=2.6.0",
        "diffusers>=0.36.0",
        "transformers>=4.48.0,<5.0.0",
        "accelerate>=1.2.0",
        "sentencepiece",
        "protobuf",
        "pillow",
        "fastapi[standard]",
    )
    .env({
        "HF_HOME": "/cache/hf",
    })
)


@app.cls(
    gpu="L40S",
    image=sota_image,
    volumes={"/cache": model_cache},
    scaledown_window=90,
    timeout=300,
)
class FluxStorybookWorker:
    @modal.enter()
    def load_model(self):
        import torch
        from diffusers import ZImageImg2ImgPipeline, ZImagePipeline

        self.pipe = ZImagePipeline.from_pretrained(
            MODEL_ID,
            torch_dtype=torch.bfloat16,
            cache_dir="/cache/hf",
        ).to("cuda")
        self.img2img = ZImageImg2ImgPipeline.from_pipe(self.pipe)
        model_cache.commit()

    def _run_one(self, payload: dict) -> bytes:
        import torch
        from PIL import Image

        prompt = str(payload.get("prompt", "warm museum-grade watercolor picture book illustration"))
        seed = int(payload.get("seed", 42))
        width = max(512, min(1280, int(payload.get("width", 1024))))
        height = max(512, min(1280, int(payload.get("height", 768))))
        width = (width // 16) * 16
        height = (height // 16) * 16
        steps = max(5, min(12, int(payload.get("steps", 9))))
        if steps < 8:
            steps = 9
        ref_b64 = payload.get("reference_image_b64")
        strength = float(payload.get("strength", 0.72))

        gen = torch.Generator(device="cuda").manual_seed(seed)

        if ref_b64:
            ref_img = Image.open(io.BytesIO(base64.b64decode(ref_b64))).convert("RGB")
            ref_img = ref_img.resize((width, height), Image.Resampling.LANCZOS)
            image = self.img2img(
                prompt=prompt,
                image=ref_img,
                strength=max(0.45, min(0.90, strength)),
                width=width,
                height=height,
                num_inference_steps=steps,
                guidance_scale=0.0,
                generator=gen,
            ).images[0]
        else:
            image = self.pipe(
                prompt=prompt,
                width=width,
                height=height,
                num_inference_steps=steps,
                guidance_scale=0.0,
                generator=gen,
            ).images[0]

        buf = io.BytesIO()
        image.save(buf, format="PNG")
        return buf.getvalue()

    @modal.method()
    def render_bytes(self, payload: dict) -> bytes:
        return self._run_one(payload)

    @modal.fastapi_endpoint(method="GET", label="zzstorybook-health")
    def health(self) -> dict:
        return {
            "ok": True,
            "engine": "ZZ-OS [47] /zzstorybook Modal SOTA GPU v2.2",
            "model": f"{MODEL_ID} (Apache-2.0)",
            "gpu": "L40S",
        }

    @modal.fastapi_endpoint(method="POST", label="zzstorybook-gpu")
    def generate(self, payload: dict) -> dict:
        img_bytes = self._run_one(payload)
        return {
            "ok": True,
            "model": f"{MODEL_ID} (Apache-2.0)",
            "seed": int(payload.get("seed", 42)),
            "image_b64": base64.b64encode(img_bytes).decode("ascii"),
        }


@app.local_entrypoint()
def smoke_test():
    import pathlib

    worker = FluxStorybookWorker()
    raw = worker.render_bytes.remote({
        "prompt": (
            "Award-winning Korean watercolor and gouache picture book illustration on textured cotton paper. "
            "An adorable fluffy little scholar owl wearing round brass spectacles and a cozy saffron knitted scarf, "
            "holding a glowing golden starlight lantern inside an enchanted sunlit library where a luminous golden brass compass "
            "floats above an open magical storybook surrounded by swirling stardust. "
            "Studio Ghibli meets classic European picture book warmth, luminous rim light, museum quality, zero text, zero watermark."
        ),
        "seed": 527800,
        "width": 1024,
        "height": 768,
        "steps": 9,
    })
    out = pathlib.Path(r"C:\Users\note\.gemini\antigravity-cli\brain\2beb0eb3-0941-448c-8750-3ad235a53e35\scratch\modal_zimage_smoke.png")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(raw)
    print("MODAL_ZIMAGE_SMOKE_OK:", out, len(raw), "bytes")
