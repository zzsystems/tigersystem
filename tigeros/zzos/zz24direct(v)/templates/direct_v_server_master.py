#!/usr/bin/env python3
r"""
ZZ-OS [24] /zz24direct(v) (= /zzdirect(v) · /zz즉석동영상)
Local Real-Time Video AI & FFmpeg MP4 Mastering Server (Pure Python 3 Stdlib · $0 Extra Cost)
- Serves the Direct(v) Video Studio UI at http://127.0.0.1:8724
- Provides /api/transcode-mp4 using local ffmpeg.exe to produce commercial-grade H.264 MP4s
  saved with Zero-Overwrite sequential numbering into result/[NNN]_direct_video.mp4
"""
import argparse
import http.server
import json
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import webbrowser

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

HERE = pathlib.Path(__file__).resolve().parent
RESULT_DIR = HERE if HERE.name.lower() == "result" else (HERE / "result")
STUDIO_HTML = HERE / "[009]_zz24direct_v_studio.html"


def next_result_path(slug: str, ext: str) -> pathlib.Path:
    RESULT_DIR.mkdir(parents=True, exist_ok=True)
    mx = 0
    for item in RESULT_DIR.iterdir():
        m = re.match(r"^\[(\d{3})\]_", item.name)
        if m:
            mx = max(mx, int(m.group(1)))
    clean = re.sub(r'[\\/:*?"<>|\s]+', "_", slug).strip("_")[:48] or "direct_video"
    ext = ext if ext.startswith(".") else f".{ext}"
    return RESULT_DIR / f"[{mx + 1:03d}]_{clean}{ext}"


class DirectVideoHandler(http.server.BaseHTTPRequestHandler):
    def _send_json(self, code: int, obj: dict):
        body = json.dumps(obj, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_OPTIONS(self):
        self.send_response(204)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.end_headers()

    def do_GET(self):
        if self.path == "/api/health":
            return self._send_json(200, {
                "ok": True,
                "service": "zz24direct(v)",
                "ffmpeg": bool(shutil.which("ffmpeg")),
            })
        if self.path in ("/", "/index.html"):
            html_path = STUDIO_HTML if STUDIO_HTML.exists() else (HERE.parent / "templates" / "direct_v_studio_master.html")
            if html_path.exists():
                data = html_path.read_bytes()
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Content-Length", str(len(data)))
                self.end_headers()
                self.wfile.write(data)
                return
        self.send_error(404)

    def do_POST(self):
        if self.path == "/api/save-result":
            import base64
            length = int(self.headers.get("Content-Length", "0"))
            body = json.loads(self.rfile.read(length).decode("utf-8", errors="replace") or "{}")
            slug = body.get("slug", "direct_video")
            ext = body.get("ext", ".webm")
            is_b64 = bool(body.get("is_base64", False))
            content = body.get("content", "")
            out_path = next_result_path(slug, ext)
            if is_b64:
                if "," in content:
                    content = content.split(",", 1)[1]
                out_path.write_bytes(base64.b64decode(content))
            else:
                out_path.write_text(str(content), encoding="utf-8")
            return self._send_json(200, {"ok": True, "path": str(out_path), "name": out_path.name, "size": out_path.stat().st_size})

        if self.path == "/api/transcode-mp4":
            if not shutil.which("ffmpeg"):
                return self._send_json(500, {"error": "ffmpeg not installed on PATH"})
            length = int(self.headers.get("Content-Length", "0"))
            raw_webm = self.rfile.read(length)
            out_path = next_result_path("direct_video", ".mp4")
            with tempfile.NamedTemporaryFile(suffix=".webm", delete=False) as tf:
                tf.write(raw_webm)
                tmp_in = pathlib.Path(tf.name)
            try:
                r = subprocess.run(
                    [
                        "ffmpeg", "-y", "-i", str(tmp_in),
                        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18",
                        "-c:a", "aac", "-b:a", "192k", str(out_path)
                    ],
                    capture_output=True, text=True, timeout=120
                )
                if r.returncode == 0 and out_path.exists():
                    return self._send_json(200, {"ok": True, "path": str(out_path), "size": out_path.stat().st_size})
                return self._send_json(500, {"ok": False, "error": r.stderr[-400:]})
            finally:
                tmp_in.unlink(missing_ok=True)
        self.send_error(404)

    def log_message(self, fmt, *args):
        print(f"[zz24direct(v)] {self.address_string()} - {fmt % args}")


def main():
    ap = argparse.ArgumentParser(description="ZZ-OS [24] /zz24direct(v) Local Video Studio & FFmpeg Server")
    ap.add_argument("--port", type=int, default=8724)
    ap.add_argument("--no-browser", action="store_true")
    args = ap.parse_args()

    url = f"http://127.0.0.1:{args.port}"
    print("=" * 78)
    print("  [ZZ-OS 24] /zz24direct(v) (= /zzdirect(v) · /zz즉석동영상) FFmpeg Studio Server")
    print("=" * 78)
    print(f"  URL    : {url}")
    print(f"  FFmpeg : {'READY' if shutil.which('ffmpeg') else 'NOT FOUND (Browser WebM export still works)'}")
    print("  Cost   : $0.00")
    print("=" * 78)

    if not args.no_browser:
        webbrowser.open(url)
    http.server.ThreadingHTTPServer(("127.0.0.1", args.port), DirectVideoHandler).serve_forever()


if __name__ == "__main__":
    main()
