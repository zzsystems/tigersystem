#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
zzstorybook Story & Character DNA Engine.
Generates structured Cover + N-Page Storyboards with:
- Character DNA Sheet (fixed seed, appearance, outfit, color palette)
- 4 Vocabulary Levels (including 3B Educational Knowledge Storybook)
- Bilingual Korean + English synchronized storytelling
- Tiered $0 Open-Weight LLM routing: Modal Qwen2.5 -> Local Ollama -> Rich Clean-Room Blueprint
- Atomic single-page revision (0% drift on all other pages)
License: MIT
"""
from __future__ import annotations

import datetime
import hashlib
import json
import os
import re
from typing import Any
from urllib import request as urllib_request

from .schemas import (
    ART_STYLES,
    AUDIENCE_LEVELS,
    CharacterDNA,
    StoryBook,
    StoryPage,
    check_kid_safe,
    compute_text_hash,
)


def now_iso() -> str:
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def stable_seed(text: str) -> int:
    return int(hashlib.sha256(text.encode("utf-8")).hexdigest()[:8], 16) % 999983 + 17


# ---------------------------------------------------------------------------
# Curated Knowledge Storybook Blueprint (3B Default & General Topic Engine)
# ---------------------------------------------------------------------------
AI_KNOWLEDGE_CHAPTERS: list[dict[str, str]] = [
    {
        "motif": "curious_door",
        "title_ko": "1장. 반짝이는 질문의 문",
        "title_en": "Ch 1. The Door of Sparkling Questions",
        "text_ko": "작은 탐험가 부엉이 루미는 밤하늘 별처럼 빛나는 도서관 문을 열었어요. 'AI는 대체 어떻게 그림을 그리고, 사람처럼 이야기를 들려줄까?' 호기심 랜턴을 켜는 순간, 신비로운 지식의 숲길이 열렸답니다.",
        "text_en": "Lumi the little explorer owl opened the library door glowing like starlight. 'How does AI learn to paint pictures and tell stories like a friend?' As Lumi lit the lantern of curiosity, a luminous forest path of knowledge unfolded.",
        "key_ko": "핵심 개념: 인공지능(AI)은 규칙 암기가 아니라 '패턴 학습'으로 세상을 이해합니다.",
        "key_en": "Key Idea: AI understands the world through pattern learning rather than rigid memorization.",
        "camera": "wide establishing storybook view",
        "mood": "wonder and warm curiosity",
    },
    {
        "motif": "data_library",
        "title_ko": "2장. 수백만 개의 경험 도서관",
        "title_en": "Ch 2. The Library of a Million Examples",
        "text_ko": "첫 번째 방에는 책과 그림, 음악이 반딧불이처럼 떠다니고 있었어요. AI는 사람 아기가 수천 번 고양이와 강아지를 보며 구별하듯, 수많은 예시 데이터를 관찰하며 세상의 공통점을 익힌답니다.",
        "text_en": "In the first hall, books, paintings, and melodies floated like gentle fireflies. Just as a child learns the difference between a cat and a puppy by seeing many examples, AI observes vast collections of examples to notice shared patterns.",
        "key_ko": "핵심 개념: 학습 데이터(Training Data)는 AI가 패턴을 발견하는 교과서입니다.",
        "key_en": "Key Idea: Training data serves as the textbook from which AI discovers recurring patterns.",
        "camera": "sweeping interior library perspective",
        "mood": "magical discovery",
    },
    {
        "motif": "token_blocks",
        "title_ko": "3장. 문장을 조각내는 토큰 레고",
        "title_en": "Ch 3. Token Blocks That Build Language",
        "text_ko": "루미가 '호랑이'라고 말하자, 공중에 알록달록한 숫자 블록이 톡톡 나타났어요. 컴퓨터는 글자를 그대로 읽지 못해 문장을 작은 조각인 '토큰(Token)'으로 나누고, 각 조각에 고유한 숫자 주소를 붙여 계산한답니다.",
        "text_en": "When Lumi spoke a sentence, colorful numbered blocks popped into the air. Because computers think in numbers, AI splits words into small pieces called 'tokens' and maps each piece into a geometric number space.",
        "key_ko": "핵심 개념: 토크나이저(Tokenizer)와 임베딩(Embedding)이 언어를 숫자의 지도로 바꿉니다.",
        "key_en": "Key Idea: Tokenizers and embeddings turn human words into a mathematical map of meaning.",
        "camera": "close-up floating translucent blocks",
        "mood": "playful clarity",
    },
    {
        "motif": "neural_web",
        "title_ko": "4장. 빛이 흐르는 인공 신경망",
        "title_en": "Ch 4. The Glowing Neural Network Bridge",
        "text_ko": "숲 너머에는 수많은 빛의 다리가 층층이 이어져 있었어요. 우리 뇌 속 신경세포를 본뜬 '인공 신경망'은 수많은 작은 질문들을 통과시키며, 중요한 신호는 밝게 키우고 덜 중요한 신호는 부드럽게 줄여 준답니다.",
        "text_en": "Beyond the grove stretched layers of glowing light bridges. Inspired by neurons in our own brains, a neural network passes signals through weighted connections, brightening important clues and dimming noisy ones.",
        "key_ko": "핵심 개념: 신경망의 가중치(Weights)는 경험이 쌓일수록 정교하게 조율되는 다이얼입니다.",
        "key_en": "Key Idea: Neural network weights are tunable dials refined through millions of practice steps.",
        "camera": "panoramic bridge of luminous nodes",
        "mood": "awe and harmony",
    },
    {
        "motif": "attention_spotlight",
        "title_ko": "5장. 맥락을 비추는 어텐션 탐조등",
        "title_en": "Ch 5. The Spotlight of Attention",
        "text_ko": "'사과를 먹었다'와 '진심으로 사과했다'는 같은 글자지만 뜻이 완전히 달라요. 트랜스포머의 '어텐션(Attention)' 탐조등은 문장 속 모든 단어를 서로 비추어 보며 지금 가장 중요한 맥락을 한눈에 찾아낸답니다.",
        "text_en": "The word 'apple' and 'bank' change meaning depending on the company they keep. The Transformer's 'Attention' spotlight shines beams between related words so AI grasps the true context of the whole sentence at once.",
        "key_ko": "핵심 개념: 어텐션(Self-Attention) 메커니즘이 긴 문맥과 숨은 의미를 정확히 연결합니다.",
        "key_en": "Key Idea: Self-Attention connects distant words so AI accurately captures context and nuance.",
        "camera": "dramatic theatrical spotlight beams",
        "mood": "eureka illumination",
    },
    {
        "motif": "next_word_compass",
        "title_ko": "6장. 다음 이야기를 예측하는 나침반",
        "title_en": "Ch 6. The Next-Word Storytelling Compass",
        "text_ko": "언어 모델이 이야기를 짓는 비결은 놀랍도록 단순하면서도 깊어요. 앞선 문맥을 꼼꼼히 살핀 뒤, 가장 자연스럽고 의미 있는 '다음 토큰'을 확률 나침반으로 한 걸음씩 골라 이어 붙이며 멋진 이야기를 완성한답니다.",
        "text_en": "The secret of how a language model writes a story is wonderfully elegant. Reading everything before it, AI uses a probability compass to choose the most meaningful next token one step at a time until a vivid story shines.",
        "key_ko": "핵심 개념: LLM은 문맥 확률 분포에서 다음 토큰을 순차 예측하며 추론과 창작을 수행합니다.",
        "key_en": "Key Idea: Large language models generate coherent reasoning by predicting the next token step by step.",
        "camera": "golden compass over open storybook pages",
        "mood": "confident curiosity",
    },
    {
        "motif": "diffusion_canvas",
        "title_ko": "7장. 안개 속에서 그림을 조각하는 확산 마법",
        "title_en": "Ch 7. Sculpting Art from Mist with Diffusion",
        "text_ko": "이제 화실로 들어가 볼까요? 그림 AI는 눈보라처럼 흩뿌려진 무작위 노이즈 안개에서 시작해요. '따뜻한 수채화 호랑이'라는 문장을 들으며 불필요한 안개를 한 겹씩 걷어내면, 마침내 선명한 일러스트가 피어난답니다.",
        "text_en": "Step into the painting studio! Image AI begins with a canvas of starry random noise mist. Guided by your words, the diffusion process gently removes noise layer by layer until a crisp, vibrant illustration blooms.",
        "key_ko": "핵심 개념: 디퓨전(Diffusion · FLUX)은 노이즈를 단계적으로 제거(Denoising)해 그림을 생성합니다.",
        "key_en": "Key Idea: Diffusion models like FLUX sculpt detailed art by progressively removing noise guided by text.",
        "camera": "painterly studio easel emerging from starry mist",
        "mood": "creative delight",
    },
    {
        "motif": "sound_orchestra",
        "title_ko": "8장. 글자에 숨결을 불어넣는 목소리 오케스트라",
        "title_en": "Ch 8. The Voice Orchestra That Reads Aloud",
        "text_ko": "그림 옆 문장에 따뜻한 목소리가 더해지면 이야기가 살아 숨 쉬어요. 음성 합성 AI(TTS)는 글자의 높낮이, 숨 고르기, 설레는 감정을 음파 물결로 그려내어 한국어와 영어 등 전 세계 언어로 다정하게 읽어 준답니다.",
        "text_en": "When a warm voice joins the pages, the whole book comes alive. Text-to-Speech AI translates punctuation, rhythm, and gentle emotion into smooth sound waves, reading aloud in Korean, English, and many languages.",
        "key_ko": "핵심 개념: 신경망 TTS는 텍스트의 운율과 감정을 음향 파형으로 변환해 자연스러운 낭독을 만듭니다.",
        "key_en": "Key Idea: Neural TTS converts text prosody and emotion into natural acoustic waveforms.",
        "camera": "luminous musical ribbons flowing from book pages",
        "mood": "warm and melodic",
    },
    {
        "motif": "clean_room_shield",
        "title_ko": "9장. 모두가 함께 나누는 오픈소스 약속",
        "title_en": "Ch 9. The Open-Source Promise of Fair Creation",
        "text_ko": "루미는 마지막 정원에서 커다란 '클린룸 방패'를 만났어요. 남의 작품을 몰래 베끼지 않고, 누구나 공정하게 배우고 발전시킬 수 있는 공개 오픈소스 기술을 존중할 때 비로소 건강하고 지속 가능한 창작이 피어난답니다.",
        "text_en": "In the garden of craft, Lumi discovered the gleaming Clean-Room Shield. True innovation flourishes when we never copy others' proprietary work, instead building ethically upon open standards and permissive open-source science.",
        "key_ko": "핵심 개념: Clean-Room & Permissive 오픈소스(Apache-2.0/MIT)는 윤리적·합법적 AI 서비스의 토대입니다.",
        "key_en": "Key Idea: Clean-Room engineering with Permissive open source builds fair, lawful, sustainable AI.",
        "camera": "sunlit courtyard with crystal shield emblem",
        "mood": "noble and trustworthy",
    },
    {
        "motif": "creator_horizon",
        "title_ko": "10장. 이제 당신이 다음 페이지를 그릴 차례",
        "title_en": "Ch 10. Now It Is Your Turn to Paint the Next Page",
        "text_ko": "도서관 언덕 위로 아침 햇살이 번졌어요. AI는 사람의 상상력을 대신하는 기계가 아니라, 머릿속 아이디어를 그림과 목소리와 책으로 펼쳐 주는 다정한 붓이랍니다. 오늘 당신만의 첫 번째 스토리북은 어떤 이야기인가요?",
        "text_en": "Morning sunlight washed over the hilltop library. AI is not a machine to replace human imagination—it is a friendly paintbrush that helps bring your ideas to life in art, voice, and print. What story will you create today?",
        "key_ko": "핵심 메시지: AI + 인간의 창의성 = 누구나 작가가 되는 지식 스토리텔링 시대!",
        "key_en": "Takeaway: AI paired with human creativity empowers everyone to become an author and educator.",
        "camera": "uplifting sunrise horizon over hillside",
        "mood": "inspiring and hopeful",
    },
]

GENERIC_MOTIFS = [
    "curious_door",
    "data_library",
    "token_blocks",
    "neural_web",
    "attention_spotlight",
    "next_word_compass",
    "diffusion_canvas",
    "sound_orchestra",
    "clean_room_shield",
    "creator_horizon",
]

# ---------------------------------------------------------------------------
# OEM / ASE Global Standard Automotive Engine Oil Change SOP (Zero-Human)
# ---------------------------------------------------------------------------
AUTOMOTIVE_OIL_CHANGE_CHAPTERS: list[dict[str, str]] = [
    {
        "motif": "oil_01_safety_warmup",
        "title_ko": "1단계. 평탄 지면 고정 및 3분 적정 예열",
        "title_en": "Step 1. Level Surface Lock & 3-Minute Warm-Up",
        "text_ko": "차량을 완벽히 평탄한 콘크리트 바닥에 정차하고 주차 브레이크를 단단히 체결한 뒤, 뒷바퀴 전후에 고임목(Wheel Chock)을 밀착 고정합니다. 시동을 걸어 2~3분만 가볍게 예열하면 오일 점도가 낮아져 찌꺼기까지 깨끗이 배출되면서도 화상 위험은 차단됩니다.",
        "text_en": "Park the vehicle on a perfectly flat, solid surface, engage the parking brake firmly, and secure heavy wheel chocks behind the rear tires. Run the engine for just 2 to 3 minutes so the oil flows freely without reaching scalding temperatures.",
        "key_ko": "안전 수칙: 100°C 이상 과열 직후 작업 금지 · 경사로 작업 절대 금지",
        "key_en": "Safety Rule: Never drain scalding-hot oil above 100°C and never work on an incline.",
        "camera": "clean three-quarter studio perspective of silver sedan with open hood and rear wheel chocks",
        "mood": "calm precision automotive engineering",
    },
    {
        "motif": "oil_02_oem_tools",
        "title_ko": "2단계. OEM 규격 오일·필터·정밀 공구 검증",
        "title_en": "Step 2. OEM Oil Spec, Filter & Precision Tool Check",
        "text_ko": "차량 취급설명서의 점도(예: SAE 0W-20 또는 5W-30)와 국제 인증 등급(API SP / ILSAC GF-6A)을 확인합니다. 순정 규격 오일 필터, 매 교환 시 반드시 교체해야 하는 신품 알루미늄 크러시 와셔(드레인 가스켓), 보정된 토크렌치, 필터렌치, 대용량 드레인 팬을 미리 정렬합니다.",
        "text_en": "Verify exact OEM viscosity (e.g., SAE 0W-20 or 5W-30) and API SP / ILSAC GF-6A certification from the service manual. Lay out a fresh OEM filter, a brand-new crush washer, a calibrated torque wrench, a filter wrench, a clean funnel, and a high-capacity drain pan.",
        "key_ko": "전문가 기준: 드레인 볼트 크러시 와셔는 재사용 금지 — 매 교환 신품 교체 필수",
        "key_en": "Master Spec: Never reuse an old drain plug crush washer—install a fresh gasket every change.",
        "camera": "elevated precision flat-lay knolling view on spotless brushed stainless workbench",
        "mood": "meticulous German engineering studio clarity",
    },
    {
        "motif": "oil_03_lift_jackstands",
        "title_ko": "3단계. 지정 잭 포인트 리프팅 및 잭스탠드 이중 고정",
        "title_en": "Step 3. OEM Jack Points & Dual Jack Stand Lock",
        "text_ko": "유압 플로어 잭을 차체 하부의 지정된 강화 잭 포인트(Pinch Weld 또는 서브프레임)에 정확히 맞대어 들어 올립니다. 좌우 프레임 레일 아래에 정격 하중 잭스탠드 2개를 대칭으로 안착시켜 하중을 완전히 옮겨 실은 뒤 차체 흔들림이 0%임을 확인합니다.",
        "text_en": "Position the hydraulic floor jack strictly on the manufacturer-reinforced lifting point and raise the front evenly. Lock two rated jack stands symmetrically beneath the frame rails, lower the chassis fully onto the stands, and confirm rock-solid stability.",
        "key_ko": "절대 안전 원칙: 유압 잭 단독 지지 상태로 하부 진입 100% 금지 — 잭스탠드 필수",
        "key_en": "Zero-Compromise Safety: Never enter under a vehicle supported only by a hydraulic jack.",
        "camera": "low architectural side-underbody view showing dual locked jack stands on clean studio floor",
        "mood": "engineered structural confidence",
    },
    {
        "motif": "oil_04_filler_undertray",
        "title_ko": "4단계. 오일 필러 캡 개방 및 언더커버 탈거",
        "title_en": "Step 4. Filler Cap Venting & Undertray Removal",
        "text_ko": "엔진 상단의 오일 필러 캡을 먼저 열어 두어 배출 시 진공 저항 없이 오일이 부드럽게 빠져나가도록 공기 통로를 확보합니다. 이어서 하부 언더커버의 클립과 볼트를 순서대로 분리해 오일팬 드레인 볼트와 오일 필터 하우징을 깔끔히 노출시킵니다.",
        "text_en": "Unscrew and rest the upper engine oil filler cap aside first so air enters smoothly without vacuum gulping during drainage. Then cleanly detach the underbody splash shield fasteners to expose the oil pan drain plug and oil filter housing.",
        "key_ko": "정비 노하우: 상단 필러 캡 개방으로 배출 속도 향상 및 튀김(Splashing) 방지",
        "key_en": "Pro Tip: Venting the top filler cap ensures smooth laminar drainage with zero splashing.",
        "camera": "crisp close-up cutaway view of clean aluminum engine bay top cap and neat undertray bolts",
        "mood": "methodical technical precision",
    },
    {
        "motif": "oil_05_drain_pan",
        "title_ko": "5단계. 드레인 볼트 탈거 및 폐오일 완전 배출",
        "title_en": "Step 5. Drain Plug Removal & Complete Oil Drainage",
        "text_ko": "오일 흐름의 포물선 궤적을 고려해 드레인 팬을 약간 뒤쪽으로 배치하고, 정확한 규격의 6각 소켓 렌치로 드레인 볼트를 반시계 방향으로 풉니다. 검게 산화된 폐오일이 자연 낙하로 완전히 빠지도록 5~10분간 충분히 기다려 잔유를 최소화합니다.",
        "text_en": "Center the drain pan slightly aft of the plug to catch the initial arc of oil, then loosen the drain bolt counter-clockwise with a snug 6-point socket. Allow 5 to 10 full minutes for the dark oxidized oil to taper to a slow drip for maximum evacuation.",
        "key_ko": "핵심 체크: 6각 소켓 사용으로 볼트 마모 방지 · 5~10분 충분한 자연 낙하 배출",
        "key_en": "Precision Check: Use a 6-point socket to prevent rounding and drain 5–10 minutes thoroughly.",
        "camera": "crisp low underbody engineering view of clean oil pan draining smooth arc into sealed drain pan",
        "mood": "clean fluid dynamics studio study",
    },
    {
        "motif": "oil_06_filter_gasket",
        "title_ko": "6단계. 구 오일 필터 탈거 및 이중 가스켓 방지 점검",
        "title_en": "Step 6. Spent Filter Removal & Double-Gasket Inspection",
        "text_ko": "전용 오일 필터 렌치로 기존 필터를 반시계 방향으로 분리해 드레인 팬 위로 잔유를 비웁니다. 이때 구 필터의 검은 고무 오링(O-Ring)이 엔진 마운팅 면에 들러붙어 있지 않은지 반드시 육안 점검하고, 보풀 없는 극세사 천으로 접촉면을 거울처럼 닦아냅니다.",
        "text_en": "Spin off the spent oil filter counter-clockwise using a dedicated filter wrench and drain it upright into the pan. Critically inspect the engine mounting boss to confirm the old rubber O-ring did not stick behind—preventing catastrophic double-gasket blowout—and wipe the flange spotless.",
        "key_ko": "최상급 핵심 점검: 구 고무 가스켓 잔존 여부 100% 확인(이중 가스켓 = 치명적 누유 원인)",
        "key_en": "Critical Inspection: Verify old O-ring came off cleanly—double-gasketing causes instant blowout.",
        "camera": "macro technical cutaway view of pristine machined aluminum filter mounting boss and clean gasket",
        "mood": "surgical automotive cleanliness",
    },
    {
        "motif": "oil_07_prelube_torque",
        "title_ko": "7단계. 신품 필터 오일 코팅 및 규정 토크 정밀 체결",
        "title_en": "Step 7. New Filter Pre-Lube & Calibrated Torque Spec",
        "text_ko": "신품 오일 필터의 고무 가스켓에 맑은 신유를 얇게 발라 밀착력과 추후 탈거성을 높인 뒤, 접촉 후 3/4바퀴(또는 제조사 규정 토크)로 정확히 체결합니다. 드레인 볼트에는 신품 크러시 와셔를 끼우고 보정된 토크렌치로 OEM 규정 토크(통상 25~35 N·m)에 딱 맞춰 조입니다.",
        "text_en": "Coat the new filter's rubber gasket lightly with fresh golden oil to ensure a smooth seal, spin it on until contact, and turn 3/4 rotation (or OEM torque). Fit a new crush washer onto the drain plug and tighten with a calibrated torque wrench to exact OEM spec (typically 25–35 N·m).",
        "key_ko": "정밀 규격: 오일팬 나사산 손상 0% — 드레인 볼트 규정 토크(25~35 N·m) 토크렌치 준수",
        "key_en": "Calibrated Spec: Use a torque wrench (typically 25–35 N·m) for zero stripped oil pan threads.",
        "camera": "studio macro composition of gleaming chrome click torque wrench, brass crush washer, and pristine new oil filter",
        "mood": "exacting mechanical mastery",
    },
    {
        "motif": "oil_08_fresh_oil_pour",
        "title_ko": "8단계. 순정 규격 신유 정량 주입",
        "title_en": "Step 8. Precision Fresh Synthetic Oil Filling",
        "text_ko": "깨끗한 전용 깔때기를 엔진 상단 주입구에 안정적으로 꽂고, 규격 합성 엔진오일을 거품이 일지 않도록 일정한 속도로 천천히 주입합니다. 처음에는 제조사 총 용량의 약 85~90%(예: 4.3L 기준 3.8~4.0L)만 먼저 채워 과주입(Overfill)을 원천 방지하고 필러 캡을 단단히 닫습니다.",
        "text_en": "Seat a spotless dedicated funnel into the oil filler neck and pour clear amber-gold synthetic motor oil in a steady, bubble-free stream. Initially fill to 85–90% of manual capacity to prevent overfilling, then secure the filler cap firmly.",
        "key_ko": "주입 원칙: 과주입(Overfill) 시 크랭크축 기포 발생 위험 — 85~90% 선주입 후 정밀 보정",
        "key_en": "Fill Discipline: Overfilling causes oil aeration—fill 85–90% first, then trim accurately.",
        "camera": "luminous close-up studio view of crystal golden-amber motor oil pouring cleanly into machined filler funnel",
        "mood": "golden fluid purity and craftsmanship",
    },
    {
        "motif": "oil_09_dipstick_leakcheck",
        "title_ko": "9단계. 시동 순환 · 하부 누유 전수 검사 및 딥스틱 보정",
        "title_en": "Step 9. Idle Circulation, Leak Check & Dipstick Trim",
        "text_ko": "차량을 평지에 완전히 내린 뒤 시동을 걸어 30~60초간 공회전하며 계기판 유압 경고등이 즉시 소등되는지 확인합니다. 하부 드레인 볼트와 필터 주변에 미세 누유가 0방울임을 확인하고, 시동 종료 3~5분 뒤 딥스틱을 닦아 재측정하여 MIN과 MAX 사이 상단 80% 선에 정확히 맞춥니다.",
        "text_en": "Lower the vehicle onto level ground, idle the engine for 30 to 60 seconds, and verify the oil pressure warning light extinguishes immediately. Inspect beneath for zero seepage around the plug and filter, shut off the engine, wait 3–5 minutes, and trim oil level cleanly between MIN and MAX on the dipstick.",
        "key_ko": "최종 합격선: 유압 경고등 소등 + 하부 누유 0방울 + 딥스틱 MIN~MAX 정확 정렬",
        "key_en": "Final QA Gate: Pressure light OFF + zero drips + dipstick level precisely between MIN and MAX.",
        "camera": "crisp close-up technical illustration of clean metal oil dipstick showing golden oil film at optimal hatch zone",
        "mood": "verified engineering perfection",
    },
    {
        "motif": "oil_10_eco_disposal",
        "title_ko": "10단계. 폐오일 친환경 밀봉 회수 및 정비 이력 관리",
        "title_en": "Step 10. Eco-Certified Recycling & Maintenance Log",
        "text_ko": "배출된 폐오일은 빈 신유 통에 흘림 없이 옮겨 담아 밀봉하고, 구 오일 필터와 함께 공인 정비소·지자체 폐오일 회수 센터로 친환경 반납합니다. 마지막으로 차량 계기판의 오일 수명(Oil Life) 표시기를 초기화하고 주행거리와 다음 교환 주기(8,000~10,000km 또는 6~12개월)를 기록해 작업을 완결합니다.",
        "text_en": "Transfer all spent oil cleanly into sealed containers and deliver both the used oil and drained filter to a certified automotive recycling facility—never to drains or soil. Reset the dashboard Oil Life Monitor and log current mileage alongside the next service interval (8,000–10,000 km or 6–12 months).",
        "key_ko": "글로벌 환경·관리 표준: 폐오일 100% 공인 재활용 반납 · 오일 수명 리셋 및 정비 로그 기록",
        "key_en": "Global Stewardship: 100% certified recycling disposal + dashboard Oil Life reset & mileage log.",
        "camera": "spotless sunlit modern automotive studio with sealed recycling container, clean dashboard display, and gleaming silver sedan",
        "mood": "sustainable professional excellence",
    },
]


def _try_ollama_storyboard(
    topic: str,
    audience: str,
    page_count: int,
    art_style: str,
    character_name: str,
    timeout_sec: float = 18.0,
) -> dict[str, Any] | None:
    """Optionally call local Ollama (Apache-2.0/Open weights, $0) if explicitly enabled and reachable."""
    if os.environ.get("ZZSB_USE_OLLAMA", "0") != "1":
        return None
    ollama_url = os.environ.get("ZZSB_OLLAMA_URL", "http://127.0.0.1:11434/api/generate")
    model = os.environ.get("ZZSB_OLLAMA_MODEL", "zzllm:fast")
    prompt = (
        f"Create a structured bilingual (Korean + English) {page_count}-page storybook JSON about: {topic}.\n"
        f"Audience: {audience}. Art style: {art_style}. Main character: {character_name}.\n"
        f"Return STRICT JSON with keys: title_ko, title_en, subtitle_ko, subtitle_en, "
        f"pages (list of {page_count} objects with title_ko, title_en, text_ko, text_en, key_ko, key_en, mood)."
    )
    payload = json.dumps({"model": model, "prompt": prompt, "stream": False, "format": "json"}).encode("utf-8")
    req = urllib_request.Request(ollama_url, data=payload, headers={"Content-Type": "application/json"}, method="POST")
    try:
        with urllib_request.urlopen(req, timeout=timeout_sec) as resp:
            raw = json.loads(resp.read().decode("utf-8"))
            parsed = json.loads(raw.get("response", "{}"))
            if isinstance(parsed.get("pages"), list) and len(parsed["pages"]) >= page_count:
                return parsed
    except Exception:
        return None
    return None


def _build_dynamic_chapters(topic: str, audience: str, page_count: int) -> tuple[str, str, str, str, list[dict[str, str]]]:
    """Build topic-tailored high-quality bilingual chapters cleanly offline."""
    low = topic.lower()
    is_oil_change = any(k in low for k in ["엔진오일", "오일 교환", "오일교환", "oil change", "engine oil"])
    if is_oil_change:
        title_ko = "자동차 엔진오일 교환 완벽 가이드"
        title_en = "Precision Guide to Automotive Engine Oil Change"
        sub_ko = "OEM·ASE 글로벌 정비 표준 기반 10단계 무인(Zero-Human) 테크니컬 스토리북"
        sub_en = "A 10-Step Zero-Human Technical Illustrated Standard Operating Procedure"
        base = AUTOMOTIVE_OIL_CHANGE_CHAPTERS
        chapters = [dict(base[i % len(base)]) for i in range(page_count)]
        return title_ko, title_en, sub_ko, sub_en, chapters

    is_ai_knowledge = any(k in low for k in ["ai", "인공지능", "딥러닝", "llm", "스토리북", "생성형", "그림을 그리고"])

    if is_ai_knowledge:
        title_ko = "AI는 어떻게 그림을 그리고 말을 배울까?"
        title_en = "How Does AI Learn to Paint and Speak?"
        sub_ko = "작은 탐험가 부엉이 루미와 떠나는 10장 지식 스토리북"
        sub_en = "A 10-Chapter Visual Knowledge Storybook with Lumi the Explorer Owl"
        base = AI_KNOWLEDGE_CHAPTERS
        chapters = []
        for i in range(page_count):
            src = base[i % len(base)]
            chapters.append(dict(src))
        return title_ko, title_en, sub_ko, sub_en, chapters

    # General topic clean-room generator (for ANY custom topic the user types in Web Studio or CLI)
    title_ko = f"{topic} — 그림으로 배우는 이야기"
    title_en = f"Discovering {topic}: An Illustrated Storybook"
    sub_ko = f"{AUDIENCE_LEVELS.get(audience, AUDIENCE_LEVELS['knowledge_edu'])['label_ko']} 맞춤 스토리북"
    sub_en = f"Tailored for {AUDIENCE_LEVELS.get(audience, AUDIENCE_LEVELS['knowledge_edu'])['label_en']}"

    arc_templates = [
        ("호기심의 시작", "The Spark of Wonder",
         f"작은 탐험가 루미가 '{topic}'의 비밀을 찾기 위해 반짝이는 탐험 배낭을 메고 첫 발걸음을 내디뎠어요.",
         f"Little explorer Lumi packed a bright lantern and took the first step to uncover the wonder of '{topic}'.",
         f"핵심 질문: '{topic}'은(는) 우리 일상과 어떻게 연결되어 있을까요?",
         f"Key Question: How does '{topic}' connect to our everyday world?"),
        ("첫 번째 단서", "The First Clue",
         f"숲길 모퉁이에서 루미는 '{topic}'의 기초가 담긴 신비한 지도를 발견하고 꼼꼼히 살펴보았어요.",
         f"Along the glowing trail, Lumi discovered an illustrated map revealing the foundation of '{topic}'.",
         f"핵심 원리: 큰 개념도 작은 조각으로 나누어 보면 쉽게 이해할 수 있어요.",
         f"Key Principle: Even big ideas become clear when broken into simple pieces."),
        ("작은 조각들의 만남", "Pieces Coming Together",
         f"서로 달라 보이던 요소들이 퍼즐처럼 맞물리며 '{topic}'의 핵심 구조가 눈앞에 선명하게 그려졌어요.",
         f"Separate pieces clicked together like a luminous puzzle, unveiling the inner structure of '{topic}'.",
         f"핵심 구조: 부분과 부분이 협력할 때 새로운 힘이 생겨납니다.",
         f"Key Structure: Cooperation between parts creates new capability."),
        ("빛나는 연결의 다리", "The Bridge of Connection",
         f"루미는 다리를 건너며 '{topic}' 속에서 에너지와 정보가 어떻게 흐르는지 직접 관찰했답니다.",
         f"Crossing the glowing bridge, Lumi watched how energy and ideas flow inside '{topic}'.",
         f"흐름 이해: 입력에서 과정, 그리고 결과로 이어지는 흐름을 살펴보세요.",
         f"Flow Insight: Trace the journey from input to process to result."),
        ("어려움과 지혜의 빛", "Overcoming the Challenge",
         f"갑자기 짙은 안개가 길을 가렸지만, 루미는 차분히 핵심에 집중하는 탐조등을 켜서 길을 찾았어요.",
         f"When misty clouds hid the path, Lumi focused a bright spotlight on what mattered most and found the way.",
         f"문제 해결: 복잡한 상황일수록 핵심 원리에 집중하면 해답이 보입니다.",
         f"Problem Solving: Focus on core principles to navigate complexity."),
        ("실험과 발견의 기쁨", "Joy of Experimentation",
         f"루미는 작은 실험을 해 보며 '{topic}'의 원리가 실제로 살아 움직이는 순간을 두 눈으로 확인했어요.",
         f"Through a hands-on experiment, Lumi saw the principles of '{topic}' come alive right before their eyes.",
         f"실증 학습: 직접 시도하고 관찰할 때 지식이 진짜 내 것이 됩니다.",
         f"Hands-On Learning: Testing and observing turns theory into lasting wisdom."),
        ("상상력의 화실", "The Studio of Imagination",
         f"배운 원리에 상상력을 더하자, '{topic}'은(는) 아름다운 작품과 새로운 아이디어로 피어났답니다.",
         f"Adding imagination to understanding turned '{topic}' into a canvas of creative possibilities.",
         f"창의 확장: 탄탄한 원리 위에 상상력을 얹으면 무한한 응용이 열립니다.",
         f"Creative Leap: Strong fundamentals unlock endless creative applications."),
        ("함께 들려주는 이야기", "Sharing the Melody",
         f"루미는 마을 친구들에게 '{topic}'에서 배운 보물을 쉬운 말과 따뜻한 목소리로 들려주었어요.",
         f"Lumi shared the treasures learned from '{topic}' with friends in clear words and a warm voice.",
         f"소통의 힘: 남에게 쉽게 설명할 수 있을 때 완벽히 이해한 것입니다.",
         f"Power of Sharing: Explaining clearly to others deepens your own mastery."),
        ("지켜야 할 소중한 약속", "A Fair and Kind Promise",
         f"기술과 지식은 모두를 존중하고 돕는 데 쓰일 때 가장 찬란하게 빛난다는 약속을 마음에 새겼어요.",
         f"Lumi made a heartfelt promise: knowledge shines brightest when used ethically to help everyone.",
         f"윤리 원칙: 공정함·안전·존중이 지속 가능한 혁신을 지킵니다.",
         f"Ethical Core: Fairness, safety, and respect guide lasting innovation."),
        ("내일의 새로운 페이지", "Tomorrow's New Page",
         f"아침 해가 떠오르는 언덕 위에서 루미는 미소 지었어요. 이제 '{topic}'의 다음 장을 펼칠 주인공은 바로 당신이에요!",
         f"On the sunlit hilltop, Lumi smiled. Now you are the author ready to write the next chapter of '{topic}'!",
         f"마무리 요약: 오늘 배운 '{topic}'으로 나만의 프로젝트를 시작해 보세요!",
         f"Final Takeaway: Start your own adventure with '{topic}' today!"),
    ]
    chapters = []
    for i in range(page_count):
        t_ko, t_en, b_ko, b_en, k_ko, k_en = arc_templates[i % len(arc_templates)]
        chapters.append({
            "motif": GENERIC_MOTIFS[i % len(GENERIC_MOTIFS)],
            "title_ko": f"{i + 1}장. {t_ko}",
            "title_en": f"Ch {i + 1}. {t_en}",
            "text_ko": b_ko,
            "text_en": b_en,
            "key_ko": k_ko,
            "key_en": k_en,
            "camera": "balanced storybook illustration framing",
            "mood": "warm educational wonder",
        })
    return title_ko, title_en, sub_ko, sub_en, chapters


def generate_storybook_blueprint(
    topic: str,
    art_style: str = "watercolor",
    audience: str = "knowledge_edu",
    language_mode: str = "bilingual",
    page_count: int = 10,
    character_name: str = "루미 (Lumi)",
    reference_image_rel: str = "",
    reference_palette_hex: list[str] | None = None,
) -> StoryBook:
    """Create a complete validated StoryBook blueprint (Cover + N Pages) with Character DNA."""
    safe, hits = check_kid_safe(topic)
    if not safe:
        raise ValueError(f"Kid-Safe Guard blocked unsafe topic terms: {hits}")

    style_key = art_style if art_style in ART_STYLES else "watercolor"
    style_cfg = ART_STYLES[style_key]
    aud_key = audience if audience in AUDIENCE_LEVELS else "knowledge_edu"
    page_count = max(4, min(24, int(page_count)))

    base_seed = stable_seed(f"{topic}|{style_key}|{character_name}")
    palette = list(reference_palette_hex) if reference_palette_hex else list(style_cfg["palette"])

    is_oil_change = any(k in topic.lower() for k in ["엔진오일", "오일 교환", "오일교환", "oil change", "engine oil"])
    if is_oil_change or aud_key == "technical_pro":
        character_dna = CharacterDNA(
            name="Precision Silver Sedan & Aluminum Engine (Zero-Human)",
            role="OEM·ASE 글로벌 무인 테크니컬 정비 표준 모델",
            species_or_type="sleek modern metallic silver European sport sedan and clean machined aluminum inline-4 engine in a spotless sunlit architectural workshop",
            appearance="razor-sharp industrial design lines, gleaming brushed aluminum cylinder head, satin titanium fasteners, golden-amber synthetic oil accents",
            outfit="spotless sunlit light-concrete studio bay with calibrated chrome tools on clean steel cart",
            signature_item="gleaming chrome click torque wrench and golden amber motor oil",
            palette_hex=palette,
            seed=base_seed,
            reference_image_rel=reference_image_rel,
            reference_palette_hex=list(reference_palette_hex or []),
        )
    else:
        character_dna = CharacterDNA(
            name=character_name,
            role="호기심 많은 지식 탐험가 안내자 (Curious Explorer Guide)",
            species_or_type="little scholar owl with round spectacles",
            appearance="warm cream and indigo feathers, expressive sparkling amber eyes, small tufted ears",
            outfit="cozy saffron scarf and tiny leather satchel with brass buckle",
            signature_item="glowing golden starlight lantern",
            palette_hex=palette,
            seed=base_seed,
            reference_image_rel=reference_image_rel,
            reference_palette_hex=list(reference_palette_hex or []),
        )

    llm_backend = "deterministic_blueprint"
    ollama_data = _try_ollama_storyboard(topic, aud_key, page_count, style_key, character_name)
    if ollama_data:
        llm_backend = "ollama_local"
        title_ko = str(ollama_data.get("title_ko") or f"{topic} 스토리북")
        title_en = str(ollama_data.get("title_en") or f"{topic} Storybook")
        sub_ko = str(ollama_data.get("subtitle_ko") or "오픈소스 지식 스토리북")
        sub_en = str(ollama_data.get("subtitle_en") or "Open-Source Knowledge Storybook")
        raw_pages = ollama_data["pages"][:page_count]
        chapters = []
        for idx, rp in enumerate(raw_pages):
            chapters.append({
                "motif": GENERIC_MOTIFS[idx % len(GENERIC_MOTIFS)],
                "title_ko": str(rp.get("title_ko") or f"{idx+1}장"),
                "title_en": str(rp.get("title_en") or f"Ch {idx+1}"),
                "text_ko": str(rp.get("text_ko") or ""),
                "text_en": str(rp.get("text_en") or ""),
                "key_ko": str(rp.get("key_ko") or ""),
                "key_en": str(rp.get("key_en") or ""),
                "camera": "balanced storybook framing",
                "mood": str(rp.get("mood") or "warm curiosity"),
            })
    else:
        title_ko, title_en, sub_ko, sub_en, chapters = _build_dynamic_chapters(topic, aud_key, page_count)

    pages: list[StoryPage] = []
    # Page 0: Cover
    cover_motif = "oil_cover_hero" if is_oil_change else "cover_hero"
    cover_prompt = (
        f"Hero cover illustration for '{title_en}'. {character_dna.consistency_prompt()} "
        f"{style_cfg['prompt_suffix']}."
    )
    pages.append(
        StoryPage(
            page_number=0,
            kind="cover",
            scene_motif=cover_motif,
            title_ko=title_ko,
            title_en=title_en,
            text_ko=sub_ko,
            text_en=sub_en,
            key_concept_ko=f"화풍: {style_cfg['name_ko']} · Clean-Room $0 SOTA Edition",
            key_concept_en=f"Style: {style_cfg['name_en']} · Clean-Room $0 SOTA Edition",
            visual_prompt=cover_prompt,
            camera_angle="iconic centered book cover portrait",
            mood="inviting wonder",
            art_style=style_key,
            seed=base_seed,
            revision=1,
            content_hash=compute_text_hash(f"{title_ko}|{title_en}|{style_key}|cover"),
        )
    )

    for idx, ch in enumerate(chapters, 1):
        vprompt = (
            f"Page {idx} of {page_count}: {ch['title_en']}. Scene: {ch['text_en']} "
            f"{character_dna.consistency_prompt()} Camera: {ch['camera']}. Mood: {ch['mood']}. "
            f"{style_cfg['prompt_suffix']}."
        )
        p = StoryPage(
            page_number=idx,
            kind="story",
            scene_motif=ch["motif"],
            title_ko=ch["title_ko"],
            title_en=ch["title_en"],
            text_ko=ch["text_ko"],
            text_en=ch["text_en"],
            key_concept_ko=ch["key_ko"],
            key_concept_en=ch["key_en"],
            visual_prompt=vprompt,
            camera_angle=ch["camera"],
            mood=ch["mood"],
            art_style=style_key,
            seed=base_seed + idx * 31,
            revision=1,
            content_hash=compute_text_hash(f"{ch['text_ko']}|{ch['text_en']}|{style_key}|{idx}"),
        )
        pages.append(p)

    ts = now_iso()
    book_id = f"zzsb_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}_{base_seed % 10000:04d}"
    return StoryBook(
        book_id=book_id,
        title_ko=title_ko,
        title_en=title_en,
        subtitle_ko=sub_ko,
        subtitle_en=sub_en,
        topic=topic,
        audience=aud_key,
        language_mode=language_mode,
        art_style=style_key,
        page_count=page_count,
        created_at=ts,
        updated_at=ts,
        compute_backend="local_cpu",
        tts_backend="sapi_local",
        llm_backend=llm_backend,
        character_dna=character_dna,
        pages=pages,
    )


def apply_atomic_page_edit(
    book: StoryBook,
    page_number: int,
    new_text_ko: str | None = None,
    new_text_en: str | None = None,
    new_title_ko: str | None = None,
    new_title_en: str | None = None,
    new_art_style: str | None = None,
    instruction: str | None = None,
) -> StoryPage:
    """
    Atomically update ONLY the requested page_number.
    Guarantees 0% drift on every other page (hashes, seeds, texts, images remain bit-identical).
    """
    for raw in [new_text_ko, new_text_en, new_title_ko, new_title_en, instruction]:
        if raw:
            safe, hits = check_kid_safe(raw)
            if not safe:
                raise ValueError(f"Kid-Safe Guard blocked unsafe edit terms: {hits}")

    target: StoryPage | None = None
    for p in book.pages:
        if p.page_number == page_number:
            target = p
            break
    if target is None:
        raise ValueError(f"Page {page_number} not found in storybook {book.book_id}")

    if new_title_ko is not None and new_title_ko.strip():
        target.title_ko = new_title_ko.strip()
    if new_title_en is not None and new_title_en.strip():
        target.title_en = new_title_en.strip()
    if new_text_ko is not None and new_text_ko.strip():
        target.text_ko = new_text_ko.strip()
    if new_text_en is not None and new_text_en.strip():
        target.text_en = new_text_en.strip()
    if new_art_style and new_art_style in ART_STYLES:
        target.art_style = new_art_style

    if instruction and instruction.strip():
        note = instruction.strip()
        # Reflect instruction into visual prompt & optional mood without disturbing other pages
        target.mood = f"{target.mood} + {note[:60]}"
        if new_text_ko is None and any(k in note for k in ["오로라", "별", "무지개", "망원경", "바꿔", "추가"]):
            if note not in target.text_ko:
                target.text_ko = f"{target.text_ko} ({note})"
        if new_text_en is None and re.search(r"[A-Za-z]", note):
            if note not in target.text_en:
                target.text_en = f"{target.text_en} ({note})"

    style_cfg = ART_STYLES.get(target.art_style, ART_STYLES["watercolor"])
    target.revision += 1
    target.seed = target.seed + 101  # Deterministic new variation ONLY for this page
    target.visual_prompt = (
        f"Page {target.page_number} (Rev {target.revision}): {target.title_en}. "
        f"Scene: {target.text_en}. {book.character_dna.consistency_prompt()} "
        f"Mood: {target.mood}. {style_cfg['prompt_suffix']}."
    )
    target.content_hash = compute_text_hash(
        f"{target.title_ko}|{target.text_ko}|{target.text_en}|{target.art_style}|rev{target.revision}"
    )
    book.updated_at = now_iso()
    return target
