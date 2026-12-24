#!/usr/bin/env python3
r"""
ZZ-OS [53] /zz53tigerbot (= /zztigerbot · /zz타이거봇 · /zz타이거봇_적용기법)
Universal Browser Robot Arm, WebApp QA Verifier, PDF Printer & Live Canvas Recorder (v1.1)
===========================================================================================
- Powered by Microsoft Playwright (Apache-2.0 · $0 · Local Edge/Chromium) + Python 3 stdlib + External FFmpeg
- Serves BOTH /zzdirect (live canvas H.264 MP4 recording, dynamic web scrape, Z-order regression)
  AND /zzcraft / /zzagy / /zz기업agy (0-error/0-CDN QA, A3/A4 PDF print, JSON Action-Script RPA)

Subcommands:
  qa      Audit any URL/HTML for console errors, page errors, external CDNs + screenshot evidence
  pdf     Print any HTML/SVG/URL into crisp high-DPI PNG + exact A3/A4 PDF
  run     Execute an agent JSON action script (goto/click/fill/select/press/wait/extract/screenshot)
  scrape  Extract rendered DOM title, headings, tables, links, and text as structured JSON
  record  Record a live web app / Direct(d) streaming animation into crisp H.264 MP4
"""
from __future__ import annotations

import argparse
import datetime
import json
import pathlib
import shutil
import subprocess
import sys
import tempfile
import time
from urllib.parse import urlparse

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")


def _to_url(target: str) -> str:
    if target.startswith(("http://", "https://", "file://")):
        return target
    p = pathlib.Path(target).resolve()
    if p.is_file():
        return p.as_uri()
    return target


def _origin_of(url: str) -> str:
    u = urlparse(url)
    if u.scheme in ("http", "https") and u.netloc:
        return f"{u.scheme}://{u.netloc}"
    return "file://"


def _launch_browser(p, channel: str = "chrome"):
    try:
        return p.chromium.launch(channel=channel, headless=True)
    except Exception:
        return p.chromium.launch(headless=True)


def cmd_qa(args) -> int:
    from playwright.sync_api import sync_playwright

    url = _to_url(args.target)
    origin = _origin_of(url)
    out_dir = pathlib.Path(args.out_dir).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    stamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")

    console_errors: list[str] = []
    page_errors: list[str] = []
    external_reqs: list[str] = []
    failed_reqs: list[str] = []

    with sync_playwright() as p:
        browser = _launch_browser(p, args.channel)
        ctx = browser.new_context(viewport={"width": args.width, "height": args.height})
        page = ctx.new_page()
        page.on("console", lambda m: console_errors.append(m.text) if m.type == "error" else None)
        page.on("pageerror", lambda e: page_errors.append(str(e)))
        page.on(
            "request",
            lambda r: external_reqs.append(r.url)
            if not r.url.startswith((origin, "data:", "blob:", "file://"))
            else None,
        )
        page.on(
            "response",
            lambda r: failed_reqs.append(f"{r.status} {r.url}") if r.status >= 400 else None,
        )

        resp = page.goto(url, wait_until="networkidle", timeout=args.timeout * 1000)
        http_status = resp.status if resp else 200
        if args.wait_ms > 0:
            page.wait_for_timeout(args.wait_ms)
        title = page.title()
        shot_path = out_dir / f"tigerbot_qa_{stamp}.png"
        page.screenshot(path=str(shot_path), full_page=args.full_page)
        browser.close()

    passed = (
        http_status < 400
        and len(console_errors) == 0
        and len(page_errors) == 0
        and (args.allow_external or len(external_reqs) == 0)
    )
    report = {
        "tool": "ZZ-OS [53] /zztigerbot (/zz타이거봇) QA",
        "target": url,
        "title": title,
        "http_status": http_status,
        "viewport": f"{args.width}x{args.height}",
        "console_errors": console_errors,
        "page_errors": page_errors,
        "external_requests": external_reqs,
        "failed_requests": failed_reqs,
        "screenshot": str(shot_path),
        "passed": passed,
    }
    rep_path = out_dir / f"tigerbot_qa_{stamp}.json"
    rep_path.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    print("=" * 92)
    print(f"  🤖 [/zztigerbot QA] {'100% PASS' if passed else 'FAIL'} — {url}")
    print(f"  HTTP={http_status} | 콘솔에러={len(console_errors)} | 페이지에러={len(page_errors)} | 외부요청={len(external_reqs)}")
    print(f"  스크린샷 : {shot_path}")
    print(f"  리포트   : {rep_path}")
    print("=" * 92)
    return 0 if passed else 2


def cmd_pdf(args) -> int:
    from playwright.sync_api import sync_playwright

    url = _to_url(args.target)
    out_dir = pathlib.Path(args.out_dir).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    stem = args.name or (pathlib.Path(args.target).stem if pathlib.Path(args.target).is_file() else "tigerbot_print")
    pdf_path = out_dir / f"{stem}.pdf"
    png_path = out_dir / f"{stem}.png"

    vp = {"width": 2100, "height": 1485} if args.size.upper() == "A3" else {"width": 1485, "height": 1050}
    if not args.landscape:
        vp = {"width": vp["height"], "height": vp["width"]}

    with sync_playwright() as p:
        browser = _launch_browser(p, args.channel)
        ctx = browser.new_context(viewport=vp, device_scale_factor=2)
        page = ctx.new_page()
        page.goto(url, wait_until="load", timeout=30000)
        page.wait_for_timeout(300)
        page.screenshot(path=str(png_path), full_page=False)
        page.pdf(
            path=str(pdf_path),
            format=args.size.upper(),
            landscape=args.landscape,
            print_background=True,
            margin={"top": "0mm", "right": "0mm", "bottom": "0mm", "left": "0mm"},
        )
        browser.close()

    print("=" * 92)
    print(f"  🖨️ [/zztigerbot PDF/PNG] {args.size.upper()} {'가로' if args.landscape else '세로'} 출고 완료")
    print(f"  PDF : {pdf_path} ({pdf_path.stat().st_size:,} bytes)")
    print(f"  PNG : {png_path} ({png_path.stat().st_size:,} bytes)")
    print("=" * 92)
    return 0


def cmd_scrape(args) -> int:
    from playwright.sync_api import sync_playwright

    url = _to_url(args.target)
    with sync_playwright() as p:
        browser = _launch_browser(p, args.channel)
        page = browser.new_page(viewport={"width": 1440, "height": 900})
        page.goto(url, wait_until="networkidle", timeout=30000)
        if args.wait_ms > 0:
            page.wait_for_timeout(args.wait_ms)
        data = page.evaluate("""() => {
          const headings = Array.from(document.querySelectorAll('h1,h2,h3')).map(e => ({tag: e.tagName, text: e.innerText.trim()})).filter(x => x.text);
          const links = Array.from(document.querySelectorAll('a[href]')).slice(0, 60).map(a => ({text: a.innerText.trim(), href: a.href})).filter(x => x.href);
          const tables = Array.from(document.querySelectorAll('table')).slice(0, 10).map(t =>
            Array.from(t.querySelectorAll('tr')).map(tr => Array.from(tr.querySelectorAll('th,td')).map(c => c.innerText.trim()))
          );
          return {
            title: document.title,
            url: location.href,
            headings,
            tables,
            links,
            text_excerpt: (document.body.innerText || '').slice(0, 4000)
          };
        }""")
        browser.close()

    if args.out:
        out_p = pathlib.Path(args.out).resolve()
        out_p.parent.mkdir(parents=True, exist_ok=True)
        out_p.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"[TIGERBOT SCRAPE OK] {url} -> {out_p} (headings={len(data['headings'])}, tables={len(data['tables'])})")
    else:
        print(json.dumps(data, ensure_ascii=False, indent=2))
    return 0


def cmd_run(args) -> int:
    """Universal JSON Action-Script executor for /zzllm and /zzagy browser automation."""
    from playwright.sync_api import sync_playwright

    script_path = pathlib.Path(args.script).resolve()
    spec = json.loads(script_path.read_text(encoding="utf-8"))
    steps = spec.get("steps", [])
    out_dir = pathlib.Path(args.out_dir).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    results = []
    with sync_playwright() as p:
        browser = _launch_browser(p, args.channel)
        ctx = browser.new_context(viewport={"width": spec.get("width", 1440), "height": spec.get("height", 900)})
        page = ctx.new_page()
        for idx, st in enumerate(steps, 1):
            op = str(st.get("op", st.get("action", ""))).lower()
            rec = {"step": idx, "op": op, "ok": True}
            try:
                if op == "goto":
                    page.goto(_to_url(st["url"]), wait_until=st.get("wait_until", "networkidle"), timeout=30000)
                elif op == "click":
                    page.click(st["selector"], timeout=10000)
                elif op == "fill":
                    page.fill(st["selector"], str(st.get("value", st.get("text", ""))), timeout=10000)
                elif op == "select":
                    page.select_option(st["selector"], str(st.get("value", "")), timeout=10000)
                elif op == "press":
                    page.keyboard.press(str(st.get("key", "Enter")))
                elif op == "wait":
                    page.wait_for_timeout(int(st.get("ms", 500)))
                elif op in ("wait_selector", "wait_for"):
                    page.wait_for_selector(st["selector"], timeout=int(st.get("timeout_ms", 10000)))
                elif op == "extract":
                    rec["value"] = page.locator(st["selector"]).inner_text(timeout=10000)
                elif op == "eval":
                    rec["value"] = page.evaluate(st["expr"])
                elif op == "screenshot":
                    sp = out_dir / (st.get("name") or st.get("path") or f"step_{idx:02d}.png")
                    page.screenshot(path=str(sp), full_page=bool(st.get("full_page", False)))
                    rec["path"] = str(sp)
                else:
                    rec["ok"] = False
                    rec["error"] = f"Unknown op: {op}"
            except Exception as exc:
                rec["ok"] = False
                rec["error"] = str(exc)
            results.append(rec)
        browser.close()

    ok_all = all(r["ok"] for r in results)
    out_log = out_dir / "tigerbot_run_result.json"
    out_log.write_text(json.dumps({"ok": ok_all, "steps": results}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"🤖 [/zztigerbot RUN] {'PASS' if ok_all else 'FAIL'} ({sum(1 for r in results if r['ok'])}/{len(results)} steps) -> {out_log}")
    return 0 if ok_all else 2


def cmd_record(args) -> int:
    """Record live Direct(d) streaming animation into crisp H.264 MP4 (system FFmpeg frame capture, 0 playwright-install needed)."""
    from playwright.sync_api import sync_playwright

    url = _to_url(args.target)
    out_dir = pathlib.Path(args.out_dir).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    stem = args.name or "tigerbot_capture"
    mp4_path = out_dir / f"{stem}.mp4"
    fps = max(4, min(20, int(getattr(args, "fps", 10))))
    total_frames = max(10, int(args.sec * fps))

    with tempfile.TemporaryDirectory(prefix="zz_rec_") as td:
        fdir = pathlib.Path(td)
        with sync_playwright() as p:
            browser = _launch_browser(p, args.channel)
            ctx = browser.new_context(viewport={"width": args.width, "height": args.height})
            page = ctx.new_page()
            page.goto(url, wait_until="domcontentloaded", timeout=30000)
            page.wait_for_timeout(300)
            t_start = time.perf_counter()
            captured = 0
            for idx in range(total_frames):
                target_t = t_start + (idx / fps)
                now = time.perf_counter()
                if target_t > now:
                    time.sleep(target_t - now)
                frame_file = fdir / f"f_{idx:05d}.jpg"
                page.screenshot(path=str(frame_file), type="jpeg", quality=92)
                captured += 1
            ctx.close()
            browser.close()

        ffmpeg_bin = shutil.which("ffmpeg")
        if not ffmpeg_bin:
            print("❌ ffmpeg가 PATH에 없어 MP4 인코딩을 완료할 수 없습니다.")
            return 2

        r = subprocess.run(
            [
                ffmpeg_bin, "-y",
                "-framerate", str(fps),
                "-i", str(fdir / "f_%05d.jpg"),
                "-vf", "scale=trunc(iw/2)*2:trunc(ih/2)*2",
                "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20",
                "-movflags", "+faststart",
                str(mp4_path),
            ],
            capture_output=True, text=True, timeout=90,
        )
        if r.returncode != 0 or not mp4_path.is_file():
            print(f"❌ FFmpeg 인코딩 실패: {r.stderr[-300:]}")
            return 2

    print("=" * 92)
    print(f"  🎥 [/zztigerbot RECORD] 실시간 웹앱·Direct 캔버스 MP4 녹화 완료 ({args.sec}초 · {captured}프레임 @ {fps}fps)")
    print(f"  MP4  : {mp4_path} ({mp4_path.stat().st_size:,} bytes)")
    print("=" * 92)
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description="ZZ-OS [53] /zztigerbot (/zz타이거봇) — Universal Browser Robot Arm")
    ap.add_argument("--channel", default="msedge", help="Browser channel (msedge | chrome | chromium)")
    sub = ap.add_subparsers(dest="cmd")

    p_qa = sub.add_parser("qa", help="WebApp QA audit (0 console/page errors, 0 CDN, screenshot)")
    p_qa.add_argument("target", help="URL or local HTML path")
    p_qa.add_argument("--out-dir", default=".")
    p_qa.add_argument("--width", type=int, default=1600)
    p_qa.add_argument("--height", type=int, default=960)
    p_qa.add_argument("--wait-ms", type=int, default=600)
    p_qa.add_argument("--timeout", type=int, default=30)
    p_qa.add_argument("--full-page", action="store_true")
    p_qa.add_argument("--allow-external", action="store_true")

    p_pdf = sub.add_parser("pdf", help="Print HTML/SVG/URL to high-DPI PNG + exact A3/A4 PDF")
    p_pdf.add_argument("target")
    p_pdf.add_argument("--out-dir", default=".")
    p_pdf.add_argument("--name", default="")
    p_pdf.add_argument("--size", default="A3", choices=["A3", "A4"])
    p_pdf.add_argument("--landscape", action="store_true", default=True)

    p_sc = sub.add_parser("scrape", help="Extract rendered DOM text/tables/links as JSON")
    p_sc.add_argument("target")
    p_sc.add_argument("--out", default="")
    p_sc.add_argument("--wait-ms", type=int, default=500)

    p_run = sub.add_parser("run", help="Run JSON Action-Script for /zzllm & /zzagy automation")
    p_run.add_argument("script")
    p_run.add_argument("--out-dir", default=".")

    p_rec = sub.add_parser("record", help="Record live Direct(d)/web animation into H.264 MP4")
    p_rec.add_argument("target")
    p_rec.add_argument("--out-dir", default=".")
    p_rec.add_argument("--name", default="tigerbot_live_record")
    p_rec.add_argument("--width", type=int, default=1280)
    p_rec.add_argument("--height", type=int, default=720)
    p_rec.add_argument("--sec", type=float, default=5.0)
    p_rec.add_argument("--fps", type=int, default=10)
    p_rec.add_argument("--mp4", action="store_true")

    args = ap.parse_args()
    if args.cmd == "qa":
        return cmd_qa(args)
    if args.cmd == "pdf":
        return cmd_pdf(args)
    if args.cmd == "scrape":
        return cmd_scrape(args)
    if args.cmd == "run":
        return cmd_run(args)
    if args.cmd == "record":
        return cmd_record(args)
    ap.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
