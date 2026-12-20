#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
zzstorybook Core Pipeline Orchestrator & Unified CLI.
Supports:
- create       : E2E storybook generation (Cover + N pages, Character DNA, 10 styles, TTS, HTML/PDF/MP4)
- edit-page    : Atomic single-page edit & regeneration (0% drift on all other pages)
- export       : Multi-format export (html, pdf, coloring_pdf, mp4)
- serve        : Launch Clean-Room Interactive WebBook Studio (FastAPI + 3D Page-Flip Reader)
- deploy-modal : Export Modal (/zz32modal) Scale-to-Zero GPU worker & Colab T4 kit
- list-styles  : Show 10 Clean-Room Art Style presets
License: MIT
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import sys
from pathlib import Path
from typing import Any

from .publisher import export_narrated_mp4, export_print_pdf, export_standalone_html
from .schemas import ART_STYLES, AUDIENCE_LEVELS, StoryBook
from .story_engine import apply_atomic_page_edit, generate_storybook_blueprint
from .tts_engine import synthesize_pages_audio
from .visual_engine import (
    extract_reference_palette,
    load_bridge_config,
    render_page_illustration,
    save_bridge_config,
    test_gpu_bridge_connectivity,
)

if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

NUM_PREFIX_RE = re.compile(r"^\[(\d{3})\]")


def next_result_number(result_dir: Path) -> int:
    if not result_dir.exists():
        return 1
    max_n = 0
    for item in result_dir.iterdir():
        m = NUM_PREFIX_RE.match(item.name)
        if m:
            max_n = max(max_n, int(m.group(1)))
    return max_n + 1


def safe_slug(text: str, default: str = "storybook") -> str:
    s = re.sub(r"[^\w가-힣-]+", "_", text.strip()).strip("_")
    return s[:36] if s else default


def save_book_manifest(book: StoryBook, book_dir: Path) -> Path:
    p = book_dir / "book.json"
    p.write_text(json.dumps(book.to_dict(), ensure_ascii=False, indent=2), encoding="utf-8")
    return p


def load_book_manifest(book_dir: Path) -> StoryBook:
    p = book_dir / "book.json"
    if not p.is_file():
        raise FileNotFoundError(f"book.json not found in {book_dir}")
    return StoryBook.from_dict(json.loads(p.read_text(encoding="utf-8")))


def create_storybook_e2e(
    workspace_dir: Path,
    topic: str,
    art_style: str = "watercolor",
    audience: str = "knowledge_edu",
    language_mode: str = "bilingual",
    page_count: int = 10,
    character_name: str = "루미 (Lumi)",
    ref_image: Path | None = None,
    export_formats: list[str] | None = None,
) -> tuple[StoryBook, Path]:
    """Full end-to-end $0 Clean-Room Storybook creation pipeline (zero overwrite)."""
    result_dir = workspace_dir.resolve() / "result"
    result_dir.mkdir(parents=True, exist_ok=True)
    seq = next_result_number(result_dir)
    book_dir = result_dir / f"[{seq:03d}]_zzstorybook_{safe_slug(topic)}"
    book_dir.mkdir(parents=True, exist_ok=False)

    ref_rel = ""
    ref_palette: list[str] = []
    copied_ref: Path | None = None
    if ref_image and ref_image.is_file():
        ref_dir = book_dir / "assets" / "reference"
        ref_dir.mkdir(parents=True, exist_ok=True)
        copied_ref = ref_dir / f"reference{ref_image.suffix.lower() or '.png'}"
        shutil.copy2(ref_image, copied_ref)
        ref_rel = f"assets/reference/{copied_ref.name}"
        ref_palette = extract_reference_palette(copied_ref, k=5)

    book = generate_storybook_blueprint(
        topic=topic,
        art_style=art_style,
        audience=audience,
        language_mode=language_mode,
        page_count=page_count,
        character_name=character_name,
        reference_image_rel=ref_rel,
        reference_palette_hex=ref_palette,
    )

    compute_used = "local_cpu"
    for page in book.pages:
        _, _, b_used = render_page_illustration(
            page=page,
            character_dna=book.character_dna,
            out_dir=book_dir,
            ref_image_path=copied_ref,
        )
        compute_used = b_used
    book.compute_backend = compute_used

    tts_used = synthesize_pages_audio(book.pages, book_dir, language_mode=language_mode)
    book.tts_backend = tts_used

    fmts = export_formats if export_formats is not None else ["html", "pdf", "coloring_pdf"]
    if "html" in fmts:
        export_standalone_html(book, book_dir)
    if "pdf" in fmts:
        export_print_pdf(book, book_dir, coloring=False)
    if "coloring_pdf" in fmts:
        export_print_pdf(book, book_dir, coloring=True)
    if "mp4" in fmts:
        export_narrated_mp4(book, book_dir, lang="ko" if language_mode != "en" else "en")
    if "mp4_en" in fmts or ("mp4_all" in fmts and language_mode == "bilingual"):
        export_narrated_mp4(book, book_dir, lang="en")
    if "mp4_all" in fmts and language_mode == "bilingual" and "mp4" not in fmts:
        export_narrated_mp4(book, book_dir, lang="ko")

    save_book_manifest(book, book_dir)
    return book, book_dir


def edit_storybook_page_e2e(
    book_dir: Path,
    page_number: int,
    new_text_ko: str | None = None,
    new_text_en: str | None = None,
    new_title_ko: str | None = None,
    new_title_en: str | None = None,
    new_art_style: str | None = None,
    instruction: str | None = None,
    re_export: bool = True,
) -> tuple[StoryBook, dict[str, Any]]:
    """
    Atomically edit and regenerate ONLY `page_number`.
    Returns updated StoryBook and a drift verification report proving 0% modification on all other pages.
    """
    book = load_book_manifest(book_dir)
    before_hashes = {p.page_number: (p.content_hash, p.image_rel, p.audio_ko_rel, p.revision) for p in book.pages}

    target = apply_atomic_page_edit(
        book=book,
        page_number=page_number,
        new_text_ko=new_text_ko,
        new_text_en=new_text_en,
        new_title_ko=new_title_ko,
        new_title_en=new_title_en,
        new_art_style=new_art_style,
        instruction=instruction,
    )

    ref_abs = (book_dir / book.character_dna.reference_image_rel) if book.character_dna.reference_image_rel else None
    render_page_illustration(
        page=target,
        character_dna=book.character_dna,
        out_dir=book_dir,
        ref_image_path=ref_abs if (ref_abs and ref_abs.is_file()) else None,
    )
    synthesize_pages_audio([target], book_dir, language_mode=book.language_mode)

    if re_export:
        export_standalone_html(book, book_dir)
        export_print_pdf(book, book_dir, coloring=False)
        export_print_pdf(book, book_dir, coloring=True)

    save_book_manifest(book, book_dir)

    drifted_pages = []
    for p in book.pages:
        if p.page_number == page_number:
            continue
        after_sig = (p.content_hash, p.image_rel, p.audio_ko_rel, p.revision)
        if before_hashes.get(p.page_number) != after_sig:
            drifted_pages.append(p.page_number)

    report = {
        "edited_page": page_number,
        "new_revision": target.revision,
        "new_image_rel": target.image_rel,
        "drifted_other_pages": drifted_pages,
        "zero_drift_verified": len(drifted_pages) == 0,
    }
    return book, report


def copy_modal_kit(workspace_dir: Path) -> Path:
    """Copy ready-to-deploy Modal (/zz32modal) + Colab T4 kit into result/[NNN]_zzstorybook_gpu_kit/."""
    src_kit = Path(__file__).resolve().parent / "modal_kit"
    result_dir = workspace_dir.resolve() / "result"
    result_dir.mkdir(parents=True, exist_ok=True)
    seq = next_result_number(result_dir)
    dest = result_dir / f"[{seq:03d}]_zzstorybook_gpu_kit"
    shutil.copytree(src_kit, dest)
    return dest


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="zzstorybook",
        description="ZZ-OS [47] /zzstorybook — Clean-Room Permissive SOTA Interactive Storybook Engine",
    )
    sub = parser.add_subparsers(dest="command")

    p_cr = sub.add_parser("create", help="E2E 동화책/지식 스토리북 생성 (result/[NNN]_zzstorybook_*)")
    p_cr.add_argument("--dir", default=".", help="작업 폴더")
    p_cr.add_argument("--topic", required=True, help="스토리북 주제")
    p_cr.add_argument("--style", default="watercolor", choices=list(ART_STYLES.keys()), help="10대 화풍 프리셋")
    p_cr.add_argument("--audience", default="knowledge_edu", choices=list(AUDIENCE_LEVELS.keys()), help="연령/모드")
    p_cr.add_argument("--lang", default="bilingual", choices=["bilingual", "ko", "en"], help="언어 모드")
    p_cr.add_argument("--pages", type=int, default=10, help="본문 페이지 수 (4~24, 기본 10)")
    p_cr.add_argument("--character", default="루미 (Lumi)", help="주인공 이름")
    p_cr.add_argument("--ref-image", default="", help="개인화 참조 사진/아이 그림 경로")
    p_cr.add_argument("--formats", default="html,pdf,coloring_pdf", help="출판 포맷(html,pdf,coloring_pdf,mp4)")

    p_ed = sub.add_parser("edit-page", help="특정 1페이지만 원자적 수정·재생성 (타 페이지 0%% Drift)")
    p_ed.add_argument("--book", required=True, help="대상 스토리북 폴더 경로")
    p_ed.add_argument("--page", type=int, required=True, help="수정할 페이지 번호 (0=표지, 1..N)")
    p_ed.add_argument("--title-ko", default=None)
    p_ed.add_argument("--title-en", default=None)
    p_ed.add_argument("--text-ko", default=None)
    p_ed.add_argument("--text-en", default=None)
    p_ed.add_argument("--style", default=None, choices=list(ART_STYLES.keys()))
    p_ed.add_argument("--instruction", default=None, help="자연어 수정 지시")

    p_ex = sub.add_parser("export", help="기존 스토리북 다중 출판 내보내기")
    p_ex.add_argument("--book", required=True, help="대상 스토리북 폴더 경로")
    p_ex.add_argument("--formats", default="html,pdf,coloring_pdf,mp4")

    p_sv = sub.add_parser("serve", help="인터랙티브 3D 책넘김 웹 스튜디오 기동")
    p_sv.add_argument("--dir", default=".", help="작업 폴더")
    p_sv.add_argument("--host", default="127.0.0.1")
    p_sv.add_argument("--port", type=int, default=7870)

    p_md = sub.add_parser("deploy-modal", help="Modal(/zz32modal) + 무료 Colab GPU 키트 배포")
    p_md.add_argument("--dir", default=".")

    p_br = sub.add_parser("bridge", help="SOTA GPU 브리지 우선순위 설정/조회 (Tier 1 동급: HF ≡ Modal -> Tier 2 후순위: Colab)")
    p_br.add_argument("--hf-token", default=None, help="Tier 1 동급: Hugging Face 무료 토큰(hf_...)")
    p_br.add_argument("--modal-url", default=None, help="Tier 1 동급: Modal L40S 엔드포인트 URL")
    p_br.add_argument("--modal-tts-url", default=None, help="Tier 1 선택: Modal TTS 엔드포인트 URL")
    p_br.add_argument("--colab-url", default=None, help="Tier 2 후순위: 무료 Colab T4 GPU URL")
    p_br.add_argument("--mode", default=None, choices=["balanced", "hf_first", "modal_first"], help="Tier 1 동급 라우팅 모드")

    sub.add_parser("list-styles", help="10대 공식 화풍 프리셋 조회")

    args = parser.parse_args(argv)

    if args.command == "list-styles":
        print("=" * 84)
        print("  [ZZ-OS 47 /zzstorybook] 10대 공식 Clean-Room 화풍 프리셋")
        print("=" * 84)
        for i, (k, v) in enumerate(ART_STYLES.items(), 1):
            print(f"  {i:02d}. {k:<15} | {v['name_ko']:<18} | {v['name_en']}")
        print("=" * 84)
        return 0

    if args.command == "create":
        fmts = [f.strip() for f in args.formats.split(",") if f.strip()]
        ref_p = Path(args.ref_image).resolve() if args.ref_image else None
        book, book_dir = create_storybook_e2e(
            workspace_dir=Path(args.dir),
            topic=args.topic,
            art_style=args.style,
            audience=args.audience,
            language_mode=args.lang,
            page_count=args.pages,
            character_name=args.character,
            ref_image=ref_p,
            export_formats=fmts,
        )
        print("=" * 84)
        print("  [ZZ-OS 47 /zzstorybook] 스토리북 E2E 생성 완료")
        print("=" * 84)
        print(f"  제목       : {book.title_ko} ({book.title_en})")
        print(f"  저장 경로  : {book_dir}")
        print(f"  페이지 수  : 표지 + {book.page_count}p | 화풍: {book.art_style} | 언어: {book.language_mode}")
        print(f"  연산 스택  : Visual={book.compute_backend} | TTS={book.tts_backend} | LLM={book.llm_backend}")
        for k, v in book.exports.items():
            print(f"  출판 파일  : [{k}] {book_dir / v}")
        print("=" * 84)
        return 0

    if args.command == "edit-page":
        book_dir = Path(args.book).resolve()
        _, rep = edit_storybook_page_e2e(
            book_dir=book_dir,
            page_number=args.page,
            new_text_ko=args.text_ko,
            new_text_en=args.text_en,
            new_title_ko=args.title_ko,
            new_title_en=args.title_en,
            new_art_style=args.style,
            instruction=args.instruction,
        )
        print(json.dumps(rep, ensure_ascii=False, indent=2))
        return 0

    if args.command == "export":
        book_dir = Path(args.book).resolve()
        book = load_book_manifest(book_dir)
        fmts = [f.strip() for f in args.formats.split(",") if f.strip()]
        if "html" in fmts:
            export_standalone_html(book, book_dir)
        if "pdf" in fmts:
            export_print_pdf(book, book_dir, coloring=False)
        if "coloring_pdf" in fmts:
            export_print_pdf(book, book_dir, coloring=True)
        if "mp4" in fmts:
            export_narrated_mp4(book, book_dir, lang="ko" if book.language_mode != "en" else "en")
        if "mp4_en" in fmts or ("mp4_all" in fmts and book.language_mode == "bilingual"):
            export_narrated_mp4(book, book_dir, lang="en")
        if "mp4_all" in fmts and book.language_mode == "bilingual" and "mp4" not in fmts:
            export_narrated_mp4(book, book_dir, lang="ko")
        save_book_manifest(book, book_dir)
        print(json.dumps(book.exports, ensure_ascii=False, indent=2))
        return 0

    if args.command == "bridge":
        updates = {}
        if args.hf_token is not None:
            updates["hf_token"] = args.hf_token
        if args.modal_url is not None:
            updates["modal_gpu_url"] = args.modal_url
        if args.modal_tts_url is not None:
            updates["modal_tts_url"] = args.modal_tts_url
        if args.colab_url is not None:
            updates["colab_gpu_url"] = args.colab_url
        if args.mode is not None:
            updates["primary_mode"] = args.mode
        if updates:
            save_bridge_config(updates)
        status = test_gpu_bridge_connectivity()
        cfg = load_bridge_config()
        masked = (cfg["hf_token"][:6] + "..." + cfg["hf_token"][-4:]) if len(cfg["hf_token"]) > 10 else ("SET" if cfg["hf_token"] else "UNSET")
        print("=" * 84)
        print("  [ZZ-OS 47 /zzstorybook] SOTA GPU 브리지 우선순위 현황")
        print("=" * 84)
        print(f"  활성 계층         : {status['tier']}")
        print(f"  Tier 1 동급 모드  : {cfg['primary_mode']}  (HF ≡ Modal 최우선 동급)")
        print(f"  • Tier 1A HF      : {masked}  ({cfg['hf_model']})")
        print(f"  • Tier 1B Modal   : {cfg['modal_gpu_url'] or 'UNSET'}")
        print(f"  • Tier 2  Colab   : {cfg['colab_gpu_url'] or 'UNSET'}  (후순위 백업)")
        print("=" * 84)
        return 0

    if args.command == "deploy-modal":
        dest = copy_modal_kit(Path(args.dir))
        print(f"[OK] Modal(/zz32modal) & Colab T4 GPU kit exported to: {dest}")
        return 0

    if args.command == "serve":
        import uvicorn
        from .web_studio import create_app

        app = create_app(Path(args.dir).resolve())
        print(f"[ZZ-OS 47 /zzstorybook] Web Studio running at http://{args.host}:{args.port}")
        uvicorn.run(app, host=args.host, port=args.port, log_level="info")
        return 0

    parser.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
