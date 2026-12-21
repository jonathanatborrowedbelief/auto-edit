#!/usr/bin/env python3
"""Check prerequisites and show the saved creator profile.

    python3 scripts/check_setup.py            # human-readable report
    python3 scripts/check_setup.py --json     # machine-readable report

Read-only: it never installs anything and never prints secret values
(it only says whether GROQ_API_KEY is set in the environment or in .env).
Exit code 0 = everything needed is present, 1 = something is missing.
"""
from __future__ import annotations

import json
import os
import platform
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROFILE = ROOT / "creator-profile.json"


def version_of(cmd: list[str]) -> str | None:
    try:
        out = subprocess.run(cmd, capture_output=True, text=True, timeout=20)
    except (OSError, subprocess.TimeoutExpired):
        return None
    text = (out.stdout or out.stderr).strip().splitlines()
    return text[0] if text else ""


def groq_key_present() -> bool:
    if os.getenv("GROQ_API_KEY"):
        return True
    env = ROOT / ".env"
    if env.exists():
        for line in env.read_text(errors="ignore").splitlines():
            if line.strip().startswith("GROQ_API_KEY=") and line.split("=", 1)[1].strip() not in ("", "gsk_..."):
                return True
    return False


def venv_python() -> Path | None:
    for cand in (ROOT / ".venv" / "bin" / "python", ROOT / ".venv" / "Scripts" / "python.exe"):
        if cand.exists():
            return cand
    return None


def module_available(py: str, module: str) -> bool:
    try:
        r = subprocess.run([py, "-c", f"import {module}"], capture_output=True, timeout=60)
        return r.returncode == 0
    except (OSError, subprocess.TimeoutExpired):
        return False


def main() -> int:
    report: dict = {"os": f"{platform.system()} {platform.release()}", "checks": {}}
    c = report["checks"]

    pyver = sys.version_info
    c["python3"] = {"ok": pyver >= (3, 10), "found": platform.python_version(), "need": "3.10+"}
    for tool in ("ffmpeg", "ffprobe"):
        path = shutil.which(tool)
        c[tool] = {"ok": bool(path), "found": version_of([tool, "-version"]) if path else None}
    c["git"] = {"ok": bool(shutil.which("git"))}

    vp = venv_python()
    py = str(vp) if vp else sys.executable
    c["venv"] = {"ok": vp is not None, "path": str(vp) if vp else None}
    for mod in ("torch", "torchaudio", "openai", "dotenv"):
        c[f"python_pkg:{mod}"] = {"ok": module_available(py, mod)}
    c["groq_api_key"] = {"ok": groq_key_present(), "note": "needed by auto-edit for transcription"}

    if PROFILE.exists():
        try:
            prof = json.loads(PROFILE.read_text())
            report["creator_profile"] = {"exists": True, "setup_complete": bool(prof.get("setup_complete"))}
        except json.JSONDecodeError as e:
            report["creator_profile"] = {"exists": True, "error": f"invalid JSON: {e}"}
    else:
        report["creator_profile"] = {"exists": False, "hint": "run the getting-started skill"}

    missing = [k for k, v in c.items() if not v.get("ok")]
    report["missing"] = missing

    if "--json" in sys.argv:
        print(json.dumps(report, indent=2))
    else:
        print(f"OS: {report['os']}")
        for k, v in c.items():
            mark = "OK  " if v.get("ok") else "MISS"
            extra = v.get("found") or v.get("note") or ""
            print(f"[{mark}] {k}  {extra}")
        cp = report["creator_profile"]
        print(f"creator-profile.json: {'found' if cp.get('exists') else 'not found'}"
              + ("" if not cp.get("exists") else f", setup_complete={cp.get('setup_complete', '?')}"))
        if missing:
            print("\nMissing: " + ", ".join(missing))
            print("See skills/getting-started/SKILL.md step 2 for install commands.")
    return 1 if missing else 0


if __name__ == "__main__":
    raise SystemExit(main())
