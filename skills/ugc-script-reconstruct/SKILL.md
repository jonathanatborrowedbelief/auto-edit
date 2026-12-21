---
name: ugc-script-reconstruct
description: Use when you have a vetted viral video (with transcript) and need to turn its script into an original script for your product, keeping its structure and emotional arc but none of its sentences. Triggers: "reconstruct this script", "rebuild this viral script for my product", "script from this reference", "steal the hook and rewrite around the product". Not for videos with no reference (use ugc-script-from-framework).
---

# ugc-script-reconstruct (D1)

## Purpose
Take a viral script apart line by line, label what each sentence does, and rebuild it in your own voice for
your IVP (ideal viewer persona) and product, with the product at the same structural moment as the original.
Rule: "The structure is transferable. The words are not." The rebuilt script should share the skeleton and
contain none of the same sentences (SRF).
Works for the creator on camera or an AI avatar; where there is no human voice the read-aloud step becomes a
listen-through (step 4).

## Load first
- `../../DEFAULTS.md` (chosen defaults and source conflicts; missing-input policy: proceed, tag the gap, never pad)
- `../../rules/ugc-rules-scripting.md`
- `../../rules/ugc-rules-originality-and-fit.md`
- `../../reference/ugc-glossary.md`
- `../../reference/ugc-script-structures.md` (the 10 sentence types, plug 3-test, CTA)
- `../../reference/ugc-hook-library.md`
- `../../checklists/ugc-cgove-rubric.md`
- `../../templates/ugc-reconstruction-table.md` (steps 1-3 output)
- `../../templates/ugc-shot-cued-script.md` (final output; handoff to ugc-shot-plan)
- `../../examples/ugc-example-script-reconstruction-tomo.md` (full mode)
- `../../examples/ugc-example-inspo-to-edit-lifes-bad.md` (light mode)

## Inputs
- Reference video link plus transcript (word for word) and what you can see (b-roll / visual changes).
  It should already have passed `ugc-reference-scout` / `ugc-video-analysis` (viral threshold, reproducible,
  a natural plug spot).
- Creator Identity Summary from `ugc-creator-identity`: IVP, character, edge (and "what they need to hear").
- Product and the plug/USP: the single benefit that solves this IVP's problem.
- Speaker: the creator on camera or AI avatar.

## Procedure (full mode; SRF 3 phases / 4 steps, L12)
1. **Transcribe line by line with b-roll notes.** Every sentence word for word, no paraphrase; note visual changes
   beside each line "to plan your own visuals" (SRF Step 1). Record link, niche/topic, and why you chose the video.
2. **Label each line** with a sentence type and one sentence on what it does *for the viewer* ("not what it says,
   but what psychological job it is performing", SRF Step 2; L12 walks the Tomo example this way). Types: hook,
   re-hook, context, problem, failed solution, product introduction, feature/USP, dream outcome, results, CTA
   (SRF; not every type has to appear). Mark where the product enters and where the problem is felt before it.
3. **Rebuild line by line** into `../../templates/ugc-reconstruction-table.md` (SRF Step 3, L12):
   - Same sequence of emotions; every word new; your IVP, experiences, brand.
   - Insert the product "at the same structural moment the original introduced its product". "Structural moment"
     means after the same sentence-type beat, e.g. right after the first problem/failed solution is felt. It is
     not a percentage of runtime (inference from SRF Step 3 and the L12 walk-through).
   - Hook: if the original hook comes from outside your niche, run `ugc-hook-rebuild` first (SRF note), then put
     the result in row 1. If it is in-niche (L12: Tomo kept the niche), rewrite it here, but it still has to pass
     the CGOVE rubric (`../../checklists/ugc-cgove-rubric.md`; HMF "run every hook you write through this
     process"). The emotion must land inside 3 seconds (`../../DEFAULTS.md` 2.2).
   - Specific vs invented: the scripting rules ask for specific results. Comic exaggeration that is obviously not
     literal (the course's "10 million applications") and any number or result presented as real both go on
     the flag list for the creator. Use placeholders like `[N applications]` when no real figure is known. Don't
     rule on the claims policy (OPEN, `../../DEFAULTS.md` section 5).
   - Delete rows that do not help (L12 deletes a context line and trailing CTA rows) and compress: "how can I
     compress this more... less ad-y" (L12).
   - Made-up first-person claims carried over from the original (counts, "I got the job") are flagged for
     the creator to decide, not silently kept or invented (`../../DEFAULTS.md` section 5). The course example's
     numbers do not add up; do not copy that.
4. **Read aloud and refine** (SRF Step 4; "This is not optional", L12). Write the full continuous script and read
   it. Fix lines that do not flow into the next, sound written rather than spoken, or do not sound like the
   creator. L12 examples of fixes: a tense mismatch, and a line replaced because it did not segue into the next.
   When there is no human voice (avatar/TTS) (inference): play the script through the voice or TTS and listen
   instead of silent-reading; mark every line you would not say; rewrite until none remain.
5. **Final check** (SRF "The Final Check", three questions): (a) does it sound like the creator/character?
   (b) would the IVP feel the video was made for them? (c) does the product introduction feel like a natural part
   of the story or like an ad? Any "no": keep rewriting. Also run the plug-on-mute test
   (`../../rules/ugc-rules-scripting.md`; Mod3 att. section 7).

## Light mode (steal the hook, rewrite around the product; L15, Inspo)
Use when the reference is short or time is tight.
1. Log the reference with the Inspo's five fields: hook, format, song, opening frame, why it did well (L15, Inspo).
2. Keep the hook's mechanism (L15 reuses "You think your life's bad?"). Caution: L5 says never copy word for word
   and borrow the idea. Default is no verbatim reuse (DEFAULTS 2b-4). Test for "generic": if a viewer who saw
   the original would recognise your line as that creator's, it is distinctive and goes through `ugc-hook-rebuild`.
   A stock phrase used across many creators (e.g. "Think your day was rough?") may stay, and you note it in
   the flags.
   - If the original has no product moment, place the plug right after the problem is felt and before the
     closing line (`../../rules/ugc-rules-scripting.md` plug rule; Mod3 att.).
   - Don't narrow the call-out while rewriting. L15 keeps the broad "partner" so more viewers feel addressed ("we want to make
     this more broad") (see `../../examples/ugc-example-inspo-to-edit-lifes-bad.md`).
3. Keep the follow-up that makes the viewer picture the situation, write a body that gives "enough context so we
   can show them the product", then the plug, then a self-aware closing line (L15).
4. Mark visual cues beside each line (`[talking head]`, `[show the product here]`), per the Inspo "My UGC Script".
5. Read it through once (step 4) and apply the final check (step 5).

## Output format
1. `../../templates/ugc-reconstruction-table.md` filled. Use its combined 6-column mapping table (original line |
   type | job | new line | type | job), one row per original line, with as many rows as needed. Deleted rows
   say "(deleted: reason)".
2. The final script as a continuous read, then converted to `../../templates/ugc-shot-cued-script.md`: one line
   per clip with bracketed cues (shot type, expression, where the product is shown), ready for `ugc-shot-plan`.
3. Flag list for the creator: made-up claims, and anything that stays too close to the original.

## Done when
- Table complete; no sentence of the original survives; the product sits at the original's structural moment.
- Script read aloud (or listened to via TTS) and refined; the 3 final questions are all "yes".
- Plug makes sense on mute; hook lands in the first 3 s.
- Shot-cued script exists for ugc-shot-plan.

## Notes
- Chain: ugc-hook-rebuild -> this skill -> ugc-shot-plan -> ugc-edit-pass.
- Example brands (Tomo, Clank.World) and first-person stories belong to the course; use them for structure only.

## Permanent Rule: Plain-Language & Natural Spoken Flow ("3rd/4th Grader or Drunk Grandma" Test)
- **Mandatory on every spoken line AND every on-screen text hook (permanent rule):** Every line must pass the **"3rd/4th grader or drunk grandma" test**—everyday spoken English that the creator actually says out loud, flowing smoothly in one natural breath with zero stiff, formal, or essay-style words.
- **Cut stiff/written words immediately:** Never use words like "mockery", "mock", "folks", "howled", "stand down", "criticism", "feedback", or literary phrasing that sounds written instead of spoken. Swap them for plain spoken equivalents ("talk trash", "make fun of", "real advice", "fight back", "haters", etc.) while still maintaining 0 reused content words vs. the reference transcript and ±1 word rhythm alignment.
- **Read-aloud gate before delivering:** Read every line and the on-screen text hook out loud; if any phrase makes you stumble or sounds like a blog post instead of a guy talking to a friend, rewrite it before QC.
