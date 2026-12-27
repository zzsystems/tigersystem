#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
TigerOS /zz56asd-ste100 (v2.0) — Andrej Karpathy ASD-STE100 (80% Rule)
& 5-Stage New-Tech Clone/Apply/Assetize Standard Engine.

License: MIT (Clean-Room $0 Python 3 stdlib only, zero external paid APIs)
"""
from __future__ import annotations

import argparse
import json
import pathlib
import re
import sys
from dataclasses import dataclass, asdict
from typing import List, Dict, Any

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

# Korean fluff, filler, marketing hype, and vague modifiers
KO_FLUFF_PATTERNS = [
    r"매우\s*", r"정말\s*", r"굉장히\s*", r"엄청나게\s*", r"대단히\s*",
    r"혁신적(?:인|으로|이고)\s*", r"획기적(?:인|으로|이고)\s*", r"압도적(?:인|으로|이고)\s*",
    r"성공적(?:인|으로)\s*", r"탁월한\s*", r"뛰어난\s*", r"놀라운\s*", r"다양한\s*", r"여러\s*가지\s*",
    r"전반적(?:인|으로)\s*", r"기본적(?:인|으로)\s*", r"사실상\s*",
    r"어느\s*정도\s*", r"다소\s*", r"상당히\s*", r"충분히\s*", r"크게\s*",
    r"효과적(?:인|으로)\s*", r"효율적(?:인|으로)\s*", r"체계적(?:인|으로)\s*",
    r"최대한\s*", r"가급적\s*", r"원활하(?:게|도록)\s*", r"적극적(?:인|으로)\s*",
    r"불가피하게\s*", r"활발하게\s*", r"안전하게\s*", r"정확하게\s*",
    r"바쁘시겠지만\s*", r"실례지만\s*", r"죄송하지만\s*", r"참고로\s*",
    r"무엇보다도?\s*", r"결과적으로\s*", r"결론적으로\s*말씀드리면,?\s*",
    r"쉽게\s*말해(?:서)?,?\s*", r"한마디로\s*",
]

EN_FLUFF_PATTERNS = [
    r"\bvery\s+", r"\breally\s+", r"\bextremely\s+", r"\bactually\s+",
    r"\bbasically\s+", r"\bessentially\s+", r"\bin order to\b",
    r"\brevolutionary\s+", r"\bgame-changing\s+", r"\bvarious\s+",
    r"\bseamlessly\s+", r"\beffortlessly\s+", r"\bsignificantly\s+",
]

# Verbose/hedged Korean sentence endings -> crisp active equivalents
KO_ENDING_REPLACEMENTS = [
    (r"주시는\s*것이\s*좋습니다\.?", "달라."),
    (r"되어지고\s*있으며\.?", "됐다."),
    (r"되었으며\.?", "됐다."),
    (r"하였으며\.?", "했다."),
    (r"이며\.?", "이다."),
    (r"감소한\s*것이다\.?", "감소했다."),
    (r"하는\s*것이\s*좋습니다\.?", "한다."),
    (r"하시는\s*것이\s*좋습니다\.?", "한다."),
    (r"하는\s*것이\s*바람직합니다\.?", "한다."),
    (r"할\s*수\s*있을\s*것으로\s*보입니다\.?", "할 수 있다."),
    (r"할\s*수\s*있을\s*것으로\s*예상됩니다\.?", "할 수 있다."),
    (r"라고\s*할\s*수\s*있습니다\.?", "이다."),
    (r"이라고\s*할\s*수\s*있습니다\.?", "이다."),
    (r"것으로\s*판단됩니다\.?", "것이다."),
    (r"것으로\s*사료됩니다\.?", "것이다."),
    (r"되어집니다\.?", "된다."),
    (r"되어지고\s*있습니다\.?", "되고 있다."),
    (r"이루어지고\s*있습니다\.?", "진행한다."),
    (r"진행되고\s*있습니다\.?", "진행 중이다."),
    (r"제공해\s*드리고\s*있습니다\.?", "제공한다."),
    (r"지원하고\s*있습니다\.?", "지원한다."),
    (r"가능합니다\.?", "가능하다."),
    (r"필요합니다\.?", "필요하다."),
    (r"있습니다\.?", "있다."),
    (r"없습니다\.?", "없다."),
    (r"됩니다\.?", "된다."),
    (r"합니다\.?", "한다."),
    (r"입니다\.?", "이다."),
]

KO_PASSIVE_MARKERS = [
    "되어지", "이루어지", "판단되", "사료되", "예상되", "보입니다", "할 수 있습니다",
    "것이 좋습니다", "라고 할 수", "진행되", "수행되",
]

KO_GREETING_PREFIXES = [
    r"^안녕하세요[^.!?\n]*[.!?\n]\s*",
    r"^반갑습니다[^.!?\n]*[.!?\n]\s*",
    r"^요청하신[^.!?\n]*정리해\s*드리겠습니다[.!?\n]\s*",
    r"^아래(?:와\s*같이|에)\s*안내해\s*드리겠습니다[.!?\n]\s*",
    r"^좋은\s*질문입니다[.!?\n]\s*",
]

NUMBER_COND_RE = re.compile(
    r"(?:\d+(?:[.,]\d+)?(?:\s*(?:%|퍼센트|원|만원|억원|명|개|건|초|분|시간|일|주|월|년|자|단어|어절|배|px|KB|MB|GB|TB|Hz|mm|cm|m|kg|V|A|W|ms|fps))?)"
    r"|(?:이상|이하|초과|미만|이내|까지|제외|필수|금지|단,|경우|조건|만약)"
)

SPLIT_CONJUNCTIONS = [
    r",\s*그리고\s+",
    r",\s*또한\s+",
    r",\s*하지만\s+",
    r",\s*그러나\s+",
    r"\s+그리고\s+",
    r"\s+또한\s+",
    r"\s+하지만\s+",
    r"\s+그러나\s+",
    r"되어지고\s*있으며,\s*",
    r"있으며,\s*",
    r"이며,\s*",
    r"하고,\s*",
    r"는데,\s*",
    r"지만,\s*",
    r"하므로\s+",
    r"이므로\s+",
    r"때문에\s+",
]


@dataclass
class SentenceAudit:
    index: int
    text: str
    char_len: int
    word_count: int
    over_limit: bool
    fluff_hits: List[str]
    passive_hits: List[str]
    numbers_conditions: List[str]


@dataclass
class AuditReport:
    sentence_count: int
    total_chars: int
    avg_chars: float
    avg_words: float
    over_limit_count: int
    fluff_count: int
    passive_count: int
    number_cond_tokens: List[str]
    score: int
    grade: str
    sentences: List[SentenceAudit]


def split_sentences(text: str) -> List[str]:
    clean = re.sub(r"\r\n?", "\n", text.strip())
    if not clean:
        return []
    raw_lines = [ln.strip() for ln in clean.split("\n") if ln.strip()]
    sentences: List[str] = []
    for line in raw_lines:
        # Strip markdown bullet prefixes for length measurement while preserving content
        line = re.sub(r"^(?:[-*•]\s+|\d+[.)]\s+|#+\s+)", "", line).strip()
        if not line:
            continue
        parts = re.split(r"(?<=[.!?])\s+(?=\S)", line)
        for p in parts:
            p = p.strip()
            if p:
                sentences.append(p)
    return sentences


def is_mostly_english(text: str) -> bool:
    ko_chars = len(re.findall(r"[가-힣]", text))
    en_chars = len(re.findall(r"[A-Za-z]", text))
    return en_chars > ko_chars * 2


def audit_text(text: str, ko_char_limit: int = 25, en_word_limit: int = 20) -> AuditReport:
    sents = split_sentences(text)
    if not sents:
        return AuditReport(0, 0, 0.0, 0.0, 0, 0, 0, [], 100, "S", [])

    eng_mode = is_mostly_english(text)
    audited: List[SentenceAudit] = []
    all_num_cond: List[str] = []
    total_chars = 0
    total_words = 0
    over_limit_cnt = 0
    fluff_cnt = 0
    passive_cnt = 0

    for idx, s in enumerate(sents, 1):
        char_len = len(re.sub(r"\s+", " ", s).strip())
        words = s.split()
        word_cnt = len(words)
        total_chars += char_len
        total_words += word_cnt

        over = (word_cnt > en_word_limit) if eng_mode else (char_len > ko_char_limit)
        if over:
            over_limit_cnt += 1

        fluff_hits: List[str] = []
        patterns = EN_FLUFF_PATTERNS if eng_mode else KO_FLUFF_PATTERNS
        for pat in patterns:
            for m in re.finditer(pat, s, flags=re.IGNORECASE):
                hit = m.group(0).strip()
                if hit:
                    fluff_hits.append(hit)
        fluff_cnt += len(fluff_hits)

        passive_hits = [mk for mk in KO_PASSIVE_MARKERS if mk in s] if not eng_mode else []
        passive_cnt += len(passive_hits)

        nums = [m.group(0).strip() for m in NUMBER_COND_RE.finditer(s)]
        all_num_cond.extend(nums)

        audited.append(
            SentenceAudit(
                index=idx,
                text=s,
                char_len=char_len,
                word_count=word_cnt,
                over_limit=over,
                fluff_hits=fluff_hits,
                passive_hits=passive_hits,
                numbers_conditions=nums,
            )
        )

    n = len(sents)
    avg_chars = round(total_chars / n, 1)
    avg_words = round(total_words / n, 1)

    # Scoring formula (0 ~ 100)
    score = 100.0
    if not eng_mode and avg_chars > 21:
        score -= min(35.0, (avg_chars - 21.0) * 1.4)
    elif eng_mode and avg_words > 18:
        score -= min(35.0, (avg_words - 18.0) * 2.0)

    score -= min(25.0, (over_limit_cnt / n) * 25.0)
    score -= min(25.0, fluff_cnt * 4.5)
    score -= min(15.0, passive_cnt * 4.0)

    final_score = max(0, min(100, int(round(score))))
    if final_score >= 90:
        grade = "S"
    elif final_score >= 80:
        grade = "A"
    elif final_score >= 65:
        grade = "B"
    elif final_score >= 50:
        grade = "C"
    else:
        grade = "D"

    return AuditReport(
        sentence_count=n,
        total_chars=total_chars,
        avg_chars=avg_chars,
        avg_words=avg_words,
        over_limit_count=over_limit_cnt,
        fluff_count=fluff_cnt,
        passive_count=passive_cnt,
        number_cond_tokens=all_num_cond,
        score=final_score,
        grade=grade,
        sentences=audited,
    )


def _split_long_ko_sentence(sent: str, limit: int) -> List[str]:
    if len(sent) <= limit:
        return [sent]
    for conj in SPLIT_CONJUNCTIONS:
        parts = re.split(conj, sent, maxsplit=1)
        if len(parts) == 2 and len(parts[0].strip()) >= 8 and len(parts[1].strip()) >= 8:
            left = parts[0].strip().rstrip(",")
            right = parts[1].strip()
            if not re.search(r"[.!?]$", left):
                if re.search(r"(?:다|요|함|됨)$", left):
                    left += "."
                else:
                    left += "한다." if re.search(r"(?:하|진행|검토|적용|제공|지원|생성|처리)$", left) else "."
            return _split_long_ko_sentence(left, limit) + _split_long_ko_sentence(right, limit)
    return [sent]


def rewrite_text(text: str, intensity: int = 80) -> Dict[str, Any]:
    """Deterministic $0 Clean-Room ASD-STE100 rewriter with 100% number preservation guard."""
    before = audit_text(text)
    working = text.strip()

    # 1) Strip greeting/meta preambles
    for g in KO_GREETING_PREFIXES:
        working = re.sub(g, "", working, flags=re.MULTILINE)

    sents = split_sentences(working)
    char_limit = 20 if intensity >= 95 else (25 if intensity >= 75 else 30)
    rewritten_sents: List[str] = []

    for s in sents:
        cur = s
        # Remove fluff modifiers
        if intensity >= 60:
            for pat in KO_FLUFF_PATTERNS:
                cur = re.sub(pat, "", cur)
            for pat in EN_FLUFF_PATTERNS:
                cur = re.sub(pat, "", cur, flags=re.IGNORECASE)

        # Clean redundant spaces
        cur = re.sub(r"\s{2,}", " ", cur).strip()
        cur = re.sub(r"\s+([,.!?])", r"\1", cur)

        # Split long compound sentences
        pieces = _split_long_ko_sentence(cur, char_limit) if intensity >= 70 else [cur]

        for p in pieces:
            p = p.strip()
            if not p:
                continue
            # Convert verbose/hedged endings
            if intensity >= 75:
                for pat, rep in KO_ENDING_REPLACEMENTS:
                    if re.search(pat + "$", p):
                        p = re.sub(pat + "$", rep, p)
                        break
            if not re.search(r"[.!?]$", p):
                p += "."
            rewritten_sents.append(p)

    output_text = "\n".join(rewritten_sents)
    after = audit_text(output_text)

    # Number & condition preservation check
    orig_nums = re.findall(r"\d+(?:[.,]\d+)?", text)
    after_nums = re.findall(r"\d+(?:[.,]\d+)?", output_text)
    preserved = 0
    temp_after = list(after_nums)
    for num in orig_nums:
        if num in temp_after:
            preserved += 1
            temp_after.remove(num)
    num_preservation = 100.0 if not orig_nums else round((preserved / len(orig_nums)) * 100.0, 1)

    char_reduction_pct = (
        round(((before.avg_chars - after.avg_chars) / before.avg_chars) * 100.0, 1)
        if before.avg_chars > 0
        else 0.0
    )

    return {
        "intensity": intensity,
        "output": output_text,
        "before": asdict(before),
        "after": asdict(after),
        "avg_char_delta": round(after.avg_chars - before.avg_chars, 1),
        "char_reduction_pct": char_reduction_pct,
        "number_preservation_pct": num_preservation,
        "orig_numbers": orig_nums,
    }


PROMPTS: Dict[str, Dict[str, str]] = {
    "basic": {
        "title": "기본 요청문 (카파시 ASD-STE100 80% 규칙)",
        "ko": (
            "[작성 규칙 — ASD-STE100 80% 적용]\n"
            "1. 한 문장에 한 가지 생각만 쓴다.\n"
            "2. 문장은 25자 이내로 짧게 끊는다.\n"
            "3. 꾸밈말·감탄사·모호한 수식어를 모두 뺀다.\n"
            "4. 행위 주체를 밝히고 능동태·현재형으로 쓴다.\n"
            "5. 숫자·기한·조건·예외는 하나도 빠짐없이 그대로 둔다.\n"
            "6. 문장이 지나치게 딱딱해지지 않게 80% 강도만 적용한다.\n"
            "주제: {topic}"
        ),
        "en": (
            "[Writing Rule — ASD-STE100 at 80%]\n"
            "1. Write one idea per sentence.\n"
            "2. Keep procedures under 20 words and descriptions under 25 words.\n"
            "3. Use active voice and simple present tense.\n"
            "4. Remove filler words, marketing adjectives, and hedging.\n"
            "5. Keep all numbers, thresholds, and conditions intact.\n"
            "6. Apply at ~80% strictness so the text stays natural.\n"
            "Topic: {topic}"
        ),
    },
    "report": {
        "title": "업무·공공 보고서 요청문",
        "ko": (
            "[보고서 작성 규칙 — ASD-STE100 80%]\n"
            "- 결론을 첫 줄에 쓴다. 인사말과 서론을 뺀다.\n"
            "- 모든 항목을 '핵심 사실 → 근거 수치 → 조치 사항' 3단으로 구성한다.\n"
            "- 한 문장은 25자 이내로 자른다. 피동형('~되어집니다')을 능동형으로 바꾼다.\n"
            "- 예산·일정·비율·조건 수치는 100% 원형 보존한다.\n"
            "보고서 주제: {topic}"
        ),
    },
    "email": {
        "title": "실무 이메일 요청문",
        "ko": (
            "[이메일 작성 규칙 — ASD-STE100 80%]\n"
            "- 첫 문장에 용건과 요청 기한을 적는다.\n"
            "- 배경 설명은 최대 3줄로 제한한다. 각 문장은 25자 이내로 쓴다.\n"
            "- 완곡 표현('검토 부탁드리겠습니다') 대신 명확한 행동('금요일 15시까지 승인 회신 바랍니다')을 적는다.\n"
            "- 날짜·시각·담당자·조건을 100% 보존한다.\n"
            "이메일 용건: {topic}"
        ),
    },
    "meeting": {
        "title": "회의록·액션아이템 요청문",
        "ko": (
            "[회의록 작성 규칙 — ASD-STE100 80%]\n"
            "- 잡담과 반복 발언을 삭제한다.\n"
            "- '결정 사항 / 미결 쟁점 / 실행 항목(담당자·기한·완료조건)' 3개 표로만 정리한다.\n"
            "- 각 항목은 1문장 20자 이내 단문으로 쓴다.\n"
            "- 숫자·일정·담당자 실명을 누락 없이 유지한다.\n"
            "회의 주제: {topic}"
        ),
    },
    "claude_md": {
        "title": "CLAUDE.md / SKILL.md 영구 규칙 주입 블록",
        "ko": (
            "## Writing Style (ASD-STE100 — 80% Rule)\n"
            "- Put the conclusion first. Skip greetings and filler.\n"
            "- Write one idea per sentence. Target <= 25 Korean chars (<= 20 English words).\n"
            "- Use active voice and consistent terms (1 word = 1 meaning).\n"
            "- Remove marketing fluff ('매우', '혁신적인', '다양한', '사실상').\n"
            "- Preserve 100% of numbers, deadlines, formulas, and constraints.\n"
            "- Apply at 80% strictness so tone remains clear and natural.\n"
            "- Escalate via Karpathy 4-Step Ladder if text alone is insufficient:\n"
            "  L1 STE100 Text -> L2 Diagram -> L3 Interactive HTML -> L4 Video."
        ),
    },
    "newtech": {
        "title": "TigerOS 1단계 신기술 홍보영상 본질 해체 요청문",
        "ko": (
            "[신기술 본질 해체 — ASD-STE100 5항목 표준]\n"
            "대상 기술/영상: {topic}\n"
            "과장·홍보 수식어를 모두 제거하고 아래 5항목만 각 3~5문장(25자 이내)으로 작성하라.\n"
            "1. 문제(Problem): 무엇이 실패하거나 느린가.\n"
            "2. 핵심 메커니즘(Mechanism): 어떤 규칙·모델·구조로 해결하는가.\n"
            "3. 정량 효과(Metric): 전/후 수치가 어떻게 변하는가.\n"
            "4. 제약 조건(Constraint): 언제 깨지거나 비용이 발생하는가.\n"
            "5. Clean-Room $0 대체 설계(/zzsota + /zzopensource): 어떤 오픈소스로 100% 재현하는가.\n"
            "마지막 줄에 [Drop / Lite / Full] 게이트 판정과 근거 1줄을 출력하라."
        ),
    },
}


def build_ladder(topic: str, complexity: str) -> Dict[str, Any]:
    levels = [
        {
            "level": 1,
            "name": "L1 · ASD-STE100 정제 텍스트",
            "tool": "/zz56asd-ste100 (/zz정비매뉴얼)",
            "format": "단문 25자 이내 · 1문장 1개념 · 숫자 100% 보존",
            "recommended": True,
        },
        {
            "level": 2,
            "name": "L2 · 구조 다이어그램 (Mermaid / SVG)",
            "tool": "/zz23direct(d) · Mermaid Flowchart",
            "format": "입력 → 처리 → 출력 흐름도 및 전/후 비교표",
            "recommended": complexity in ("medium", "high", "extreme"),
        },
        {
            "level": 3,
            "name": "L3 · 인터랙티브 웹 시뮬레이터 (Dual-Display HTML)",
            "tool": "/zz26direct(webapp) · /zz40craft(webapp)",
            "format": "파라미터를 직접 조작하며 전/후 수치를 실측하는 단일 HTML 앱",
            "recommended": complexity in ("high", "extreme"),
        },
        {
            "level": 4,
            "name": "L4 · 해설 쇼츠 / 시연 영상 (MP4)",
            "tool": "/zz24direct(v) · /zz38craft(v)",
            "format": "30~60초 핵심 시연 + 자막 동기화 영상",
            "recommended": complexity == "extreme",
        },
    ]
    return {"topic": topic, "complexity": complexity, "ladder": levels}


def dissect_newtech(
    title: str,
    url: str,
    problem: str,
    mechanism: str,
    metric: str,
    constraint: str,
    oss: str,
) -> Dict[str, Any]:
    sections = {
        "problem": rewrite_text(problem, 80)["output"],
        "mechanism": rewrite_text(mechanism, 80)["output"],
        "metric": rewrite_text(metric, 80)["output"],
        "constraint": rewrite_text(constraint, 80)["output"],
        "oss": rewrite_text(oss, 80)["output"],
    }
    combined = "\n".join(sections.values())
    rep = audit_text(combined)
    # Auto gate logic
    has_metric = len(rep.number_cond_tokens) > 0
    has_oss = len(oss.strip()) >= 10
    if has_metric and has_oss:
        gate = "FULL"
    elif has_oss:
        gate = "LITE"
    else:
        gate = "DROP"

    is_cross_os = bool(re.search(r"ste100|표준|규칙|프롬프트|감사|os|공용|횡단", title + " " + mechanism, re.I))
    asset_target = (
        "/zzskills (zzskill[NNNN]) + /zzos (/zzNN 4조1셋트 · 전 프로젝트 횡단 공용 엔진 동시 승격)"
        if (gate == "FULL" and is_cross_os)
        else ("/zzskills (zzskill[NNNN] · 특정 도메인/사례 카트리지)" if gate != "DROP" else "1단계 요약만 보관 후 종료 (Drop)")
    )

    md = (
        f"# [1단계 ASD-STE100 본질 해체] {title}\n\n"
        f"- **원본 URL**: {url or 'N/A'}\n"
        f"- **게이트 판정**: **{gate}** (STE100 점수: `{rep.score}/100 ({rep.grade})` · 평균 문장 `{rep.avg_chars}자` · 벤치마크 `33자→21자`)\n"
        f"- **자산화 승격 기준**: {asset_target}\n\n"
        f"## 1. 문제 (Problem)\n{sections['problem']}\n\n"
        f"## 2. 핵심 메커니즘 (Mechanism)\n{sections['mechanism']}\n\n"
        f"## 3. 정량 효과 (Metric)\n{sections['metric']}\n\n"
        f"## 4. 제약 조건 (Constraint)\n{sections['constraint']}\n\n"
        f"## 5. Clean-Room $0 대체 설계 (/zzsota + /zzopensource)\n{sections['oss']}\n\n"
        f"## 6. 5단계 표준 실행 경로\n"
        f"- 실행 순서: `GitHub(원천)` -> `AWS(zzarchive.kr) · Vercel · HuggingFace` -> `모두아이(최종 URL 등록)`\n"
        f"- 보고 순서: `(모두아이) - (AWS) - (허깅페이스) - (Vercel) - (GitHub)`\n"
    )
    return {"title": title, "url": url, "gate": gate, "asset_target": asset_target, "audit": asdict(rep), "markdown": md}


def cmd_guide() -> None:
    print("=" * 84)
    print("  /zz56asd-ste100 (v2.0) — 카파시 ASD-STE100 (80% 규칙 · 33자->21자) & 5단계 표준 엔진")
    print("=" * 84)
    print("  [5대 STE100 규칙]")
    print("   1) 1문장 = 1개념 (한국어 25자 / 영어 20단어 이내 · 벤치마크 33자->21자)")
    print("   2) 행위 주체 명시 + 능동태·현재형")
    print("   3) 1단어 = 1의미 (동의어 남용 금지)")
    print("   4) 결론 우선 · 꾸밈말/인사말/완곡어법 0%")
    print("   5) 숫자·조건 100% 보존 + 80% 유연성 원칙 + 4단계 설명 사다리")
    print("  [TigerOS 신기술 복제·응용·자산화 5단계 표준 & 4대 핵심 규칙]")
    print("   Stage 1: ASD-STE100 5항목 본질 인지 + Drop(종료) / Lite(1->4) / Full(1->5) 게이트")
    print("   Stage 2: /zzsota + /zzopensource $0 Clean-Room 복제 + /zzdod 정량 검증 의무화")
    print("   Stage 3: 한국 실무/교육 새 상황 부여 -> Dual-Display(좌 Direct / 우 Craft) 독자 창조")
    print("   Stage 4: /zzassetization(/zzskills 카트리지) + 전 프로젝트 횡단 공용 시 /zzos 동시 승격")
    print("   Stage 5: 실행(GitHub -> AWS·Vercel·HF -> 모두아이) / 보고(모두아이 1순위)")
    print("=" * 84)


def main() -> int:
    parser = argparse.ArgumentParser(description="TigerOS /zz56asd-ste100 Engine v2.0")
    sub = parser.add_subparsers(dest="cmd")

    p_prompt = sub.add_parser("prompt", help="ASD-STE100 프롬프트 생성")
    p_prompt.add_argument("--topic", default="신규 AI 기능 도입 보고서")
    p_prompt.add_argument("--preset", choices=list(PROMPTS.keys()), default="basic")
    p_prompt.add_argument("--lang", choices=["ko", "en", "both"], default="ko")

    p_audit = sub.add_parser("audit", help="문서/텍스트 ASD-STE100 정량 감사")
    p_audit.add_argument("--file", type=str, default="")
    p_audit.add_argument("--text", type=str, default="")
    p_audit.add_argument("--json", action="store_true")

    p_rw = sub.add_parser("rewrite", help="ASD-STE100 80%% 규칙 결정론적 정제")
    p_rw.add_argument("--file", type=str, default="")
    p_rw.add_argument("--text", type=str, default="")
    p_rw.add_argument("--intensity", type=int, default=80)
    p_rw.add_argument("--json", action="store_true")

    p_lad = sub.add_parser("ladder", help="카파시 4단계 설명 사다리 라우팅")
    p_lad.add_argument("--topic", required=True)
    p_lad.add_argument("--complexity", choices=["low", "medium", "high", "extreme"], default="high")
    p_lad.add_argument("--json", action="store_true")

    p_dis = sub.add_parser("dissect", help="신기술 홍보영상 1단계 ASD-STE100 해체")
    p_dis.add_argument("--title", required=True)
    p_dis.add_argument("--url", default="")
    p_dis.add_argument("--problem", required=True)
    p_dis.add_argument("--mechanism", required=True)
    p_dis.add_argument("--metric", required=True)
    p_dis.add_argument("--constraint", required=True)
    p_dis.add_argument("--oss", required=True)
    p_dis.add_argument("--out", default="")

    args = parser.parse_args()
    if not args.cmd:
        cmd_guide()
        return 0

    if args.cmd == "prompt":
        item = PROMPTS[args.preset]
        print(f"=== {item['title']} ===")
        if args.lang in ("ko", "both") and "ko" in item:
            print(item["ko"].format(topic=args.topic))
        if args.lang in ("en", "both") and "en" in item:
            if args.lang == "both":
                print("\n--- EN ---")
            print(item["en"].format(topic=args.topic))
        return 0

    if args.cmd == "audit":
        src = pathlib.Path(args.file).read_text(encoding="utf-8") if args.file else args.text
        rep = audit_text(src)
        if args.json:
            print(json.dumps(asdict(rep), ensure_ascii=False, indent=2))
        else:
            print(f"[ASD-STE100 AUDIT] Score: {rep.score}/100 ({rep.grade})")
            print(f" - 문장 수: {rep.sentence_count} | 평균 글자: {rep.avg_chars}자 | 평균 어절: {rep.avg_words}")
            print(f" - 길이 초과: {rep.over_limit_count}건 | 꾸밈말: {rep.fluff_count}건 | 피동/완곡: {rep.passive_count}건")
            print(f" - 보호 대상 숫자·조건({len(rep.number_cond_tokens)}): {', '.join(rep.number_cond_tokens[:12])}")
        return 0

    if args.cmd == "rewrite":
        src = pathlib.Path(args.file).read_text(encoding="utf-8") if args.file else args.text
        res = rewrite_text(src, intensity=args.intensity)
        if args.json:
            print(json.dumps(res, ensure_ascii=False, indent=2))
        else:
            print(f"[ASD-STE100 REWRITE ({args.intensity}%)]")
            print(
                f" - 평균 문장 길이: {res['before']['avg_chars']}자 -> {res['after']['avg_chars']}자 "
                f"({res['char_reduction_pct']}% 단축)"
            )
            print(
                f" - 준수 점수: {res['before']['score']} ({res['before']['grade']}) "
                f"-> {res['after']['score']} ({res['after']['grade']})"
            )
            print(f" - 숫자 보존율: {res['number_preservation_pct']}%")
            print("--- 정제 결과 ---")
            print(res["output"])
        return 0

    if args.cmd == "ladder":
        res = build_ladder(args.topic, args.complexity)
        if args.json:
            print(json.dumps(res, ensure_ascii=False, indent=2))
        else:
            print(f"[카파시 4단계 설명 사다리] 주제: {res['topic']} (복잡도: {res['complexity']})")
            for lv in res["ladder"]:
                mark = "[권장]" if lv["recommended"] else "[선택]"
                print(f" {mark} {lv['name']} | {lv['tool']} | {lv['format']}")
        return 0

    if args.cmd == "dissect":
        res = dissect_newtech(
            args.title, args.url, args.problem, args.mechanism, args.metric, args.constraint, args.oss
        )
        if args.out:
            out_path = pathlib.Path(args.out)
            out_path.parent.mkdir(parents=True, exist_ok=True)
            out_path.write_text(res["markdown"], encoding="utf-8")
            print(f"[SAVED] {out_path} (Gate: {res['gate']})")
        else:
            print(res["markdown"])
        return 0

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
