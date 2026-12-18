#!/usr/bin/env python3
r"""
ZZ-OS [23] /zz23direct(d) (= /zzdirect(d) · /zz다이렉트(디))
Local Real-AI Multimodal Bridge Server (Pure Python 3 Stdlib · $0 Extra Cost · Clean-Room)
- Serves the Direct(D) Studio UI at http://127.0.0.1:8723
- Connects to local authenticated AI engines (Gemini CLI / Claude CLI / Ollama / Free GEMINI_API_KEY)
  so ANY text or image in the world compiles into a rich layered <svg viewBox="0 0 800 600"> traced live by the Direct(D) vector cursor.
"""
import argparse
import base64
import http.server
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.request
import webbrowser

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

HERE = pathlib.Path(__file__).resolve().parent
RESULT_DIR = HERE if HERE.name.lower() == "result" else (HERE / "result")
STUDIO_HTML = HERE / "[007]_zz23direct_d_studio.html"


def next_result_path(slug: str, ext: str) -> pathlib.Path:
    RESULT_DIR.mkdir(parents=True, exist_ok=True)
    mx = 0
    for item in RESULT_DIR.iterdir():
        m = re.match(r"^\[(\d{3})\]_", item.name)
        if m:
            mx = max(mx, int(m.group(1)))
    clean = re.sub(r'[\\/:*?"<>|\s]+', "_", slug).strip("_")[:48] or "direct_d_output"
    ext = ext if ext.startswith(".") else f".{ext}"
    return RESULT_DIR / f"[{mx + 1:03d}]_{clean}{ext}"


def detect_backends():
    found = []
    if shutil.which("gemini"):
        found.append("gemini")
    if shutil.which("claude"):
        found.append("claude")
    if os.environ.get("GEMINI_API_KEY"):
        found.append("gemini_api")
    try:
        req = urllib.request.urlopen("http://127.0.0.1:11434/api/tags", timeout=1.0)
        data = json.loads(req.read().decode("utf-8"))
        if data.get("models"):
            found.append("ollama")
    except Exception:
        pass
    return found


def extract_svg(text: str) -> str:
    m = re.search(r"<svg\b[\s\S]*?</svg>", text, re.IGNORECASE)
    if not m:
        return ""
    svg = m.group(0)
    # Strip any <script> tags for safe browser rendering
    svg = re.sub(r"<script\b[\s\S]*?</script>", "", svg, flags=re.IGNORECASE)
    return svg


def call_llm(prompt: str, engine: str = "auto") -> tuple[str, str]:
    backends = detect_backends()
    order = [engine] if engine != "auto" and engine in backends else backends

    for be in order:
        try:
            if be == "gemini":
                r = subprocess.run(
                    ["gemini", "-p", prompt],
                    capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=90
                )
                if r.returncode == 0 and r.stdout.strip():
                    return r.stdout.strip(), "gemini-cli"
            elif be == "claude":
                r = subprocess.run(
                    ["claude", "-p", prompt],
                    capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=90
                )
                if r.returncode == 0 and r.stdout.strip():
                    return r.stdout.strip(), "claude-cli"
            elif be == "ollama":
                tags = json.loads(urllib.request.urlopen("http://127.0.0.1:11434/api/tags", timeout=2).read().decode())
                model = tags["models"][0]["name"]
                payload = json.dumps({"model": model, "prompt": prompt, "stream": False}).encode("utf-8")
                req = urllib.request.Request(
                    "http://127.0.0.1:11434/api/generate", data=payload,
                    headers={"Content-Type": "application/json"}
                )
                resp = json.loads(urllib.request.urlopen(req, timeout=90).read().decode("utf-8"))
                if resp.get("response"):
                    return resp["response"], f"ollama:{model}"
            elif be == "gemini_api":
                key = os.environ["GEMINI_API_KEY"]
                url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key={key}"
                payload = json.dumps({"contents": [{"parts": [{"text": prompt}]}]}).encode("utf-8")
                req = urllib.request.Request(url, data=payload, headers={"Content-Type": "application/json"})
                resp = json.loads(urllib.request.urlopen(req, timeout=60).read().decode("utf-8"))
                txt = resp["candidates"][0]["content"]["parts"][0]["text"]
                return txt, "gemini-free-api"
        except Exception:
            continue
    return "", "none"


def make_draw_prompt(user_prompt: str, answers: list, edit_instruction: str = "", prev_svg: str = "") -> str:
    if edit_instruction and prev_svg:
        return (
            "You are a world-class vector illustrator. Modify the existing SVG below according to the user's edit request.\n"
            f"Original topic: {user_prompt}\n"
            f"Edit request: {edit_instruction}\n"
            "Rules:\n"
            "1) Output ONLY a single clean <svg viewBox=\"0 0 800 600\" xmlns=\"http://www.w3.org/2000/svg\">...</svg> block.\n"
            "2) Organize layers in <g data-step=\"1. ...\"> ... </g> so a live cursor can draw step-by-step.\n"
            "3) No <script> tags, no markdown commentary outside SVG.\n\n"
            f"EXISTING SVG:\n{prev_svg}"
        )
    ans_str = " / ".join(answers) if answers else "High-detail precision vector"
    return (
        "You are a master vector artist & industrial CAD illustrator.\n"
        f"Draw the exact subject requested: \"{user_prompt}\"\n"
        f"Style / user preferences: {ans_str}\n"
        "STRICT OUTPUT RULES:\n"
        "1) Output ONLY valid <svg viewBox=\"0 0 800 600\" xmlns=\"http://www.w3.org/2000/svg\">...</svg>.\n"
        "2) Use 4 to 6 ordered <g data-step=\"1. ...\"> layers (silhouette, core structure, fine mechanical/visual details, highlights, title caption) with crisp paths, shapes, and vivid accurate colors.\n"
        "3) Make it immediately recognizable, iconic, balanced inside 800x600 with generous margins, and NO <script> tags.\n"
    )


def make_grill_prompt(user_prompt: str) -> str:
    return (
        f"The user wants to draw: \"{user_prompt}\".\n"
        "Generate exactly 2 concise Korean /grill-me interview questions to clarify visual angle, style, or key details.\n"
        "Output ONLY valid JSON in this exact format:\n"
        '{"questions":[{"q":"질문1","options":[{"t":"★ (추천) 선택1","s":"부가설명"},{"t":"선택2","s":"부가설명"}]},{"q":"질문2","options":[{"t":"★ (추천) 선택1","s":"부가설명"},{"t":"선택2","s":"부가설명"}]}]}'
    )


class DirectDrawingHandler(http.server.BaseHTTPRequestHandler):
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
            return self._send_json(200, {"ok": True, "service": "zz23direct(d)", "backends": detect_backends()})
        if self.path in ("/", "/index.html"):
            html_path = STUDIO_HTML if STUDIO_HTML.exists() else (HERE.parent / "templates" / "direct_d_studio_master.html")
            if html_path.exists():
                data = html_path.read_bytes()
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Content-Length", str(len(data)))
                self.end_headers()
                self.wfile.write(data)
                return
        if self.path == "/api/save-result":
            slug = body.get("slug", "direct_d_output")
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
            return self._send_json(200, {"ok": True, "path": str(out_path), "name": out_path.name, "size": out_path.stat().st_size})

        self.send_error(404)

    def do_POST(self):
        length = int(self.headers.get("Content-Length", "0"))
        raw = self.rfile.read(length).decode("utf-8", errors="replace")
        try:
            body = json.loads(raw) if raw else {}
        except Exception:
            return self._send_json(400, {"error": "invalid json"})

        eng = body.get("engine", "auto")
        if self.path == "/api/grill":
            txt, be = call_llm(make_grill_prompt(body.get("prompt", "")), eng)
            m = re.search(r"\{[\s\S]*\}", txt)
            if m:
                try:
                    parsed = json.loads(m.group(0))
                    parsed["backend"] = be
                    return self._send_json(200, parsed)
                except Exception:
                    pass
            return self._send_json(200, {"questions": [], "backend": be})

        if self.path in ("/api/draw", "/api/edit"):
            is_edit = self.path == "/api/edit"
            p_str = make_draw_prompt(
                body.get("prompt", ""),
                body.get("answers", []),
                body.get("edit", "") if is_edit else "",
                body.get("svg", "") if is_edit else "",
            )
            txt, be = call_llm(p_str, eng)
            svg = extract_svg(txt)
            return self._send_json(200, {"svg": svg, "backend": be, "ok": bool(svg)})

        if self.path == "/api/save-result":
            slug = body.get("slug", "direct_d_output")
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
            return self._send_json(200, {"ok": True, "path": str(out_path), "name": out_path.name, "size": out_path.stat().st_size})

        self.send_error(404)

    def log_message(self, fmt, *args):
        print(f"[zz23direct(d)] {self.address_string()} - {fmt % args}")


def main():
    ap = argparse.ArgumentParser(description="ZZ-OS [23] /zz23direct(d) Local Real-AI Drawing Server")
    ap.add_argument("--port", type=int, default=8723)
    ap.add_argument("--no-browser", action="store_true")
    args = ap.parse_args()

    url = f"http://127.0.0.1:{args.port}"
    print("=" * 78)
    print("  [ZZ-OS 23] /zz23direct(d) (= /zzdirect(d) · /zz즉석그림) AI Bridge Server")
    print("=" * 78)
    print(f"  URL      : {url}")
    print(f"  Backends : {detect_backends() or ['none (instant built-in + image tracer active)']}")
    print("  API Cost : $0.00")
    print("=" * 78)

    if not args.no_browser:
        webbrowser.open(url)
    http.server.ThreadingHTTPServer(("127.0.0.1", args.port), DirectDrawingHandler).serve_forever()


if __name__ == "__main__":
    main()
