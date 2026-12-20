#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ZZ-OS [47] /zz47storybook (= /zzstorybook · /zz스토리북 · /zz스토리북_적용기법)
Standalone entrypoint invoking the bundled Clean-Room SOTA zzstorybook_app engine.
License: MIT
"""
from __future__ import annotations

import sys
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

from zzstorybook_app.cli import main

if __name__ == "__main__":
    raise SystemExit(main())
