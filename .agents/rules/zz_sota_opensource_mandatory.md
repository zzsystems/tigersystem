---
description: "Mandatory /zzsota + /zzopensource Clean-Room rule for all skill, ZZ-OS, and app creation"
---

# Mandatory Skill Creation Rule: `/zzsota` + `/zzopensource`

Whenever creating, modifying, or registering ANY skill (`zzskill[NNNN]`), ZZ-OS module (`/zzNN*`), or web app in this workspace, the agent MUST automatically enforce `/zz36sota` (`/zzsota`) and `/zz19opensource` (`/zzopensource`) — even if the user does not explicitly mention them:

1. **SOTA Quality (`>=100% Parity`)**: Never use crude geometric shapes or SVG wireframe placeholders for real artwork or thumbnails.
2. **Permissive `$0` Open-Source Only**: Use `Apache-2.0`, `MIT`, `BSD`, `PSF`, `ISC`, or `OFL` in core code. No `GPL`/`AGPL` contamination in core, no `NC` (non-commercial) models, no forced paid API lock-in.
3. **Clean-Room `0%` Infringement**: Zero copying of proprietary third-party code, weights, trademarks, or UI assets.
4. **Mandatory SBOM & Verification**: Always create `APPLIED_TECH_SBOM.md` inside every new skill/module directory and verify with:
   `python "C:\Users\note\tigersystem\tigeros\zzos\zz36sota\scripts\zzsota_engine.py" verify --dir "<target_dir>" --with-opensource`
5. **Dual-Peer GPU & Zero Secret Leaks**: Any Modal app must support `Modal ≡ Hugging Face` dual-peer fallback; zero secrets/keys may ever be printed or committed.
