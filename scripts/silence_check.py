#!/usr/bin/env python3
"""Report silences longer than a limit (default 0.30 s) in a video or audio file.

    python3 scripts/silence_check.py clean.mp4
    python3 scripts/silence_check.py clean.mp4 --max-silence 0.3 --noise -35dB
    python3 scripts/silence_check.py clean.mp4 --profile     # read limit from creator-profile.json

Uses ffmpeg silencedetect only (no Python packages). Read-only: never modifies the input.
Exit code 0 = no silence over the limit, 1 = at least one found, 2 = error.
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def profile_limit(default: float) -> float:
    p = ROOT / "creator-profile.json"
    if p.exists():
        try:
            v = json.loads(p.read_text()).get("editing", {}).get("max_silence_s")
            if isinstance(v, (int, float)) and v > 0:
                return float(v)
        except json.JSONDecodeError:
            pass
    return default


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("input")
    ap.add_argument("--max-silence", type=float, default=None, help="seconds (default 0.30, or profile editing.max_silence_s)")
    ap.add_argument("--noise", default="-35dB", help="silence threshold for silencedetect (default -35dB)")
    ap.add_argument("--profile", action="store_true", help="use editing.max_silence_s from creator-profile.json")
    a = ap.parse_args()

    if not shutil.which("ffmpeg"):
        print("ERROR: ffmpeg not found on PATH"); return 2
    if not Path(a.input).exists():
        print(f"ERROR: file not found: {a.input}"); return 2

    limit = a.max_silence if a.max_silence is not None else (profile_limit(0.30) if a.profile else 0.30)
    # detect from a small floor so every gap is listed, then filter by the limit
    floor = min(0.05, limit / 2)
    cmd = ["ffmpeg", "-hide_banner", "-nostats", "-i", a.input, "-vn",
           "-af", f"silencedetect=noise={a.noise}:d={floor}", "-f", "null", "-"]
    r = subprocess.run(cmd, capture_output=True, text=True)
    log = r.stderr
    starts = [float(x) for x in re.findall(r"silence_start: (-?[\d.]+)", log)]
    ends = [(float(e), float(d)) for e, d in re.findall(r"silence_end: (-?[\d.]+) \| silence_duration: ([\d.]+)", log)]
    gaps = []
    for i, (end, dur) in enumerate(ends):
        start = starts[i] if i < len(starts) else end - dur
        gaps.append((max(start, 0.0), end, dur))

    over = [g for g in gaps if g[2] > limit + 1e-3]
    print(f"File: {a.input}")
    print(f"Limit: {limit:.2f} s   gaps detected: {len(gaps)}   over limit: {len(over)}")
    for s, e, d in over:
        print(f"  {s:8.2f}s -> {e:8.2f}s   ({d:.2f} s)")
    if over:
        print("FAIL: tighten these gaps (re-run auto-edit, or trim them in the edit).")
        return 1
    print("PASS: no silence longer than the limit.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
