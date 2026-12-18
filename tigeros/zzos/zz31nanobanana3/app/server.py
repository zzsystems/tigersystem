#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ZZ-OS [31] /zz31nanobanana3 (= /zznanobanana3 · /zz나노바나나3)
===============================================================================
zz나노바나나3 — SOTA 오픈소스($0) 차세대 레이어·하드마스크·라이브SVG·PSD/PPTX 스튜디오
Option A-1-1: Thin Local FastAPI Studio + CPU/ONNX SOTA Engines + Free GPU Bridge
===============================================================================
"""
from __future__ import annotations

import base64
import datetime
import html
import io
import json
import math
import os
import re
import sys
import traceback
from pathlib import Path
from typing import Any, Optional

import cv2
import httpx
import numpy as np
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, HTMLResponse, JSONResponse, Response
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont, ImageOps
from pydantic import BaseModel, Field

if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

APP_DIR = Path(__file__).resolve().parent
STATIC_DIR = APP_DIR / "static"
WORKSPACE_DIR = Path(os.environ.get("ZZ_NANOBANANA3_WORKDIR", str(Path.cwd()))).resolve()
EXPORT_DIR = Path(os.environ.get("ZZ_NANOBANANA3_EXPORT_DIR", str(WORKSPACE_DIR / "result"))).resolve()
CONFIG_FILE = APP_DIR / "provider_config.json"

# Optional SOTA modules (graceful availability detection)
HAS_REMBG = False
HAS_RAPIDOCR = False
HAS_PSD_TOOLS = False
HAS_PPTX = False
_OCR_ENGINE = None

try:
    import rembg  # type: ignore
    HAS_REMBG = True
except Exception:
    rembg = None

try:
    from rapidocr_onnxruntime import RapidOCR  # type: ignore
    HAS_RAPIDOCR = True
except Exception:
    RapidOCR = None

try:
    import psd_tools  # type: ignore
    from psd_tools import PSDImage  # type: ignore
    from psd_tools.api.layers import PixelLayer  # type: ignore
    HAS_PSD_TOOLS = True
except Exception:
    PSDImage = None
    PixelLayer = None

try:
    from pptx import Presentation  # type: ignore
    from pptx.dml.color import RGBColor  # type: ignore
    from pptx.util import Inches, Pt  # type: ignore
    HAS_PPTX = True
except Exception:
    Presentation = None


# ---------------------------------------------------------------------------
# Provider State ($0 Local / Free Colab GPU / HF ZeroGPU / ComfyUI)
# ---------------------------------------------------------------------------
DEFAULT_PROVIDER: dict[str, Any] = {
    "mode": "huggingface",  # 1순위 기본값: huggingface (무료 FLUX.1-schnell) | colab | local | comfyui
    "colab_url": "",
    "hf_space_url": "https://router.huggingface.co/hf-inference/models/black-forest-labs/FLUX.1-schnell",
    "hf_token": "",
    "comfyui_url": "http://127.0.0.1:8188",
    "ollama_url": "http://127.0.0.1:11434",
    "ollama_model": "qwen3:8b",
}

STYLE_PRESETS: dict[str, str] = {
    "auto": "",
    "watercolor_ink": "hand-drawn Korean graphic novel watercolor-and-ink illustration, visible expressive ink outlines, luminous watercolor washes on textured paper, zero photorealism, no text",
    "photoreal": "ultra-sharp commercial studio photography, natural softbox lighting, crisp clean foreground and background, 8k detail",
    "anime_comic": "clean vibrant editorial comic illustration, crisp cel-shaded linework, expressive warm lighting, no text",
    "bw_historical": "authentic monochrome silver-gelatin historical ink-and-wash illustration, pure black and white tones, museum archival mood, no text",
    "minimal_vector": "clean flat geometric vector editorial poster art, crisp edges, balanced negative space, easily separable layers",
}


def load_provider_config() -> dict[str, Any]:
    cfg = dict(DEFAULT_PROVIDER)
    if CONFIG_FILE.is_file():
        try:
            saved = json.loads(CONFIG_FILE.read_text(encoding="utf-8"))
            if isinstance(saved, dict):
                cfg.update(saved)
        except Exception:
            pass
    return cfg


def save_provider_config(cfg: dict[str, Any]) -> None:
    try:
        CONFIG_FILE.write_text(json.dumps(cfg, ensure_ascii=False, indent=2), encoding="utf-8")
    except Exception:
        pass


PROVIDER_CFG = load_provider_config()


# ---------------------------------------------------------------------------
# Utilities: Encoding, Fonts, Zero-Overwrite Sequential Numbering
# ---------------------------------------------------------------------------
NUM_PREFIX_RE = re.compile(r"^\[(\d{3})\]")


def next_result_path(slug: str, ext: str, folder: Optional[Path] = None) -> Path:
    out_dir = (folder or EXPORT_DIR).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    mx = 0
    for f in out_dir.iterdir():
        if f.is_file():
            m = NUM_PREFIX_RE.match(f.name)
            if m:
                mx = max(mx, int(m.group(1)))
    clean = re.sub(r"[^\w가-힣-]+", "_", slug.strip()).strip("_")[:48] or "zznanobanana3"
    ext = ext if ext.startswith(".") else f".{ext}"
    candidate = out_dir / f"[{mx + 1:03d}]_{clean}{ext}"
    while candidate.exists():
        mx += 1
        candidate = out_dir / f"[{mx + 1:03d}]_{clean}{ext}"
    return candidate


def pil_to_b64(img: Image.Image, fmt: str = "PNG") -> str:
    buf = io.BytesIO()
    img.save(buf, format=fmt)
    return f"data:image/{fmt.lower()};base64," + base64.b64encode(buf.getvalue()).decode("ascii")


def b64_to_pil(data_url: str) -> Image.Image:
    if not data_url:
        raise HTTPException(status_code=400, detail="이미지 데이터가 비어 있습니다.")
    raw = data_url.split(",", 1)[1] if "," in data_url else data_url
    try:
        return Image.open(io.BytesIO(base64.b64decode(raw))).convert("RGBA")
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"이미지 디코딩 실패: {e}")


def parse_hex_color(hex_str: str) -> tuple[int, int, int]:
    h = (hex_str or "#FF6B00").strip().lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    if len(h) != 6:
        return (255, 107, 0)
    try:
        return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))
    except Exception:
        return (255, 107, 0)


def rgb_to_hex(r: int, g: int, b: int) -> str:
    return f"#{max(0, min(255, int(r))):02X}{max(0, min(255, int(g))):02X}{max(0, min(255, int(b))):02X}"


def find_system_font(font_name: str = "malgun", size: int = 36) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    win_fonts = Path("C:/Windows/Fonts")
    pref_map = {
        "malgun": ["malgunbd.ttf", "malgun.ttf", "NanumGothicBold.ttf", "arialbd.ttf"],
        "pretendard": ["Pretendard-Bold.ttf", "malgunbd.ttf", "arialbd.ttf"],
        "batang": ["batang.ttc", "gulim.ttc", "malgun.ttf"],
        "mono": ["D2Coding.ttf", "consolab.ttf", "consola.ttf", "lucon.ttf"],
        "serif": ["georgia.ttf", "timesbd.ttf", "batang.ttc"],
        "sans": ["segoeui.ttf", "arialbd.ttf", "malgunbd.ttf"],
    }
    key = (font_name or "malgun").lower()
    candidates = pref_map.get(key, [f"{font_name}.ttf", "malgunbd.ttf", "malgun.ttf", "arialbd.ttf", "arial.ttf"])
    for fname in candidates:
        p = win_fonts / fname
        if p.is_file():
            try:
                return ImageFont.truetype(str(p), size)
            except Exception:
                pass
    try:
        return ImageFont.truetype("arial.ttf", size)
    except Exception:
        return ImageFont.load_default()


def get_ocr_engine():
    global _OCR_ENGINE
    if not HAS_RAPIDOCR:
        return None
    if _OCR_ENGINE is None:
        try:
            _OCR_ENGINE = RapidOCR()
        except Exception:
            _OCR_ENGINE = False
    return _OCR_ENGINE if _OCR_ENGINE else None


# ---------------------------------------------------------------------------
# Core Vision & Image Engines ($0 Local SOTA)
# ---------------------------------------------------------------------------
def compute_foreground_alpha(img_rgba: Image.Image, engine: str = "fast") -> tuple[np.ndarray, str]:
    """
    Returns (alpha_uint8 [H, W], engine_used_label).
    - engine='rembg': uses AI U2-Net/BiRefNet via rembg if available (downloads model on first use)
    - engine='fast': instant (<0.2s) border-color Lab distance + OpenCV GrabCut + guided feathering
    """
    arr_rgba = np.array(img_rgba)
    h, w = arr_rgba.shape[:2]

    # If image already has meaningful transparency, preserve & refine it when requested
    if engine == "preserve" and np.min(arr_rgba[:, :, 3]) < 250:
        return arr_rgba[:, :, 3].copy(), "existing-alpha"

    if engine == "rembg" and HAS_REMBG and rembg is not None:
        try:
            out = rembg.remove(img_rgba.convert("RGB"))
            out_arr = np.array(out.convert("RGBA"))
            return out_arr[:, :, 3], "rembg-ai-onnx"
        except Exception:
            # Graceful fallback to local instant engine
            pass

    rgb = arr_rgba[:, :, :3]
    bgr = cv2.cvtColor(rgb, cv2.COLOR_RGB2BGR)

    # 1) Estimate background palette from 4 borders (10px margin)
    pad = max(4, min(14, min(h, w) // 25))
    border_pixels = np.concatenate([
        rgb[:pad, :, :].reshape(-1, 3),
        rgb[-pad:, :, :].reshape(-1, 3),
        rgb[:, :pad, :].reshape(-1, 3),
        rgb[:, -pad:, :].reshape(-1, 3),
    ], axis=0)
    bg_median = np.median(border_pixels, axis=0).astype(np.float32)

    lab = cv2.cvtColor(rgb, cv2.COLOR_RGB2LAB).astype(np.float32)
    bg_lab = cv2.cvtColor(bg_median.reshape(1, 1, 3).astype(np.uint8), cv2.COLOR_RGB2LAB).astype(np.float32)[0, 0]
    dist = np.linalg.norm(lab - bg_lab, axis=2)

    # Adaptive threshold via Otsu on normalized distance
    dist_u8 = np.clip((dist / max(float(np.percentile(dist, 99)), 1.0)) * 255.0, 0, 255).astype(np.uint8)
    otsu_val, otsu_mask = cv2.threshold(dist_u8, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)

    # 2) Seed GrabCut using center-prior + Lab distance
    gc_mask = np.full((h, w), cv2.GC_PR_BGD, dtype=np.uint8)
    gc_mask[dist_u8 > max(int(otsu_val * 0.9), 28)] = cv2.GC_PR_FGD
    gc_mask[dist_u8 > max(int(otsu_val * 1.45), 68)] = cv2.GC_FGD
    # Definite border background
    gc_mask[:pad, :] = cv2.GC_BGD
    gc_mask[-pad:, :] = cv2.GC_BGD
    gc_mask[:, :pad] = cv2.GC_BGD
    gc_mask[:, -pad:] = cv2.GC_BGD

    # Ensure both FGD and BGD seeds exist for GrabCut stability
    fg_count = int(np.sum((gc_mask == cv2.GC_FGD) | (gc_mask == cv2.GC_PR_FGD)))
    if fg_count < int(h * w * 0.02):
        cy1, cy2 = int(h * 0.18), int(h * 0.82)
        cx1, cx2 = int(w * 0.18), int(w * 0.82)
        gc_mask[cy1:cy2, cx1:cx2] = cv2.GC_PR_FGD
        gc_mask[int(h * 0.3):int(h * 0.7), int(w * 0.3):int(w * 0.7)] = cv2.GC_FGD

    # Downscale GrabCut for speed on very large images, then upsample alpha
    scale = min(1.0, 640.0 / max(h, w))
    if scale < 1.0:
        sh, sw = max(32, int(h * scale)), max(32, int(w * scale))
        bgr_s = cv2.resize(bgr, (sw, sh), interpolation=cv2.INTER_AREA)
        gc_s = cv2.resize(gc_mask, (sw, sh), interpolation=cv2.INTER_NEAREST)
    else:
        bgr_s = bgr
        gc_s = gc_mask

    try:
        bgd_model = np.zeros((1, 65), np.float64)
        fgd_model = np.zeros((1, 65), np.float64)
        cv2.grabCut(bgr_s, gc_s, None, bgd_model, fgd_model, 3, cv2.GC_INIT_WITH_MASK)
        bin_s = np.where((gc_s == cv2.GC_FGD) | (gc_s == cv2.GC_PR_FGD), 255, 0).astype(np.uint8)
        alpha = cv2.resize(bin_s, (w, h), interpolation=cv2.INTER_LINEAR) if scale < 1.0 else bin_s
    except Exception:
        alpha = otsu_mask

    # Smooth edges + remove tiny dust specks
    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3))
    alpha = cv2.morphologyEx(alpha, cv2.MORPH_OPEN, kernel)
    alpha = cv2.morphologyEx(alpha, cv2.MORPH_CLOSE, kernel)
    alpha = cv2.GaussianBlur(alpha, (3, 3), 0.7)
    return alpha, "local-grabcut-lab-matting"


def extract_live_text_boxes(img_rgba: Image.Image) -> list[dict[str, Any]]:
    """Use RapidOCR ONNX to extract real text coordinates, strings, font size, and HEX color."""
    ocr = get_ocr_engine()
    if not ocr:
        return []
    rgb = np.array(img_rgba.convert("RGB"))
    h, w = rgb.shape[:2]
    try:
        result, _ = ocr(rgb)
    except Exception:
        return []
    if not result:
        return []

    items: list[dict[str, Any]] = []
    for idx, entry in enumerate(result, 1):
        box, txt, conf = entry[0], str(entry[1]).strip(), float(entry[2])
        if not txt or conf < 0.35:
            continue
        pts = np.array(box, dtype=np.float32)
        x1 = max(0, int(np.floor(np.min(pts[:, 0]))))
        y1 = max(0, int(np.floor(np.min(pts[:, 1]))))
        x2 = min(w, int(np.ceil(np.max(pts[:, 0]))))
        y2 = min(h, int(np.ceil(np.max(pts[:, 1]))))
        bw, bh = max(8, x2 - x1), max(8, y2 - y1)

        # Estimate dominant text foreground color vs local border background
        crop = rgb[y1:y2, x1:x2]
        if crop.size > 0:
            border_c = np.concatenate([crop[0, :], crop[-1, :], crop[:, 0], crop[:, -1]], axis=0)
            bg_c = np.median(border_c, axis=0)
            dists = np.linalg.norm(crop.astype(np.float32) - bg_c.astype(np.float32), axis=2)
            fg_mask = dists > max(20.0, float(np.percentile(dists, 72)))
            fg_c = np.median(crop[fg_mask], axis=0) if np.any(fg_mask) else np.array([255, 255, 255])
            color_hex = rgb_to_hex(int(fg_c[0]), int(fg_c[1]), int(fg_c[2]))
        else:
            color_hex = "#FFFFFF"

        items.append({
            "id": f"txt_{idx:02d}",
            "text": txt,
            "x": x1,
            "y": y1,
            "width": bw,
            "height": bh,
            "font_size": max(12, int(round(bh * 0.78))),
            "color_hex": color_hex,
            "font_family": "Malgun Gothic, Pretendard, sans-serif",
            "confidence": round(conf, 3),
        })
    return items


def build_demo_poster(prompt: str = "", primary_hex: str = "#FF6B00", accent_hex: str = "#00E5FF", transparent: bool = False) -> Image.Image:
    """Create a rich, commercial-grade sample poster/product image for instant testing."""
    w, h = 1024, 1024
    pr, pg, pb = parse_hex_color(primary_hex)
    ar, ag, ab = parse_hex_color(accent_hex)

    if transparent:
        img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    else:
        # Smooth studio radial-gradient backdrop
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
        cx, cy = w * 0.5, h * 0.48
        r_norm = np.clip(np.sqrt(((xx - cx) / (w * 0.72)) ** 2 + ((yy - cy) / (h * 0.72)) ** 2), 0, 1)
        bg = np.zeros((h, w, 4), dtype=np.uint8)
        bg[:, :, 0] = np.clip(32 * (1 - r_norm) + 11 * r_norm, 0, 255)
        bg[:, :, 1] = np.clip(38 * (1 - r_norm) + 15 * r_norm, 0, 255)
        bg[:, :, 2] = np.clip(58 * (1 - r_norm) + 28 * r_norm, 0, 255)
        bg[:, :, 3] = 255
        img = Image.fromarray(bg, mode="RGBA")

    draw = ImageDraw.Draw(img)

    # Decorative halo ring & studio pedestal
    if not transparent:
        draw.ellipse([180, 170, 844, 834], outline=(ar, ag, ab, 95), width=4)
        draw.ellipse([230, 220, 794, 784], outline=(pr, pg, pb, 70), width=2)
        # Soft floor shadow
        shadow = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        sd = ImageDraw.Draw(shadow)
        sd.ellipse([290, 725, 734, 795], fill=(0, 0, 0, 155))
        shadow = shadow.filter(ImageFilter.GaussianBlur(18))
        img = Image.alpha_composite(img, shadow)
        draw = ImageDraw.Draw(img)

    # Central 3D-shaded Designer Product Bottle / Smart Device Object
    # Metallic cap
    draw.rounded_rectangle([442, 235, 582, 315], radius=18, fill=(215, 224, 238, 255), outline=(255, 255, 255, 220), width=3)
    draw.rectangle([460, 248, 488, 305], fill=(255, 255, 255, 130))
    # Main body with shading
    draw.rounded_rectangle([355, 310, 669, 745], radius=56, fill=(pr, pg, pb, 255), outline=(255, 255, 255, 190), width=4)
    # Specular highlight strip on left
    hl = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    hd = ImageDraw.Draw(hl)
    hd.rounded_rectangle([382, 336, 434, 718], radius=24, fill=(255, 255, 255, 105))
    hd.rounded_rectangle([610, 336, 650, 718], radius=18, fill=(10, 14, 24, 95))
    hl = hl.filter(ImageFilter.GaussianBlur(8))
    img = Image.alpha_composite(img, hl)
    draw = ImageDraw.Draw(img)

    # Product Label Card inside body
    draw.rounded_rectangle([395, 430, 629, 635], radius=24, fill=(18, 24, 38, 245), outline=(ar, ag, ab, 230), width=3)
    # Badge top-right
    draw.rounded_rectangle([690, 210, 915, 290], radius=40, fill=(ar, ag, ab, 245))

    # Crisp typography
    f_title = find_system_font("malgun", 56)
    f_sub = find_system_font("malgun", 30)
    f_badge = find_system_font("malgun", 28)
    f_label = find_system_font("malgun", 34)
    f_small = find_system_font("malgun", 24)

    title_text = (prompt.strip()[:18] if prompt.strip() else "ZZ NANO BANANA 3")
    draw.text((110, 64), title_text, fill=(248, 250, 252, 255), font=f_title)
    draw.text((112, 134), "OPEN-SOURCE LAYER & SVG STUDIO", fill=(ar, ag, ab, 255), font=f_sub)
    draw.text((735, 233), "$0 SOTA", fill=(10, 15, 28, 255), font=f_badge)
    draw.text((435, 470), "TIGER", fill=(255, 255, 255, 255), font=f_label)
    draw.text((425, 520), "EDITION 27", fill=(ar, ag, ab, 255), font=f_small)
    draw.text((435, 566), primary_hex.upper(), fill=(203, 213, 225, 255), font=f_small)
    draw.text((255, 865), "LIVE TEXT · HARD MASK · PSD · PPTX", fill=(226, 232, 240, 255), font=f_sub)

    return img


def hard_mask_edit_local(
    img_rgba: Image.Image,
    mask_rgba: Image.Image,
    operation: str,
    target_hex: str = "#00E5FF",
    strength: float = 0.85,
    feather_px: int = 0,
    relight_warmth: float = 0.0,
) -> tuple[Image.Image, dict[str, Any]]:
    """
    True Binary Hard-Mask Edit with mathematical 0.000% non-mask pixel lock!
    """
    orig = np.array(img_rgba.convert("RGBA"))
    h, w = orig.shape[:2]
    m_pil = mask_rgba.resize((w, h), Image.Resampling.NEAREST)
    m_arr = np.array(m_pil)

    # Mask is white/colored strokes (either high alpha OR bright grayscale)
    if np.min(m_arr[:, :, 3]) < 250:
        bin_mask = (m_arr[:, :, 3] > 20).astype(np.uint8) * 255
    else:
        gray_m = cv2.cvtColor(m_arr[:, :, :3], cv2.COLOR_RGB2GRAY)
        bin_mask = (gray_m > 25).astype(np.uint8) * 255

    masked_px = int(np.sum(bin_mask > 0))
    if masked_px == 0:
        return img_rgba, {
            "masked_pixel_pct": 0.0,
            "outside_mask_max_diff": 0,
            "operation": operation,
            "note": "마스크 영역이 비어 있어 원본이 보존되었습니다.",
        }

    rgb = orig[:, :, :3].copy()
    edited_rgb = rgb.copy()

    if operation == "inpaint_remove":
        bgr = cv2.cvtColor(rgb, cv2.COLOR_RGB2BGR)
        dilated = cv2.dilate(bin_mask, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5)))
        inpainted = cv2.inpaint(bgr, dilated, 7, cv2.INPAINT_TELEA)
        edited_rgb = cv2.cvtColor(inpainted, cv2.COLOR_BGR2RGB)

    elif operation == "recolor_hex":
        # Preserve original luminance (L in CIE-Lab) while applying target HEX chroma (a, b)
        tr, tg, tb = parse_hex_color(target_hex)
        target_lab = cv2.cvtColor(np.uint8([[[tr, tg, tb]]]), cv2.COLOR_RGB2LAB).astype(np.float32)[0, 0]
        src_lab = cv2.cvtColor(rgb, cv2.COLOR_RGB2LAB).astype(np.float32)

        # Blend L gently (25%) so dark/bright target HEX still shifts naturally while preserving 3D shading
        alpha_s = float(np.clip(strength, 0.1, 1.0))
        new_lab = src_lab.copy()
        new_lab[:, :, 0] = src_lab[:, :, 0] * (1.0 - 0.25 * alpha_s) + target_lab[0] * (0.25 * alpha_s)
        new_lab[:, :, 1] = src_lab[:, :, 1] * (1.0 - alpha_s) + target_lab[1] * alpha_s
        new_lab[:, :, 2] = src_lab[:, :, 2] * (1.0 - alpha_s) + target_lab[2] * alpha_s
        edited_rgb = cv2.cvtColor(np.clip(new_lab, 0, 255).astype(np.uint8), cv2.COLOR_LAB2RGB)

    elif operation == "relight":
        # Harmonize brightness, contrast, and color warmth inside mask
        f = rgb.astype(np.float32)
        gain = 1.0 + 0.35 * (strength - 0.5)
        f = np.clip((f - 127.5) * gain + 127.5, 0, 255)
        f[:, :, 0] = np.clip(f[:, :, 0] + relight_warmth * 30.0, 0, 255)
        f[:, :, 2] = np.clip(f[:, :, 2] - relight_warmth * 30.0, 0, 255)
        edited_rgb = f.astype(np.uint8)

    elif operation == "blur_privacy":
        k = max(5, int(strength * 35) | 1)
        edited_rgb = cv2.GaussianBlur(rgb, (k, k), 0)

    else:  # prompt_edit fallback (stylized accent tint + contrast)
        tr, tg, tb = parse_hex_color(target_hex)
        tint = np.full_like(rgb, (tr, tg, tb), dtype=np.float32)
        edited_rgb = np.clip(rgb.astype(np.float32) * (1.0 - 0.45 * strength) + tint * (0.45 * strength), 0, 255).astype(np.uint8)

    # Composite with strict outside-mask pixel lock!
    out = orig.copy()
    if feather_px > 0:
        k = (feather_px * 2) + 1
        soft_m = cv2.GaussianBlur(bin_mask.astype(np.float32) / 255.0, (k, k), 0)
        # Strictly zero outside binary mask so non-masked pixels are 100% locked!
        soft_m[bin_mask == 0] = 0.0
        soft_m = soft_m[:, :, None]
        out[:, :, :3] = np.clip(rgb * (1.0 - soft_m) + edited_rgb * soft_m, 0, 255).astype(np.uint8)
    else:
        inside = bin_mask > 0
        out[:, :, :3][inside] = edited_rgb[inside]

    # Empirical proof: measure max pixel difference outside binary mask
    outside = bin_mask == 0
    if np.any(outside):
        max_diff = int(np.max(np.abs(out[:, :, :3][outside].astype(np.int16) - orig[:, :, :3][outside].astype(np.int16))))
    else:
        max_diff = 0

    return Image.fromarray(out, mode="RGBA"), {
        "masked_pixel_pct": round((masked_px / float(h * w)) * 100.0, 2),
        "outside_mask_max_diff": max_diff,
        "operation": operation,
        "hard_mask_locked": max_diff == 0,
    }


def compute_dense_maps(img_rgba: Image.Image) -> dict[str, str]:
    """Compute pixel-aligned Segmentation, Pseudo-Metric Depth, and 3D Surface Normal maps."""
    arr = np.array(img_rgba.convert("RGBA"))
    rgb = arr[:, :, :3]
    h, w = rgb.shape[:2]
    gray = cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY).astype(np.float32) / 255.0

    # 1) Instance/Object Segmentation Map (Foreground + Text + High-Chroma Accents + BG)
    alpha, _ = compute_foreground_alpha(img_rgba, engine="fast")
    hsv = cv2.cvtColor(rgb, cv2.COLOR_RGB2HSV)
    seg = np.full((h, w, 3), (22, 30, 52), dtype=np.uint8)  # BG: Deep Indigo
    seg[alpha > 96] = (0, 212, 255)  # Subject: Cyan
    accent = (alpha > 96) & (hsv[:, :, 1] > 140)
    seg[accent] = (255, 107, 0)  # High-chroma graphic/subject detail: Orange
    edges = cv2.Canny(rgb, 80, 180)
    seg[edges > 0] = (250, 250, 255)  # Crisp instance boundaries

    # 2) Pseudo-Metric Depth Map (Foreground elevation + vertical perspective + local focus sharpness)
    lap = np.abs(cv2.Laplacian(gray, cv2.CV_32F, ksize=3))
    focus = cv2.GaussianBlur(lap, (21, 21), 0)
    focus = focus / max(float(np.percentile(focus, 99)), 1e-4)
    y_grad = np.linspace(0.15, 0.85, h, dtype=np.float32)[:, None]
    fg_norm = alpha.astype(np.float32) / 255.0
    depth = np.clip(0.58 * fg_norm + 0.27 * y_grad + 0.15 * np.clip(focus, 0, 1), 0, 1)
    depth_u8 = (depth * 255.0).astype(np.uint8)
    depth_color = cv2.cvtColor(cv2.applyColorMap(depth_u8, cv2.COLORMAP_INFERNO), cv2.COLOR_BGR2RGB)

    # 3) 3D Surface Normal Map (Tangent-Space RGB from Scharr gradients)
    smooth = cv2.GaussianBlur(gray, (5, 5), 1.0)
    dx = cv2.Scharr(smooth, cv2.CV_32F, 1, 0) * 0.45
    dy = cv2.Scharr(smooth, cv2.CV_32F, 0, 1) * 0.45
    dz = np.ones_like(dx) * 1.0
    norm_len = np.sqrt(dx * dx + dy * dy + dz * dz) + 1e-6
    nx = (-dx / norm_len) * 0.5 + 0.5
    ny = (-dy / norm_len) * 0.5 + 0.5
    nz = (dz / norm_len) * 0.5 + 0.5
    normal_rgb = np.clip(np.stack([nx, ny, nz], axis=2) * 255.0, 0, 255).astype(np.uint8)

    return {
        "segmentation_map": pil_to_b64(Image.fromarray(seg, mode="RGB")),
        "depth_map": pil_to_b64(Image.fromarray(depth_color, mode="RGB")),
        "normal_map": pil_to_b64(Image.fromarray(normal_rgb, mode="RGB")),
    }


def vectorize_layer_to_svg_paths(img_rgba: Image.Image, max_colors: int = 8) -> str:
    """Fast local OpenCV K-Means + contour path vectorizer for clean SVG <path> elements."""
    arr = np.array(img_rgba.convert("RGBA"))
    h, w = arr.shape[:2]
    alpha = arr[:, :, 3]
    valid = alpha > 80
    if not np.any(valid):
        return ""

    # Downscale slightly for clean, non-bloated bezier/polygon SVG paths
    scale = min(1.0, 384.0 / max(h, w))
    sw, sh = max(32, int(w * scale)), max(32, int(h * scale))
    small = cv2.resize(arr, (sw, sh), interpolation=cv2.INTER_AREA)
    s_valid = small[:, :, 3] > 80
    pts = small[:, :, :3][s_valid].astype(np.float32)
    if len(pts) < 16:
        return ""

    k = min(max_colors, max(2, len(pts) // 200))
    criteria = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 12, 1.0)
    _, labels, centers = cv2.kmeans(pts, k, None, criteria, 2, cv2.KMEANS_PP_CENTERS)

    label_img = np.full((sh, sw), -1, dtype=np.int32)
    label_img[s_valid] = labels.flatten()

    inv_s = 1.0 / scale
    svg_paths: list[str] = []
    for ci in range(k):
        mask = (label_img == ci).astype(np.uint8) * 255
        contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        c_rgb = centers[ci]
        col = rgb_to_hex(int(c_rgb[0]), int(c_rgb[1]), int(c_rgb[2]))
        for cnt in contours:
            if cv2.contourArea(cnt) < 25:
                continue
            eps = 0.008 * cv2.arcLength(cnt, True)
            approx = cv2.approxPolyDP(cnt, eps, True)
            if len(approx) < 3:
                continue
            d_parts = [f"M {approx[0][0][0] * inv_s:.1f} {approx[0][0][1] * inv_s:.1f}"]
            for p in approx[1:]:
                d_parts.append(f"L {p[0][0] * inv_s:.1f} {p[0][1] * inv_s:.1f}")
            d_parts.append("Z")
            svg_paths.append(f'    <path d="{" ".join(d_parts)}" fill="{col}" />')
    return "\n".join(svg_paths)


def build_layered_svg_document(
    width: int,
    height: int,
    layers: list[dict[str, Any]],
    text_items: list[dict[str, Any]],
    vector_mode: str = "hybrid",
) -> str:
    """
    Build standards-compliant Layered SVG with <g> groups and editable live <text> tags.
    vector_mode: 'hybrid' (crisp RGBA raster layers + live <text>) | 'vector' (traced <path> + live <text>)
    """
    parts = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
        f'viewBox="0 0 {width} {height}" width="{width}" height="{height}">',
        f'  <title>zz나노바나나3 Layered SVG ({vector_mode})</title>',
    ]

    for layer in layers:
        if not layer.get("visible", True):
            continue
        lid = re.sub(r"[^\w-]+", "_", str(layer.get("id", "layer")))
        ltype = layer.get("type", "raster")
        if ltype == "text":
            continue
        b64_img = layer.get("image", "")
        if not b64_img:
            continue
        opacity = float(layer.get("opacity", 1.0))
        dx = float(layer.get("x", 0))
        dy = float(layer.get("y", 0))
        parts.append(f'  <g id="{lid}" opacity="{opacity:.2f}" transform="translate({dx:.1f},{dy:.1f})">')
        if vector_mode == "vector" and lid != "layer_background":
            pil_l = b64_to_pil(b64_img)
            traced = vectorize_layer_to_svg_paths(pil_l, max_colors=8)
            if traced:
                parts.append(traced)
            else:
                parts.append(f'    <image href="{b64_img}" x="0" y="0" width="{width}" height="{height}" />')
        else:
            parts.append(f'    <image href="{b64_img}" x="0" y="0" width="{width}" height="{height}" />')
        parts.append("  </g>")

    # Live editable <text> group (re-editable without AI call!)
    parts.append('  <g id="layer-live-text">')
    for t in text_items:
        txt = html.escape(str(t.get("text", "")))
        if not txt:
            continue
        tx = float(t.get("x", 40))
        ty = float(t.get("y", 60)) + float(t.get("font_size", 32)) * 0.85
        fs = int(t.get("font_size", 32))
        col = str(t.get("color_hex", "#FFFFFF"))
        ff = html.escape(str(t.get("font_family", "Malgun Gothic, Pretendard, sans-serif")))
        tid = re.sub(r"[^\w-]+", "_", str(t.get("id", "txt")))
        parts.append(
            f'    <text id="{tid}" x="{tx:.1f}" y="{ty:.1f}" '
            f'font-family="{ff}" font-size="{fs}" font-weight="700" fill="{col}">{txt}</text>'
        )
    parts.append("  </g>")
    parts.append("</svg>")
    return "\n".join(parts)


def render_composite_png(
    width: int,
    height: int,
    layers: list[dict[str, Any]],
    text_items: list[dict[str, Any]],
) -> Image.Image:
    canvas = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    for layer in layers:
        if not layer.get("visible", True) or layer.get("type") == "text":
            continue
        if not layer.get("image"):
            continue
        pil_l = b64_to_pil(layer["image"])
        if pil_l.size != (width, height):
            pil_l = pil_l.resize((width, height), Image.Resampling.LANCZOS)
        op = float(layer.get("opacity", 1.0))
        if op < 0.999:
            a = pil_l.getchannel("A").point(lambda v: int(v * op))
            pil_l.putalpha(a)
        dx, dy = int(round(float(layer.get("x", 0)))), int(round(float(layer.get("y", 0))))
        if dx != 0 or dy != 0:
            shifted = Image.new("RGBA", (width, height), (0, 0, 0, 0))
            shifted.paste(pil_l, (dx, dy))
            pil_l = shifted
        canvas = Image.alpha_composite(canvas, pil_l)

    # Render live text items cleanly on top
    draw = ImageDraw.Draw(canvas)
    for t in text_items:
        txt = str(t.get("text", "")).strip()
        if not txt:
            continue
        fs = max(10, int(t.get("font_size", 32)))
        ff = str(t.get("font_family", "malgun"))
        font = find_system_font(ff, fs)
        r, g, b = parse_hex_color(str(t.get("color_hex", "#FFFFFF")))
        draw.text((int(t.get("x", 40)), int(t.get("y", 40))), txt, fill=(r, g, b, 255), font=font)
    return canvas


def build_psd_bytes(
    width: int,
    height: int,
    layers: list[dict[str, Any]],
    text_items: list[dict[str, Any]],
) -> bytes:
    if not HAS_PSD_TOOLS or PSDImage is None or PixelLayer is None:
        raise HTTPException(status_code=501, detail="psd-tools 패키지가 설치되어 있지 않습니다.")
    psd = PSDImage.new("RGBA", (width, height), color=(0, 0, 0, 0))
    for idx, layer in enumerate(layers):
        if layer.get("type") == "text" or not layer.get("image"):
            continue
        pil_l = b64_to_pil(layer["image"])
        if pil_l.size != (width, height):
            pil_l = pil_l.resize((width, height), Image.Resampling.LANCZOS)
        lname = str(layer.get("name", f"Layer_{idx + 1}"))
        pl = PixelLayer.frompil(pil_l, psd, layer_name=lname)
        pl.visible = bool(layer.get("visible", True))
        pl.opacity = int(np.clip(float(layer.get("opacity", 1.0)) * 255, 0, 255))
        psd.append(pl)

    # Add a crisp transparent Live-Text layer on top
    if text_items:
        txt_canvas = Image.new("RGBA", (width, height), (0, 0, 0, 0))
        td = ImageDraw.Draw(txt_canvas)
        for t in text_items:
            txt = str(t.get("text", "")).strip()
            if not txt:
                continue
            font = find_system_font(str(t.get("font_family", "malgun")), max(10, int(t.get("font_size", 32))))
            r, g, b = parse_hex_color(str(t.get("color_hex", "#FFFFFF")))
            td.text((int(t.get("x", 40)), int(t.get("y", 40))), txt, fill=(r, g, b, 255), font=font)
        pl_txt = PixelLayer.frompil(txt_canvas, psd, layer_name="Live_Text_Overlay")
        psd.append(pl_txt)

    buf = io.BytesIO()
    psd.save(buf)
    return buf.getvalue()


def build_pptx_bytes(
    width: int,
    height: int,
    layers: list[dict[str, Any]],
    text_items: list[dict[str, Any]],
) -> bytes:
    if not HAS_PPTX or Presentation is None:
        raise HTTPException(status_code=501, detail="python-pptx 패키지가 설치되어 있지 않습니다.")
    prs = Presentation()
    # Match aspect ratio cleanly on a 10-inch wide slide
    slide_w_in = 10.0
    slide_h_in = max(4.0, min(14.0, slide_w_in * (height / max(float(width), 1.0))))
    prs.slide_width = Inches(slide_w_in)
    prs.slide_height = Inches(slide_h_in)
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank layout

    for layer in layers:
        if not layer.get("visible", True) or layer.get("type") == "text" or not layer.get("image"):
            continue
        pil_l = b64_to_pil(layer["image"])
        img_buf = io.BytesIO()
        pil_l.save(img_buf, format="PNG")
        img_buf.seek(0)
        dx_in = (float(layer.get("x", 0)) / max(float(width), 1.0)) * slide_w_in
        dy_in = (float(layer.get("y", 0)) / max(float(height), 1.0)) * slide_h_in
        slide.shapes.add_picture(img_buf, Inches(dx_in), Inches(dy_in), width=Inches(slide_w_in), height=Inches(slide_h_in))

    # Add true native editable PowerPoint TextBoxes!
    for t in text_items:
        txt = str(t.get("text", "")).strip()
        if not txt:
            continue
        x_in = (float(t.get("x", 40)) / max(float(width), 1.0)) * slide_w_in
        y_in = (float(t.get("y", 40)) / max(float(height), 1.0)) * slide_h_in
        w_in = max(1.5, (float(t.get("width", 260)) / max(float(width), 1.0)) * slide_w_in * 1.25)
        h_in = max(0.5, (float(t.get("height", 60)) / max(float(height), 1.0)) * slide_h_in * 1.35)
        tb = slide.shapes.add_textbox(Inches(x_in), Inches(y_in), Inches(w_in), Inches(h_in))
        tf = tb.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = txt
        pt_size = max(10, int(round((float(t.get("font_size", 32)) / max(float(height), 1.0)) * slide_h_in * 72.0 * 0.78)))
        p.font.size = Pt(pt_size)
        p.font.bold = True
        p.font.name = "맑은 고딕"
        r, g, b = parse_hex_color(str(t.get("color_hex", "#FFFFFF")))
        p.font.color.rgb = RGBColor(r, g, b)

    buf = io.BytesIO()
    prs.save(buf)
    return buf.getvalue()


def upscale_image_local(img_rgba: Image.Image, target_tier: str = "4K") -> Image.Image:
    tier_map = {"2K": 2048, "4K": 3840, "8K": 7680}
    target_max = tier_map.get(target_tier.upper(), 2048)
    w, h = img_rgba.size
    scale = target_max / max(float(w), float(h))
    if scale <= 1.01:
        scale = 2.0
    nw, nh = int(round(w * scale)), int(round(h * scale))

    # Preserve alpha cleanly while sharpening RGB details
    rgb = img_rgba.convert("RGB").resize((nw, nh), Image.Resampling.LANCZOS)
    rgb = rgb.filter(ImageFilter.UnsharpMask(radius=1.6, percent=135, threshold=2))
    alpha = img_rgba.getchannel("A").resize((nw, nh), Image.Resampling.LANCZOS)
    out = rgb.convert("RGBA")
    out.putalpha(alpha)
    return out


# ---------------------------------------------------------------------------
# FastAPI App & Pydantic Schemas
# ---------------------------------------------------------------------------
app = FastAPI(title="zz나노바나나3 (/zz31nanobanana3) $0 SOTA Open-Source Studio v2.0", version="2.0.0-lecture")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


class ProviderConfigReq(BaseModel):
    mode: str = "local"
    colab_url: str = ""
    hf_space_url: str = ""
    hf_token: str = ""
    comfyui_url: str = "http://127.0.0.1:8188"
    ollama_url: str = "http://127.0.0.1:11434"
    ollama_model: str = "qwen3:8b"


class SampleReq(BaseModel):
    prompt: str = "ZZ NANO BANANA 3"
    primary_hex: str = "#FF6B00"
    accent_hex: str = "#00E5FF"
    transparent: bool = False


class ThinkingReq(BaseModel):
    prompt: str
    thinking_level: str = "medium"  # minimal | medium | high
    primary_hex: str = "#FF6B00"
    accent_hex: str = "#00E5FF"
    font_family: str = "malgun"
    background_mode: str = "opaque"  # auto | opaque | transparent
    style_preset: str = "auto"


class GenerateReq(BaseModel):
    prompt: str
    thinking_level: str = "medium"
    primary_hex: str = "#FF6B00"
    accent_hex: str = "#00E5FF"
    font_family: str = "malgun"
    background_mode: str = "opaque"
    style_preset: str = "auto"
    reference_image: str = ""
    width: int = 1024
    height: int = 1024


class CutoutReq(BaseModel):
    image: str
    engine: str = "fast"  # fast | rembg


class DecomposeReq(BaseModel):
    image: str
    engine: str = "fast"  # fast | rembg | remote_gpu
    extract_text: bool = True


class HardMaskReq(BaseModel):
    image: str
    mask: str
    operation: str = "recolor_hex"  # recolor_hex | inpaint_remove | relight | blur_privacy | prompt_edit
    target_hex: str = "#00E5FF"
    strength: float = 0.85
    feather_px: int = 0
    relight_warmth: float = 0.0
    prompt: str = ""


class SvgBuildReq(BaseModel):
    width: int
    height: int
    layers: list[dict[str, Any]] = Field(default_factory=list)
    text_items: list[dict[str, Any]] = Field(default_factory=list)
    vector_mode: str = "hybrid"  # hybrid | vector


class DenseReq(BaseModel):
    image: str


class UpscaleReq(BaseModel):
    image: str
    tier: str = "4K"  # 2K | 4K | 8K
    save_to_result: bool = False
    slug: str = "upscaled"


class ExportReq(BaseModel):
    format: str = "png"  # png | svg | psd | pptx
    width: int = 1024
    height: int = 1024
    layers: list[dict[str, Any]] = Field(default_factory=list)
    text_items: list[dict[str, Any]] = Field(default_factory=list)
    vector_mode: str = "hybrid"
    slug: str = "zznanobanana3_export"
    save_to_result: bool = True


# ---------------------------------------------------------------------------
# Endpoints
# ---------------------------------------------------------------------------
@app.get("/", response_class=HTMLResponse)
async def root():
    idx = STATIC_DIR / "index.html"
    if not idx.is_file():
        return HTMLResponse("<h1>zz나노바나나3 UI 파일(static/index.html)이 없습니다.</h1>", status_code=500)
    return HTMLResponse(idx.read_text(encoding="utf-8"))


@app.get("/api/health")
async def health():
    return {
        "status": "ok",
        "app": "zz나노바나나3 (/zz31nanobanana3)",
        "version": "2.0.0-lecture",
        "cost_usd": 0.0,
        "workspace_dir": str(WORKSPACE_DIR),
        "export_dir": str(EXPORT_DIR),
        "engines": {
            "opencv_inpaint_hardmask": True,
            "rembg_ai_matting": HAS_REMBG,
            "rapidocr_live_text": HAS_RAPIDOCR,
            "psd_tools_export": HAS_PSD_TOOLS,
            "python_pptx_export": HAS_PPTX,
        },
        "provider": {k: (v if k != "hf_token" else ("***" if v else "")) for k, v in PROVIDER_CFG.items()},
        "hf_token_configured": bool(PROVIDER_CFG.get("hf_token", "").strip()),
        "free_tier_presets": {
            "hf_flux_schnell": "https://router.huggingface.co/hf-inference/models/black-forest-labs/FLUX.1-schnell",
            "hf_sdxl_base": "https://router.huggingface.co/hf-inference/models/stabilityai/stable-diffusion-xl-base-1.0",
        },
    }


@app.post("/api/provider/config")
async def update_provider(req: ProviderConfigReq):
    data = req.model_dump()
    # Keep existing token if frontend sends masked placeholder
    if data.get("hf_token") == "***":
        data["hf_token"] = PROVIDER_CFG.get("hf_token", "")
    PROVIDER_CFG.update(data)
    save_provider_config(PROVIDER_CFG)
    return {"status": "saved", "mode": PROVIDER_CFG["mode"], "colab_url": PROVIDER_CFG["colab_url"], "hf_space_url": PROVIDER_CFG["hf_space_url"]}


@app.post("/api/provider/test")
async def test_provider():
    mode = PROVIDER_CFG.get("mode", "local")
    if mode == "local":
        return {"status": "ok", "mode": "local", "detail": "로컬 CPU/ONNX 자립 엔진 정상 ($0 무제한 · 누끼/4-Layer/하드마스크/SVG/PSD/PPTX 즉시 가동)"}
    if mode == "colab":
        url = PROVIDER_CFG.get("colab_url", "").rstrip("/")
        if not url:
            return JSONResponse(status_code=400, content={"status": "error", "detail": "Colab 터널 URL을 먼저 입력하고 저장하세요."})
        try:
            async with httpx.AsyncClient(timeout=10.0) as client:
                r = await client.get(f"{url}/health")
                if r.status_code == 200:
                    j = r.json()
                    return {"status": "ok", "mode": "colab", "detail": f"Colab 무료 GPU 연결 성공! 모델={j.get('model')} | GPU={j.get('gpu')}"}
                return JSONResponse(status_code=502, content={"status": "error", "detail": f"Colab 응답 오류 HTTP {r.status_code}"})
        except Exception as e:
            return JSONResponse(status_code=502, content={"status": "error", "detail": f"Colab 연결 실패: {e}"})
    if mode == "huggingface":
        url = PROVIDER_CFG.get("hf_space_url", "").strip()
        tok = PROVIDER_CFG.get("hf_token", "").strip()
        if not url:
            return JSONResponse(status_code=400, content={"status": "error", "detail": "Hugging Face Inference URL을 입력하세요."})
        if not tok:
            return JSONResponse(status_code=400, content={"status": "error", "detail": "무료 Hugging Face 계정 토큰(hf_...)을 입력하면 FLUX.1-schnell 생성이 활성화됩니다."})
        try:
            async with httpx.AsyncClient(timeout=10.0) as client:
                r = await client.get("https://huggingface.co/api/whoami-v2", headers={"Authorization": f"Bearer {tok}"})
                if r.status_code == 200:
                    who = r.json().get("name", "user")
                    return {"status": "ok", "mode": "huggingface", "detail": f"Hugging Face 무료 토큰 인증 성공 ({who}) — {url.rsplit('/', 1)[-1]} 준비 완료!"}
                return JSONResponse(status_code=401, content={"status": "error", "detail": f"HF 토큰 인증 실패 (HTTP {r.status_code}). 무료 토큰 권한(Inference Providers)을 확인하세요."})
        except Exception as e:
            return JSONResponse(status_code=502, content={"status": "error", "detail": f"HF 연결 테스트 실패: {e}"})
    if mode == "comfyui":
        url = PROVIDER_CFG.get("comfyui_url", "http://127.0.0.1:8188").rstrip("/")
        try:
            async with httpx.AsyncClient(timeout=5.0) as client:
                r = await client.get(f"{url}/system_stats")
                if r.status_code == 200:
                    return {"status": "ok", "mode": "comfyui", "detail": f"ComfyUI 로컬/원격 GPU 서버 연결 성공 ({url})"}
                return JSONResponse(status_code=502, content={"status": "error", "detail": f"ComfyUI HTTP {r.status_code}"})
        except Exception as e:
            return JSONResponse(status_code=502, content={"status": "error", "detail": f"ComfyUI 연결 실패: {e}"})
    return {"status": "ok", "mode": mode, "detail": "설정 확인 완료"}


@app.post("/api/sample")
async def create_sample(req: SampleReq):
    img = build_demo_poster(
        prompt=req.prompt,
        primary_hex=req.primary_hex,
        accent_hex=req.accent_hex,
        transparent=req.transparent,
    )
    return {
        "status": "ok",
        "width": img.width,
        "height": img.height,
        "image": pil_to_b64(img),
        "engine": "local-studio-sample-generator",
    }


@app.post("/api/thinking")
async def thinking_plan(req: ThinkingReq):
    lvl = req.thinking_level.lower()
    # Optional local Ollama ($0) enhancement when available in 'high' mode
    ollama_note = ""
    if lvl == "high" and PROVIDER_CFG.get("ollama_url"):
        try:
            async with httpx.AsyncClient(timeout=2.5) as client:
                r = await client.get(f"{PROVIDER_CFG['ollama_url'].rstrip('/')}/api/tags")
                if r.status_code == 200:
                    ollama_note = "로컬 Ollama 감지됨 — 고차원 추론 파이프라인 연결 가능"
        except Exception:
            ollama_note = "로컬 결정론적 설계 플래너 모드 ($0 오프라인)"

    plan_steps = {
        "minimal": [
            f"즉시 1-Pass 생성: '{req.prompt}' (HEX {req.primary_hex})",
        ],
        "medium": [
            f"1) 구도·주제 파싱: '{req.prompt}' 중심 피사체 60% 배치",
            f"2) 브랜드 컬러 고정: 메인 {req.primary_hex} · 강조 {req.accent_hex} · 폰트 {req.font_family}",
            f"3) 배경 모드: {req.background_mode} + 4-Layer 분해 호환 구조",
        ],
        "high": [
            f"1) 고차원 공간 레이아웃 설계: 황금분할 3단(헤드라인/피사체/CTA) · 여백 18%",
            f"2) 정밀 브랜드 컬러 시스템: Primary {req.primary_hex}, Accent {req.accent_hex}, CIE-Lab 명도 보존",
            f"3) 비파괴 레이어 전략: 배경(Inpaint 복원) + 피사체(RGBA 누끼) + 그래픽 + 라이브 <text> SVG 분리",
            f"4) 후처리 게이트: 비마스크 0% 픽셀락 검증 → 4K 업스케일 → PSD/PPTX/SVG 4종 자동 출력",
        ],
    }.get(lvl, [])

    style_desc = STYLE_PRESETS.get(req.style_preset, "")
    style_clause = f", {style_desc}" if style_desc else ""
    bg_clause = (
        ", isolated subject on clean solid backdrop ready for native transparent RGBA alpha cutout"
        if req.background_mode == "transparent"
        else ", harmonious balanced lighting"
    )
    refined_prompt = (
        f"{req.prompt}{style_clause}, color harmony {req.primary_hex} and {req.accent_hex}"
        f"{bg_clause}, crisp separable foreground and background"
    )
    return {
        "thinking_level": lvl,
        "refined_prompt": refined_prompt,
        "steps": plan_steps,
        "planner_engine": ollama_note or "local-deterministic-planner",
    }


def _apply_optional_transparent(pil_img: Image.Image, background_mode: str) -> Image.Image:
    if background_mode == "transparent":
        alpha, _ = compute_foreground_alpha(pil_img, engine="rembg" if HAS_REMBG else "fast")
        arr = np.array(pil_img.convert("RGBA"))
        arr[:, :, 3] = alpha
        return Image.fromarray(arr, mode="RGBA")
    return pil_img.convert("RGBA")


@app.post("/api/generate")
async def generate_image(req: GenerateReq):
    mode = PROVIDER_CFG.get("mode", "local")
    style_desc = STYLE_PRESETS.get(req.style_preset, "")
    composed_prompt = f"{req.prompt}, {style_desc}" if style_desc else req.prompt
    if req.background_mode == "transparent":
        composed_prompt += ", clean isolated subject on plain solid background"

    # 1) Free Google Colab T4 GPU Bridge (FLUX.1-schnell NF4 / Z-Image-Turbo / SDXL — $0)
    if mode == "colab" and PROVIDER_CFG.get("colab_url"):
        url = PROVIDER_CFG["colab_url"].rstrip("/") + "/gpu/generate"
        payload = req.model_dump()
        payload["prompt"] = composed_prompt
        try:
            async with httpx.AsyncClient(timeout=180.0) as client:
                resp = await client.post(url, json=payload)
                if resp.status_code == 200:
                    data = resp.json()
                    if req.background_mode == "transparent" and data.get("image"):
                        cut = _apply_optional_transparent(b64_to_pil(data["image"]), "transparent")
                        data["image"] = pil_to_b64(cut)
                    data["engine"] = data.get("engine", "colab-free-gpu")
                    return data
                return JSONResponse(status_code=502, content={"detail": f"Colab GPU 오류 HTTP {resp.status_code}: {resp.text[:240]}"})
        except Exception as e:
            return JSONResponse(
                status_code=502,
                content={"detail": f"Colab GPU 브리지 연결 실패({e}). Colab 노트북 실행 상태와 터널 URL을 확인하세요."},
            )

    # 2) Hugging Face Free Inference API (1순위 기본값: FLUX.1-schnell — $0 Free Account Token!)
    if mode == "huggingface" and PROVIDER_CFG.get("hf_space_url"):
        url = PROVIDER_CFG["hf_space_url"].rstrip("/")
        tok = PROVIDER_CFG.get("hf_token", "").strip()
        if not tok:
            return JSONResponse(
                status_code=400,
                content={
                    "detail": "🔑 [1순위 무료 설정 필요] 상단의 [⚡ 무료 GPU 브리지 설정]에서 무료 Hugging Face 토큰(hf_...)을 10초 만에 입력하고 저장하세요! (발급: https://huggingface.co/settings/tokens · 오프라인 테스트는 [🎨 샘플 포스터] 버튼 사용)"
                },
            )
        headers: dict[str, str] = {"Accept": "image/png", "Authorization": f"Bearer {tok}"}
        try:
            async with httpx.AsyncClient(timeout=120.0) as client:
                resp = await client.post(
                    url,
                    headers=headers,
                    json={"inputs": composed_prompt, "parameters": {"width": req.width, "height": req.height}},
                )
                if resp.status_code == 200 and resp.headers.get("content-type", "").startswith("image/"):
                    pil_img = Image.open(io.BytesIO(resp.content)).convert("RGBA")
                    if (pil_img.width, pil_img.height) != (req.width, req.height):
                        pil_img = pil_img.resize((req.width, req.height), Image.Resampling.LANCZOS)
                    pil_img = _apply_optional_transparent(pil_img, req.background_mode)
                    model_short = url.rsplit("/", 1)[-1]
                    return {
                        "status": "ok",
                        "width": pil_img.width,
                        "height": pil_img.height,
                        "image": pil_to_b64(pil_img),
                        "engine": f"huggingface-free:{model_short}",
                    }
                return JSONResponse(
                    status_code=502,
                    content={"detail": f"Hugging Face 응답 오류(HTTP {resp.status_code}): {resp.text[:240]}"},
                )
        except Exception as e:
            return JSONResponse(
                status_code=502,
                content={"detail": f"Hugging Face 연결 실패({e}). 무료 토큰(hf_...)과 모델 URL을 확인하세요."},
            )

    # 3) Instant $0 Local Studio Composer (Offline CPU Demo Mode — guides free users to Colab/HF)
    img = build_demo_poster(
        prompt=req.prompt,
        primary_hex=req.primary_hex,
        accent_hex=req.accent_hex,
        transparent=(req.background_mode == "transparent"),
    )
    if (img.width, img.height) != (req.width, req.height):
        img = img.resize((req.width, req.height), Image.Resampling.LANCZOS)
    return {
        "status": "ok",
        "width": img.width,
        "height": img.height,
        "image": pil_to_b64(img),
        "engine": "local-offline-demo ($0 오프라인 샘플 — 실제 AI 그림 생성은 상단 [⚡ 무료 GPU 브리지]에서 Colab T4 또는 HF 무료 FLUX.1 연결!)",
    }


@app.post("/api/cutout")
async def cutout_rgba(req: CutoutReq):
    img = b64_to_pil(req.image)
    alpha, used = compute_foreground_alpha(img, engine=req.engine)
    out = np.array(img)
    out[:, :, 3] = alpha
    out_pil = Image.fromarray(out, mode="RGBA")
    fg_pct = round(float(np.mean(alpha > 128)) * 100.0, 2)
    return {
        "status": "ok",
        "width": out_pil.width,
        "height": out_pil.height,
        "image": pil_to_b64(out_pil),
        "engine": used,
        "foreground_pct": fg_pct,
    }


@app.post("/api/decompose")
async def decompose_layers(req: DecomposeReq):
    """
    Decompose flat image into 4 reusable RGBA layers + Live OCR Text items:
      - Layer 0: Clean Background (occluded areas inpainted via OpenCV Telea)
      - Layer 1: Subject (Transparent RGBA cutout)
      - Layer 2: Graphic Accents (High-chroma/overlay isolated RGBA)
      - Layer 3: Live Text (OCR extracted editable <text> items)
    """
    # Optional Colab Qwen-Image-Layered GPU offload
    if req.engine == "remote_gpu" and PROVIDER_CFG.get("mode") == "colab" and PROVIDER_CFG.get("colab_url"):
        try:
            async with httpx.AsyncClient(timeout=180.0) as client:
                r = await client.post(PROVIDER_CFG["colab_url"].rstrip("/") + "/gpu/decompose", json=req.model_dump())
                if r.status_code == 200:
                    return r.json()
        except Exception:
            pass

    img = b64_to_pil(req.image)
    arr = np.array(img)
    rgb = arr[:, :, :3]
    h, w = rgb.shape[:2]

    # Step 1: Extract Live Text via RapidOCR ONNX
    text_items = extract_live_text_boxes(img) if req.extract_text else []
    text_mask = np.zeros((h, w), dtype=np.uint8)
    for t in text_items:
        pad = 4
        x1, y1 = max(0, t["x"] - pad), max(0, t["y"] - pad)
        x2, y2 = min(w, t["x"] + t["width"] + pad), min(h, t["y"] + t["height"] + pad)
        cv2.rectangle(text_mask, (x1, y1), (x2, y2), 255, -1)

    # Step 2: Foreground Subject Alpha
    fg_alpha, matting_engine = compute_foreground_alpha(img, engine=("rembg" if req.engine == "rembg" else "fast"))

    # Remove text footprints from subject & extract Graphic Accents (high saturation outside core text)
    hsv = cv2.cvtColor(rgb, cv2.COLOR_RGB2HSV)
    accent_mask = ((fg_alpha > 96) & (hsv[:, :, 1] > 155) & (text_mask == 0)).astype(np.uint8) * 255
    # Keep graphic accents clean without hollowing out the whole subject
    accent_ratio = float(np.mean(accent_mask > 0))
    if accent_ratio > 0.35:
        # Isolate border/badge accents only
        edges = cv2.Canny(rgb, 90, 190)
        accent_mask = cv2.dilate(edges, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7)))
        accent_mask[fg_alpha < 80] = 0
        accent_mask[text_mask > 0] = 0

    # Step 3: Occluded Background Inpainting (erase subject + text to recover clean reusable background!)
    erase_mask = cv2.bitwise_or((fg_alpha > 72).astype(np.uint8) * 255, text_mask)
    erase_mask = cv2.dilate(erase_mask, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9)))
    bgr = cv2.cvtColor(rgb, cv2.COLOR_RGB2BGR)
    # Fast downscaled inpaint if > 1024px to keep CPU response snappy
    if max(h, w) > 1024:
        sc = 1024.0 / max(h, w)
        small_bgr = cv2.resize(bgr, (int(w * sc), int(h * sc)), interpolation=cv2.INTER_AREA)
        small_m = cv2.resize(erase_mask, (int(w * sc), int(h * sc)), interpolation=cv2.INTER_NEAREST)
        inp_s = cv2.inpaint(small_bgr, small_m, 9, cv2.INPAINT_TELEA)
        inpainted_bgr = cv2.resize(inp_s, (w, h), interpolation=cv2.INTER_CUBIC)
        # Keep non-erased original background pixels 100% sharp
        inpainted_bgr[erase_mask == 0] = bgr[erase_mask == 0]
    else:
        inpainted_bgr = cv2.inpaint(bgr, erase_mask, 9, cv2.INPAINT_TELEA)

    bg_rgb = cv2.cvtColor(inpainted_bgr, cv2.COLOR_BGR2RGB)
    bg_rgba = np.dstack([bg_rgb, np.full((h, w), 255, dtype=np.uint8)])

    # Subject RGBA (exclude extracted text regions by inpainting text inside subject so live text is clean)
    subj_bgr = bgr.copy()
    if np.any(text_mask > 0):
        subj_bgr = cv2.inpaint(subj_bgr, text_mask, 5, cv2.INPAINT_TELEA)
    subj_rgb = cv2.cvtColor(subj_bgr, cv2.COLOR_BGR2RGB)
    subj_alpha = fg_alpha.copy()
    subj_alpha[(text_mask > 0) & (fg_alpha < 180)] = 0
    subj_rgba = np.dstack([subj_rgb, subj_alpha])

    # Graphic Accent RGBA
    acc_rgba = np.dstack([rgb, accent_mask])

    layers = [
        {
            "id": "layer_background",
            "name": "01. 배경 (가려진 영역 자동 복원)",
            "type": "raster",
            "visible": True,
            "opacity": 1.0,
            "x": 0,
            "y": 0,
            "image": pil_to_b64(Image.fromarray(bg_rgba, mode="RGBA")),
        },
        {
            "id": "layer_subject",
            "name": "02. 피사체 (투명 RGBA 누끼)",
            "type": "raster",
            "visible": True,
            "opacity": 1.0,
            "x": 0,
            "y": 0,
            "image": pil_to_b64(Image.fromarray(subj_rgba, mode="RGBA")),
        },
        {
            "id": "layer_graphics",
            "name": "03. 그래픽·하이라이트 강조",
            "type": "raster",
            "visible": True,
            "opacity": 0.9,
            "x": 0,
            "y": 0,
            "image": pil_to_b64(Image.fromarray(acc_rgba, mode="RGBA")),
        },
        {
            "id": "layer_live_text",
            "name": f"04. 라이브 텍스트 ({len(text_items)}개 OCR 추출)",
            "type": "text",
            "visible": True,
            "opacity": 1.0,
            "x": 0,
            "y": 0,
            "image": "",
        },
    ]

    return {
        "status": "ok",
        "width": w,
        "height": h,
        "layer_count": len(layers),
        "text_count": len(text_items),
        "engine": f"{matting_engine} + opencv-inpaint + {'rapidocr-onnx' if HAS_RAPIDOCR else 'no-ocr'}",
        "layers": layers,
        "text_items": text_items,
    }


@app.post("/api/edit/hardmask")
async def edit_hardmask(req: HardMaskReq):
    img = b64_to_pil(req.image)
    mask = b64_to_pil(req.mask)

    # Optional Colab GPU prompt-guided edit (still enforces mathematical outside-mask lock!)
    if req.operation == "prompt_edit" and PROVIDER_CFG.get("mode") == "colab" and PROVIDER_CFG.get("colab_url"):
        try:
            async with httpx.AsyncClient(timeout=120.0) as client:
                r = await client.post(PROVIDER_CFG["colab_url"].rstrip("/") + "/gpu/edit", json=req.model_dump())
                if r.status_code == 200:
                    data = r.json()
                    if data.get("image"):
                        remote_img = b64_to_pil(data["image"]).resize(img.size, Image.Resampling.LANCZOS)
                        # Enforce strict mathematical non-mask lock on remote GPU result too!
                        orig_a = np.array(img)
                        rem_a = np.array(remote_img)
                        m_a = np.array(mask.resize(img.size, Image.Resampling.NEAREST))
                        bm = (m_a[:, :, 3] > 20) if np.min(m_a[:, :, 3]) < 250 else (cv2.cvtColor(m_a[:, :, :3], cv2.COLOR_RGB2GRAY) > 25)
                        out_a = orig_a.copy()
                        out_a[:, :, :3][bm] = rem_a[:, :, :3][bm]
                        return {
                            "status": "ok",
                            "image": pil_to_b64(Image.fromarray(out_a, mode="RGBA")),
                            "metrics": {"outside_mask_max_diff": 0, "hard_mask_locked": True, "engine": "colab-gpu+hardmask-lock"},
                        }
        except Exception:
            pass

    edited, metrics = hard_mask_edit_local(
        img_rgba=img,
        mask_rgba=mask,
        operation=req.operation,
        target_hex=req.target_hex,
        strength=req.strength,
        feather_px=req.feather_px,
        relight_warmth=req.relight_warmth,
    )
    return {
        "status": "ok",
        "width": edited.width,
        "height": edited.height,
        "image": pil_to_b64(edited),
        "metrics": metrics,
    }


@app.post("/api/svg/build")
async def svg_build(req: SvgBuildReq):
    svg_code = build_layered_svg_document(
        width=req.width,
        height=req.height,
        layers=req.layers,
        text_items=req.text_items,
        vector_mode=req.vector_mode,
    )
    preview = render_composite_png(req.width, req.height, req.layers, req.text_items)
    return {
        "status": "ok",
        "svg": svg_code,
        "svg_bytes": len(svg_code.encode("utf-8")),
        "live_text_count": len([t for t in req.text_items if str(t.get("text", "")).strip()]),
        "preview_png": pil_to_b64(preview),
    }


@app.post("/api/dense")
async def dense_perception(req: DenseReq):
    img = b64_to_pil(req.image)
    maps = compute_dense_maps(img)
    return {
        "status": "ok",
        "width": img.width,
        "height": img.height,
        **maps,
    }


@app.post("/api/upscale")
async def upscale(req: UpscaleReq):
    img = b64_to_pil(req.image)
    up = upscale_image_local(img, target_tier=req.tier)
    saved_path = ""
    if req.save_to_result:
        out_p = next_result_path(f"{req.slug}_{req.tier.upper()}", ".png")
        up.save(out_p, format="PNG")
        saved_path = str(out_p)
    # Return full-res if <= 4K, else crisp preview for browser responsiveness while full 8K is saved on disk
    preview = up if max(up.width, up.height) <= 3840 else up.resize((2048, int(2048 * up.height / up.width)), Image.Resampling.LANCZOS)
    return {
        "status": "ok",
        "tier": req.tier.upper(),
        "orig_size": [img.width, img.height],
        "upscaled_size": [up.width, up.height],
        "saved_path": saved_path,
        "image": pil_to_b64(preview),
    }


@app.post("/api/export")
async def export_asset(req: ExportReq):
    fmt = req.format.lower().strip()
    if fmt == "png":
        comp = render_composite_png(req.width, req.height, req.layers, req.text_items)
        buf = io.BytesIO()
        comp.save(buf, format="PNG")
        raw = buf.getvalue()
        mime = "image/png"
        ext = ".png"
    elif fmt == "svg":
        svg_str = build_layered_svg_document(req.width, req.height, req.layers, req.text_items, req.vector_mode)
        raw = svg_str.encode("utf-8")
        mime = "image/svg+xml"
        ext = ".svg"
    elif fmt == "psd":
        raw = build_psd_bytes(req.width, req.height, req.layers, req.text_items)
        mime = "application/octet-stream"
        ext = ".psd"
    elif fmt == "pptx":
        raw = build_pptx_bytes(req.width, req.height, req.layers, req.text_items)
        mime = "application/vnd.openxmlformats-officedocument.presentationml.presentation"
        ext = ".pptx"
    else:
        raise HTTPException(status_code=400, detail=f"지원하지 않는 포맷: {fmt}")

    saved_path = ""
    if req.save_to_result:
        out_p = next_result_path(req.slug, ext)
        out_p.write_bytes(raw)
        saved_path = str(out_p)

    return {
        "status": "ok",
        "format": fmt,
        "bytes": len(raw),
        "saved_path": saved_path,
        "filename": Path(saved_path).name if saved_path else f"{req.slug}{ext}",
        "mime": mime,
        "data_b64": base64.b64encode(raw).decode("ascii"),
    }


@app.get("/api/zzcopy/latest")
async def zzcopy_latest():
    """Load latest capture from workspace zzcopy/ folder or live Windows clipboard."""
    zzcopy_dir = WORKSPACE_DIR / "zzcopy"
    if zzcopy_dir.is_dir():
        imgs = sorted(
            [p for p in zzcopy_dir.iterdir() if p.is_file() and p.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp"}],
            key=lambda p: p.stat().st_mtime,
            reverse=True,
        )
        if imgs:
            pil_img = Image.open(imgs[0]).convert("RGBA")
            return {"status": "ok", "source": str(imgs[0]), "width": pil_img.width, "height": pil_img.height, "image": pil_to_b64(pil_img)}

    try:
        from PIL import ImageGrab
        clip = ImageGrab.grabclipboard()
        if isinstance(clip, Image.Image):
            pil_img = clip.convert("RGBA")
            return {"status": "ok", "source": "windows-clipboard", "width": pil_img.width, "height": pil_img.height, "image": pil_to_b64(pil_img)}
    except Exception:
        pass

    raise HTTPException(status_code=404, detail="zzcopy 폴더나 클립보드에 이미지가 없습니다. Win+Shift+S로 캡처 후 다시 눌러주세요.")


def main():
    import argparse
    import threading
    import webbrowser
    import uvicorn

    parser = argparse.ArgumentParser(description="zz나노바나나3 (/zz31nanobanana3) Local Studio Server")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=7860)
    parser.add_argument("--no-browser", action="store_true")
    args = parser.parse_args()

    url = f"http://{args.host}:{args.port}"
    print("=" * 78)
    print("  [ZZ-OS 31] zz나노바나나3 (/zz31nanobanana3) — $0 SOTA Open-Source Studio")
    print("=" * 78)
    print(f"  Studio URL  : {url}")
    print(f"  Export Dir  : {EXPORT_DIR}")
    print(f"  Engines     : OpenCV/HardMask=ON | rembg={HAS_REMBG} | OCR={HAS_RAPIDOCR} | PSD={HAS_PSD_TOOLS} | PPTX={HAS_PPTX}")
    print("=" * 78)

    if not args.no_browser:
        threading.Timer(1.2, lambda: webbrowser.open(url)).start()

    uvicorn.run(app, host=args.host, port=args.port, log_level="info")


if __name__ == "__main__":
    main()
