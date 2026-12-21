# UGC rules: visual and edit (G3)

Purpose: enforceable checks for every shot plan and every render. Written from phone-filmed human footage; each rule must also hold for a human on camera AND an AI avatar / AI-generated shots. Where a rule is adapted for AI rather than taught in the course it is marked "(inference)". Citation keys per `../README.md`. No platform button steps are included (by design, see README "Not converted").

Loaded by: `ugc-shot-plan`, `ugc-edit-pass`.

Defaults applied (see `../DEFAULTS.md`): emotion and hook land within the first 3 s (2.2); 1-2 sound effects per video (2.5). On camera vs AI avatar is OPEN (#5); claims/disclosure policy is OPEN (#5), none invented here.

## Frame and composition

- **V1. Film/generate vertical 9:16.** Horizontal only to copy a specific viral format. (Mod4 att.) Why: horizontal "looks immediately out of place" in these feeds. AI: set the aspect ratio at generation, don't crop later (inference).
- **V2. Centre the subject, face fully visible and not cut off, clear of captions and the platform's UI icons.** Standard framing is mid-chest to top of head; closer = intimate, farther = detached. (Mod4 att., L7) Why: seeing the face builds trust and lip-reading aids comprehension. AI: state framing and safe zone in every shot prompt (inference).
- **V3. Keep the camera stable and the distance consistent.** (Mod4 att.) Why: shake is "disorienting and erodes trust". AI: reject takes with unmotivated camera wobble, warping or face drift between cuts (inference).
- **V4. Lighting must define the face: bright key light in front, no half-lit face or hard shadow; match the mood.** (Mod4 att., L7, L16) Mood: exciting = bright, warm, high contrast; calm/educational = soft, even; emotional/serious = dimmer, cooler; comedic = bright, even. AI: write the lighting into the prompt and keep it consistent across shots (inference). Conflict on friendly backlight colour: L7 "bright yellow" vs Mod4 att. "warm white" (1 vs 1). Per DEFAULTS 2b-1: **bright yellow**, with warm white as the accepted alternative (see `../reference/ugc-mood-tables.md`).
- **V5. Background and clothing signal credibility to the IVP: topic-relevant, tidy, intentional.** (Mod4 att., L20) AI: set background/wardrobe from the persona sheet so it stays consistent (inference).

## Hook visuals

- **V6. The first frame needs a visual hook: movement, contrast, something unusual, or a strong expression, not a neutral waiting face.** Test: screenshot frame 1, view with no sound; would it make you want to know what happens next? (Mod3 att., L6)
- **V7. Text hook (title text) is large, high contrast, in a clear area, readable in under 1 s, and on screen from the first frame.** It opens a curiosity gap and doesn't repeat the spoken hook. (Mod3 att., Mod5 att., L6)
- **V8. Cut the first 3 seconds to be visually busy (several shots in the hook window).** (L19, Mod6 att.) Why: the hook is 3 s; L19 spaces three overlays one second each. AI: generate 2-3 angle/shot variants for the hook beat (inference).
- **V9. Face and words tell the same story: expression, gaze and energy match what is said, including the first frame.** (Mod4 att., L7, Mod3 att.) Why: "If your face and your words are telling different stories, they will scroll." AI: specify the expression per line in the shot plan and check each generated take (inference). Human-only: warm-up exercises, blink rate (Mod4 att.).

## Captions

- **V10. Captions are mandatory.** (Mod5 att., L8) Why: over 80% scroll with sound off (Mod5 att.).
- **V11. Caption style: the "Classic" font, white or black-outlined, large and high contrast.** (Mod5 att., L8, L17) "Classic" is TikTok's default font; in another tool use the equivalent plain default sans-serif (inference). Purple captions and a school logo in L19 are one account's branding: not carried over (agency-specific).
- **V12. Place captions just below the mouth (about chin level).** (Mod5 att., L8, L17) Why: lips and text read together. AI: still place below the avatar's mouth.
- **V13. 2-4 words at a time, maximum 2 lines, tight timing.** (Mod5 att., L8, L13) Conflict: L19 shows one word on screen at a time and L17 uses one-line captions that change every second; 3 sources vs 1 so 2-4 words stands (L17 is compatible).
- **V14. Proofread every caption word (names, niche terms, fast speech).** (Mod5 att., L19) Why: "Incorrect captions erode trust".

## Cutting and pacing

- **V15. Cut dead space: any pause, hesitation or silence over 0.3 s, plus filler sounds and false starts; start each clip exactly on the first word.** Slightly rushed is right. (Mod5 att., L8; L17 shows the cutting in practice but does not state 0.3 s) AI: apply to generated speech and lipsync gaps too (inference).
- **V16. Vary pace: speed up through setup and context, slow down for the payoff.** (Mod5 att., L8)
- **V17. Change the frame about every 3 seconds, with variation of shot type and shot angle.** The visuals alone should tell the story with audio off. (Mod6 att., L9) Note: Mod6 att. takeaways list "hero positioning" but the body says visual pacing; the body is used. AI: the shot plan lists a different shot type/angle per roughly 3 s beat (inference).
- **V18. Make the product demo visible on mute: product in shot and in motion at the plug moment.** (L16, Mod3 att.) AI: use a screen recording or a clean product shot rather than invented UI (inference).

## Sound

- **V19. Music matches the mood, not the trend.** (Mod5 att., L8) Moods: high-energy = fast, driving; emotional = slow, melodic; serious = minimal; comedic = playful, familiar.
- **V20. Music has no lyrics and sits under the voice; the voice is the loudest element.** (no lyrics: Mod5 att., L8; voice loudest: Mod5 att., L17) Why: lyrics "compete directly with your voiceover".
- **V21. Use 1-2 sound effects per video, matched to the tone.** (Mod5 att.; DEFAULTS 2.5) L8 gives no number and warns against one every 2-3 s. Source SFX from a licensed library, not a YouTube-to-MP3 rip (L19 does the rip; copyright risk, not carried over).

## B-roll

- **V22. Use B-roll only when it matches what is said; mismatched B-roll is worse than none.** (Mod5 att., L8)
- **V23. Don't cut away from a moment that depends on the face (emotional delivery, punchline, reveal), and don't use blurry, shaky or low-quality B-roll.** (Mod5 att., L8) AI: reject generated B-roll with artifacts, warped hands/text or off-brand UI (inference).
- **V24. Add B-roll to show claims, process or results, or to give the eye a break from long stretches of face.** (Mod5 att.)

## Review

- **V25. Final review: watch start to finish as a first-time viewer; every second purposeful, cut anything slow, simplify anything confusing.** (Mod5 att., L8) Optional L8 trick: scroll the feed for about 5 minutes, then re-watch to see if it still holds attention.
- **V26. Workflow order: review footage, rough cut, cut dead space, captions, music and SFX, B-roll, final review.** (Mod5 att.; L8 narrates the same order with B-roll plus zooms, then the final watch.) Tool-agnostic (CapCut, editing room or other).

## Agency-specific (may not apply)

- "You make $900 a month in this program" as the reason to pay for CapCut Pro (L8): not carried over (agency-specific).
- Pre-film warm-ups (tongue twisters, fake FaceTime call) and "FaceTime Energy" (Mod4 att.) apply to a human on camera only; for an AI avatar use the persona's delivery notes instead (inference).

## Dropped or adjusted

- None of the plan's G3 items lacked a source. Adjusted: "Expression matches the words" is in Mod4 att. and L7 (not L9/L17/L18). "Change the frame about every 3 s" is in Mod6 att. and L9, and L19 supports the 3 s hook window. "Subject clear of platform UI" is Mod4 att. only.
- Dropped on purpose: L18 (green screen, speed curve), L17/L19 button steps, L19 YouTube-to-MP3 sound effect (copyright risk), purple captions and school logo (one account's branding).
