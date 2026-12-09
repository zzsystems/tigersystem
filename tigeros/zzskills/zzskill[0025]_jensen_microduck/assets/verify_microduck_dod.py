#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
[0025] 젠슨황_마이크로덕 — Antigravity Native /dod 자동 검증 하네스
=====================================================================
1) 동봉된 5대 핵심 파이썬 검증 엔진(I01/K01/L01/M01/RK3566 RC RX --self-test) 실측 실행
2) ESP32-S3 TX 펌웨어(.ino) 16-Byte 패킷/CRC16/핀맵 정적 검증
3) 원본 2개 실전 프로젝트(로봇01_젠슨황로봇, 로봇02_수동조작_마이크로덕) 핵심 산출물 실존 확인
"""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

ASSETS_DIR = Path(__file__).resolve().parent
ROBOT01_DIR = Path(r"%USERPROFILE%\TigerSYSTEM\tigerfactory\tf04_robot\로봇01_젠슨황로봇\result")
ROBOT02_DIR = Path(r"%USERPROFILE%\TigerSYSTEM\tigerfactory\tf04_robot\로봇02_수동조작_마이크로덕\result")


def run_py(script_name: str, extra_args: list[str] | None = None) -> tuple[bool, str]:
    script = ASSETS_DIR / script_name
    if not script.exists():
        return False, f"Missing script: {script}"
    cmd = [sys.executable, str(script)] + (extra_args or [])
    proc = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=30)
    ok = proc.returncode == 0
    out = (proc.stdout or "").strip()
    err = (proc.stderr or "").strip()
    return ok, out if ok else (err or out)


def main() -> int:
    checks: list[dict[str, object]] = []

    # 1. Stage I PoC 5-Core Hardware Self-Test
    ok, out = run_py("I01_poc_5core_hardware_selftest.py")
    if ok:
        data = json.loads(out)
        ok = bool(data.get("all_pass"))
    checks.append({"id": "DOD_01_STAGE_I_POC_5CORE", "pass": ok, "detail": "5-core PoC self-test (Power/I2C/STS3215/Vision/Audio)"})

    # 2. Stage K 15-DOF STS3215 Servo Calibrator
    ok, out = run_py("K01_sts3215_15dof_id_calibrator.py")
    checks.append({"id": "DOD_02_STAGE_K_15DOF_CAL", "pass": ok, "detail": "15-DOF STS3215 ID(01~15) & neutral(2048) calibrator"})

    # 3. Stage L Continuity & 2-Stage Smoke Test
    ok, out = run_py("L01_smoke_test_runner.py")
    if ok:
        data = json.loads(out)
        ok = bool(data.get("all_pass")) and float(data.get("total_mass_g", 999)) <= 800.0
    checks.append({"id": "DOD_03_STAGE_L_SMOKETEST", "pass": ok, "detail": "Pre-power continuity + 2-stage smoke test (<=800g)"})

    # 4. Stage M 50Hz 30,000-Frame (10-min) Endurance OQC
    ok, out = run_py("M01_microduck_mvp_master_runtime.py")
    if ok:
        data = json.loads(out)
        s = data.get("summary", {})
        ok = (
            s.get("total_frames_executed") == 30000
            and s.get("resets_count") == 0
            and s.get("oqc_verdict") == "MVP_FINAL_SHIPMENT_APPROVED_PASS"
        )
    checks.append({"id": "DOD_04_STAGE_M_50HZ_OQC", "pass": ok, "detail": "50Hz 30,000-frame (10min) endurance OQC, 0 resets"})

    # 5. Phase 2 RK3566 16-Byte RC RX & 10-Action/Booster/500ms Fail-Safe Self-Test
    ok, out = run_py("02_rk3566_microduck_rc_rx_bridge.py", ["--self-test"])
    checks.append({"id": "DOD_05_PHASE2_RC_RX_SELFTEST", "pass": ok, "detail": "16B CRC16 + 10 Actions + Booster + 500ms Fail-Safe"})

    # 6. ESP32-S3 TX Firmware 16-Byte Struct & CRC16 Check
    ino_path = ASSETS_DIR / "01_esp32s3_microduck_rc_tx.ino"
    ino_ok = False
    if ino_path.exists():
        txt = ino_path.read_text(encoding="utf-8", errors="replace")
        ino_ok = (
            "sizeof(MicroDuckRCPacket) == 16" in txt
            and "0x1021" in txt
            and "PIN_BTN_BOOST" in txt
        )
    checks.append({"id": "DOD_06_ESP32S3_TX_FIRMWARE", "pass": ino_ok, "detail": "ESP32-S3 16-byte struct assert + CRC16 + Booster pin"})

    # 7. Reference Benchmark & Protocol Files Present
    refs_ok = (
        (ASSETS_DIR / "ref_13stage_nonai_vs_ai_benchmark.csv").exists()
        and (ASSETS_DIR / "ref_rc_16ch_10action_booster_protocol.md").exists()
        and (ASSETS_DIR / "rhino8_8part_mvp_autoload_inspector.py").exists()
    )
    checks.append({"id": "DOD_07_BUNDLED_REFS_CAD", "pass": refs_ok, "detail": "Benchmark CSV + 16ch Protocol + Rhino 8 Inspector"})

    # 8. Source Workspaces Linked Integrity Check (Non-destructive)
    src_ok = ROBOT01_DIR.exists() and ROBOT02_DIR.exists()
    r1_count = len(list(ROBOT01_DIR.iterdir())) if ROBOT01_DIR.exists() else 0
    r2_count = len(list(ROBOT02_DIR.iterdir())) if ROBOT02_DIR.exists() else 0
    checks.append({
        "id": "DOD_08_SOURCE_WORKSPACES",
        "pass": src_ok and r1_count >= 100 and r2_count >= 10,
        "detail": f"로봇01={r1_count} items, 로봇02={r2_count} items linked OK",
    })

    all_pass = all(bool(c["pass"]) for c in checks)
    report = {
        "vault_id": "0025",
        "skill_name": "젠슨황_마이크로덕",
        "all_pass": all_pass,
        "passed": sum(1 for c in checks if c["pass"]),
        "total": len(checks),
        "checks": checks,
    }
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0 if all_pass else 1


if __name__ == "__main__":
    sys.exit(main())
