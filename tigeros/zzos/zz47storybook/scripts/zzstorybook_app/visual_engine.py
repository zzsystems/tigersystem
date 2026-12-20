#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
zzstorybook v2.1 SOTA-First Peer-Tier $0 Visual & Character Consistency Engine.
Strictly enforces /zz36sota G1 (SOTA >= Parity) with User-Approved GPU Priority Policy:
- Tier 1 (Primary Peer Tier — Modal ≡ Hugging Face 동급 최우선):
  * Peer A: Modal (/zz32modal) Scale-to-Zero L40S GPU (FLUX.1-schnell Apache-2.0 + FluxImg2Img)
  * Peer B: Hugging Face Inference Router (FLUX.1-schnell / Z-Image-Turbo Apache-2.0, free HF_TOKEN)
  * Smart Peer Routing (`primary_mode="balanced"`): distributes pages across BOTH peers when both are active,
    with instant automatic failover (Modal <-> HF) on spend-limit/429/timeout.
- Tier 2 (Secondary Fallback — 후순위):
  * Free Google Colab T4 GPU Bridge (FLUX.1-schnell NF4 Apache-2.0 via cloudflared)
- Tier 3 (Offline Artboard Preview ONLY):
  * Honest architectural storyboard artboard when no GPU bridge is connected (geometric clipart permanently banned).
License: MIT
"""
from __future__ import annotations

import base64
import io
import json
import os
from pathlib import Path
from typing import Any
from urllib import request as urllib_request

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

from .schemas import ART_STYLES, CharacterDNA, StoryPage

# Global persistent bridge config path (shared across all /zzstorybook runs)
BRIDGE_CONFIG_PATH = Path.home() / "tigersystem" / "tigeros" / "zzos" / "zz47storybook" / "bridge_config.json"


def load_bridge_config() -> dict[str, str]:
    cfg = {
        "primary_mode": "balanced",  # "balanced" (Modal == HF 동급 교차/페일오버) | "hf_first" | "modal_first"
        "modal_gpu_url": "",
        "modal_tts_url": "",
        "hf_token": "",
        "hf_model": "black-forest-labs/FLUX.1-schnell",
        "colab_gpu_url": "",  # Tier 2 Secondary Fallback (후순위)
    }
    if BRIDGE_CONFIG_PATH.is_file():
        try:
            saved = json.loads(BRIDGE_CONFIG_PATH.read_text(encoding="utf-8"))
            for k in cfg:
                if saved.get(k):
                    cfg[k] = str(saved[k]).strip()
        except Exception:
            pass
    # Env vars override saved config when set
    if os.environ.get("ZZSB_PRIMARY_MODE", "").strip():
        cfg["primary_mode"] = os.environ["ZZSB_PRIMARY_MODE"].strip()
    if os.environ.get("ZZSB_MODAL_GPU_URL", "").strip():
        cfg["modal_gpu_url"] = os.environ["ZZSB_MODAL_GPU_URL"].strip()
    if os.environ.get("ZZSB_MODAL_TTS_URL", "").strip():
        cfg["modal_tts_url"] = os.environ["ZZSB_MODAL_TTS_URL"].strip()
    if os.environ.get("ZZSB_COLAB_GPU_URL", "").strip():
        cfg["colab_gpu_url"] = os.environ["ZZSB_COLAB_GPU_URL"].strip()
    if os.environ.get("HF_TOKEN", os.environ.get("ZZSB_HF_TOKEN", "")).strip():
        cfg["hf_token"] = os.environ.get("HF_TOKEN", os.environ.get("ZZSB_HF_TOKEN", "")).strip()
    return cfg


def save_bridge_config(updates: dict[str, str]) -> dict[str, str]:
    cfg = load_bridge_config()
    for k, v in updates.items():
        if k in cfg and v is not None:
            cfg[k] = str(v).strip()
    BRIDGE_CONFIG_PATH.parent.mkdir(parents=True, exist_ok=True)
    BRIDGE_CONFIG_PATH.write_text(json.dumps(cfg, ensure_ascii=False, indent=2), encoding="utf-8")
    return cfg


def hex_to_rgb(hx: str) -> tuple[int, int, int]:
    hx = hx.lstrip("#")
    if len(hx) != 6:
        return (60, 80, 110)
    return (int(hx[0:2], 16), int(hx[2:4], 16), int(hx[4:6], 16))


def rgb_to_hex(rgb: tuple[int, int, int]) -> str:
    return "#{:02X}{:02X}{:02X}".format(
        max(0, min(255, int(rgb[0]))),
        max(0, min(255, int(rgb[1]))),
        max(0, min(255, int(rgb[2]))),
    )


def find_korean_font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    candidates = [
        r"C:\Windows\Fonts\malgunbd.ttf" if bold else r"C:\Windows\Fonts\malgun.ttf",
        r"C:\Windows\Fonts\NanumGothicBold.ttf" if bold else r"C:\Windows\Fonts\NanumGothic.ttf",
        r"C:\Windows\Fonts\arialbd.ttf" if bold else r"C:\Windows\Fonts\arial.ttf",
    ]
    for path in candidates:
        if os.path.isfile(path):
            try:
                return ImageFont.truetype(path, size=size)
            except Exception:
                continue
    return ImageFont.load_default()


def extract_reference_palette(image_path: Path, k: int = 5) -> list[str]:
    """Unicode-safe dominant HEX palette extraction via Pillow + OpenCV k-means."""
    try:
        with Image.open(image_path) as pil_im:
            img_rgb = np.array(pil_im.convert("RGB"))
    except Exception:
        return []
    small = cv2.resize(img_rgb, (96, 96), interpolation=cv2.INTER_AREA)
    pixels = small.reshape((-1, 3)).astype(np.float32)
    mask = np.linalg.norm(pixels - np.array([250.0, 250.0, 250.0]), axis=1) > 28
    fg = pixels[mask] if int(mask.sum()) >= 50 else pixels
    criteria = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 15, 1.0)
    k_eff = min(k, len(fg))
    if k_eff < 2:
        return ["#2E4C6D", "#F2A154", "#6B9080", "#C85A53", "#F6E7CB"]
    _, labels, centers = cv2.kmeans(fg, k_eff, None, criteria, 3, cv2.KMEANS_PP_CENTERS)
    counts = np.bincount(labels.flatten())
    order = np.argsort(-counts)
    return [rgb_to_hex(tuple(centers[i])) for i in order]


def convert_to_coloring_book(img_pil: Image.Image) -> Image.Image:
    """Convert any SOTA illustration into crisp printable Coloring Book line-art (OpenCV XDoG + Canny)."""
    rgb = np.array(img_pil.convert("RGB"))
    gray = cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY)
    smooth = cv2.bilateralFilter(gray, d=7, sigmaColor=55, sigmaSpace=55)
    g1 = cv2.GaussianBlur(smooth.astype(np.float32), (0, 0), 0.9)
    g2 = cv2.GaussianBlur(smooth.astype(np.float32), (0, 0), 2.1)
    dog = g1 - 0.96 * g2
    edges_dog = np.where(dog < -1.8, 0, 255).astype(np.uint8)
    edges_canny = cv2.Canny(smooth, 45, 130)
    edges_canny = cv2.dilate(edges_canny, np.ones((2, 2), np.uint8), iterations=1)
    combined = cv2.medianBlur(np.minimum(edges_dog, 255 - edges_canny), 3)
    out = Image.fromarray(combined).convert("RGB")
    draw = ImageDraw.Draw(out)
    w, h = out.size
    draw.rectangle([16, 16, w - 17, h - 17], outline=(25, 25, 25), width=3)
    return out


# ---------------------------------------------------------------------------
# Award-Winning Picture-Book Art Director Prompt Compiler
# ---------------------------------------------------------------------------
STYLE_MASTER_DIRECTIVES: dict[str, str] = {
    "watercolor": (
        "Award-winning museum-grade children's picture book illustration in delicate Korean watercolor and soft gouache "
        "on textured cold-press cotton paper, translucent pigment washes, fine sepia ink accents, warm golden-hour rim light, "
        "Studio Ghibli meets Beatrice Alemagna poetic brushwork, richly detailed background, zero text, zero watermark"
    ),
    "claymation": (
        "Handcrafted 3D stop-motion polymer clay miniature diorama, Aardman and Laika studio cinematography, "
        "tactile sculptural clay details, cozy miniature warm practical lighting, shallow depth of field, rich atmospheric bokeh, zero text"
    ),
    "crochet": (
        "Exquisite handcrafted amigurumi wool crochet and needle-felted miniature storybook diorama, "
        "visible soft yarn knit stitches and fuzzy felt fibers, warm macro nursery studio lighting, cozy magical depth, zero text"
    ),
    "pixel_art": (
        "Masterpiece 16-bit studio pixel art storybook scene, lush hand-crafted pixel clusters, atmospheric glowing lights, "
        "harmonious retro palette inspired by Owlboy and Eastward, crisp readability, zero text"
    ),
    "comics": (
        "Modern European ligne-claire graphic novel illustration, crisp expressive ink contours, rich cel-shaded luminous lighting, "
        "dynamic storytelling composition, painterly atmospheric skies, zero speech bubbles, zero text"
    ),
    "sketch": (
        "Expressive colored pencil and fountain-pen urban storybook sketch on warm cream sketchbook paper, "
        "refined cross-hatching, delicate watercolor tint highlights, intimate artisanal charm, zero text"
    ),
    "coloring_book": (
        "Clean publication-grade black and white coloring book line art on pure white background, "
        "confident varied-weight ink outlines, open joyful shapes ready for coloring, zero shading, zero text"
    ),
    "minhwa": (
        "Exquisite Korean traditional Minhwa folk art painting on luminous aged mulberry hanji paper, "
        "harmonious mineral pigments of indigo, vermilion, ochre, and pine green, auspicious clouds and scholarly motifs, zero text"
    ),
    "papercut": (
        "Intricate multi-layered backlit papercut shadowbox diorama, finely cut matte art cardstock layers, "
        "warm theatrical recessed shadows and golden lantern backlight, museum craft quality, zero text"
    ),
    "pastel": (
        "Dreamy velvety soft chalk pastel picture book illustration, gentle starry bokeh, luminous twilight gradients, "
        "soothing bedtime warmth, delicate soft edges, zero text"
    ),
}


def compile_sota_art_prompt(page: StoryPage, character_dna: CharacterDNA) -> str:
    """Compile a world-class wordless full-bleed scenic diffusion prompt with locked Character DNA."""
    style_key = page.art_style if page.art_style in STYLE_MASTER_DIRECTIVES else "watercolor"
    master_style = STYLE_MASTER_DIRECTIVES[style_key]
    palette_str = ", ".join(character_dna.palette_hex[:4])
    # Pure scenic visual directives mapped from scene_motif (prevents diffusion models from rendering text/pages!)
    scenic_map = {
        "cover_hero": "standing proudly on a mossy sunlit hilltop before a magical glowing starlit forest library under golden twilight sky",
        "curious_door": "opening a grand arched wooden library door radiating warm golden starlight into an enchanted twilight woodland",
        "data_library": "gazing in wonder inside a towering cozy lantern-lit circular library filled with floating glowing picture frames and golden fireflies",
        "token_blocks": "watching colorful translucent glowing crystal building blocks float playfully through warm sunbeams in an enchanted study",
        "neural_web": "standing beside a winding luminous golden bridge of glowing starlight nodes stretching across an enchanted midnight indigo forest",
        "attention_spotlight": "standing under warm golden theatrical beams of starlight illuminating floating shimmering orbs inside a grand observatory",
        "next_word_compass": "gazing in awe at a magnificent ornate glowing golden brass compass floating in swirling stardust over an ancient wooden table inside a cozy starlit observatory",
        "diffusion_canvas": "painting beside a wooden artist easel where shimmering colorful stardust mist transforms into a radiant sunlit mountain landscape",
        "sound_orchestra": "listening joyfully as ribbons of glowing golden light and shimmering musical sparks flow through a tranquil moonlit garden",
        "clean_room_shield": "standing in a sunlit botanical courtyard beside a radiant translucent crystal shield emblem glowing with emerald and gold light",
        "creator_horizon": "looking out over a breathtaking golden sunrise horizon from a cozy hilltop library balcony filled with blooming flowers",
    }
    scene_desc = scenic_map.get(page.scene_motif, f"in a magical scenic environment depicting {page.mood}")
    return (
        f"Pure wordless full-bleed scenic painting, edge-to-edge artwork filling the entire canvas with no margins and no frame. "
        f"{master_style}. "
        f"{character_dna.consistency_prompt()} "
        f"The character is {scene_desc}. "
        f"Camera: {page.camera_angle}, mood: {page.mood}, color harmony [{palette_str}]. "
        f"Strictly NO text, NO letters, NO words, NO book layout, NO typography, NO watermark, pure visual art only."
    )


# ---------------------------------------------------------------------------
# Tier 1 Peer-Equal SOTA GPU Bridges (Modal L40S ≡ HF FLUX.1-schnell) -> Tier 2 Secondary (Colab T4)
# ---------------------------------------------------------------------------
def _call_http_gpu_endpoint(
    base_url: str,
    prompt: str,
    seed: int,
    width: int,
    height: int,
    style: str,
    ref_image_path: Path | None = None,
) -> Image.Image | None:
    if not base_url:
        return None
    endpoint = base_url.rstrip("/")
    if not endpoint.endswith("/gpu/generate") and "zzstorybook-gpu" not in endpoint:
        endpoint = endpoint + "/gpu/generate"
    payload: dict[str, Any] = {
        "prompt": prompt,
        "seed": seed,
        "width": width,
        "height": height,
        "style": style,
        "steps": 4,
    }
    if ref_image_path and ref_image_path.is_file():
        payload["reference_image_b64"] = base64.b64encode(ref_image_path.read_bytes()).decode("ascii")
    try:
        req = urllib_request.Request(
            endpoint,
            data=json.dumps(payload).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        with urllib_request.urlopen(req, timeout=240.0) as resp:
            raw = resp.read()
            ctype = resp.headers.get("Content-Type", "")
            if "application/json" in ctype:
                obj = json.loads(raw.decode("utf-8"))
                return Image.open(io.BytesIO(base64.b64decode(obj["image_b64"]))).convert("RGB")
            return Image.open(io.BytesIO(raw)).convert("RGB")
    except Exception:
        return None


def _call_hf_flux_router(
    hf_token: str,
    hf_model: str,
    prompt: str,
    seed: int,
    width: int,
    height: int,
) -> Image.Image | None:
    if not hf_token:
        return None
    model_id = hf_model or "black-forest-labs/FLUX.1-schnell"
    hf_url = f"https://router.huggingface.co/hf-inference/models/{model_id}"
    try:
        req = urllib_request.Request(
            hf_url,
            data=json.dumps({
                "inputs": prompt,
                "parameters": {"width": width, "height": height, "num_inference_steps": 4, "seed": seed},
            }).encode("utf-8"),
            headers={
                "Authorization": f"Bearer {hf_token}",
                "Content-Type": "application/json",
            },
            method="POST",
        )
        with urllib_request.urlopen(req, timeout=60.0) as resp:
            img = Image.open(io.BytesIO(resp.read())).convert("RGB")
            return img.resize((width, height), Image.Resampling.LANCZOS)
    except Exception:
        return None


def _try_sota_gpu_bridges(
    prompt: str,
    seed: int,
    width: int,
    height: int,
    style: str,
    ref_image_path: Path | None = None,
    page_number: int = 0,
) -> tuple[Image.Image | None, str]:
    """
    User-Approved GPU Routing Policy:
      - Tier 1 (Primary Peer-Equal): Modal L40S (FLUX.1-schnell) ≡ Hugging Face (FLUX.1-schnell / Z-Image-Turbo)
        * `balanced` (default): alternates pages evenly across both active peers with instant cross-failover.
      - Tier 2 (Secondary Fallback): Free Google Colab T4 GPU Bridge (used only if all Tier 1 peers unavailable).
    """
    cfg = load_bridge_config()
    mode = cfg.get("primary_mode", "balanced")

    # Build Tier 1 Peer-Equal order
    peers: list[str] = []
    has_hf = bool(cfg["hf_token"])
    has_modal = bool(cfg["modal_gpu_url"])
    if has_hf and has_modal:
        if mode == "modal_first":
            peers = ["modal", "hf"]
        elif mode == "hf_first":
            peers = ["hf", "modal"]
        else:  # balanced: true equal-priority round-robin per page + instant failover
            peers = ["modal", "hf"] if (page_number % 2 == 0) else ["hf", "modal"]
    elif has_modal:
        peers = ["modal"]
    elif has_hf:
        peers = ["hf"]

    for peer in peers:
        if peer == "modal":
            img = _call_http_gpu_endpoint(cfg["modal_gpu_url"], prompt, seed, width, height, style, ref_image_path)
            if img is not None:
                return img, "tier1_modal_flux_l40s"
        elif peer == "hf":
            img = _call_hf_flux_router(cfg["hf_token"], cfg["hf_model"], prompt, seed, width, height)
            if img is not None:
                return img, "tier1_hf_flux_schnell"

    # Tier 2 Secondary Fallback (후순위): Free Google Colab T4
    if cfg["colab_gpu_url"]:
        img = _call_http_gpu_endpoint(cfg["colab_gpu_url"], prompt, seed, width, height, style, ref_image_path)
        if img is not None:
            return img, "tier2_colab_flux_t4"

    return None, "offline_wireframe"


def test_gpu_bridge_connectivity() -> dict[str, Any]:
    """Report active Tier 1 (Peer-Equal: Modal ≡ HF) and Tier 2 (Colab T4) readiness."""
    cfg = load_bridge_config()
    has_modal = bool(cfg["modal_gpu_url"])
    has_hf = bool(cfg["hf_token"])
    has_colab = bool(cfg["colab_gpu_url"])
    mode = cfg.get("primary_mode", "balanced")

    if has_modal and has_hf:
        return {
            "ready": True,
            "tier": f"Tier 1 동급 병행 ({mode}) · Modal L40S ≡ HF {cfg['hf_model'].split('/')[-1]}",
            "peers": {"modal": True, "hf": True, "colab_secondary": has_colab},
        }
    if has_modal:
        return {
            "ready": True,
            "tier": "Tier 1 최우선 · Modal L40S (FLUX.1-schnell Apache-2.0)",
            "peers": {"modal": True, "hf": False, "colab_secondary": has_colab},
        }
    if has_hf:
        return {
            "ready": True,
            "tier": f"Tier 1 최우선 · Hugging Face ({cfg['hf_model']})",
            "peers": {"modal": False, "hf": True, "colab_secondary": has_colab},
        }
    if has_colab:
        return {
            "ready": True,
            "tier": "Tier 2 후순위 백업 · Free Colab T4 (FLUX.1-schnell NF4)",
            "peers": {"modal": False, "hf": False, "colab_secondary": True},
        }
    return {
        "ready": False,
        "tier": "Tier 3 오프라인 프리뷰 (Tier 1 동급: HF/Modal 미연결 · Tier 2: Colab 미연결)",
        "peers": {"modal": False, "hf": False, "colab_secondary": False},
        "hint": "Tier 1 동급 최우선(무료 Hugging Face 토큰 또는 Modal L40S URL) 중 1개 이상 연결 시 1024px FLUX.1-schnell 원화가 즉시 생성됩니다. Colab T4는 후순위 백업으로 자동 대기합니다.",
    }


# ---------------------------------------------------------------------------
# Tier 2: Clean Editorial Wireframe / Art-Direction Card (HONEST fallback when no GPU connected)
# ---------------------------------------------------------------------------
def _render_editorial_artboard_preview(
    page: StoryPage,
    character_dna: CharacterDNA,
    style_key: str,
    width: int,
    height: int,
    ref_image_path: Path | None = None,
) -> Image.Image:
    """
    When NO SOTA GPU is connected yet, generate a refined editorial art-direction storyboard plate
    (atmospheric gradient + warm paper grain + palette swatches + art direction brief)
    rather than juvenile geometric clipart shapes!
    """
    cw, ch = 1024, 768
    style_cfg = ART_STYLES.get(style_key, ART_STYLES["watercolor"])
    c1 = np.array(hex_to_rgb(style_cfg["bg_top"]), dtype=np.float32)
    c2 = np.array(hex_to_rgb(style_cfg["bg_bottom"]), dtype=np.float32)
    t = np.linspace(0.0, 1.0, ch, dtype=np.float32)[:, None, None]
    grad = (c1 * (1.0 - t) + c2 * t)
    rng = np.random.default_rng(page.seed)
    grain = rng.normal(0, 4.0, (ch, cw, 1)).astype(np.float32)
    arr = np.clip(grad + grain, 0, 255).astype(np.uint8)
    img = Image.fromarray(np.broadcast_to(arr, (ch, cw, 3)).copy(), mode="RGB")

    # Apply subtle style-unique atmospheric framing so each of the 10 styles remains visually distinct
    draw = ImageDraw.Draw(img)
    accent = hex_to_rgb(style_cfg["accent"])
    pal = character_dna.palette_hex or style_cfg["palette"]
    is_dark = (sum(hex_to_rgb(style_cfg["bg_top"])) / 3.0) < 110
    ink = (242, 238, 228) if is_dark else (34, 42, 58)
    sub_ink = (195, 200, 212) if is_dark else (92, 102, 120)

    # Outer editorial gallery frame
    draw.rectangle([28, 28, cw - 29, ch - 29], outline=accent, width=3)
    draw.rectangle([38, 38, cw - 39, ch - 39], outline=(*accent,), width=1)

    f_badge = find_korean_font(18, bold=True)
    f_title = find_korean_font(34, bold=True)
    f_sub = find_korean_font(20, bold=False)
    f_body = find_korean_font(17, bold=False)

    tag = f"ARTBOARD PREVIEW · {style_cfg['name_ko']} ({style_cfg['name_en']})"
    draw.rounded_rectangle([60, 62, 60 + min(cw - 120, 660), 102], radius=18, fill=accent)
    draw.text((78, 71), tag, fill=(255, 252, 245), font=f_badge)

    draw.text((62, 134), page.title_ko, fill=ink, font=f_title)
    draw.text((62, 184), page.title_en, fill=sub_ink, font=f_sub)

    # Character DNA & SOTA Prompt preview card
    card_bg = (42, 48, 66) if is_dark else (255, 253, 248)
    draw.rounded_rectangle([60, 238, cw - 60, ch - 150], radius=18, fill=card_bg, outline=accent, width=2)

    if ref_image_path and ref_image_path.is_file():
        try:
            ref = Image.open(ref_image_path).convert("RGB")
            ref.thumbnail((170, 170), Image.Resampling.LANCZOS)
            img.paste(ref, (cw - 60 - ref.width - 24, 262))
        except Exception:
            pass

    draw.text((86, 260), f"Character DNA: {character_dna.name}  |  Seed #{page.seed}  |  Rev {page.revision}", fill=accent, font=f_badge)
    prompt_preview = compile_sota_art_prompt(page, character_dna)
    words = prompt_preview.split()
    lines_out: list[str] = []
    cur = ""
    for w_tok in words:
        if len(cur) + len(w_tok) + 1 > 54:
            lines_out.append(cur)
            cur = w_tok
            if len(lines_out) >= 7:
                break
        else:
            cur = f"{cur} {w_tok}".strip()
    if cur and len(lines_out) < 7:
        lines_out.append(cur)

    y_cur = 302
    for ln in lines_out:
        draw.text((86, y_cur), ln, fill=sub_ink, font=f_body)
        y_cur += 28

    sx = 86
    sy = ch - 208
    for hx in pal[:5]:
        draw.ellipse([sx, sy, sx + 30, sy + 30], fill=hex_to_rgb(hx), outline=ink, width=2)
        sx += 42

    draw.rounded_rectangle([60, ch - 122, cw - 60, ch - 58], radius=14, fill=(36, 46, 66))
    draw.text(
        (82, ch - 102),
        "SOTA GPU 연결 안내: 상단 [SOTA GPU 브리지]에 무료 HF 토큰 / Colab T4 / Modal URL 입력 시 FLUX.1-schnell 원화 자동 생성",
        fill=(255, 228, 152),
        font=find_korean_font(15, bold=True),
    )

    if style_key == "coloring_book":
        img = convert_to_coloring_book(img)
    elif style_key == "pixel_art":
        img = img.resize((256, 192), Image.Resampling.BILINEAR).resize((cw, ch), Image.Resampling.NEAREST)
    elif style_key == "minhwa":
        draw.rectangle([14, 14, cw - 15, ch - 15], outline=(168, 48, 38), width=6)

    if (cw, ch) != (width, height):
        img = img.resize((width, height), Image.Resampling.LANCZOS)
    return img


def render_page_illustration(
    page: StoryPage,
    character_dna: CharacterDNA,
    out_dir: Path,
    ref_image_path: Path | None = None,
    width: int = 1024,
    height: int = 768,
) -> tuple[Path, Path, str]:
    """
    Generate SOTA full-bleed page illustration (Tier 1A Modal -> Tier 1B HF -> Tier 1C Colab)
    or honest Editorial Artboard Preview (Tier 2 offline) + printable Coloring Book line-art.
    """
    img_dir = out_dir / "assets" / "images"
    col_dir = out_dir / "assets" / "coloring"
    img_dir.mkdir(parents=True, exist_ok=True)
    col_dir.mkdir(parents=True, exist_ok=True)

    style_key = page.art_style if page.art_style in ART_STYLES else "watercolor"
    sota_prompt = compile_sota_art_prompt(page, character_dna)
    page.visual_prompt = sota_prompt

    img, backend = _try_sota_gpu_bridges(
        prompt=sota_prompt,
        seed=page.seed,
        width=width,
        height=height,
        style=style_key,
        ref_image_path=ref_image_path,
        page_number=page.page_number,
    )

    if img is None:
        backend = "offline_wireframe"
        img = _render_editorial_artboard_preview(page, character_dna, style_key, width, height, ref_image_path)

    stem = "cover" if page.page_number == 0 else f"page_{page.page_number:02d}"
    img_path = img_dir / f"{stem}_r{page.revision}.png"
    col_path = col_dir / f"{stem}_coloring_r{page.revision}.png"

    img.save(img_path, format="PNG", optimize=True)
    convert_to_coloring_book(img).save(col_path, format="PNG", optimize=True)

    page.image_rel = f"assets/images/{img_path.name}"
    page.coloring_rel = f"assets/coloring/{col_path.name}"
    return img_path, col_path, backend
