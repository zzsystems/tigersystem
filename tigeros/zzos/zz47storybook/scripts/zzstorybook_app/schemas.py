#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
zzstorybook Clean-Room Core Schemas, 10 Art Style Presets & Kid-Safe Guard.
License: MIT (100% Clean-Room TigerSYSTEM implementation, $0 Permissive stack).
"""
from __future__ import annotations

from dataclasses import dataclass, field, asdict
from typing import Any
import hashlib
import re

# ---------------------------------------------------------------------------
# 10 Official Clean-Room Art Style Presets
# ---------------------------------------------------------------------------
ART_STYLES: dict[str, dict[str, Any]] = {
    "watercolor": {
        "id": "watercolor",
        "name_ko": "한국 수채·잉크 동화",
        "name_en": "Korean Watercolor & Ink",
        "prompt_suffix": "delicate Korean picture book watercolor and fine ink illustration, warm hanji paper grain, soft pigment washes, luminous gentle lighting, expressive storybook composition",
        "palette": ["#2E4C6D", "#F2A154", "#E8E2D5", "#6B9080", "#C85A53"],
        "bg_top": "#F7F3EA",
        "bg_bottom": "#E4ECE9",
        "accent": "#2E4C6D",
    },
    "claymation": {
        "id": "claymation",
        "name_ko": "3D 클레이메이션",
        "name_en": "3D Stop-Motion Claymation",
        "prompt_suffix": "handcrafted 3D stop-motion polymer clay miniature scene, soft studio key light, tactile fingerprint texture, rounded adorable figures, shallow depth of field",
        "palette": ["#E76F51", "#2A9D8F", "#F4A261", "#264653", "#F6E7CB"],
        "bg_top": "#FFF3E0",
        "bg_bottom": "#D7ECE8",
        "accent": "#E76F51",
    },
    "crochet": {
        "id": "crochet",
        "name_ko": "코바늘 뜨개·펠트",
        "name_en": "Amigurumi Crochet & Felt Craft",
        "prompt_suffix": "cozy handmade amigurumi wool crochet and felt craft diorama, visible yarn knit stitches, soft warm nursery lighting, tactile textile depth",
        "palette": ["#D4746A", "#5B8E7D", "#F4D35E", "#4F5D75", "#FAF3E0"],
        "bg_top": "#FDF7E7",
        "bg_bottom": "#EFE5D1",
        "accent": "#D4746A",
    },
    "pixel_art": {
        "id": "pixel_art",
        "name_ko": "레트로 픽셀아트",
        "name_en": "16-Bit Storybook Pixel Art",
        "prompt_suffix": "charming 16-bit crisp pixel art storybook illustration, rich harmonious color dithering, vibrant RPG town lighting, clean pixel silhouettes",
        "palette": ["#3A506B", "#5BC0BE", "#F9C74F", "#F94144", "#1C2541"],
        "bg_top": "#1C2541",
        "bg_bottom": "#3A506B",
        "accent": "#5BC0BE",
    },
    "comics": {
        "id": "comics",
        "name_ko": "그래픽노블·코믹스",
        "name_en": "Modern Graphic Novel Comics",
        "prompt_suffix": "dynamic modern graphic novel comic book illustration, clean bold ink linework, subtle Ben-Day halftone shading, expressive storytelling angle",
        "palette": ["#1D3557", "#E63946", "#FFB703", "#457B9D", "#F1FAEE"],
        "bg_top": "#FFFDF5",
        "bg_bottom": "#DCEEF8",
        "accent": "#E63946",
    },
    "sketch": {
        "id": "sketch",
        "name_ko": "연필·어반스케치",
        "name_en": "Colored Pencil & Urban Sketch",
        "prompt_suffix": "expressive colored pencil and fountain pen urban sketch on textured sketchbook paper, visible hatching strokes, warm architectural detail",
        "palette": ["#3D405B", "#E07A5F", "#81B29A", "#F2CC8F", "#F4F1DE"],
        "bg_top": "#F9F6EC",
        "bg_bottom": "#EAE2CE",
        "accent": "#3D405B",
    },
    "coloring_book": {
        "id": "coloring_book",
        "name_ko": "컬러링북 흑백선화",
        "name_en": "Printable Coloring Book Line-Art",
        "prompt_suffix": "clean crisp black and white coloring book line art on pure white paper, bold clear outlines, zero grayscale shading, kid-friendly open regions ready to color",
        "palette": ["#111111", "#333333", "#FFFFFF", "#555555", "#000000"],
        "bg_top": "#FFFFFF",
        "bg_bottom": "#FFFFFF",
        "accent": "#111111",
    },
    "minhwa": {
        "id": "minhwa",
        "name_ko": "한국 민화·전통채색",
        "name_en": "Korean Traditional Minhwa Folk Painting",
        "prompt_suffix": "Korean traditional Minhwa folk art painting on aged mulberry hanji paper, harmonious obangsaek mineral pigments, auspicious clouds and pine motifs, refined ink contour",
        "palette": ["#1E4E79", "#C0392B", "#E6B422", "#2E7D5B", "#F3E8D2"],
        "bg_top": "#F5ECD7",
        "bg_bottom": "#E7D7B5",
        "accent": "#C0392B",
    },
    "papercut": {
        "id": "papercut",
        "name_ko": "페이퍼컷 디오라마",
        "name_en": "Layered Papercut Lightbox Diorama",
        "prompt_suffix": "intricate multi-layered papercut shadowbox diorama, crisp cardstock silhouettes, soft backlit depth shadows, warm theatrical glow",
        "palette": ["#2B2D42", "#EF8354", "#4F5D75", "#BFC0C0", "#FFF8F0"],
        "bg_top": "#2B2D42",
        "bg_bottom": "#4F5D75",
        "accent": "#EF8354",
    },
    "pastel": {
        "id": "pastel",
        "name_ko": "몽환 파스텔 드림",
        "name_en": "Dreamy Soft Pastel Illustration",
        "prompt_suffix": "dreamy soft chalk pastel storybook illustration, gentle starry bokeh, velvety color gradients, soothing bedtime mood",
        "palette": ["#6D597A", "#B56576", "#E56B6F", "#EAAC8B", "#F9F1F6"],
        "bg_top": "#FBF2F7",
        "bg_bottom": "#E4E0F5",
        "accent": "#6D597A",
    },
    "technical_studio": {
        "id": "technical_studio",
        "name_ko": "글로벌 테크니컬 스튜디오",
        "name_en": "Global Automotive & Industrial Technical Studio",
        "prompt_suffix": "museum-grade industrial design studio illustration, spotless sunlit European automotive engineering workshop, precision brushed aluminum and chrome tools, warm golden amber synthetic oil accents, zero humans, zero text",
        "palette": ["#1B2A41", "#D49A3A", "#E9EEF5", "#324A5F", "#C84B31"],
        "bg_top": "#162030",
        "bg_bottom": "#25364D",
        "accent": "#D49A3A",
    },
}

AUDIENCE_LEVELS: dict[str, dict[str, str]] = {
    "toddler_3_5": {
        "label_ko": "유아 (만 3~5세)",
        "label_en": "Early Childhood (Ages 3-5)",
        "style_note": "짧고 리듬감 있는 의성어·의태어 중심 2~3문장",
    },
    "kids_6_8": {
        "label_ko": "초등 저학년 (6~8세)",
        "label_en": "Early Readers (Ages 6-8)",
        "style_note": "호기심 질문과 따뜻한 비유 중심 3~4문장",
    },
    "elementary_9_12": {
        "label_ko": "초등 고학년·청소년 (9~12세)",
        "label_en": "Middle Grade (Ages 9-12)",
        "style_note": "핵심 원리를 쉬운 스토리 비유로 풀어내는 4~5문장",
    },
    "knowledge_edu": {
        "label_ko": "교육·강의용 지식 스토리북",
        "label_en": "Educational Knowledge Storybook",
        "style_note": "복잡한 과학·AI·기술 개념을 직관적 은유와 핵심 요약 노트로 해설하는 교육 스토리북",
    },
    "technical_pro": {
        "label_ko": "글로벌 전문가 테크니컬 SOP (무인)",
        "label_en": "Global Professional Technical SOP (Zero-Human)",
        "style_note": "OEM·국제 정비 표준(ASE/ISO) 기반의 사람 없는 초정밀 테크니컬 일러스트 매뉴얼",
    },
}

# Kid-Safe Guard blocked patterns (clean, transparent, local safety filter)
BLOCKED_PATTERNS = [
    r"\b(gore|bloodbath|murder|suicide|self-harm|porn|nsfw|nude|explicit\s+sex|terrorist|bomb\s+making)\b",
    r"(자살|자해|음란물|성인물|살해\s*방법|폭탄\s*제조)",
]


def check_kid_safe(text: str) -> tuple[bool, list[str]]:
    """Verify prompt/text passes Kid-Safe Guard rules."""
    hits: list[str] = []
    for pat in BLOCKED_PATTERNS:
        m = re.search(pat, text, flags=re.IGNORECASE)
        if m:
            hits.append(m.group(0))
    return (len(hits) == 0, hits)


def compute_text_hash(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:12]


@dataclass
class CharacterDNA:
    name: str
    role: str
    species_or_type: str
    appearance: str
    outfit: str
    signature_item: str
    palette_hex: list[str]
    seed: int
    reference_image_rel: str = ""
    reference_palette_hex: list[str] = field(default_factory=list)

    def consistency_prompt(self) -> str:
        colors = ", ".join(self.palette_hex[:4])
        return (
            f"Recurring main character {self.name} ({self.species_or_type}): "
            f"{self.appearance}, wearing {self.outfit}, holding/carrying {self.signature_item}, "
            f"consistent color palette [{colors}], exact same character design across all pages."
        )


@dataclass
class StoryPage:
    page_number: int          # 0 = Cover, 1..N = Story Pages
    kind: str                 # "cover" | "story"
    scene_motif: str          # Visual motif key for deterministic/guided composition
    title_ko: str
    title_en: str
    text_ko: str
    text_en: str
    key_concept_ko: str       # Educational takeaway pill (for knowledge_edu mode)
    key_concept_en: str
    visual_prompt: str
    camera_angle: str
    mood: str
    art_style: str
    seed: int
    image_rel: str = ""
    coloring_rel: str = ""
    audio_ko_rel: str = ""
    audio_en_rel: str = ""
    audio_ko_duration: float = 0.0
    audio_en_duration: float = 0.0
    cues_ko: list[dict[str, Any]] = field(default_factory=list)
    cues_en: list[dict[str, Any]] = field(default_factory=list)
    revision: int = 1
    content_hash: str = ""


@dataclass
class StoryBook:
    book_id: str
    title_ko: str
    title_en: str
    subtitle_ko: str
    subtitle_en: str
    topic: str
    audience: str
    language_mode: str        # "ko" | "en" | "bilingual"
    art_style: str
    page_count: int
    created_at: str
    updated_at: str
    compute_backend: str      # "modal" | "colab" | "hf" | "local_cpu"
    tts_backend: str          # "modal_cosyvoice2" | "modal_kokoro" | "piper" | "sapi_local"
    llm_backend: str          # "modal_qwen" | "ollama_local" | "deterministic_blueprint"
    character_dna: CharacterDNA
    pages: list[StoryPage]
    exports: dict[str, str] = field(default_factory=dict)
    clean_room_attestation: str = (
        "100% Clean-Room Permissive SOTA implementation (/zz47storybook). "
        "Zero proprietary code, weights, trademarks, or UI copied from any commercial vendor."
    )

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "StoryBook":
        cd = CharacterDNA(**data["character_dna"])
        pages = [StoryPage(**p) for p in data["pages"]]
        return cls(
            book_id=data["book_id"],
            title_ko=data["title_ko"],
            title_en=data["title_en"],
            subtitle_ko=data.get("subtitle_ko", ""),
            subtitle_en=data.get("subtitle_en", ""),
            topic=data["topic"],
            audience=data["audience"],
            language_mode=data["language_mode"],
            art_style=data["art_style"],
            page_count=data["page_count"],
            created_at=data["created_at"],
            updated_at=data["updated_at"],
            compute_backend=data.get("compute_backend", "local_cpu"),
            tts_backend=data.get("tts_backend", "sapi_local"),
            llm_backend=data.get("llm_backend", "deterministic_blueprint"),
            character_dna=cd,
            pages=pages,
            exports=data.get("exports", {}),
            clean_room_attestation=data.get("clean_room_attestation", ""),
        )
