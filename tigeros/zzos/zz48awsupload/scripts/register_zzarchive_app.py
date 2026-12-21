#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
zzARCHIVE 1-Command AWS Content Registrar (#001 ~ #999 / 100+ Scale)
- Registers any new web app, AI tool, video, or e-book into https://www.zzarchive.kr
- Auto-assigns next 3-digit ID (--auto-id) or uses explicit --id (e.g., 004, 010, 020, 100)
- Auto-converts thumbnail to crisp 1280x720 (16:9) PNG
- Stamps top-right `zzarchive.kr/tigerstudio` badge & KR/EN/ZH i18n runtime hook
- Updates site/catalog.json & site/sitemap.xml (for public items)
- Optionally deploys straight to AWS S3 (ap-southeast-2) + CloudFront invalidation (--deploy)
"""
from __future__ import annotations

import argparse
import json
import mimetypes
import pathlib
import shutil
import time
from PIL import Image

ARCHIVE_ROOT = pathlib.Path(r"C:\Users\note\tigersystem\tiger&d\rnd18_zzarchive.kr")
SITE = ARCHIVE_ROOT / "site"
APPS_DIR = SITE / "apps"
ASSETS_DIR = SITE / "assets"
CATALOG_PATH = SITE / "catalog.json"
SITEMAP_PATH = SITE / "sitemap.xml"
AWS_STATE = ARCHIVE_ROOT / "aws_deploy_state.json"
REGION = "ap-southeast-2"

mimetypes.add_type("application/javascript", ".js")
mimetypes.add_type("image/webp", ".webp")
mimetypes.add_type("image/svg+xml", ".svg")
mimetypes.add_type("video/mp4", ".mp4")
mimetypes.add_type("text/vtt", ".vtt")

BADGE_SNIPPET = """
<!-- zzARCHIVE / TigerSTUDIO Official Top-Right Brand Mark -->
<style id="zz-tigerstudio-badge-css">
#zz-ts-mark{position:fixed;bottom:14px;left:14px;z-index:2147483640;display:inline-flex;align-items:center;gap:6px;padding:5px 11px;border-radius:999px;background:rgba(7,11,18,0.84);backdrop-filter:blur(8px);-webkit-backdrop-filter:blur(8px);border:1px solid rgba(245,158,11,0.58);color:#F8FAFC;font-family:'Pretendard','Noto Sans KR',system-ui,sans-serif;font-size:11px;font-weight:800;letter-spacing:0.01em;text-decoration:none;box-shadow:0 4px 16px rgba(0,0,0,0.42);transition:transform .15s,border-color .15s}
#zz-ts-mark:hover{transform:translateY(-1px);border-color:#06B6D4;color:#fff}
#zz-ts-mark .zz-dot{width:7px;height:7px;border-radius:50%;background:linear-gradient(135deg,#06B6D4,#F59E0B);flex-shrink:0}
#zz-ts-mark .zz-sl{color:#F59E0B}
@media print{#zz-ts-mark{display:none!important}}
</style>
<a id="zz-ts-mark" href="../../" title="zzARCHIVE 공식 아카이브 홈으로 이동"><span class="zz-dot"></span><span>zzarchive.kr<span class="zz-sl">/tigerstudio</span></span></a>
"""


def next_auto_id(catalog: dict) -> str:
    nums = [int(str(it.get("id", "0"))) for it in catalog.get("items", []) if str(it.get("id", "")).isdigit()]
    return f"{(max(nums) + 1) if nums else 1:03d}"


def inject_badge_and_i18n(html_path: pathlib.Path, app_id: str) -> None:
    txt = html_path.read_text(encoding="utf-8")
    if "zz-tigerstudio-badge-css" not in txt:
        pos = txt.rfind("</body>")
        if pos != -1:
            txt = txt[:pos] + BADGE_SNIPPET + "\n" + txt[pos:]
        else:
            txt += BADGE_SNIPPET
    if "zz-i18n-runtime.js" not in txt:
        tag = f'<script src="../../assets/zz-dict-{app_id}.js"></script>\n<script src="../../assets/zz-i18n-runtime.js"></script>\n'
        pos = txt.rfind("</body>")
        if pos != -1:
            txt = txt[:pos] + tag + txt[pos:]
        else:
            txt += tag
    html_path.write_text(txt, encoding="utf-8")


def prepare_thumb(thumb_src: pathlib.Path, dst_png: pathlib.Path) -> None:
    im = Image.open(thumb_src).convert("RGB")
    if im.size != (1280, 720):
        im = im.resize((1280, 720), Image.Resampling.LANCZOS)
    im.save(dst_png, "PNG", optimize=True)


def upload_to_aws(app_folder: str, app_id: str, upload_portal: bool = True) -> None:
    import boto3

    st = json.loads(AWS_STATE.read_text(encoding="utf-8"))
    bucket = st["bucket"]
    dist_id = st["distribution_id"]
    s3 = boto3.client("s3", region_name=REGION)
    cf = boto3.client("cloudfront")

    # 1) Upload staged app directory
    local_app = APPS_DIR / app_folder
    files = sorted([p for p in local_app.rglob("*") if p.is_file()])
    for f in files:
        rel = f.relative_to(local_app).as_posix()
        key = f"apps/{app_folder}/{rel}"
        ct, _ = mimetypes.guess_type(str(f))
        cc = "no-cache, must-revalidate" if f.suffix.lower() in (".html", ".json") else "public, max-age=31536000, immutable"
        s3.upload_file(str(f), bucket, key, ExtraArgs={"ContentType": ct or "application/octet-stream", "CacheControl": cc})
    print(f"[AWS] Uploaded {len(files)} files -> s3://{bucket}/apps/{app_folder}/")

    # 2) Upload portal root & assets (thumbnails + i18n dicts)
    if upload_portal:
        for name in ("index.html", "catalog.json", "sitemap.xml"):
            p = SITE / name
            if p.is_file():
                ct, _ = mimetypes.guess_type(str(p))
                s3.upload_file(str(p), bucket, name, ExtraArgs={"ContentType": ct or "application/octet-stream", "CacheControl": "no-cache"})
        for p in sorted(ASSETS_DIR.glob("thumb_*.png")) + sorted(ASSETS_DIR.glob("zz-dict-*.js")):
            ct, _ = mimetypes.guess_type(str(p))
            cc = "no-cache" if p.suffix == ".js" else "public, max-age=86400"
            s3.upload_file(str(p), bucket, f"assets/{p.name}", ExtraArgs={"ContentType": ct or "application/octet-stream", "CacheControl": cc})
        print(f"[AWS] Synced index.html, catalog.json, sitemap.xml, thumbnails & i18n dicts")

    inv = cf.create_invalidation(
        DistributionId=dist_id,
        InvalidationBatch={"Paths": {"Quantity": 1, "Items": ["/*"]}, "CallerReference": f"reg-{app_id}-{int(time.time())}"},
    )
    print(f"[AWS] CloudFront invalidation created: {inv['Invalidation']['Id']} ({inv['Invalidation']['Status']})")


def main() -> None:
    ap = argparse.ArgumentParser(description="zzARCHIVE 1-Command AWS Content Registrar (#001 ~ #100+)")
    ap.add_argument("--id", help="3-digit ID (e.g. 004, 010, 100)")
    ap.add_argument("--auto-id", action="store_true", help="Auto-assign next sequential 3-digit ID from catalog.json")
    ap.add_argument("--slug", required=True, help="URL slug (e.g. zzstorybook)")
    ap.add_argument("--src", required=True, help="Path to built HTML file or web app folder containing index.html")
    ap.add_argument("--thumb", help="Optional path to 16:9 thumbnail image (auto-resized to 1280x720 PNG)")
    ap.add_argument("--category", choices=["webapp", "tool", "video", "book"], default="webapp")
    ap.add_argument("--title-ko", required=True)
    ap.add_argument("--title-en", default="")
    ap.add_argument("--title-zh", default="")
    ap.add_argument("--sub-ko", required=True)
    ap.add_argument("--sub-en", default="")
    ap.add_argument("--sub-zh", default="")
    ap.add_argument("--tags-ko", default="zzARCHIVE,무료체험,AI웹앱")
    ap.add_argument("--tags-en", default="zzARCHIVE,FreeTrial,AIWebApp")
    ap.add_argument("--tags-zh", default="zzARCHIVE,免费体验,AI应用")
    ap.add_argument("--accent", default="#F59E0B")
    ap.add_argument("--visibility", choices=["public", "private"], default="public")
    ap.add_argument("--dry-run", action="store_true", help="Preview registration without modifying files or uploading")
    ap.add_argument("--deploy", action="store_true", help="Deploy staged app + updated portal to AWS S3 & CloudFront")
    args = ap.parse_args()

    cat = json.loads(CATALOG_PATH.read_text(encoding="utf-8"))
    app_id = next_auto_id(cat) if (args.auto_id or not args.id) else f"{int(args.id):03d}"
    app_folder = f"{app_id}-{args.slug}"
    thumb_name = f"thumb_{app_id}_{args.slug}.png"
    live_url = f"https://www.zzarchive.kr/apps/{app_folder}/"

    entry = {
        "id": app_id,
        "category": args.category,
        "url": f"./apps/{app_folder}/index.html",
        "thumb": f"./assets/{thumb_name}",
        "accent": args.accent,
        "date": time.strftime("%Y-%m-%d"),
        "i18n": {
            "ko": {
                "title": args.title_ko,
                "subtitle": args.sub_ko,
                "tags": [t.strip() for t in args.tags_ko.split(",") if t.strip()],
            },
            "en": {
                "title": args.title_en or args.title_ko,
                "subtitle": args.sub_en or args.sub_ko,
                "tags": [t.strip() for t in args.tags_en.split(",") if t.strip()],
            },
            "zh": {
                "title": args.title_zh or args.title_ko,
                "subtitle": args.sub_zh or args.sub_ko,
                "tags": [t.strip() for t in args.tags_zh.split(",") if t.strip()],
            },
        },
    }

    if args.dry_run:
        print("=== DRY-RUN PREVIEW (NO CHANGES WRITTEN) ===")
        print("Assigned ID :", app_id)
        print("Folder      :", APPS_DIR / app_folder)
        print("Live URL    :", live_url)
        print("Thumb       :", ASSETS_DIR / thumb_name)
        print(json.dumps(entry, ensure_ascii=False, indent=2))
        return

    src = pathlib.Path(args.src)
    if not src.exists():
        raise FileNotFoundError(f"Source not found: {src}")

    dst = APPS_DIR / app_folder
    if src.is_dir():
        if dst.exists():
            shutil.rmtree(dst)
        shutil.copytree(src, dst)
    else:
        dst.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst / "index.html")

    idx_html = dst / "index.html"
    if not idx_html.is_file():
        raise FileNotFoundError(f"index.html missing inside {dst}")
    inject_badge_and_i18n(idx_html, app_id)

    dict_path = ASSETS_DIR / f"zz-dict-{app_id}.js"
    if not dict_path.is_file():
        dict_path.write_text("window.ZZ_I18N_DICT = {};\n", encoding="utf-8")

    if args.thumb:
        prepare_thumb(pathlib.Path(args.thumb), ASSETS_DIR / thumb_name)

    if args.visibility == "public":
        items = [it for it in cat.get("items", []) if str(it.get("id")) != app_id]
        items.append(entry)
        items.sort(key=lambda x: int(str(x.get("id", "0"))))
        cat["items"] = items
        cat["updated_at"] = time.strftime("%Y-%m-%d")
        CATALOG_PATH.write_text(json.dumps(cat, ensure_ascii=False, indent=2), encoding="utf-8")

        if SITEMAP_PATH.is_file():
            sm = SITEMAP_PATH.read_text(encoding="utf-8")
            if live_url not in sm:
                node = f"  <url>\n    <loc>{live_url}</loc>\n    <lastmod>{time.strftime('%Y-%m-%d')}</lastmod>\n    <changefreq>weekly</changefreq>\n    <priority>0.9</priority>\n  </url>\n</urlset>"
                SITEMAP_PATH.write_text(sm.replace("</urlset>", node, 1), encoding="utf-8")

    print(f"[OK] Staged #{app_id} ({args.visibility.upper()}) -> {dst}")
    print(f"[OK] Catalog total items: {len(cat.get('items', []))}")
    if args.deploy:
        upload_to_aws(app_folder, app_id, upload_portal=True)
        print(f"[LIVE] {live_url}")


if __name__ == "__main__":
    main()
