---
name: ugc-edit-pass
description: Use when raw UGC clips (talking head, avatar clips, screen recordings) need assembling into a finished 9:16 short - cutting dead space, captions, music, SFX, b-roll, zooms, and a final review. Triggers - "edit this UGC video", "cut and caption these clips", "edit pass", "tighten the pacing", "add captions and music", "make the 3-second multi-take hook".
---

# ugc-edit-pass

## Purpose
Turn finished clips (from `ugc-shot-plan`, a camera, or any other source) into one tight vertical video that removes every reason to scroll (L8, Mod5 att.: "editing has one job"). Ends by running the pre-publish checklist.

**Standalone procedure.** This is NOT a stage of `reel-pipeline` or any other pipeline and does not call into one. It is tool-agnostic (CapCut, TikTok editor, an AI video editor or anything else). The course's button-by-button steps (L17-L19) are deliberately not included; only the editorial decisions are.

## Load first
- `../../DEFAULTS.md` (chosen defaults and source conflicts; missing-input policy: proceed, tag the gap, never pad)
- `../../rules/ugc-rules-visual-edit.md` (G3: captions, dead space, music, SFX count, b-roll, frame changes)
- `../../reference/ugc-mood-tables.md` (music and light by mood)
- `../../reference/ugc-glossary.md`
- `../../templates/ugc-shot-cued-script.md` (the script/shot order to assemble against)
- `../../checklists/ugc-pre-publish-review.md` (run at the end)
- `../../examples/ugc-example-inspo-to-edit-lifes-bad.md` (L15 > L16 > L17 worked example)
- `../../examples/ugc-example-street-interview-edit-L19.md` (only for interview-style / multi-take hook formats)

## Inputs
- All clips in script order, plus the script text (for caption proofreading).
- Mood of the video (from the shot plan) and, if known, a music track or search direction.
- B-roll sources: screen recordings of the product/app, product clips, earlier footage.
- Output spec: 9:16.

## Procedure
Workflow order (decision explained under Notes): **import/review > rough cut > cut dead space > captions > music + SFX > b-roll and zooms > re-watch tests > final review.**

1. **Import and review (Mod5 att. step 1; L8).** Bring in all footage, b-roll and music. Watch everything once before touching the timeline. Identify the best take for each script line. If the hook has several takes or regenerations, pick the one where the emotion lands in the first 3 s (L16; DEFAULTS 2.2).
2. **Rough cut (Mod5 att. step 2; L8 "put all of your clips, A-roll in order").** Place clips in script order and remove obvious errors: wrong takes, flubs, long silences. Do not over-cut yet.
3. **Cut dead space (Mod5 att. step 3; L8).** Remove every pause, hesitation or silence longer than 0.3 s, including breaths; remove filler ("uh", "um", "like", "you know"), restarts and false starts; trim silence before and after each clip so each starts as the voice starts (L8). Stacked 0.3 s gaps add 1-2 s of dead time to a video (L8). It should sound slightly rushed, "like you're cutting yourself off"; that is the right pace (L8, Mod5 att.). Check the worked example (L17): one line per clip, "cut, cut, cut", no stutters. For avatar/generated clips: trim lead-in and tail-out frames the same way.
   - Vary pace on purpose: faster through setup/context, slower on the key payoff; jump cuts at the moment of delivery (L8, Mod5 att. section 2).
4. **Captions (Mod5 att. step 4; L8; L17).** Generate auto-captions if the tool has them, then correct every word (names, niche terms and fast speech are where they fail; L8, Mod5 att.). Rules from L8/Mod5 att., enforced via `../../rules/ugc-rules-visual-edit.md`: Classic font; white text or white with a black outline; just below the mouth at chin level; 2-4 words at a time; at most 2 lines; large enough to read at arm's length; high contrast; timing never lags the speech. Same size and position across all clips (L17). The **title text/hook** (large, readable in under one second) sits at the beginning (Mod5 att.). Do not use the L19 purple style or school-logo overlay: that was one account's branding.
5. **Music, then SFX (Mod5 att. step 5; L8; L17).** Choose by mood, not by trend (L8): instrumental/no lyrics; familiar-sounding is a plus; never louder than the voice (L8, L17: speaking volume highest). Music by mood: fast tempo for high energy; slower/melodic for emotional storytelling; minimal or none for serious; playful for comedy (Mod5 att.; table in `ugc-mood-tables.md`). L17 example: red background so the music adds suspense. **SFX: 1-2 per video** (Mod5 att.; DEFAULTS 2.5), placed on a key moment, matched to tone. L19 puts a cash sound on three money words in one video; do not copy that count. Do not use a ripped YouTube-to-MP3 file (copyright risk; PLAN section 4). Use a licensed/library effect.
6. **B-roll and zooms (Mod5 att. step 6; L8; L18; L19).**
   - B-roll only if it directly illustrates the words: a visible claim, a process, a result, the product in action, a mood match (Mod5 att.). "Mismatched B-roll is worse than none" (L8, Mod5 att.). Never cover the face during an emotional delivery or punchline. No blurry/shaky/low-quality b-roll.
   - **Screen recordings of the AI tool/app are the natural b-roll for an AI-tools page** (Mod5 att. says screen recordings are for "tech, software, or digital topics"; this page is an inference from that).
   - **Zoom** into the face at chosen moments (L8: "sometimes I'll zoom in on my face in certain points"). **Zoom on on-screen text** you want the viewer to read, e.g. a message in a screenshot (L18: "pinch out... zoom in"; the numbers are in the next bullet).
   - **Speed curve for emphasis (L18): use a custom speed curve, not the plain "normal" speed setting.** L18: with normal speed, the speed-up has no "Alvin chipmunk" voice effect and the slow-down just sounds raspy; with a curve, speed-up sounds chipmunk-like and slow-down sounds like slow motion, which is the wanted effect. Example values from L18: **0.7x** for the slow section and **1.4x** for the fast ones. Treat these as the example settings, not a mandatory spec. Apply only where emphasis is needed; do not apply to every line.
   - **Keyframe zooms (L19):** slow zoom-in over a clip when it "is taking too long"; reverse zoom (start tight, end wide) is allowed; cut to the interviewer when they ask the follow-up so the viewer knows who speaks. Use these only for talking-head or interview formats.
   - **Multi-take 3-second hook (L19, interview format):** pick the most concise, engaging answer for the first 3 s; overlay the other takes about 1 s each over it, with the picked take's audio only (mute the overlays). This is a format for interview-style videos; do not force it on a single-creator script.
   - **Green screen only for avatar-over-image formats (L18):** the avatar/creator cutout sits over a still or screenshot. Skip otherwise.
7. **Frame-change check (Mod6 att.; L13).** Walk the timeline: something visible should change about every 3 s (shot, angle, caption, zoom, b-roll, light colour). Where a single static frame runs longer, add a zoom or cut. Text changes about every second in the L13 example.
8. **Re-watch tests (Mod5 att. step 7; L8).** Watch start to finish "as if for the first time": does every second feel purposeful? Cut anything slow; simplify anything confusing. Then the **doom-scroll re-watch test (L8: "a trick I've recently learned")**: scroll an app for about five minutes, come back and watch the video with that jaded brain; if it fails to hold attention, fix it. Mute test: does the video still make sense and stay visually stimulating with no sound (L13)?
9. **Final review: run `../../checklists/ugc-pre-publish-review.md`** end to end. Fix and re-run until every item passes. Do not publish from this skill; hand the file back to the creator.

## Output
One finished 9:16 video file (or project) plus a short edit log: chosen hook take, number of cuts, caption proofread done (yes/no), music track and why (mood), SFX list (1-2) with timecodes, b-roll list with the line each supports, speed-curve and zoom moments, and the completed pre-publish checklist.

## Done when
- No pause over 0.3 s remains; starts/ends trimmed; filler and false starts gone.
- Captions are proofread, Classic/white or outlined, chin level, 2-4 words, max 2 lines, in sync.
- Music has no lyrics, matches the mood and sits under the voice; 1-2 SFX only.
- Every b-roll clip matches the words it covers; none covers an emotional face moment.
- Frame changes about every 3 s; hook emotion lands within 3 s.
- Doom-scroll re-watch and mute test passed.
- `../../checklists/ugc-pre-publish-review.md` is complete.

## Notes
- **Workflow-order conflict (decided):** L8 (spoken) walks through about 8 steps: (1) import footage/b-roll/music, (2) A-roll in order, (3) cut, (4) captions, (5) music + SFX, (6) b-roll + face zooms, (7) watch through several times, (8) doom-scroll re-watch, then "would I watch this". Mod5 att. gives 7: import/review, rough cut, cut dead space, captions, music (+SFX), b-roll, final review; its takeaway bullet lists six. The core order (cut, then captions, then music, then b-roll, then review) is identical in L8, Mod5 att. and L17 (cut, captions, volume/music) = 3 sources. The differences are packaging: L8 merges rough cut and dead-space cut, puts zooms with b-roll, and adds the doom-scroll test. This skill keeps the 7-step skeleton, adds L8's zoom placement, and keeps the doom-scroll test (stricter). L19's interview recipe (hook overlays and keyframe zooms before captions) is format-specific and applies only to that format.
- Course tools named (TikTok, CapCut) are examples only. Caption and zoom features differ by tool.
- Disclosure/AI-label and claims policy are OPEN (DEFAULTS 5). Do not add or remove an AI label here; flag it for the creator.
- Uncertain: "doom-scroll" duration (about five minutes, L8) is a personal trick, not a measured rule; the 0.7x/1.4x curve values are L18's example for one clip.
