#!/usr/bin/env python3
r"""
ZZ-OS [25]+[26] /zzdirect (= /zz25direct · /zz무한창작 v2) & /zzbrainstorming v2
Unified Local AI, 35mm Cinema, 6-in-1 Whiteboard (Coloring Book Included) & FFmpeg Server ($0)
- Main Studio     : http://127.0.0.1:8725/
- Brainstorming   : http://127.0.0.1:8725/brainstorming
- 100% Output Dir : result/[001]~[999]_... (Zero Overwrite)
"""
import argparse
import base64
import http.server
import json
import mimetypes
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.parse
import urllib.request
import webbrowser

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

HERE = pathlib.Path(__file__).resolve().parent
PROJECT_ROOT = HERE.parent if HERE.name.lower() == "result" else HERE
RESULT_DIR = HERE if HERE.name.lower() == "result" else (HERE / "result")
ZZCOPY_DIR = PROJECT_ROOT / "zzcopy"
MEDIA_DIR = RESULT_DIR / "media"
STUDIO_HTML = HERE / "[031]_zz25direct_v2_studio.html"
BRAINSTORM_HTML = HERE / "[032]_zz26brainstorming_v2_studio.html"
ZZCOPY_ENGINE = pathlib.Path(r"C:\Users\note\.gemini\config\skills\zz07copy\scripts\zzcopy_engine.py")


def list_zzcopy_images():
    if not ZZCOPY_DIR.is_dir():
        return []
    return sorted(
        [p for p in ZZCOPY_DIR.iterdir() if p.is_file() and p.suffix.lower() in (".png", ".jpg", ".jpeg", ".webp")],
        key=lambda p: p.stat().st_mtime,
        reverse=True,
    )


def file_to_data_url(p: pathlib.Path) -> str:
    mime = mimetypes.guess_type(str(p))[0] or "image/png"
    b64 = base64.b64encode(p.read_bytes()).decode("ascii")
    return f"data:{mime};base64,{b64}"


def next_result_path(slug: str, ext: str) -> pathlib.Path:
    RESULT_DIR.mkdir(parents=True, exist_ok=True)
    mx = 0
    for item in RESULT_DIR.iterdir():
        m = re.match(r"^\[(\d{3})\]_", item.name)
        if m:
            mx = max(mx, int(m.group(1)))
    clean = re.sub(r'[\\/:*?"<>|\s]+', "_", slug).strip("_")[:48] or "zzdirect_output"
    ext = ext if ext.startswith(".") else f".{ext}"
    return RESULT_DIR / f"[{mx + 1:03d}]_{clean}{ext}"


def detect_backends():
    found = []
    if shutil.which("gemini"):
        found.append("gemini")
    if shutil.which("claude"):
        found.append("claude")
    try:
        req = urllib.request.urlopen("http://127.0.0.1:11434/api/tags", timeout=1.0)
        data = json.loads(req.read().decode("utf-8"))
        if data.get("models"):
            found.append("ollama")
    except Exception:
        pass
    return found


def fetch_wikimedia_photos(query: str, limit: int = 4) -> list[dict]:
    photos = []
    try:
        q = urllib.parse.quote(query.strip() or "Lamborghini sports car")
        url = (
            "https://commons.wikimedia.org/w/api.php?action=query&generator=search"
            f"&gsrsearch={q}&gsrnamespace=6&gsrlimit={limit * 2}&prop=imageinfo"
            "&iiprop=url|mime&iiurlwidth=1280&format=json"
        )
        req = urllib.request.Request(url, headers={"User-Agent": "ZZ25DirectV2/2.0 ($0 OpenSource)"})
        data = json.loads(urllib.request.urlopen(req, timeout=8).read().decode("utf-8"))
        pages = (data.get("query") or {}).get("pages") or {}
        for page in pages.values():
            infos = page.get("imageinfo") or []
            if not infos:
                continue
            info = infos[0]
            mime = info.get("mime", "")
            if not mime.startswith("image/") or "svg" in mime or "tiff" in mime:
                continue
            img_url = info.get("thumburl") or info.get("url")
            if not img_url:
                continue
            try:
                img_req = urllib.request.Request(img_url, headers={"User-Agent": "ZZ25DirectV2/2.0"})
                raw = urllib.request.urlopen(img_req, timeout=8).read()
                b64 = base64.b64encode(raw).decode("ascii")
                photos.append({"title": page.get("title", "").replace("File:", ""), "data_url": f"data:{mime};base64,{b64}"})
                if len(photos) >= limit:
                    break
            except Exception:
                continue
    except Exception:
        pass
    return photos


class UnifiedDirectV2Handler(http.server.BaseHTTPRequestHandler):
    def _json(self, code: int, obj: dict):
        body = json.dumps(obj, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _html(self, path: pathlib.Path):
        raw = path.read_bytes()
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)

    def do_OPTIONS(self):
        self.send_response(204)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.end_headers()

    def do_GET(self):
        parsed = urllib.parse.urlsplit(self.path)
        p = parsed.path
        if p == "/api/health":
            return self._json(200, {
                "ok": True,
                "service": "zz25direct-v2",
                "backends": detect_backends(),
                "ffmpeg": bool(shutil.which("ffmpeg")),
                "result_dir": str(RESULT_DIR),
                "zzcopy_count": len(list_zzcopy_images()),
            })
        if p == "/api/zzcopy-latest":
            imgs = list_zzcopy_images()
            if not imgs:
                return self._json(200, {"ok": False, "error": "zzcopy 폴더에 캡처 이미지가 없습니다."})
            latest = imgs[0]
            return self._json(200, {"ok": True, "name": latest.name, "path": str(latest), "count": len(imgs), "data_url": file_to_data_url(latest)})
        if p == "/brainstorming":
            bp = BRAINSTORM_HTML if BRAINSTORM_HTML.exists() else (HERE.parent / "templates" / "zz26brainstorming_master.html")
            if bp.exists():
                return self._html(bp)
        if p.startswith("/media/"):
            fname = pathlib.Path(urllib.parse.unquote(p[len("/media/"):])).name
            fp = MEDIA_DIR / fname
            if fp.exists() and fp.is_file():
                ctype = mimetypes.guess_type(str(fp))[0] or "application/octet-stream"
                raw = fp.read_bytes()
                self.send_response(200)
                self.send_header("Content-Type", ctype)
                self.send_header("Access-Control-Allow-Origin", "*")
                self.send_header("Content-Length", str(len(raw)))
                self.end_headers()
                self.wfile.write(raw)
                return
        if p in ("/", "/index.html"):
            hp = STUDIO_HTML if STUDIO_HTML.exists() else (HERE.parent / "templates" / "zz25direct_unified_master.html")
            if hp.exists():
                return self._html(hp)
        self.send_error(404)

    def do_POST(self):
        length = int(self.headers.get("Content-Length", "0"))
        if self.path == "/api/transcode-mp4":
            if not shutil.which("ffmpeg"):
                return self._json(500, {"error": "ffmpeg not found"})
            raw_webm = self.rfile.read(length)
            out_path = next_result_path("zzdirect_cinema", ".mp4")
            with tempfile.NamedTemporaryFile(suffix=".webm", delete=False) as tf:
                tf.write(raw_webm)
                tmp_in = pathlib.Path(tf.name)
            try:
                r = subprocess.run(
                    ["ffmpeg", "-y", "-i", str(tmp_in), "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", "-c:a", "aac", "-b:a", "192k", str(out_path)],
                    capture_output=True, text=True, timeout=120
                )
                if r.returncode == 0 and out_path.exists():
                    return self._json(200, {"ok": True, "path": str(out_path), "name": out_path.name, "size": out_path.stat().st_size})
                return self._json(500, {"ok": False, "error": r.stderr[-400:]})
            finally:
                tmp_in.unlink(missing_ok=True)

        raw = self.rfile.read(length).decode("utf-8", errors="replace")
        try:
            body = json.loads(raw) if raw else {}
        except Exception:
            return self._json(400, {"error": "invalid json"})

        if self.path == "/api/save-result":
            slug = body.get("slug", "zzdirect_output")
            ext = body.get("ext", ".svg")
            is_b64 = bool(body.get("is_base64", False))
            content = body.get("content", "")
            out_path = next_result_path(slug, ext)
            if is_b64:
                if "," in content:
                    content = content.split(",", 1)[1]
                out_path.write_bytes(base64.b64decode(content))
            else:
                out_path.write_text(str(content), encoding="utf-8")
            return self._json(200, {"ok": True, "path": str(out_path), "name": out_path.name, "size": out_path.stat().st_size})

        if self.path == "/api/zzcopy-grab":
            if ZZCOPY_ENGINE.exists():
                try:
                    subprocess.run([sys.executable, str(ZZCOPY_ENGINE), "grab", "--dir", str(PROJECT_ROOT)], capture_output=True, text=True, timeout=15)
                except Exception:
                    pass
            imgs = list_zzcopy_images()
            if not imgs:
                return self._json(200, {"ok": False, "error": "클립보드 또는 zzcopy 폴더에 이미지가 없습니다."})
            latest = imgs[0]
            return self._json(200, {"ok": True, "name": latest.name, "path": str(latest), "data_url": file_to_data_url(latest)})

        if self.path == "/api/fetch-photos":
            photos = fetch_wikimedia_photos(body.get("query", ""), int(body.get("limit", 4)))
            return self._json(200, {"ok": bool(photos), "photos": photos})

        self.send_error(404)

    def log_message(self, fmt, *args):
        print(f"[zzdirect-v2] {self.address_string()} - {fmt % args}")


def main():
    ap = argparse.ArgumentParser(description="ZZ-OS [25]+[26] /zzdirect v2 & /zzbrainstorming v2 Server")
    ap.add_argument("--port", type=int, default=8725)
    ap.add_argument("--no-browser", action="store_true")
    args = ap.parse_args()
    url = f"http://127.0.0.1:{args.port}"
    print("=" * 80)
    print("  [ZZ-OS 25+26] /zzdirect v2 (화이트보드 6종·색칠공부) & /zzbrainstorming v2 Server")
    print("=" * 80)
    print(f"  Main Studio   : {url}/")
    print(f"  Brainstorming : {url}/brainstorming")
    print(f"  Result Folder : {RESULT_DIR}")
    print("=" * 80)
    if not args.no_browser:
        webbrowser.open(url)
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", args.port), UnifiedDirectV2Handler)
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        print("\n[zzdirect-v2] Server stopped.")


if __name__ == "__main__":
    main()
