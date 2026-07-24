# INSTALL — for Claude Code

You are **Claude Code**, installing the **auto-edit** skill on the user's machine.
Do each step in order, report progress in one line each, and **STOP** where told.
This runs locally (macOS/Windows/Linux). Do not skip the Groq key step.

## 1. Prerequisites

```bash
python3 --version              # need 3.10+
which ffmpeg || echo "MISSING ffmpeg"
```

If ffmpeg is missing, install it:
- macOS: `brew install ffmpeg`
- Windows: `winget install ffmpeg`
- Linux: `sudo apt install ffmpeg`

## 2. Clone (skip if you're already inside the repo)

```bash
git clone https://github.com/jonathanatborrowedbelief/auto-edit.git
cd auto-edit
```

## 3. Python env + dependencies

```bash
python3 -m venv .venv && source .venv/bin/activate && pip install -r requirements.txt
```

## 4. Groq API key — **STOP and ask the user**

This tool transcribes with **Groq** (free tier, fast).

> **Say to the user:**
> "Create a free Groq API key: open https://console.groq.com/keys → sign in →
> **Create API Key** → copy it. Paste the key here (starts with `gsk_`)."

Wait for the key. Then write it to `.env` (do **not** echo the key back in chat):

```bash
cp .env.example .env
# then set GROQ_API_KEY=<the key the user pasted> in .env
```

## 5. Install the skill

```bash
mkdir -p ~/.claude/skills && cp -r skills/auto-edit ~/.claude/skills/
```

## 6. Done — tell the user

Setup complete. They can now run:

```
/auto-edit <path-to-raw.mp4>
```

or just say **"clean up this raw video"** and drop in an mp4.
First run downloads a ~20MB voice-detection model (one-time), then it's instant.
