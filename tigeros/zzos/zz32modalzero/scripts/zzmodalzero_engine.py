#!/usr/bin/env python3
r"""
ZZ-OS [32] /zz32modalzero (= /zzmodalzero · /zz모달제로)
Modal (modal.com) Serverless Cloud GPU Zero-Token & Zero-Heat Offload Engine (v1.0)
Pure Python 3 standard library only (0 external packages).
"""
import argparse
import pathlib
import re
import shutil
import subprocess
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

# Approximate Modal on-demand GPU reference rates (USD per hour) for budget estimation
GPU_RATES_HR = {
    "T4": 0.59,
    "L4": 0.80,
    "A10G": 1.10,
    "L40S": 1.95,
    "A100": 2.50,
    "H100": 3.95,
}
FREE_CREDIT_USD = 30.0

TEMPLATES = {
    "flux": {
        "title": "FLUX.1-schnell 이미지 생성 API (/zz31nanobanana3 브리지 100% 호환)",
        "gpu": "L4",
        "desc": "Colab 세션 끊김 없이 Modal Scale-to-Zero FastAPI URL로 /health · /gpu/generate 제공",
        "code": '''import base64
import io
import modal
from pydantic import BaseModel

app = modal.App("zz28-modalzero-flux")

image = (
    modal.Image.debian_slim(python_version="3.11")
    .pip_install(
        "fastapi[standard]",
        "torch",
        "diffusers",
        "transformers",
        "accelerate",
        "sentencepiece",
        "protobuf",
        "pillow",
    )
)
hf_cache = modal.Volume.from_name("zz28-hf-cache", create_if_missing=True)


class GenReq(BaseModel):
    prompt: str
    width: int = 1024
    height: int = 1024
    style_preset: str = "auto"
    background_mode: str = "opaque"


@app.cls(
    gpu="L4",
    image=image,
    volumes={"/root/.cache/huggingface": hf_cache},
    scaledown_window=90,
    timeout=300,
)
class FluxWorker:
    @modal.enter()
    def load_model(self):
        import torch
        from diffusers import FluxPipeline

        self.model_id = "black-forest-labs/FLUX.1-schnell"
        self.pipe = FluxPipeline.from_pretrained(self.model_id, torch_dtype=torch.bfloat16)
        self.pipe.enable_model_cpu_offload()

    @modal.fastapi_endpoint(method="GET")
    def health(self):
        return {"status": "ok", "engine": "ModalZero", "model": self.model_id, "gpu": "L4"}

    @modal.fastapi_endpoint(method="POST")
    def gpu_generate(self, req: GenReq):
        w = max(512, min(1024, (req.width // 64) * 64))
        h = max(512, min(1024, (req.height // 64) * 64))
        img = self.pipe(
            prompt=req.prompt,
            width=w,
            height=h,
            num_inference_steps=4,
            guidance_scale=0.0,
            max_sequence_length=256,
        ).images[0]
        buf = io.BytesIO()
        img.convert("RGBA").save(buf, format="PNG")
        b64 = "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode("ascii")
        return {"status": "ok", "image": b64, "model": self.model_id}
''',
    },
    "whisper": {
        "title": "faster-whisper (large-v3-turbo) 초고속 클라우드 자막·ASR",
        "gpu": "T4",
        "desc": "로컬 발열 0%로 대용량 음성/영상 파일을 T4 GPU에서 수십 배속 SRT 자막 추출",
        "code": '''import pathlib
import modal

app = modal.App("zz28-modalzero-whisper")
image = modal.Image.debian_slim(python_version="3.11").pip_install("faster-whisper")


@app.function(gpu="T4", image=image, scaledown_window=60, timeout=600)
def transcribe_bytes(audio_bytes: bytes, language: str = "ko"):
    import tempfile
    from faster_whisper import WhisperModel

    with tempfile.NamedTemporaryFile(suffix=".mp3", delete=False) as tf:
        tf.write(audio_bytes)
        tmp_path = tf.name
    model = WhisperModel("large-v3-turbo", device="cuda", compute_type="float16")
    segments, info = model.transcribe(tmp_path, language=language, vad_filter=True)
    return [{"start": s.start, "end": s.end, "text": s.text.strip()} for s in segments]


@app.local_entrypoint()
def main(audio_path: str):
    data = pathlib.Path(audio_path).read_bytes()
    segs = transcribe_bytes.remote(data)
    for s in segs[:20]:
        print(f"[{s['start']:6.2f}s -> {s['end']:6.2f}s] {s['text']}")
    print(f"Total segments: {len(segs)}")
''',
    },
    "demucs": {
        "title": "Demucs (htdemucs) 클라우드 BGM 완전 제거 · 보컬 추출",
        "gpu": "T4",
        "desc": "노트북 팬 소음 없이 T4 GPU에서 음원 분리(vocals / no_vocals) 고속 처리",
        "code": '''import pathlib
import modal

app = modal.App("zz28-modalzero-demucs")
image = (
    modal.Image.debian_slim(python_version="3.11")
    .apt_install("ffmpeg")
    .pip_install("demucs", "torch", "torchaudio")
)


@app.function(gpu="T4", image=image, scaledown_window=60, timeout=900)
def separate_vocals(audio_bytes: bytes, filename: str = "input.mp3") -> bytes:
    import subprocess, tempfile

    with tempfile.TemporaryDirectory() as td:
        in_p = pathlib.Path(td) / filename
        in_p.write_bytes(audio_bytes)
        out_dir = pathlib.Path(td) / "out"
        subprocess.run(
            ["demucs", "-n", "htdemucs", "--two-stems=vocals", "-o", str(out_dir), str(in_p)],
            check=True,
        )
        vocals = next(out_dir.rglob("vocals.wav"))
        return vocals.read_bytes()


@app.local_entrypoint()
def main(audio_path: str, out_wav: str = "vocals_only.wav"):
    src = pathlib.Path(audio_path)
    wav_bytes = separate_vocals.remote(src.read_bytes(), src.name)
    pathlib.Path(out_wav).write_bytes(wav_bytes)
    print(f"[ModalZero Demucs] Saved -> {out_wav} ({len(wav_bytes):,} bytes)")
''',
    },
    "tts": {
        "title": "Kokoro / 오픈소스 고속 클라우드 TTS 합성",
        "gpu": "T4",
        "desc": "대량 대본 나레이션을 Modal 서버리스 GPU/CPU로 제로토큰·제로발열 생성",
        "code": '''import pathlib
import modal

app = modal.App("zz28-modalzero-tts")
image = modal.Image.debian_slim(python_version="3.11").pip_install("edge-tts")


@app.function(cpu=2, image=image, scaledown_window=60, timeout=300)
async def synth_tts(text: str, voice: str = "ko-KR-InJoonNeural") -> bytes:
    import edge_tts

    comm = edge_tts.Communicate(text, voice)
    chunks = []
    async for ch in comm.stream():
        if ch["type"] == "audio":
            chunks.append(ch["data"])
    return b"".join(chunks)


@app.local_entrypoint()
def main(text: str = "안녕하세요. 모달 제로토큰 제로발열 테스트입니다.", out_mp3: str = "modal_tts.mp3"):
    audio = synth_tts.remote(text)
    pathlib.Path(out_mp3).write_bytes(audio)
    print(f"[ModalZero TTS] Saved -> {out_mp3} ({len(audio):,} bytes)")
''',
    },
    "llm": {
        "title": "오픈소스 LLM (Qwen2.5 / Gemma 3) 제로토큰 대량 배치 추론",
        "gpu": "L4",
        "desc": "수백~수천 건 문서 분류·요약·추출을 에이전트 LLM 토큰 0 소모로 Modal GPU에서 일괄 처리",
        "code": '''import modal

app = modal.App("zz28-modalzero-llm")
image = modal.Image.debian_slim(python_version="3.11").pip_install(
    "torch", "transformers", "accelerate"
)
hf_cache = modal.Volume.from_name("zz28-hf-cache", create_if_missing=True)


@app.function(
    gpu="L4",
    image=image,
    volumes={"/root/.cache/huggingface": hf_cache},
    scaledown_window=90,
    timeout=600,
)
def batch_summarize(prompts: list[str], model_id: str = "Qwen/Qwen2.5-7B-Instruct") -> list[str]:
    import torch
    from transformers import pipeline

    pipe = pipeline("text-generation", model=model_id, torch_dtype=torch.bfloat16, device_map="auto")
    outs = []
    for p in prompts:
        res = pipe([{"role": "user", "content": p}], max_new_tokens=256)
        outs.append(res[0]["generated_text"][-1]["content"])
    return outs


@app.local_entrypoint()
def main():
    samples = ["Modal 서버리스 GPU의 장점 3가지를 한 줄로 요약해줘."]
    for r in batch_summarize.remote(samples):
        print(r)
''',
    },
    "batch": {
        "title": "최대 10 GPU 동시 분산 병렬 처리 (.map) 골격",
        "gpu": "T4",
        "desc": "대규모 작업을 Modal 컨테이너 여러 대에 동시 분산 실행 후 Scale-to-Zero 자동 종료",
        "code": '''import modal

app = modal.App("zz28-modalzero-batch")
image = modal.Image.debian_slim(python_version="3.11").pip_install("torch")


@app.function(gpu="T4", image=image, scaledown_window=30, timeout=300)
def worker(item: dict) -> dict:
    import torch

    return {
        "id": item["id"],
        "gpu": torch.cuda.get_device_name(0) if torch.cuda.is_available() else "cpu",
        "status": "done",
    }


@app.local_entrypoint()
def main(count: int = 4):
    items = [{"id": i + 1} for i in range(count)]
    results = list(worker.map(items))
    for r in results:
        print(r)
''',
    },
}


def next_result_num(result_dir: pathlib.Path) -> int:
    if not result_dir.exists():
        return 1
    nums = []
    for p in result_dir.iterdir():
        m = re.match(r"^\[(\d{3})\]_", p.name)
        if m:
            nums.append(int(m.group(1)))
    return max(nums) + 1 if nums else 1


def cmd_status(_args):
    modal_bin = shutil.which("modal")
    modal_toml = pathlib.Path.home() / ".modal.toml"
    py_ver = f"{sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}"

    mod_ver = "미설치"
    try:
        r = subprocess.run(
            [sys.executable, "-c", "import modal; print(modal.__version__)"],
            capture_output=True, text=True, timeout=5
        )
        if r.returncode == 0 and r.stdout.strip():
            mod_ver = r.stdout.strip()
    except Exception:
        pass

    print("=" * 88)
    print("  [ZZ-OS 32] /zz32modalzero (= /zzmodalzero · /zz모달제로) — 환경 진단")
    print("=" * 88)
    print(f"  Python 버전     : {py_ver}")
    print(f"  modal 패키지    : {mod_ver}")
    print(f"  modal CLI 경로  : {modal_bin or '미설치 (pip install modal 실행 필요)'}")
    print(f"  인증 토큰 파일  : {'OK (' + str(modal_toml) + ')' if modal_toml.exists() else '미인증 (modal setup 실행 필요)'}")
    print(f"  무료 Starter    : 월 ${FREE_CREDIT_USD:.0f} 무료 크레딧 · 1 TiB Volume · Scale-to-Zero ($0 유휴)")
    print("-" * 88)
    if mod_ver == "미설치" or not modal_toml.exists():
        print("  [30초 최초 셋업 안내]")
        print("    1) pip install modal")
        print("    2) modal setup   (브라우저에서 modal.com 무료 로그인)")
    else:
        print("  [준비 완료] 즉시 `scaffold --template flux|whisper|demucs|tts|llm|batch` 후 `modal run` 가능!")
    print("=" * 88)


def cmd_catalog(_args):
    print("=" * 92)
    print("  [ZZ-OS 32] /zz32modalzero — 6대 제로토큰 · 제로발열 Modal GPU 템플릿 카탈로그")
    print("=" * 92)
    for key, info in TEMPLATES.items():
        rate = GPU_RATES_HR.get(info["gpu"], 0.80)
        hrs = FREE_CREDIT_USD / rate
        print(f"  • [{key:<7}] (권장 GPU: {info['gpu']:<4} · 월 $30 기준 약 {hrs:4.1f}시간)  {info['title']}")
        print(f"               ↳ {info['desc']}")
    print("=" * 92)


def cmd_estimate(args):
    gpu = args.gpu.upper()
    if gpu not in GPU_RATES_HR:
        print(f"[ERROR] 지원 GPU 목록: {', '.join(GPU_RATES_HR.keys())}")
        sys.exit(1)
    rate_hr = GPU_RATES_HR[gpu]
    cost = rate_hr * (args.minutes / 60.0)
    max_runs = int(FREE_CREDIT_USD / cost) if cost > 0 else 999999
    print("=" * 84)
    print(f"  [ZZ-OS 32 /zz32modalzero] Modal 서버리스 비용 시뮬레이터 (Scale-to-Zero 기준)")
    print("=" * 84)
    print(f"  선택 GPU        : {gpu} (참고 단가 ~${rate_hr:.2f}/시간 · 초당 과금)")
    print(f"  작업 실행 시간  : {args.minutes:.1f} 분")
    print(f"  예상 크레딧 소모: ${cost:.4f} (미사용 유휴 과금: $0.00)")
    print(f"  월 $30 무료 한도: 동일 작업 약 {max_runs:,}회 실행 가능 (잔여: ${max(0.0, FREE_CREDIT_USD - cost):.2f})")
    print("=" * 84)


def cmd_scaffold(args):
    tpl_key = args.template.lower()
    if tpl_key not in TEMPLATES:
        print(f"[ERROR] 알 수 없는 템플릿 '{tpl_key}'. 선택 가능: {', '.join(TEMPLATES.keys())}")
        sys.exit(1)
    info = TEMPLATES[tpl_key]
    base_dir = pathlib.Path(args.dir).resolve()
    result_dir = base_dir / "result"
    result_dir.mkdir(parents=True, exist_ok=True)
    num = next_result_num(result_dir)
    out_dir = result_dir / f"[{num:03d}]_modalzero_{tpl_key}"
    out_dir.mkdir(parents=True, exist_ok=False)

    app_py = out_dir / "modal_app.py"
    app_py.write_text(info["code"], encoding="utf-8")

    readme = out_dir / "README_MODALZERO.md"
    readme.write_text(
        f"# [{num:03d}] ModalZero — {info['title']}\n\n"
        f"- **권장 GPU**: `{info['gpu']}` (Scale-to-Zero 자동 종료 · 유휴 과금 `$0`)\n"
        f"- **설명**: {info['desc']}\n\n"
        f"## 실행 방법\n"
        f"```powershell\n"
        f"# 1회 실행 테스트 (제로발열 클라우드 GPU 오프로드)\n"
        f"modal run \"{app_py}\"\n\n"
        f"# 상시 엔드포인트 배포 (미사용 시 Scale-to-Zero $0)\n"
        f"modal deploy \"{app_py}\"\n"
        f"```\n",
        encoding="utf-8",
    )

    print("=" * 88)
    print(f"  [ZZ-OS 32 /zz32modalzero] 제로토큰·제로발열 Modal 앱 생성 완료 (덮어쓰기 0%)")
    print("=" * 88)
    print(f"  템플릿   : {tpl_key} — {info['title']}")
    print(f"  생성경로 : {out_dir}")
    print(f"  앱 코드  : {app_py}")
    print(f"  가이드   : {readme}")
    print("=" * 88)


def main():
    ap = argparse.ArgumentParser(description="ZZ-OS [32] /zz32modalzero — Modal Zero-Token & Zero-Heat Engine")
    sub = ap.add_subparsers(dest="cmd")

    sub.add_parser("status", help="로컬 Modal CLI 설치·인증 상태 진단")
    sub.add_parser("catalog", help="6대 제로토큰·제로발열 GPU 템플릿 카탈로그")

    p_est = sub.add_parser("estimate", help="GPU별 예상 크레딧 및 월 $30 무료 한도 계산")
    p_est.add_argument("--gpu", default="L4", help="T4, L4, A10G, L40S, A100, H100")
    p_est.add_argument("--minutes", type=float, default=30.0, help="실행 시간(분)")

    p_sc = sub.add_parser("scaffold", help="result/[NNN]_modalzero_<tpl>/ 앱 자동 생성")
    p_sc.add_argument("--template", required=True, choices=list(TEMPLATES.keys()))
    p_sc.add_argument("--dir", default=".", help="대상 프로젝트 폴더")

    args = ap.parse_args()
    if args.cmd == "catalog":
        cmd_catalog(args)
    elif args.cmd == "estimate":
        cmd_estimate(args)
    elif args.cmd == "scaffold":
        cmd_scaffold(args)
    else:
        cmd_status(args)


if __name__ == "__main__":
    main()
