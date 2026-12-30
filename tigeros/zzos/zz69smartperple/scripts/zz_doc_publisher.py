#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ZZ-OS [69] Clean-Room Zero-CDN Markdown -> Editorial HTML + Headerless A4 PDF Publisher ($0)
============================================================================================
Converts any research report or comparison table `.md` into:
  1. Standalone Zero-CDN `.html` (Korean Pretendard/Malgun Gothic editorial layout, clean tables, badges)
  2. Headerless A4 `.pdf` via local Edge/Chrome (`--headless --print-to-pdf --no-pdf-header-footer`)
Pure Python 3 stdlib only. Zero external CDN, zero paid API.
"""
from __future__ import annotations

import argparse
import html as html_lib
import os
import pathlib
import re
import shutil
import subprocess
import sys
from typing import List, Optional, Tuple

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")


def find_headless_browser() -> Optional[str]:
    candidates = [
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    ]
    for c in candidates:
        if pathlib.Path(c).exists():
            return c
    for cmd in ("msedge", "chrome", "chromium", "google-chrome"):
        found = shutil.which(cmd)
        if found:
            return found
    return None


def inline_md_to_html(text: str) -> str:
    s = html_lib.escape(text)
    # Markdown links [label](url)
    s = re.sub(
        r"\[([^\]]+)\]\(([^)]+)\)",
        lambda m: f'<a href="{m.group(2)}" target="_blank" rel="noopener noreferrer">{m.group(1)}</a>',
        s,
    )
    # Bare https URLs not already inside href=""
    s = re.sub(
        r'(?<!href=")(https?://[^\s<>"\)\]]+)',
        lambda m: f'<a href="{m.group(1)}" target="_blank" rel="noopener noreferrer">{m.group(1)}</a>',
        s,
    )
    # Inline code `...`
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    # Bold **...**
    s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
    # Italic *...*
    s = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<em>\1</em>", s)
    # Highlight VERIFIED / OFFICIAL_PASS / AUTO_DISCARDED badges
    s = s.replace("OFFICIAL_PASS", '<span class="badge ok">OFFICIAL_PASS</span>')
    s = s.replace("AUTO_DISCARDED", '<span class="badge err">AUTO_DISCARDED</span>')
    s = re.sub(r"\bVERIFIED\b", '<span class="badge ok">VERIFIED</span>', s)
    return s


def md_to_html_body(md_text: str) -> Tuple[str, str]:
    lines = md_text.splitlines()
    title = "Research Report"
    out: List[str] = []
    i = 0
    n = len(lines)

    while i < n:
        ln = lines[i]
        stripped = ln.strip()

        if not stripped:
            i += 1
            continue

        if stripped == "---":
            out.append("<hr/>")
            i += 1
            continue

        # Code fence
        if stripped.startswith("```"):
            buf = []
            i += 1
            while i < n and not lines[i].strip().startswith("```"):
                buf.append(html_lib.escape(lines[i]))
                i += 1
            i += 1
            out.append("<pre><code>" + "\n".join(buf) + "</code></pre>")
            continue

        # Headings
        m_h = re.match(r"^(#{1,4})\s+(.*)$", stripped)
        if m_h:
            lvl = len(m_h.group(1))
            htxt = m_h.group(2).strip()
            if lvl == 1 and title == "Research Report":
                title = htxt
            out.append(f"<h{lvl}>{inline_md_to_html(htxt)}</h{lvl}>")
            i += 1
            continue

        # Blockquote
        if stripped.startswith(">"):
            q_lines = []
            while i < n and lines[i].strip().startswith(">"):
                q_lines.append(inline_md_to_html(lines[i].strip().lstrip(">").strip()))
                i += 1
            out.append("<blockquote>" + "<br/>".join(q_lines) + "</blockquote>")
            continue

        # Table
        if stripped.startswith("|") and i + 1 < n and re.match(r"^\|[\s:\-\|]+\|$", lines[i + 1].strip()):
            header_cells = [c.strip() for c in stripped.strip("|").split("|")]
            i += 2
            rows = []
            while i < n and lines[i].strip().startswith("|"):
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                rows.append(cells)
                i += 1
            t_html = ['<div class="table-wrap"><table><thead><tr>']
            for hc in header_cells:
                t_html.append(f"<th>{inline_md_to_html(hc)}</th>")
            t_html.append("</tr></thead><tbody>")
            for r in rows:
                t_html.append("<tr>")
                for ci in range(len(header_cells)):
                    val = r[ci] if ci < len(r) else ""
                    t_html.append(f"<td>{inline_md_to_html(val)}</td>")
                t_html.append("</tr>")
            t_html.append("</tbody></table></div>")
            out.append("".join(t_html))
            continue

        # Unordered list
        if re.match(r"^[-*]\s+", stripped):
            items = []
            while i < n and re.match(r"^[-*]\s+", lines[i].strip()):
                items.append(inline_md_to_html(re.sub(r"^[-*]\s+", "", lines[i].strip())))
                i += 1
            out.append("<ul>" + "".join(f"<li>{it}</li>" for it in items) + "</ul>")
            continue

        # Ordered list
        if re.match(r"^\d+\.\s+", stripped):
            items = []
            while i < n and re.match(r"^\d+\.\s+", lines[i].strip()):
                items.append(inline_md_to_html(re.sub(r"^\d+\.\s+", "", lines[i].strip())))
                i += 1
            out.append("<ol>" + "".join(f"<li>{it}</li>" for it in items) + "</ol>")
            continue

        # Paragraph (always consume at least 1 line to guarantee loop termination on #hashtags or bare |)
        p_lines = []
        while i < n and lines[i].strip():
            cur = lines[i].strip()
            if p_lines and (
                re.match(r"^#{1,6}\s+", cur)
                or cur.startswith((">", "```", "---"))
                or (cur.startswith("|") and i + 1 < n and re.match(r"^\|[\s:\-\|]+\|$", lines[i + 1].strip()))
                or re.match(r"^([-*]|\d+\.)\s+", cur)
            ):
                break
            p_lines.append(inline_md_to_html(cur))
            i += 1
        out.append("<p>" + " ".join(p_lines) + "</p>")

    return title, "\n".join(out)


def build_standalone_html(md_text: str, subtitle_badge: str = "TigerOS $0 Clean-Room Report") -> str:
    title, body_html = md_to_html_body(md_text)
    safe_title = html_lib.escape(title)
    safe_badge = html_lib.escape(subtitle_badge)
    return f"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{safe_title}</title>
<style>
  @page {{ size: A4 portrait; margin: 14mm 12mm; }}
  :root {{
    --bg: #f6f7f4;
    --paper: #ffffff;
    --ink: #161b22;
    --muted: #4b5563;
    --line: #d9dfd3;
    --accent: #0f5f59;
    --accent-soft: #e6f4f1;
    --navy: #1e3a8a;
    --ok: #157347;
    --ok-bg: #e6f5ec;
    --err: #b42318;
    --err-bg: #fdecec;
    --font: "Pretendard", "Malgun Gothic", "Apple SD Gothic Neo", "Segoe UI", system-ui, sans-serif;
    --mono: "D2Coding", "JetBrains Mono", "Consolas", monospace;
  }}
  * {{ box-sizing: border-box; }}
  body {{
    margin: 0;
    padding: 24px 16px 48px;
    background: var(--bg);
    color: var(--ink);
    font-family: var(--font);
    font-size: 14px;
    line-height: 1.68;
  }}
  .toolbar {{
    max-width: 1020px;
    margin: 0 auto 12px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 10px;
    flex-wrap: wrap;
  }}
  .pill {{
    display: inline-block;
    padding: 4px 11px;
    border-radius: 999px;
    background: var(--accent-soft);
    color: var(--accent);
    font-weight: 800;
    font-size: 12px;
  }}
  .btn-print {{
    border: 1px solid var(--accent);
    background: var(--accent);
    color: #fff;
    padding: 7px 14px;
    border-radius: 8px;
    font-weight: 700;
    font-size: 12.5px;
    cursor: pointer;
  }}
  article.sheet {{
    max-width: 1020px;
    margin: 0 auto;
    background: var(--paper);
    border: 1px solid var(--line);
    border-radius: 14px;
    padding: 32px 36px;
    box-shadow: 0 10px 28px rgba(22, 27, 34, 0.06);
  }}
  h1 {{
    margin: 0 0 14px;
    font-size: 22px;
    line-height: 1.35;
    color: #0f172a;
    border-bottom: 2.5px solid var(--accent);
    padding-bottom: 10px;
  }}
  h2 {{
    margin: 24px 0 10px;
    font-size: 16.5px;
    color: var(--accent);
    border-left: 4px solid var(--accent);
    padding-left: 10px;
    page-break-after: avoid;
  }}
  h3 {{
    margin: 18px 0 8px;
    font-size: 14.5px;
    color: var(--navy);
    page-break-after: avoid;
  }}
  p {{ margin: 0 0 11px; }}
  blockquote {{
    margin: 12px 0 16px;
    padding: 12px 16px;
    background: #f8faf8;
    border-left: 4px solid var(--navy);
    border-radius: 0 10px 10px 0;
    color: #334155;
    font-size: 13px;
  }}
  ul, ol {{ margin: 6px 0 14px; padding-left: 22px; }}
  li {{ margin-bottom: 5px; }}
  hr {{ border: 0; border-top: 1px solid var(--line); margin: 20px 0; }}
  code {{
    font-family: var(--mono);
    font-size: 12px;
    background: #eef2f0;
    padding: 1px 5px;
    border-radius: 4px;
    color: #0f172a;
  }}
  pre {{
    background: #141920;
    color: #e6edf3;
    padding: 12px 14px;
    border-radius: 8px;
    overflow-x: auto;
    font-size: 12px;
  }}
  pre code {{ background: transparent; color: inherit; padding: 0; }}
  a {{ color: var(--navy); text-decoration: none; word-break: break-all; }}
  a:hover {{ text-decoration: underline; }}
  .table-wrap {{ width: 100%; overflow-x: auto; margin: 12px 0 18px; }}
  table {{
    width: 100%;
    border-collapse: collapse;
    font-size: 12px;
  }}
  th, td {{
    border: 1px solid #cbd5e1;
    padding: 7px 9px;
    text-align: left;
    vertical-align: top;
    word-break: break-word;
  }}
  th {{
    background: #eef3f0;
    color: #0f172a;
    font-weight: 800;
  }}
  tr:nth-child(even) td {{ background: #fafcfa; }}
  .badge {{
    display: inline-block;
    padding: 1px 7px;
    border-radius: 999px;
    font-size: 10.5px;
    font-weight: 800;
    font-family: var(--mono);
    white-space: nowrap;
  }}
  td code, th {{ white-space: nowrap; }}
  .badge.ok {{ background: var(--ok-bg); color: var(--ok); }}
  .badge.err {{ background: var(--err-bg); color: var(--err); }}
  @media print {{
    body {{ background: #fff; padding: 0; font-size: 11.5px; }}
    .toolbar {{ display: none !important; }}
    article.sheet {{
      max-width: none;
      border: 0;
      border-radius: 0;
      box-shadow: none;
      padding: 0;
    }}
    table {{ font-size: 10px; }}
    th, td {{ padding: 4px 6px; }}
    tr {{ break-inside: avoid; }}
  }}
</style>
</head>
<body>
  <div class="toolbar">
    <span class="pill">{safe_badge}</span>
    <button class="btn-print" onclick="window.print()">🖨️ A4 PDF 인쇄 / 저장</button>
  </div>
  <article class="sheet">
    {body_html}
  </article>
</body>
</html>
"""


def publish_md_to_html_pdf(
    md_path: pathlib.Path,
    badge: str = "TigerOS $0 Clean-Room Report",
) -> Tuple[pathlib.Path, Optional[pathlib.Path]]:
    md_path = md_path.resolve()
    html_path = md_path.with_suffix(".html")
    pdf_path = md_path.with_suffix(".pdf")

    md_text = md_path.read_text(encoding="utf-8")
    html_str = build_standalone_html(md_text, subtitle_badge=badge)
    html_path.write_text(html_str, encoding="utf-8")

    browser = find_headless_browser()
    pdf_ok = False
    if browser:
        cmd = [
            browser,
            "--headless=new",
            "--disable-gpu",
            "--no-sandbox",
            "--no-pdf-header-footer",
            f"--print-to-pdf={str(pdf_path)}",
            html_path.as_uri(),
        ]
        try:
            proc = subprocess.run(cmd, capture_output=True, text=True, timeout=45)
            pdf_ok = proc.returncode == 0 and pdf_path.exists() and pdf_path.stat().st_size > 1000
        except Exception:
            pdf_ok = False
        if not pdf_ok:
            # Fallback older headless flag
            cmd[1] = "--headless"
            try:
                proc = subprocess.run(cmd, capture_output=True, text=True, timeout=45)
                pdf_ok = proc.returncode == 0 and pdf_path.exists() and pdf_path.stat().st_size > 1000
            except Exception:
                pdf_ok = False

    return html_path, (pdf_path if pdf_ok else None)


def main() -> None:
    ap = argparse.ArgumentParser(description="Convert Markdown reports to Zero-CDN HTML + Headerless A4 PDF")
    ap.add_argument("files", nargs="+", help="Markdown file paths to publish")
    ap.add_argument("--badge", default="TigerOS $0 Clean-Room Report")
    args = ap.parse_args()

    failed = 0
    for f in args.files:
        p = pathlib.Path(f)
        if not p.exists():
            print(f"[MISSING] {p}")
            failed += 1
            continue
        hp, pp = publish_md_to_html_pdf(p, badge=args.badge)
        print(f"[PUBLISHED] {p.name}")
        print(f"  -> HTML: {hp} ({hp.stat().st_size:,} bytes)")
        if pp and pp.exists():
            print(f"  -> PDF : {pp} ({pp.stat().st_size:,} bytes)")
        else:
            print("  -> PDF : FAILED")
            failed += 1
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
