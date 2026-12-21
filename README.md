> **New here? Start with the `getting-started` skill.** Open this repo in your AI coding agent and say
> "get started". It interviews you, checks ffmpeg/Python/transcription, and saves `creator-profile.json`.
> The full pipeline (research, hooks, scripting, shot plan, auto-edit, edit pass, review) is in [AGENTS.md](AGENTS.md).

## Skills in this repo

| Skill | Use it for |
|---|---|
| `getting-started` | First run: interview, prerequisites, creator profile |
| `ugc-creator-identity` | Define the on-camera voice and ideal viewer |
| `ugc-reference-scout` | Vet viral references worth adapting |
| `ugc-video-analysis` | Explain why a video worked or flopped |
| `ugc-hook-rebuild` | Write and score hooks |
| `ugc-script-reconstruct` | Turn a reference script into an original script |
| `ugc-script-from-framework` | Write a script from scratch |
| `ugc-shot-plan` | Plan each shot of a script |
| `auto-edit` | Cut silences, retakes and breaths; master audio |
| `ugc-edit-pass` | Captions, music, SFX, b-roll, zooms, final review |

Install for Claude Code: `mkdir -p ~/.claude/skills && cp -r skills/* ~/.claude/skills/` (keep this repo as the working folder).

---

# auto-edit

**Single-command talking head video editor.** Drop in raw footage → get a tight cut ready for captions.

```bash
python auto_edit.py -i raw.mp4 -o clean.mp4
```

That's the whole interface. The pipeline handles silence, retakes, breath cuts, and audio mastering without you touching a timeline.

---

## What it does

Four stages, all automatic:

1. **Silence Removal** — [Silero VAD](https://github.com/snakers4/silero-vad) (local, no API) finds speech segments, ffmpeg trims dead air
2. **Retake Detection** — Whisper transcribes, keyword scanning catches verbal retake markers ("let me do that again", "fuck redo that") and cuts the bad take
3. **Breath Removal** — Fine-grained Silero VAD finds 0.10–0.60s breath gaps and cuts them. Strategic pauses (>0.60s) survive
4. **Audio Mastering** — High-pass 80Hz → compressor → limiter → loudness normalized to -14 LUFS (broadcast standard)

Output: 1080x1920, H.264, 30fps, AAC 192k, CRF 18. Ready for Reels/TikTok/Shorts.

---

## Requirements

- **Python 3.10+**
- **ffmpeg + ffprobe** on PATH
- **Groq API key** — free tier, fast (`whisper-large-v3`). Get one at [console.groq.com/keys](https://console.groq.com/keys)

### Install ffmpeg

```bash
# macOS
brew install ffmpeg

# Ubuntu / Debian
sudo apt install ffmpeg

# Windows
winget install ffmpeg
```

---

## Setup

```bash
git clone https://github.com/jonathanatborrowedbelief/auto-edit.git
cd auto-edit
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

cp .env.example .env
# Add your GROQ_API_KEY  (free: https://console.groq.com/keys)
```

**First run downloads Silero VAD (~20MB) via `torch.hub`.** One-time, cached locally after that.

---

## Usage

```bash
# Basic
python auto_edit.py -i raw.mp4 -o clean.mp4

# Bias Whisper toward your vocabulary (proper nouns, brand names)
python auto_edit.py -i raw.mp4 -o clean.mp4 --script-file script.txt

# Skip stages
python auto_edit.py -i raw.mp4 -o clean.mp4 --skip-breaths
python auto_edit.py -i raw.mp4 -o clean.mp4 --skip-normalize
python auto_edit.py -i raw.mp4 -o clean.mp4 --skip-retakes

# Custom config
python auto_edit.py -i raw.mp4 -o clean.mp4 --config my_config.json

# Diagnostic mode (dumps JSON with transcript, cut points, timings)
python auto_edit.py -i raw.mp4 -o clean.mp4 --diagnostic
```

---

## Configuration (`config.json`)

- **`retake_markers`** — Phrases that signal "cut the take before this" (e.g., `"let me do that again"`)
- **`profanity_words`** — Used in proximity matching: profanity + "again" nearby = probable retake
- **`protected_phrases`** — Time windows around anchor words where **no cuts ever happen**. Use for dramatic pauses, CTAs, signature lines
- **`misheard_corrections`** — Post-transcription find/replace for Whisper errors specific to your vocabulary
- **`whisper_context_prompt`** — Vocabulary hint fed to Whisper (proper nouns, brand names, jargon)

### Protected phrase example

```json
{
  "protected_phrases": [
    {
      "name": "signature_closer",
      "anchors": ["follow for more", "link in bio", "subscribe"],
      "window_before": 2.0,
      "window_after": 10.0
    }
  ]
}
```

Translation: if Whisper hears "link in bio" at timestamp `t`, the pipeline protects the window `[t-2s, t+10s]` from all cut logic. No silence removal, no breath cuts. Strategic pauses survive.

---

## How it works

- **Silero VAD** runs twice at different granularities — coarse pass kills silence (stage 1), fine pass kills breaths (stage 3). Local model, zero API cost
- **Whisper** handles transcription for retake detection + protected phrase matching. Groq's `whisper-large-v3` via `GROQ_API_KEY`
- **ffmpeg** handles all cuts via `trim` + `concat` filter_complex — no re-encoding per segment, just one final pass
- **Hardware encoding** — macOS VideoToolbox auto-detected. Falls back to libx264 elsewhere

---

## Troubleshooting

**`ffmpeg: command not found`** — Install ffmpeg (see above). Must be on PATH.

**`GROQ_API_KEY not set`** — Add `GROQ_API_KEY` to `.env`. Free tier at [console.groq.com/keys](https://console.groq.com/keys), supports `whisper-large-v3`.

**First run hangs on `torch.hub.load`** — It's downloading Silero VAD (~20MB). Takes 30-60s on first run, instant after.

**Cuts killing my signature line** — Add anchors to `protected_phrases`. Any word/phrase in the anchor list triggers a protection window.

**Whisper mangles brand names** — Add them to `whisper_context_prompt` in config. Or pass `--script-file` so the pipeline extracts vocabulary from your written script.

**Output video is longer than expected** — Check `--diagnostic` output. If retakes weren't caught, add your specific retake phrases to `retake_markers`.

---

## Limits

- **CPU-only by default.** GPU not required but speeds up long files. ~2-4x realtime on an M1/M2 Mac for the VAD passes. Whisper API is the slowest step for long files (runs in parallel with local work where possible)
- **English-only retake detection** out of the box. `retake_markers` is English; override for other languages in `config.json`
- **Single-speaker assumption.** Pipeline is tuned for one talking head. Multi-speaker footage still works but retake detection is less precise

---

## License

MIT. Use it, modify it, ship it. See [LICENSE](LICENSE).

---

## Built by

Built for talking-head creators who edit with AI agents.
