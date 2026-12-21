---
name: getting-started
description: Use on the very first run after this repo is cloned or opened, when creator-profile.json does not exist or setup_complete is false, or when the user says "set up", "getting started", "onboard me", "configure my setup", or asks to change their saved preferences. Interviews the creator about their workflow, checks and guides setup of ffmpeg, ffprobe, Python and transcription, and saves creator-profile.json that every other skill reads.
---

# getting-started (Step 1: run this before any other skill)

## Purpose
Make the repo work out of the box for this creator. You learn how they work once, check that the tools
are installed, and save the answers in `creator-profile.json` at the repo root. Every other skill
(`auto-edit`, the `ugc-*` content and scripting skills, `ugc-edit-pass`) reads that file.

## When to run
- `creator-profile.json` is missing, or its `"setup_complete"` is `false`.
- The user asks to set up, reconfigure, or change a saved preference.
- Before the first `auto-edit` or scripting job in a fresh clone.

If the profile exists and `setup_complete` is `true`, skip the interview, read the profile, and go
straight to what the user asked for.

## Step 1: Look before asking
```bash
python3 scripts/check_setup.py        # OS, ffmpeg, ffprobe, Python, venv, packages, Groq key, profile
```
Note what is already there so you only ask what you cannot detect (OS and tools are detected; preferences are not).

## Step 2: Check and guide prerequisites
Needed: **Python 3.10+**, **ffmpeg + ffprobe** on PATH, the Python packages in `requirements.txt`,
and a **Groq API key** (free tier) for transcription in `auto-edit`.

If something is missing, show the matching command and let the user confirm before installing anything:

| Tool | macOS | Windows | Linux (Debian/Ubuntu) |
|---|---|---|---|
| ffmpeg / ffprobe | `brew install ffmpeg` | `winget install ffmpeg` | `sudo apt install ffmpeg` |
| Python 3.10+ | `brew install python` | `winget install Python.Python.3.12` | `sudo apt install python3 python3-venv` |

Python environment (from the repo root):
```bash
python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

Groq key: ask the user to create one at https://console.groq.com/keys, then have them put it in `.env`
(copy `.env.example`). **Never print, repeat, log or commit the key.** Only check that it is set.
The first `auto-edit` run downloads the Silero voice-detection model (~20 MB, one time).

Re-run `python3 scripts/check_setup.py` until nothing required is missing. If the user does not want a
Groq key yet, continue onboarding and note it in the profile under `transcription.notes`; scripting
skills still work without it, `auto-edit` does not.

## Step 3: Interview the creator
Ask in plain language, a few questions at a time (group them, don't fire 20 at once). Offer the default
in brackets and accept "default". Skip a question if the answer is already known.

1. **You:** your name or creator name, handle (optional), niche/topic, language you record in [English].
2. **Machine and agent:** operating system [detected], which AI coding agent you use (Claude Code, Cursor, Codex, other).
3. **Recording:** camera/phone, microphone, aspect ratio [9:16 vertical], resolution [1080x1920], fps [30],
   do you appear on camera, use an AI avatar, or both?
4. **Platforms:** where you post (Instagram Reels, TikTok, YouTube Shorts, Facebook Reels, other).
5. **Folders:** where raw footage lands, where scripts should be saved [`scripts/`], where finished exports go.
6. **Editing style:** pacing; longest pause allowed [0.3 s]; remove "um/uh/like" filler [yes]; cut breaths [yes];
   any signature lines, CTAs or dramatic pauses that must never be cut.
7. **Captions:** do you want captions [yes]? Style (font, size, colour for key words, position).
8. **Music and sound:** music [yes/no], style, sound effects; any licensing limits.
9. **Content:** who your ideal viewer is, your usual call to action, products or brands you promote,
   references or creators whose style you like.
10. **Scripting voice:** words or phrases you never say; tone (funny, calm, hype...).

## Step 4: Save `creator-profile.json`
Copy the shape of `creator-profile.example.json`, fill in the answers, and set `"setup_complete": true`.
Keep unknown answers as empty strings rather than inventing them.
```bash
cp creator-profile.example.json creator-profile.json   # then edit it with the answers
python3 -c "import json;json.load(open('creator-profile.json'));print('profile OK')"
```
`creator-profile.json` is in `.gitignore` because it is local to each creator. Never store API keys in it.

Also apply answers that belong in `auto-edit`'s `config.json`:
- signature lines / CTAs that must never be cut → add to `protected_phrases`
- retake phrases the creator uses ("cut", "again", ...) → add to `retake_markers`
- brand names and vocabulary → `whisper_context_prompt`

## Step 5: Install the skills for the user's agent (optional)
If the agent loads skills from a home folder, copy them (keep the repo as the working folder so the
relative paths `../../rules/...` still resolve when a skill is run from the repo):
```bash
mkdir -p ~/.claude/skills && cp -r skills/* ~/.claude/skills/     # Claude Code example
```
For other agents, point them at `AGENTS.md`.

## Step 6: Hand off
Tell the user in 3-5 lines: what was saved, what is still missing, and the next step, for example:
- "Find references" → `ugc-reference-scout` → `ugc-video-analysis`
- "Write a script" → `ugc-hook-rebuild` → `ugc-script-reconstruct` (with a reference) or `ugc-script-from-framework` (no reference) → `ugc-shot-plan`
- "Clean up my raw video" → `auto-edit`, then `ugc-edit-pass` for captions, music and b-roll

## Done when
- `python3 scripts/check_setup.py` shows the required tools present (or the gaps are listed for the user).
- `creator-profile.json` exists, is valid JSON, and has `"setup_complete": true`.
- No secret was printed or written anywhere except `.env`.
