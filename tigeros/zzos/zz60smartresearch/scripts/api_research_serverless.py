# -*- coding: utf-8 -*-
"""
Vercel $0 Serverless Full-Power Deep Research API (Clean-Room Permissive · CORS *)
Supports:
  - GET  /api/research -> Health check
  - POST /api/research -> Full 10-Axis Search + 85-Page Full-Text + A++ Cross-Verification + NotebookLM Visual Pack
  - POST /api/research?action=pptx -> Native 16:9 Editable 12-Slide PPTX binary
"""
import json
import sys
import urllib.parse
from http.server import BaseHTTPRequestHandler
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _engine as eng  # noqa: E402


class handler(BaseHTTPRequestHandler):
    def _cors_headers(self):
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type, Authorization")

    def _send_json(self, payload: dict, status: int = 200):
        raw = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self._cors_headers()
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)

    def do_OPTIONS(self):
        self.send_response(204)
        self._cors_headers()
        self.end_headers()

    def do_GET(self):
        self._send_json({
            "ok": True,
            "version": "5.5",
            "mode": "vercel-serverless",
            "engine": "zzSmartResearch v5.5 Cloud ($0 Unlimited · 10-Axis · NotebookLM Slide Pack · PPTX)",
            "pptx_support": True,
            "notebooklm_ready": True,
        })

    def do_POST(self):
        parsed = urllib.parse.urlparse(self.path)
        qs = urllib.parse.parse_qs(parsed.query)
        action = (qs.get("action") or ["full"])[0]
        length = int(self.headers.get("Content-Length") or 0)
        body = self.rfile.read(length) if length > 0 else b"{}"
        try:
            payload = json.loads(body.decode("utf-8", errors="replace"))
        except Exception:
            self._send_json({"ok": False, "error": "invalid json"}, 400)
            return

        if action == "pptx" or payload.get("action") == "pptx":
            rep = payload.get("report") or {}
            pptx_bytes = eng.export_pptx_bytes(rep)
            if not pptx_bytes:
                self._send_json({"ok": False, "error": "pptx unavailable"}, 500)
                return
            self.send_response(200)
            self.send_header("Content-Type", "application/vnd.openxmlformats-officedocument.presentationml.presentation")
            self._cors_headers()
            self.send_header("Content-Length", str(len(pptx_bytes)))
            self.end_headers()
            self.wfile.write(pptx_bytes)
            return

        topic = (payload.get("topic") or "").strip()
        if not topic:
            self._send_json({"ok": False, "error": "topic required"}, 400)
            return
        en_q = (payload.get("en") or "").strip()
        depth = (payload.get("depth") or "deep").strip()
        codes = eng.normalize_codes(",".join(payload.get("codes") or ["KILLCRITIC", "X10THINK", "/HUMAN", "ALT3", "ELI10"]))
        goal = (payload.get("goal") or "").strip()
        local_docs = payload.get("localDocs") or []

        try:
            sd = eng.recursive_deep_search(topic, en_q, depth, local_docs=local_docs)
            rep = eng.synthesize_deep_report(sd, codes, goal=goal)
            self._send_json({"ok": True, "searchData": sd, "report": rep})
        except Exception as exc:
            self._send_json({"ok": False, "error": str(exc)}, 500)
