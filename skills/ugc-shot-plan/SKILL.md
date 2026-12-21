---
name: ugc-shot-plan
description: Use when a UGC script already exists as a shot-cued script (one line per row with [talking head] / [show the product] cues) and you need one shot spec per line/clip before generating or filming it. Triggers - "plan the shots", "shot list for this UGC script", "brief the AI avatar clips", "what should each clip look like", "how should the creator film this", "regenerate the hook clip".
---

# ugc-shot-plan

**Everything in this skill is "(inference: adapted)".** The course teaches physical phone filming (L7, Mod4 att., L16). This skill adapts those teachings into a per-line shot spec that works for either (a) AI shot generation with an avatar/creator, or (b) a filming plan if the creator is on camera. The course never described AI generation. See `DEFAULTS.md` section 5 (on camera vs avatar is OPEN; write the plan so it works for both).

## Purpose
Turn the shot-cued script into **one shot spec per script line / clip**, so each clip can be generated (or filmed) independently and the whole video lands on one mood.

## Load first
- `../../DEFAULTS.md` (chosen defaults and source conflicts; missing-input policy: proceed, tag the gap, never pad)
- `../../rules/ugc-rules-visual-edit.md` (G3: 9:16, centred, clear of platform UI, expression matches words)
- `../../rules/ugc-rules-scripting.md` (read only for the plug-on-mute and one-USP constraints that affect which lines need the product in frame; do not rewrite the script here)
- `../../reference/ugc-mood-tables.md` (E3: mood to light colour, brightness, background, distance, music)
- `../../reference/ugc-glossary.md` (IVP = ideal viewer persona; hook; plug; A-roll/B-roll)
- `../../templates/ugc-shot-cued-script.md` (the input format; this skill adds columns to it)
- `../../checklists/ugc-pre-publish-review.md` (read the visual items now so the plan does not violate them later)
- `../../examples/ugc-example-inspo-to-edit-lifes-bad.md` (one script followed from script to shots to edit; L15 > L16 > L17)

## Inputs
1. The shot-cued script (output of `ugc-script-reconstruct` or `ugc-script-from-framework`): one line per row with cues such as `[talking head]`, `[show the product here]`, `[look sad]` (format from the Inspo att., "My UGC Script").
2. The creator identity summary and IVP sheet for this persona (from `ugc-creator-identity`): edge, character, IVP, what they need to hear.
3. The mood of the video (one word: angry/provocative, sad, happy, serious, funny...). If missing, ask; do not guess (Mod4 att.: "do not leave it to chance"). In a non-interactive run, derive it from the hook's emotion and the script's cues, state it as "(assumed mood: X; confirm)", and continue. If the mood has no row in the mood table (e.g. deadpan or ironic-sad comedy), use the closest row and say which (inference).
4. Product or plug and what it looks like in motion (screen recording, app UI, physical product).
5. Delivery mode: AI avatar generation, the creator on camera, or unknown (then write both columns).

## Procedure
1. **Ask the two pre-take questions (L7; Mod4 att. "2 Questions To Ask Before Every Take").** "Who am I speaking to right now?" (name the IVP specifically, how they talk, what tone) and "What mood am I going for?" Write both answers at the top of the plan. Every later choice must trace to them.
2. **Fix the frame defaults for the whole video (L7; Mod4 att. section 1).**
   - Vertical 9:16 only. Horizontal only to copy one specific viral format (L7).
   - Talking-head distance: mid-chest to top of head, eyes at about the two-thirds level (L7 says "around the two thirds level"; it does not say measured from top or bottom. Read as two-thirds up from the bottom edge. *Uncertain, verify against a reference frame.*).
   - Subject centred, face not cut off at top or sides, nothing covering the face (L7).
   - Keep the face clear of platform UI. L7: the bottom third and the side panel carry the caption and buttons, so keep the face to the left and top of those. Do not place plug text or product in that zone either.
   - Closer to camera = intimate / FaceTime energy; farther = detached, "observing the creator in its habitat" (L7, L20). Mid-chest to top of head is the default frame. Go closer on purpose for intimate or relatable lines and note it per row.
   - Stable camera: no handheld shake (L7). For generated clips: no random camera drift.
3. **Pick light colour, brightness and background from the mood (L7, Mod4 att. "Lighting by Mood", L16, L20), via `../../reference/ugc-mood-tables.md`.** Examples from sources: red = angry / provocative (L16, chosen there for a provocative script so the viewer feels it before a word is said); blue = sad / emotional (L16, Mod4 att.); pink = happy / uplifting (L20); exciting = bright, warm, high contrast; calm/educational = soft, even; emotional/serious = dimmer, cooler (Mod4 att.). Two-point look: bright key light on the face plus a contrasting-colour LED behind (L7, L16 "one light behind, duller; one in front, brighter"). Backlight colour for "friendly" is a source conflict (yellow in L7 vs warm white in Mod4 att.); default is bright yellow with warm white as the alternative (DEFAULTS 2b-1, mood table).
4. **Pick setting and clothing from the IVP (L7; Mod4 att. section 3).** Background matches the topic and is clean but not blank (study = bedroom/desk/library; fitness = gym; business = office; lifestyle = tidy living space). Clothing is what the IVP would expect from someone they trust on this topic. Test: "If my IVP walked past, would they assume I know what I'm talking about?" Keep these identical across all clips of the video unless the script changes scene on purpose.
5. **Write one row per script line (L16: "one line at a time").** For each line fill:
   - Clip # and exact line text (do not edit the words; wording belongs to the script skills).
   - Shot type: talking head / product in motion / screen recording / reaction / other. Match the script cue.
   - Distance and angle (close, mid, wide; straight-on or other). Vary shot type and angle across rows: the best viral videos change about every 3 s with variation in shot type and angle (Mod6 att.; L13: "every three seconds" and, in the WhisperFlow example, "every two to three seconds"). Cadence is an observation from examples, not a hard rule. Do not bury the speaker for long stretches of one angle.
   - Light and colour for this clip (the video's mood colour; allowed to shift on purpose, e.g. L13 example goes from blue to red when the story turns).
   - Expression and body cue matched to the words (L7; Mod4 att. section 5): excited = eyebrows raised, eyes wide, smile, lean in; serious = neutral mouth, steady eye contact, still face; confused/surprised = eyebrows arched, forehead wrinkled, slight head tilt; empathetic/warm = soft eyes, slight smile, relaxed. Add a low-blink note for the hook (L7: frequent blinking reads as nervousness, especially in the first impression). Energy of the body matches the content (if muted, the viewer should still feel it).
   - Product/plug in frame? yes/no. On a product line: product in motion, in shot, clearly demoed (L16), with the face light turned off or lowered so the product is the brightest thing (L16: "I'm gonna actually not use this light so that I can highlight the product better").
   - On-screen text/caption notes only if the script has them (details belong to `ugc-edit-pass`).
   - Delivery: `generate` (prompt/brief), `film` (setup + take notes) or `screen-record` (real product UI; preferred for software demos over generated UI, inference from Mod5 att. screen-recording b-roll). The face-light rule doesn't apply to screen recordings.
   - Non-spoken beats (a sigh, a reaction, a pause shot) get their own row with the line marked `(no dialogue)`. A text hook that is not in the script goes in the hook row's on-screen text note for `ugc-edit-pass`.
6. **Write the clip brief.** For `generate`: a self-contained prompt with subject (reference the persona/avatar), frame, light colour, background, wardrobe, expression, action, and "9:16, centred, UI-safe". For `film`: the same fields as a setup note. State the voice/mood so energy matches (L7 mood-matching warm-up is a film-only note; skip for avatars).
7. **Flag the hook clip (first line) as the regeneration target (L16).** L16: "you want to do the hook as many times until you feel like you get a take that really captures your feelings." Plan multiple takes/regenerations of clip 1 and judge by the emotion landing in the first 3 seconds (DEFAULTS 2.2: emotion and hook must land within 3 s), not by technical cleanliness. Record the intended emotion in one phrase (L16 example: "inquisitive, curious look" for "You think your life's bad?").
7b. **Takes may drift from the script.** In L16/L17 the spoken words differ slightly from the script, and the final cut keeps what was said. If a take (or regeneration) lands the emotion with small wording drift, keep it, and update the script/captions to match the take. Don't edit the words here; just record it for `ugc-edit-pass`. Film-only delivery prep from L16: script where you can see it, "take a deep breath in and speak from your diaphragm" before each line.
8. **Plan cuts between clips.** Because each line is its own clip, the edit will cut hard between them with no dead space (L8, L17). Note continuity items that must match across clips: wardrobe, background, light colour, framing, so the stitch looks like one take.
9. **Hand-off for generation.** If the skills `reel-reverse-regen` or `clone-frame-exact` are installed, use them to generate or match frames from this plan (mention by name only; this skill does not duplicate or modify them). If a reference video exists, `clone-frame-exact` enforces shot-by-shot fidelity. If neither is installed, hand the clip briefs to whatever generation tool is in use (tool-agnostic).
10. **Self-check against `../../rules/ugc-rules-visual-edit.md`** and the visual items in `../../checklists/ugc-pre-publish-review.md` before declaring the plan done.

## Output
A shot-plan table: the shot-cued script's rows plus added columns. Suggested header:

| # | Line (verbatim) | Cue from script | Shot type | Distance/angle | Light & colour | Setting & wardrobe | Expression/body | Product in frame | Delivery (generate/film) | Clip brief or take note |
|---|---|---|---|---|---|---|---|---|---|---|

Above the table: the two pre-take answers (IVP, mood), the frame defaults, the intended hook emotion, and a hand-off note naming `reel-reverse-regen` / `clone-frame-exact` if installed.

## Done when
- Every script line has exactly one row and one clip brief; no line shares a clip.
- Each row's light colour, background and wardrobe trace to the stated mood and IVP.
- The hook clip is marked for repeated regeneration (or retakes) with the target emotion named.
- Product rows show product in motion, in frame, with the face light off or reduced.
- Frame defaults (9:16, centred, mid-chest to top of head, clear of platform UI) appear in every brief.
- Shot types and angles vary roughly every 2-3 s of runtime (estimate using line length).
- No wording changes were made to the script.

## Notes
- Do not decide the on-camera vs avatar question or the disclosure/claims policy (DEFAULTS 5). If a line makes a first-person claim (e.g. results or "I spent an hour"), flag it for the creator; do not rule on it.
- Lighting equipment advice (ring light, softbox, laptop screen, window) in L7/L16 only matters if the creator films. For avatars it becomes a prompt description of the light.
- Camera-presence exercises (tongue twisters, fake FaceTime call, 3-minute freewrite; L7) apply only to the creator on camera.
- The plan assumes edit follows later in `ugc-edit-pass`; it does not assign music, captions or SFX beyond noting mood.
- One L7 / Mod4 att. detail is uncertain: the eye-line reference direction. The backlight colour for "friendly" was a conflict, now resolved in DEFAULTS 2b-1. The Mod4 att. framing images are placeholders; the written text is the source.
