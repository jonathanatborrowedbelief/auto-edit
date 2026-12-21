---
name: auto-edit
description: Auto-edit a talking head video — cut silences, remove retakes, cut breaths, normalize audio. Runs the 4-stage auto_edit.py pipeline (Silero VAD + Whisper + ffmpeg). Use when user says "auto edit my video", "clean up this reel", "cut silences from this video", "tight cut for my talking head", "remove breaths", or provides a raw .mp4 and asks for a ready-to-post cut.
---

# auto-edit (Claude Code Skill)

This skill wraps [`auto_edit.py`](https://github.com/jonathanatborrowedbelief/auto-edit) — a single-command talking head editor — so Claude can run it for you.

## When to trigger

Activate on requests like:
- "auto edit this video"
- "clean up my reel"
- "cut the silences and breaths from raw.mp4"
- "tight cut of my talking head"
- "prep raw_2026-04-21.mp4 for posting"

User typically supplies: an input `.mp4` path. Optional: reference script, protected phrases, output path.

## What it does

4-stage pipeline (see repo README for deep detail):
1. **Silence removal** — Silero VAD + ffmpeg trim+concat
2. **Retake detection** — Whisper transcribe + keyword scan, cut bad takes
3. **Breath removal** — fine-grain VAD, cut 0.10–0.60s gaps
4. **Audio mastering** — high-pass, compressor, limiter, -14 LUFS

Output: 1080x1920 H.264 @ 30fps, ready for Reels/TikTok/Shorts.

## Preflight checks

Before running, verify:

```bash
# 1. ffmpeg on PATH
which ffmpeg || echo "MISSING: install ffmpeg first"

# 2. Repo cloned
ls auto_edit.py 2>/dev/null || echo "MISSING: clone github.com/jonathanatborrowedbelief/auto-edit"

# 3. venv + deps
ls .venv/bin/python 2>/dev/null || echo "MISSING: python -m venv .venv && pip install -r requirements.txt"

# 4. API key
grep -qE '^GROQ_API_KEY=' .env || echo "MISSING: add GROQ_API_KEY to .env (free: https://console.groq.com/keys)"
```

If any missing → show user the install block from README. Don't try to auto-install; user should see what's happening.

## Run pattern

```bash
source .venv/bin/activate
python auto_edit.py -i <INPUT> -o <OUTPUT> [--script-file <SCRIPT>] [--config <CONFIG>]
```

**Infer defaults:**
- `--output` — if not provided, use `<input-stem>_clean.mp4` next to the input
- `--script-file` — if user has a nearby script (`.txt`, `.md`), offer it. Biases Whisper toward their vocabulary
- `--config` — use default `config.json` unless user supplies one

**Always pass `--diagnostic`** on first run for a user — dumps JSON transcript + cut points they can inspect.

## Post-run

After pipeline completes:
1. Report output file path + duration (via `ffprobe`)
2. Report compression ratio: `clean_duration / raw_duration`
3. Offer to open output: `open <path>` (macOS) or `xdg-open <path>` (Linux)
4. If `--diagnostic` ran → point to the JSON for review

## When to NOT use this skill

- **Multi-speaker footage** — retake detection assumes one talking head
- **Non-English content** — `retake_markers` is English; tell user to override in `config.json` first
- **Very long files (>30 min)** — Whisper API cost + runtime balloon; suggest splitting first
- **Music / podcasts** — this is tuned for talking heads. VAD will cut musical rests as "silence"

## Customization

If user hits a cut killing their signature line / CTA / dramatic pause → edit `config.json` `protected_phrases`. Add anchor words + time window. No re-render needed for config changes; just re-run pipeline.

If user has recurring Whisper mishears ("Venmo" → "vend me") → add to `misheard_corrections`.

## Creator profile (read first)

If `creator-profile.json` exists at the repo root, read it before running:
- **Input folder:** look for raw footage in `folders.raw_footage` when the user doesn't give a path.
- **Output folder:** write the clean cut to `folders.exports` when set; otherwise `<input-stem>_clean.mp4` next to the input.
- **Breaths:** if `editing.remove_breaths` is `false`, add `--skip-breaths`.
- **Script vocabulary:** if the user has the script, pass `--script-file <script>`.
- **Language:** `retake_markers` in `config.json` are English; if `creator.language` is not English, update them first.

If `creator-profile.json` is missing, run `getting-started` first (or continue with the defaults above).

## QA after the run: no silence longer than 0.3 s

House rule: no pause, hesitation or silence longer than **0.3 s** (including breaths), and no filler
("uh", "um"), restarts or false starts. `auto_edit.py` cuts silences with `--min-silence` default
**0.5 s**, so check the output:

```bash
python3 scripts/silence_check.py <OUTPUT> --profile     # limit = editing.max_silence_s (default 0.30)
```

If it reports gaps over the limit, re-run with a tighter threshold, e.g. `--min-silence 0.3`, and check
again. Keep intentional dramatic pauses that are protected in `config.json` `protected_phrases`.
Also read the `--diagnostic` transcript for leftover filler words or retakes and flag them.
