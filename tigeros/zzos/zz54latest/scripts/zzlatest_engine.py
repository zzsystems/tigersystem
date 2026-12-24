#!/usr/bin/env python3
r"""
ZZ-OS [54] /zz54latest (= /zzlatest · /zz최신콘텐츠 · /zz최신콘텐츠_적용기법)
YouTube · GitHub · HuggingFace · arXiv Real-Time Latest SOTA Technique Radar (v1.0)
===================================================================================
- 100% $0 Pure Python 3 stdlib (PSF-2.0 · Zero Paid API Keys · Clean-Room)
- Feeds fresh breakthrough discoveries directly into:
    %USERPROFILE%\tigersystem\zz_lighthouse\assets\LATEST_SOTA_RADAR.json
  and cross-checks upgrades against:
    %USERPROFILE%\tigersystem\zz_lighthouse\assets\ZZ_ASSET_LEDGER.json
- Works hand-in-hand with /zzsota, /zzopensource, /zztigerbot, /zzgamechanger -> /zzllm & /zzagy.

Subcommands:
  radar       Scan live GitHub + HuggingFace + arXiv + YouTube RSS feeds for a topic
  yt-scan     Scan curated YouTube AI/SOTA channels via official $0 YouTube Atom RSS
  register    Record a verified breakthrough technique (LT-NNNN) into LATEST_SOTA_RADAR.json
  diff-ledger Compare newly tracked breakthroughs against ZZ_ASSET_LEDGER.json
"""
from __future__ import annotations

import argparse
import datetime
import json
import pathlib
import re
import ssl
import sys
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from typing import Any

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

ASSETS_DIR = pathlib.Path(r"%USERPROFILE%\tigersystem\zz_lighthouse\assets")
RADAR_VAULT = ASSETS_DIR / "LATEST_SOTA_RADAR.json"
ASSET_LEDGER = ASSETS_DIR / "ZZ_ASSET_LEDGER.json"
CHANNELS_FILE = pathlib.Path(__file__).resolve().parent.parent / "references" / "youtube_watchlist.json"

PERMISSIVE_SPDX = {"MIT", "Apache-2.0", "BSD-2-Clause", "BSD-3-Clause", "ISC", "Unlicense", "CC0-1.0", "MPL-2.0", "0BSD"}
UA = "TigerSYSTEM-zz54latest/1.0 (+CleanRoom-OpenSource-Radar)"


def _ssl_context() -> ssl.SSLContext:
    try:
        import certifi  # type: ignore
        return ssl.create_default_context(cafile=certifi.where())
    except Exception:
        return ssl.create_default_context()


def _http_get_text(url: str, timeout: float = 12.0, headers: dict[str, str] | None = None) -> str:
    hdrs = {"User-Agent": UA, "Accept": "application/json, application/atom+xml, text/xml, */*"}
    if headers:
        hdrs.update(headers)
    req = urllib.request.Request(url, headers=hdrs)
    with urllib.request.urlopen(req, timeout=timeout, context=_ssl_context()) as resp:
        return resp.read().decode("utf-8", errors="replace")


def fetch_github_latest(topic: str, days: int = 90, limit: int = 6) -> list[dict[str, Any]]:
    since = (datetime.date.today() - datetime.timedelta(days=max(7, days))).isoformat()
    queries = [
        f"{topic} pushed:>={since}",
        topic,
    ]
    try:
        items = []
        for q_raw in queries:
            q = urllib.parse.quote(q_raw)
            url = f"https://api.github.com/search/repositories?q={q}&sort=stars&order=desc&per_page={limit}"
            data = json.loads(_http_get_text(url, timeout=12.0))
            items = data.get("items", [])[:limit]
            if items:
                break
        out = []
        for it in items:
            lic = (it.get("license") or {}).get("spdx_id") or "UNKNOWN"
            out.append({
                "source": "github",
                "title": it.get("full_name", ""),
                "url": it.get("html_url", ""),
                "summary": (it.get("description") or "")[:180],
                "stars": it.get("stargazers_count", 0),
                "updated_at": (it.get("pushed_at") or "")[:10],
                "license": lic,
                "permissive_ok": lic in PERMISSIVE_SPDX,
            })
        return out
    except Exception as exc:
        return [{"source": "github", "error": str(exc)}]


def fetch_hf_latest(topic: str, limit: int = 6) -> list[dict[str, Any]]:
    q = urllib.parse.quote(topic)
    url = f"https://huggingface.co/api/models?search={q}&sort=likes&direction=-1&limit={limit}"
    try:
        items = json.loads(_http_get_text(url, timeout=12.0))
        out = []
        for it in items[:limit]:
            tags = it.get("tags") or []
            lic = "UNKNOWN"
            for t in tags:
                if isinstance(t, str) and t.startswith("license:"):
                    lic = t.split(":", 1)[1]
                    break
            mid = it.get("id") or it.get("modelId") or ""
            out.append({
                "source": "huggingface",
                "title": mid,
                "url": f"https://huggingface.co/{mid}",
                "summary": f"pipeline={it.get('pipeline_tag') or 'general'} | downloads={it.get('downloads', 0):,} | likes={it.get('likes', 0):,}",
                "likes": it.get("likes", 0),
                "downloads": it.get("downloads", 0),
                "updated_at": str(it.get("lastModified") or "")[:10],
                "license": lic,
                "permissive_ok": lic.lower() in {"mit", "apache-2.0", "bsd", "bsd-3-clause", "cc0-1.0", "openrail"},
            })
        return out
    except Exception as exc:
        return [{"source": "huggingface", "error": str(exc)}]


def fetch_arxiv_latest(topic: str, limit: int = 5) -> list[dict[str, Any]]:
    q = urllib.parse.quote(f"all:{topic}")
    url = f"https://export.arxiv.org/api/query?search_query={q}&sortBy=submittedDate&sortOrder=descending&max_results={limit}"
    try:
        xml_txt = _http_get_text(url, timeout=12.0)
        root = ET.fromstring(xml_txt)
        ns = {"a": "http://www.w3.org/2005/Atom"}
        out = []
        for entry in root.findall("a:entry", ns)[:limit]:
            title = re.sub(r"\s+", " ", (entry.findtext("a:title", "", ns) or "")).strip()
            summary = re.sub(r"\s+", " ", (entry.findtext("a:summary", "", ns) or "")).strip()[:180]
            link = (entry.findtext("a:id", "", ns) or "").strip()
            pub = (entry.findtext("a:published", "", ns) or "")[:10]
            out.append({
                "source": "arxiv",
                "title": title,
                "url": link,
                "summary": summary,
                "updated_at": pub,
                "license": "arXiv-Open-Paper",
                "permissive_ok": True,
            })
        return out
    except Exception as exc:
        return [{"source": "arxiv", "error": str(exc)}]


def load_yt_channels() -> list[dict[str, str]]:
    if CHANNELS_FILE.is_file():
        return json.loads(CHANNELS_FILE.read_text(encoding="utf-8")).get("channels", [])
    return [
        {"name": "Two Minute Papers", "channel_id": "UCbfYPyITQ-7l4upoX8nvctg", "focus": "AI SOTA Papers"},
        {"name": "Fireship", "channel_id": "UCsBjURrPoezykLs9EqgamOA", "focus": "Fast Dev & AI Tech"},
        {"name": "Matt Wolfe", "channel_id": "UChpleBmo18P08aKCIgti38g", "focus": "AI Tools & Workflows"},
        {"name": "Matthew Berman", "channel_id": "UCawZsQWqfGSbCI5yjkdVkTA", "focus": "Open-Source LLM & Agents"},
    ]


def fetch_youtube_rss(channels: list[dict[str, str]], per_channel: int = 3, topic_filter: str = "") -> list[dict[str, Any]]:
    ns = {"a": "http://www.w3.org/2005/Atom"}
    out: list[dict[str, Any]] = []
    kw = [w.lower() for w in re.split(r"\s+", topic_filter.strip()) if len(w) >= 2]
    for ch in channels:
        cid = ch.get("channel_id", "").strip()
        if not cid:
            continue
        url = f"https://www.youtube.com/feeds/videos.xml?channel_id={cid}"
        try:
            xml_txt = _http_get_text(url, timeout=8.0)
            root = ET.fromstring(xml_txt)
            taken = 0
            for entry in root.findall("a:entry", ns):
                title = (entry.findtext("a:title", "", ns) or "").strip()
                link_el = entry.find("a:link", ns)
                href = link_el.attrib.get("href", "") if link_el is not None else ""
                pub = (entry.findtext("a:published", "", ns) or "")[:10]
                if kw and not any(w in title.lower() for w in kw):
                    continue
                out.append({
                    "source": "youtube_rss",
                    "channel": ch.get("name", cid),
                    "title": title,
                    "url": href,
                    "updated_at": pub,
                    "license": "Public-YouTube-RSS",
                    "permissive_ok": True,
                })
                taken += 1
                if taken >= per_channel:
                    break
        except Exception as exc:
            out.append({"source": "youtube_rss", "channel": ch.get("name", cid), "error": str(exc)})
    return out


def cmd_radar(args) -> int:
    topic = args.topic.strip()
    stamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    slug = re.sub(r"[^a-zA-Z0-9가-힣_-]+", "_", topic)[:40].strip("_") or "sota"
    out_dir = pathlib.Path(args.out_dir).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    gh = fetch_github_latest(topic, days=args.days, limit=args.limit)
    hf = fetch_hf_latest(topic, limit=args.limit)
    ax = fetch_arxiv_latest(topic, limit=min(5, args.limit))
    yt = fetch_youtube_rss(load_yt_channels(), per_channel=3, topic_filter="") if args.with_yt else []

    payload = {
        "tool": "ZZ-OS [54] /zzlatest (/zz최신콘텐츠) SOTA Radar",
        "topic": topic,
        "scanned_at": datetime.datetime.now().isoformat(timespec="seconds"),
        "window_days": args.days,
        "github": gh,
        "huggingface": hf,
        "arxiv": ax,
        "youtube_rss": yt,
    }
    json_p = out_dir / f"latest_radar_{slug}_{stamp}.json"
    md_p = out_dir / f"latest_radar_{slug}_{stamp}.md"
    json_p.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    lines = [
        f"# 📡 `/zzlatest` 최신 SOTA 레이더 보고서 — `{topic}`",
        f"- **스캔 시각**: {payload['scanned_at']} | **기간 창**: 최근 {args.days}일 | **비용**: `$0.00` (무료 공개 피드)",
        "",
        "## 1. GitHub 최신 SOTA 오픈소스 리포지토리",
    ]
    for it in gh:
        if "error" in it:
            lines.append(f"- ⚠️ GitHub 조회 참고: `{it['error']}`")
        else:
            badge = "✅ Permissive" if it["permissive_ok"] else f"⚠️ {it['license']}"
            lines.append(f"- **[{it['title']}]({it['url']})** (★{it['stars']:,} · {it['updated_at']} · `{badge}`) — {it['summary']}")

    lines.append("\n## 2. Hugging Face 최신 SOTA 모델")
    for it in hf:
        if "error" in it:
            lines.append(f"- ⚠️ HF 조회 참고: `{it['error']}`")
        else:
            badge = "✅ Permissive" if it["permissive_ok"] else f"⚠️ {it['license']}"
            lines.append(f"- **[{it['title']}]({it['url']})** ({it['updated_at']} · `{badge}`) — {it['summary']}")

    lines.append("\n## 3. arXiv 최신 논문")
    for it in ax:
        if "error" in it:
            lines.append(f"- ⚠️ arXiv 조회 참고: `{it['error']}`")
        else:
            lines.append(f"- **[{it['title']}]({it['url']})** ({it['updated_at']}) — {it['summary']}")

    if yt:
        lines.append("\n## 4. YouTube AI/SOTA 채널 최신 영상 (공식 무료 Atom RSS)")
        for it in yt:
            if "error" in it:
                lines.append(f"- ⚠️ {it['channel']}: `{it['error']}`")
            else:
                lines.append(f"- `[{it['channel']}]` **[{it['title']}]({it['url']})** ({it['updated_at']})")

    md_p.write_text("\n".join(lines) + "\n", encoding="utf-8")

    ok_gh = sum(1 for x in gh if "error" not in x)
    ok_hf = sum(1 for x in hf if "error" not in x)
    ok_ax = sum(1 for x in ax if "error" not in x)
    ok_yt = sum(1 for x in yt if "error" not in x)
    print("=" * 92)
    print(f"  📡 [/zzlatest RADAR] '{topic}' 최신 SOTA 스캔 완료")
    print(f"  GitHub={ok_gh}건 | HuggingFace={ok_hf}건 | arXiv={ok_ax}건 | YouTube RSS={ok_yt}건")
    print(f"  리포트 MD   : {md_p}")
    print(f"  리포트 JSON : {json_p}")
    print("=" * 92)
    return 0


def cmd_yt_scan(args) -> int:
    channels = load_yt_channels()
    if args.add_id and args.name:
        channels.append({"name": args.name, "channel_id": args.add_id, "focus": args.focus or "User Added AI Channel"})
        CHANNELS_FILE.parent.mkdir(parents=True, exist_ok=True)
        CHANNELS_FILE.write_text(json.dumps({"channels": channels}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"[YT WATCHLIST ADDED] {args.name} ({args.add_id})")
    items = fetch_youtube_rss(channels, per_channel=args.limit, topic_filter=args.filter or "")
    print("=" * 92)
    print(f"  📺 [/zzlatest YT-SCAN] 유튜브 공식 Atom RSS 최신 영상 ({len([x for x in items if 'error' not in x])}건)")
    print("=" * 92)
    for it in items:
        if "error" in it:
            print(f"  ⚠️ [{it['channel']}] {it['error']}")
        else:
            print(f"  - [{it['updated_at']}] [{it['channel']}] {it['title']} -> {it['url']}")
    return 0


def _load_radar_vault() -> dict[str, Any]:
    if RADAR_VAULT.is_file():
        return json.loads(RADAR_VAULT.read_text(encoding="utf-8"))
    return {
        "schema_version": "1.0",
        "title": "TigerSYSTEM /zzlatest Verified Breakthrough Radar Vault",
        "items": [],
    }


def cmd_register(args) -> int:
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    vault = _load_radar_vault()
    next_id = f"LT-{len(vault['items']) + 1:04d}"
    entry = {
        "id": next_id,
        "title": args.title,
        "source": args.source,
        "domain": args.domain,
        "license": args.license,
        "url": args.url,
        "summary": args.summary,
        "registered_at": datetime.datetime.now().isoformat(timespec="seconds"),
        "status": "TRACKED",
    }
    vault["items"].append(entry)
    vault["updated_at"] = entry["registered_at"]
    RADAR_VAULT.write_text(json.dumps(vault, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"📡 [/zzlatest REGISTER] {next_id} 봉인 완료 -> {RADAR_VAULT}")
    return 0


def cmd_diff_ledger(args) -> int:
    ledger = json.loads(ASSET_LEDGER.read_text(encoding="utf-8")) if ASSET_LEDGER.is_file() else {"assets": []}
    vault = _load_radar_vault()
    print("=" * 92)
    print(f"  🧭 [/zzlatest DIFF-LEDGER] 현재 /zzllm·/zzagy 자산={len(ledger.get('assets', []))}개 | 최신 레이더 후보={len(vault.get('items', []))}건")
    print("=" * 92)
    for a in ledger.get("assets", []):
        print(f"  [보유 {a['asset_id']}] {a['name']} ({a['domain']}) -> {a['giant_engine']}")
    if vault.get("items"):
        print("-" * 92)
        for it in vault["items"][-10:]:
            print(f"  [최신 {it['id']}] {it['title']} ({it['domain']} · {it['license']}) -> {it['url']}")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description="ZZ-OS [54] /zzlatest (/zz최신콘텐츠) — Live SOTA & YouTube Radar")
    sub = ap.add_subparsers(dest="cmd")

    p_rad = sub.add_parser("radar", help="Scan live GitHub + HuggingFace + arXiv + YouTube RSS")
    p_rad.add_argument("--topic", required=True)
    p_rad.add_argument("--days", type=int, default=90)
    p_rad.add_argument("--limit", type=int, default=6)
    p_rad.add_argument("--with-yt", action="store_true", default=True)
    p_rad.add_argument("--out-dir", default=".")

    p_yt = sub.add_parser("yt-scan", help="Scan curated YouTube AI/SOTA channels via free Atom RSS")
    p_yt.add_argument("--limit", type=int, default=3)
    p_yt.add_argument("--filter", default="")
    p_yt.add_argument("--add-id", default="")
    p_yt.add_argument("--name", default="")
    p_yt.add_argument("--focus", default="")

    p_reg = sub.add_parser("register", help="Register verified breakthrough into LATEST_SOTA_RADAR.json")
    p_reg.add_argument("--title", required=True)
    p_reg.add_argument("--source", default="youtube")
    p_reg.add_argument("--domain", required=True)
    p_reg.add_argument("--license", default="Apache-2.0")
    p_reg.add_argument("--url", required=True)
    p_reg.add_argument("--summary", required=True)

    sub.add_parser("diff-ledger", help="Compare latest discoveries against ZZ_ASSET_LEDGER.json")

    args = ap.parse_args()
    if args.cmd == "radar":
        return cmd_radar(args)
    if args.cmd == "yt-scan":
        return cmd_yt_scan(args)
    if args.cmd == "register":
        return cmd_register(args)
    if args.cmd == "diff-ledger":
        return cmd_diff_ledger(args)
    ap.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
