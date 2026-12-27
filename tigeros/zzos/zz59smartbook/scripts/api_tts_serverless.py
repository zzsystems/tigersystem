# -*- coding: utf-8 -*-
import asyncio
import urllib.parse
import urllib.request
from http.server import BaseHTTPRequestHandler
import edge_tts

VOICE_MAP = {
    "ko": "ko-KR-SunHiNeural",
    "en": "en-US-JennyNeural",
    "ja": "ja-JP-NanamiNeural",
    "zh": "zh-CN-XiaoxiaoNeural",
    "es": "es-ES-ElviraNeural",
    "fr": "fr-FR-DeniseNeural",
    "vi": "vi-VN-HoaiMyNeural",
}


async def _synth_edge_tts(text: str, voice: str, rate: str = "+0%") -> bytes:
    comm = edge_tts.Communicate(text=text, voice=voice, rate=rate)
    chunks = []
    async for chunk in comm.stream():
        if chunk["type"] == "audio":
            chunks.append(chunk["data"])
    return b"".join(chunks)


def _synth_google_fallback(text: str, lang: str) -> bytes:
    tl = "zh-CN" if lang == "zh" else lang[:2]
    url = "https://translate.google.com/translate_tts?" + urllib.parse.urlencode({
        "ie": "UTF-8",
        "client": "tw-ob",
        "tl": tl,
        "q": text[:190],
    })
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=10) as r:
        return r.read()


class handler(BaseHTTPRequestHandler):
    def do_OPTIONS(self):
        self.send_response(204)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "*")
        self.end_headers()

    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        qs = urllib.parse.parse_qs(parsed.query)
        text = (qs.get("text", [""])[0] or "").strip()[:1400]
        lang = (qs.get("lang", ["ko"])[0] or "ko").lower()[:2]
        rate = (qs.get("rate", ["+0%"])[0] or "+0%").strip()
        if not text:
            self.send_response(400)
            self.send_header("Access-Control-Allow-Origin", "*")
            self.end_headers()
            self.wfile.write(b"missing text")
            return

        voice = VOICE_MAP.get(lang, "ko-KR-SunHiNeural")
        audio = b""
        try:
            audio = asyncio.run(_synth_edge_tts(text, voice, rate))
        except Exception:
            audio = b""

        if len(audio) < 500:
            try:
                audio = _synth_google_fallback(text, lang)
            except Exception as e:
                self.send_response(502)
                self.send_header("Access-Control-Allow-Origin", "*")
                self.end_headers()
                self.wfile.write(f"tts error: {e}".encode("utf-8"))
                return

        self.send_response(200)
        self.send_header("Content-Type", "audio/mpeg")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Cache-Control", "public, max-age=86400")
        self.send_header("Content-Length", str(len(audio)))
        self.end_headers()
        self.wfile.write(audio)
