#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ZZ-OS [58] /zz58humanprompt (= /zzhumanprompt · /zz휴먼프롬프트)
5대 프롬프트 코드(KILLCRITIC · ALT3 · X10THINK · ELI10 · /HUMAN) 컴파일·코드사전·AI티 감사 엔진
- Based on public prompt-engineering concepts from YouTube Shorts R87a8A6uTxA
- 100% Python 3 Standard Library · Clean-Room $0 Permissive (PSF)
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

CODES: dict[str, dict[str, str]] = {
    "KILLCRITIC": {
        "position": "front",
        "slash": "none",
        "title": "아첨 제거 · 냉철 비판 감사",
        "rule": (
            "습관적 칭찬·맞장구를 금지한다. 안 되는 점·허점·리스크는 '왜 안 되는지' 근거와 함께 먼저 지적하고, "
            "맞는 점·강점은 '왜 맞는지' 이유를 구분해 제시한 뒤 현실적인 수정 대안을 제안한다."
        ),
    },
    "X10THINK": {
        "position": "front",
        "slash": "none",
        "title": "전제 검증 · 10배 깊은 구조 분석",
        "rule": (
            "즉답하지 말고 질문에 숨은 전제·가정·제약조건·반례를 먼저 점검한 뒤, "
            "1차 원인 → 2차 파급효과 → 실행 우선순위 순으로 깊게 구조화해 답한다. "
            "(참고: 모델 자체 추론 레벨은 설정에서 함께 상향할 것)"
        ),
    },
    "/HUMAN": {
        "position": "front",
        "slash": "required",
        "title": "AI 티 제거 · 자연스러운 사람 말투",
        "rule": (
            "기계적 번역투('~할 뿐만 아니라', '결론적으로', '혁신적인 패러다임'), 과도한 감탄사·불릿 나열을 제거하고 "
            "실제 사람이 말하듯 담백하고 자연스러운 한국어 문장으로 작성한다. "
            "(참고: AI 탐지 통과를 보장하지 않으므로 기관·과제 규정을 우선 준수할 것)"
        ),
    },
    "ALT3": {
        "position": "back",
        "slash": "none",
        "title": "서로 다른 3가지 대안 동시 제시",
        "rule": (
            "단일 답 대신 전략·관점·톤이 뚜렷하게 다른 A안·B안·C안 3가지 버전을 한 번에 제시하고, "
            "각 버전의 장단점과 가장 잘 맞는 사용 상황을 비교한다."
        ),
    },
    "ELI10": {
        "position": "back",
        "slash": "none",
        "title": "10살도 이해하는 초간단 비유 풀이",
        "rule": (
            "전문용어·영어 약어·복잡한 수식을 빼고, 10살 초등학생이나 비전공 어르신도 "
            "단번에 알아들을 수 있는 일상 비유와 짧은 문장으로 쉽게 설명한다."
        ),
    },
}

PRESETS = [
    {
        "id": "P01",
        "name": "사업·기획서 레드팀 감사",
        "codes": ["KILLCRITIC", "X10THINK"],
        "example": "KILLCRITIC X10THINK 신규 모바일 앱 출시 전략의 치명적 약점과 검증 항목을 찾아줘",
    },
    {
        "id": "P02",
        "name": "초등학생·어르신 초간단 안내문",
        "codes": ["/HUMAN", "ELI10"],
        "example": "/HUMAN 스마트폰 와이파이 연결하는 방법을 어르신과 초등학생도 이해하게 설명해줘 ELI10",
    },
    {
        "id": "P03",
        "name": "사람 말투 카피라이팅 3종",
        "codes": ["/HUMAN", "ALT3"],
        "example": "/HUMAN 교회 행사 초대 카톡 메시지 써줘 ALT3",
    },
    {
        "id": "P04",
        "name": "전제 검증 후 3대 전략 비교",
        "codes": ["X10THINK", "ALT3"],
        "example": "X10THINK 우리 소상공인 매장 재방문율을 높이는 전략 짜줘 ALT3",
    },
    {
        "id": "P05",
        "name": "완전무결 기획 최종 심사 + 대안 3종",
        "codes": ["KILLCRITIC", "X10THINK", "ALT3"],
        "example": "KILLCRITIC X10THINK 무료 체험 후 유료 전환 퍼널 설계안 검토하고 대안 3개 줘 ALT3",
    },
    {
        "id": "P06",
        "name": "난해한 기술 문서 → 쉬운 사람 말투 3버전",
        "codes": ["/HUMAN", "ELI10", "ALT3"],
        "example": "/HUMAN 클라우드 CDN과 캐시 무효화 개념을 설명해줘 ELI10 ALT3",
    },
]

AI_CLICHES = [
    "혁신적인",
    "패러다임",
    "시너지를 극대화",
    "결론적으로 말씀드리자면",
    "뿐만 아니라",
    "획기적인",
    "최적화된 솔루션",
    "좋은 질문입니다",
    "훌륭한 아이디어입니다",
    "다양한 측면에서",
    "핵심적인 역할을 합니다",
    "종합적으로 고려할 때",
]


def normalize_codes(raw_codes: str) -> list[str]:
    result: list[str] = []
    for part in re.split(r"[,\s+]+", raw_codes.strip()):
        if not part:
            continue
        up = part.upper()
        if up == "HUMAN":
            up = "/HUMAN"
        elif up in ("/KILLCRITIC", "/ALT3", "/X10THINK", "/ELI10"):
            up = up[1:]
        if up in CODES and up not in result:
            result.append(up)
    return result


def build_shortcut_line(codes: list[str], prompt: str) -> str:
    front = [c for c in codes if CODES[c]["position"] == "front"]
    back = [c for c in codes if CODES[c]["position"] == "back"]
    parts = [*front, prompt.strip(), *back]
    return " ".join(p for p in parts if p)


def cmd_compile(args: argparse.Namespace) -> None:
    codes = normalize_codes(args.codes)
    if not codes:
        print("[ERR] 유효한 코드가 없습니다. 사용 가능: KILLCRITIC, ALT3, X10THINK, ELI10, /HUMAN")
        sys.exit(1)

    shortcut = build_shortcut_line(codes, args.prompt)
    rules_block = "\n".join(
        f"- [{c} · {CODES[c]['title']}]: {CODES[c]['rule']}" for c in codes
    )

    compiled = (
        f"[단축 실행문]\n{shortcut}\n\n"
        f"[복사해 바로 쓰는 구조화 프롬프트]\n"
        f"아래 약속 규칙을 모두 엄격히 지켜서 답변해 주세요:\n"
        f"{rules_block}\n\n"
        f"[질문 / 요청]\n{args.prompt.strip()}\n"
    )
    print(compiled)
    if args.out:
        out_p = Path(args.out)
        out_p.parent.mkdir(parents=True, exist_ok=True)
        out_p.write_text(compiled, encoding="utf-8")
        print(f"[SAVED] {out_p}")


def cmd_dictionary(args: argparse.Namespace) -> None:
    lines = [
        "# [코드 사전] 5대 휴먼 프롬프트 약속 코드 (ChatGPT 사용자 지정 지침 · Claude · Gemini · CLI 공용)",
        "",
        "내가 질문 맨 앞이나 맨 뒤에 아래 코드를 붙이면, 매번 설명하지 않아도 즉시 아래 규칙대로 답해 줘.",
        "(슬래시 `/`는 `/HUMAN`에만 붙이고 나머지 4개는 슬래시 없이 사용한다.)",
        "",
    ]
    for code, spec in CODES.items():
        pos_ko = "질문 맨 앞" if spec["position"] == "front" else "질문 맨 뒤"
        lines.append(f"- **{code}** ({pos_ko} · {spec['title']}): {spec['rule']}")
    lines.extend([
        "",
        "※ 여러 코드를 함께 붙이면 모든 규칙을 동시에 적용한다. 예: `KILLCRITIC /HUMAN <질문> ALT3`",
    ])
    text = "\n".join(lines) + "\n"
    print(text)
    if args.out:
        out_p = Path(args.out)
        out_p.parent.mkdir(parents=True, exist_ok=True)
        out_p.write_text(text, encoding="utf-8")
        print(f"[SAVED] {out_p}")


def cmd_audit(args: argparse.Namespace) -> None:
    text = args.text
    if args.file:
        text = Path(args.file).read_text(encoding="utf-8")
    text = (text or "").strip()
    if not text:
        print("[ERR] --text 또는 --file 로 검사할 글을 넣어주세요.")
        sys.exit(1)

    hits = [c for c in AI_CLICHES if c in text]
    bullet_lines = len(re.findall(r"(?m)^\s*[-*•]\s+", text))
    bold_count = len(re.findall(r"\*\*[^*]+\*\*", text))
    sentences = [s.strip() for s in re.split(r"[.!?\n]+", text) if s.strip()]
    avg_len = round(sum(len(s) for s in sentences) / max(1, len(sentences)), 1)

    penalty = len(hits) * 14 + max(0, bullet_lines - 4) * 3 + max(0, bold_count - 4) * 2
    if avg_len > 65:
        penalty += 12
    human_score = max(0, 100 - penalty)

    report = {
        "human_naturalness_score": human_score,
        "grade": "자연스러움(PASS)" if human_score >= 80 else "AI티 주의(/HUMAN 권장)" if human_score >= 55 else "AI티 강함(/HUMAN + ELI10 필수)",
        "ai_cliche_hits": hits,
        "avg_sentence_chars": avg_len,
        "bullet_lines": bullet_lines,
        "bold_spans": bold_count,
        "recommended_codes": ["/HUMAN", "ELI10"] if avg_len > 60 else ["/HUMAN"],
    }
    print(json.dumps(report, ensure_ascii=False, indent=2))


def cmd_presets(_args: argparse.Namespace) -> None:
    print("=" * 72)
    print("  ZZ-OS [58] /zzhumanprompt — 5대 코드 실전 조합 레시피")
    print("=" * 72)
    for p in PRESETS:
        print(f"  [{p['id']}] {p['name']} ({' + '.join(p['codes'])})")
        print(f"       예시: {p['example']}")
    print("=" * 72)


def main() -> None:
    ap = argparse.ArgumentParser(description="ZZ-OS [58] /zz58humanprompt — 5대 휴먼 프롬프트 코드 엔진")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p_comp = sub.add_parser("compile", help="5대 코드 조합 프롬프트 컴파일")
    p_comp.add_argument("--codes", required=True, help="예: KILLCRITIC,/HUMAN,ALT3")
    p_comp.add_argument("--prompt", required=True, help="원본 질문 또는 요청")
    p_comp.add_argument("--out", help="선택 저장 파일 경로")
    p_comp.set_defaults(func=cmd_compile)

    p_dict = sub.add_parser("dictionary", help="사용자 지정 지침용 5대 코드 사전 출력")
    p_dict.add_argument("--out", help="선택 저장 파일 경로")
    p_dict.set_defaults(func=cmd_dictionary)

    p_aud = sub.add_parser("audit", help="글의 AI 티 정량 진단 및 /HUMAN·ELI10 처방")
    p_aud.add_argument("--text", default="", help="진단할 텍스트")
    p_aud.add_argument("--file", help="진단할 파일 경로")
    p_aud.set_defaults(func=cmd_audit)

    p_pre = sub.add_parser("presets", help="실전 5대 코드 조합 레시피 조회")
    p_pre.set_defaults(func=cmd_presets)

    args = ap.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
