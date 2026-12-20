#!/usr/bin/env python3
"""ZZ-OS [28] /zz28hada (= /zzhada · /zz하늘다이빙 · /zz하다) Launcher."""
import argparse
import pathlib
import subprocess
import sys
import time
import urllib.request
import webbrowser

AGENT_DIR = pathlib.Path(r"C:\Users\note\TigerSYSTEM\tiger&d\rnd06_20261216_스카이다이브\result\zz28hada")
VENV_PY = AGENT_DIR / ".venv" / "Scripts" / "python.exe"
AGENT_PY = AGENT_DIR / "zzhada_agent.py"
VERCEL_URL = "https://zz-hada.vercel.app"


def is_alive() -> bool:
    try:
        with urllib.request.urlopen("http://127.0.0.1:8728/api/health", timeout=1.0) as r:
            return r.status == 200
    except Exception:
        return False


def main() -> None:
    parser = argparse.ArgumentParser(description="Launch zz하늘다이빙 (ZZ-28 HADA)")
    parser.add_argument("--no-browser", action="store_true")
    parser.add_argument("--no-minibar", action="store_true")
    args = parser.parse_args()

    py = str(VENV_PY) if VENV_PY.is_file() else sys.executable
    if not is_alive():
        cmd = [py, str(AGENT_PY)]
        if not args.no_minibar:
            cmd.append("--with-minibar")
        subprocess.Popen(cmd, cwd=str(AGENT_DIR))
        for _ in range(15):
            if is_alive():
                break
            time.sleep(0.3)

    if not args.no_browser:
        webbrowser.open(VERCEL_URL)
    print(f"zz하늘다이빙 준비 완료 -> {VERCEL_URL} (로컬 브리지 http://127.0.0.1:8728)")


if __name__ == "__main__":
    main()
