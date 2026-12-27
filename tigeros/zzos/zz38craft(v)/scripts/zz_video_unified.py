#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
TigerOS Unified Video Core Router — /zzdirect(v) + /zzcraft(v) Single Source of Truth
=====================================================================================
Provides ONE unified management entry point combining:
  - /zz24direct(v) : Fast single/multi-voice generation, longform sharding clone, MuseTalk 1.5/F5-TTS kit
  - /zz38craft(v)  : 7-stage deterministic master planning, Dual-Display studio, quantitative QA
  - /zz불러오기[0039]: 6-Pillar Enterprise Mass-Production Factory + Modal Cloud Render Farm

Modes (--mode):
  - auto   : Automatically routes batch/CSV/mass jobs to [0039] Factory (Modal/Local),
             scene patches to [0039] Incremental Cache, clones to direct(v), plans to craft(v)
  - direct : Speed & Volume Factory (CSV batch / instant generation / sharding clone)
  - craft  : Precision Master Studio (7-stage spec / 3D CAD / patch-scene / QC portal)
"""
import sys
import subprocess
import argparse
from pathlib import Path

TIGEROS = Path.home() / "tigersystem" / "tigeros"
VOICEBANK_SCRIPTS = Path.home() / "tigersystem" / "zzvoicebank" / "scripts"
DIRECT_ENGINE = TIGEROS / "zzos" / "zz24direct(v)" / "scripts" / "zzdirect_v_engine.py"
CRAFT_ENGINE = TIGEROS / "zzos" / "zz38craft(v)" / "scripts" / "zzcraft_v_engine.py"
DUAL_STUDIO = TIGEROS / "zzos" / "zz38craft(v)" / "scripts" / "zz_v_dual_studio.py"
FACTORY_ENGINE = TIGEROS / "zzskills" / "zzskill[0039]_tiger_video_mass_factory" / "scripts" / "tiger_video_factory.py"
VOICEBANK_CLI = VOICEBANK_SCRIPTS / "voicebank_cli.py"
DIALOGUE_1ON1 = VOICEBANK_SCRIPTS / "dialogue_1on1_engine.py"


def _run(cmd):
    print(f"[ZZ-VIDEO-UNIFIED] -> {' '.join(str(c) for c in cmd)}", flush=True)
    return subprocess.call([str(c) for c in cmd])


def main():
    ap = argparse.ArgumentParser(
        description="TigerOS Unified Video Router (/zzdirect(v) + /zzcraft(v) + [0039] Mass Factory + VOICE BANK)"
    )
    ap.add_argument("--mode", choices=["auto", "direct", "craft"], default="auto")
    ap.add_argument(
        "action",
        choices=[
            "build", "patch-scene", "init-demo", "status",
            "generate", "clone", "voice", "lipsync-pack",
            "plan", "studio", "qa",
            "voicebank", "dialogue-1on1",
        ],
        help="Unified video operation",
    )
    args, rest = ap.parse_known_args()

    # Route cleanly to the single authoritative engine for each action
    if args.action in ("build", "patch-scene", "init-demo", "status"):
        rc = _run([sys.executable, FACTORY_ENGINE, args.action, *rest])
    elif args.action == "voicebank":
        rc = _run([sys.executable, VOICEBANK_CLI, *rest])
    elif args.action == "dialogue-1on1":
        rc = _run([sys.executable, DIALOGUE_1ON1, *rest])
    elif args.action in ("generate", "clone", "voice", "lipsync-pack"):
        rc = _run([sys.executable, DIRECT_ENGINE, args.action, *rest])
    elif args.action == "studio":
        rc = _run([sys.executable, DUAL_STUDIO, "build", *rest])
    elif args.action in ("plan", "qa"):
        rc = _run([sys.executable, CRAFT_ENGINE, args.action, *rest])
    else:
        ap.error(f"Unknown action: {args.action}")
        return
    sys.exit(rc)


if __name__ == "__main__":
    main()
