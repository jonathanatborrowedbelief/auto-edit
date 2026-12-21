# AGENTS.md: how to work in this repo

This repo turns raw ideas and raw talking-head footage into finished short vertical videos (9:16).
It holds agent skills in `skills/<name>/SKILL.md`. Read this file first, then open the skill you need.

## Step 0: always check setup
```bash
python3 scripts/check_setup.py
```
- If `creator-profile.json` is missing or `setup_complete` is `false`, run **`skills/getting-started/SKILL.md`** first.
- If it exists, read `creator-profile.json` and use its folders, platforms, caption, music and editing preferences everywhere.

## The pipeline (in order)

| # | Stage | Skill | Output |
|---|---|---|---|
| 1 | Onboard | `getting-started` | `creator-profile.json`, tools checked |
| 2 | Know the voice | `ugc-creator-identity` (once per persona, refresh weekly) | Creator Identity Summary + ideal viewer (IVP) sheet |
| 3 | Find references | `ugc-reference-scout` | vetted references + inspiration log |
| 4 | Understand why they worked | `ugc-video-analysis` | 3-layer analysis worksheet |
| 5 | Hook | `ugc-hook-rebuild` | 3-5 hook options scored with the CGOVE rubric |
| 6a | Script from a reference | `ugc-script-reconstruct` | original shot-cued script |
| 6b | Script with no reference | `ugc-script-from-framework` | shot-cued script |
| 7 | Shot plan | `ugc-shot-plan` | one shot spec per script line |
| 8 | Record | (the creator films or generates the clips) | raw footage |
| 9 | Clean the take | `auto-edit` | tight cut: silences, retakes, breaths removed, audio mastered |
| 10 | Edit pass | `ugc-edit-pass` | captions, music, SFX, b-roll, zooms |
| 11 | Review | `checklists/ugc-pre-publish-review.md` | pass/fail list; hand back to the creator |
| 12 | After posting | `ugc-video-analysis` (self mode) + `checklists/ugc-post-mortem.md` | what to repeat or change |

Skip stages the user doesn't need (e.g. they already have a script), but never skip Step 0.

## Rules every skill follows
- **Plain spoken language:** every spoken line and on-screen text hook must sound like a person talking to a friend
  (the "3rd/4th grader" test). Read it out loud before delivering.
- **Original, not copied:** keep a reference's structure and emotional arc, never its sentences.
- **No silence longer than 0.3 s** in the final cut (including breaths); no filler words, restarts or false starts.
  Check with `python3 scripts/silence_check.py <file> --profile`.
- **Missing inputs:** proceed, tag the gap ("provisional", "unverified"), never invent facts. See `DEFAULTS.md`.
- **Claims:** flag made-up first-person claims or results for the creator; don't decide for them.
- **Never publish or post** anything. Hand finished files back to the creator for approval.
- **Secrets:** never print, log or commit API keys or `.env`. `creator-profile.json` stays local (gitignored).

## Where things live
```
skills/getting-started/     first-run interview + setup
skills/auto-edit/           talking-head cleanup (runs auto_edit.py)
skills/ugc-*/               content creation, hooks, scripting, shot planning, edit pass
rules/  reference/  templates/  checklists/  examples/     shared files the ugc-* skills load by relative path
DEFAULTS.md                 chosen defaults and open questions
scripts/check_setup.py      prerequisite + profile check
scripts/silence_check.py    finds silences longer than the limit
creator-profile.example.json  template for creator-profile.json
auto_edit.py  transcribe_audio.py  config.json  requirements.txt   the auto-edit engine
```

## Shared files and paths
Each `ugc-*` skill loads its rules, references, templates, checklists and examples with paths relative to its own
folder, e.g. `../../rules/ugc-rules-scripting.md`. Run skills from inside the repo so those paths resolve.

`CLAUDE.md` points here; Claude Code reads it automatically.
