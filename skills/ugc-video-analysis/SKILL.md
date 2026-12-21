---
name: ugc-video-analysis
description: Use when the creator wants to understand why a video went viral (a reference) or why one of their own published videos over- or under-performed. Runs the 3-layer analysis (visual, verbal, intangible), positioning, synthesis and replicate test, and fills the analysis worksheet.
---

# ugc-video-analysis (B1)

## Purpose
Reverse-engineer a video to first principles, specific enough that someone else could reproduce what made it work (VAF; L9; L13).

- "Vague observations teach you nothing. If your answer could apply to any video on the internet, it is not specific enough" (VAF).
- Used on references before scripting, and on the creator's own published videos after results come in.

## Load first
- `../../DEFAULTS.md` (chosen defaults and source conflicts; missing-input policy: proceed, tag the gap, never pad)
- `../../templates/ugc-video-analysis-worksheet.md` (output form)
- `../../examples/ugc-example-video-analysis-hinge.md` (specificity standard; few-shot for structure)
- `../../examples/ugc-example-three-live-analyses-L21.md` (analysis order in practice; positioning and plug placement)
- `../../rules/ugc-rules-originality-and-fit.md` (specificity standard, fundamentals over gimmicks, reproduce on all 3 layers)
- `../../reference/ugc-virality-and-positioning.md` (3 buckets; viral patterns)
- `../../reference/ugc-glossary.md` (hook, call-out, value condition, open loop)
- `../../checklists/ugc-post-mortem.md` (for own-video mode, step 8)
- Creator Identity Summary from `ugc-creator-identity`, if one exists (needed for the replicate test)

## Inputs
- The video: link plus engagement, niche/topic and format (worksheet header; VAF), and either the footage or a transcript. Ask for missing fields; never invent engagement.
- Optional feed (unverified): an AI video-analysis output or a transcript can supply frames or words for the passes below. Treat it as a draft to check, not ground truth.
- Mode: reference (before scripting) or own video (before posting, or after under/over-performance).

## Procedure
1. **First instinct.**
   - Watch to the end and write down why you think it went viral. Hold it: it is usually incomplete or wrong by the end, and the gap is the learning (VAF; L13).
   - Record it in the worksheet before doing anything else.
2. **Layer 1, visual.** Sound off, only what you see (VAF; L9; L13). Agent version: a frames-only pass over frames or stills, no transcript (inference).
   - Creator presence: assumptions before they speak; credibility signals (clothing, grooming, props); first-frame expression and posture; hand gestures.
   - Setting: background, lighting and what it communicates (L13: blue LED = night/intrigue, red = struggle; L20: red = angry, pink = happier).
   - On-screen text: words per caption, placement, whether it works with no sound.
   - Visual hook: movement or something unexpected in frame one.
   - Pacing: cut frequency and shot types (about every 3 s per L9 and Mod6 att.); "does it still engage with audio off?".
3. **Layer 2, verbal.** Eyes closed, only what you hear (VAF; L9; L13). Agent version: a transcript-only pass, no frames (inference).
   - Hook word for word (transcribe the first 3-5 s verbatim), hook type, call-out, value condition.
   - The emotion in the first 3 s and the exact words that trigger it. The emotion must land within 3 s (`../../DEFAULTS.md` 2.2).
   - Delivery: pace, volume, intonation, where it speeds up or slows down, performing vs talking to you.
   - Music and SFX: mood, volume under the voice, beat drop.
   - Script structure: does each sentence introduce the next, any dead space, any drift from the hook (VAF; Mod6 att.).
4. **Layer 3, intangible.** Full attention, using layers 1 and 2 (VAF; L9; L13).
   - Creator positioning and why it works for this audience.
   - Emotional arc: emotion in the hook, sustained, where it intensifies or risks dropping.
   - Open loop: planted when, closed when, any new loop opened.
   - Shareability: the moment, and the specific person it gets sent to.
5. **Positioning, 3 buckets.** Name exactly one: **mentor/teacher**, **peer/best friend**, or **entertainer** (L9; Mod6 att.; VAF; Example VA). Decide by why viewers stay: to learn something → mentor/teacher; to feel understood ("that's me") → peer; to find out what happens next or to be entertained (a plot with stakes, a bit, a stunt) → entertainer (inference from L9, L20 and Example VA). If a video straddles two, name the primary bucket (the one that explains why viewers stay) and add the other as "secondary" with one line of evidence. (Example VA names one; the tie-break is an inference.)
   - L20's four-bucket set maps in: "relatable" = peer, "brain rot" = entertainer. "Aspirational" is a noted flavour only, not a bucket (`../../DEFAULTS.md` 2.3).
   - Record the mood the viewer feels and why it makes them stay (L20).
   - Note whether demographic or look is doing work: the same script from a different creator can perform differently (L20).
6. **Synthesis.**
   - One sentence for the single biggest reason it went viral (a mechanism, not a list).
   - The one concrete thing to take into the next video: a technique, hook structure or positioning choice (VAF), tied to where the plug could go.
   - Compare with the first instinct and state what changed (VAF; L13).
7. **Replicate test (4 boxes)** for the creator on camera or the avatar (VAF; L13; Mod6 att.):
   - Visual elements match the persona's identity and presence.
   - The verbal hook structure can be adapted to the persona's voice.
   - The intangible positioning can be credibly held.
   - A natural place exists for the plug.
   - All four checked = strong candidate. Any unchecked = decide dealbreaker vs workaround by rescripting.
   - For an avatar, "can I replicate it" means can the avatar, the generation tool and the plug replicate it. Kill anything that needs an improvised real-person performance (inference).
8. **Self-application mode.** For the creator's own video, run the same layers (Mod6 att.; L9).
   - Before posting: sound off, then eyes closed. Would you stop, watch to the end, share?
   - After under-performance: find the layer where it breaks (weak visual hook, script drift from the hook, energy drop mid-video).
   - After over-performance: find the first-principles factors; do not reproduce frame for frame.
   - Hand the failure point to `../../checklists/ugc-post-mortem.md`. Be a harsh critic of your own video (L9).
9. **Write-up rules.**
   - Describe behaviour, not adjectives. Bad: "the creator looks depressed". Good: "sad because her face is wrinkled, she is frowning and she talks in a slow mourning tone" (L9; Mod6 att.).
   - Ask why it worked, not how to copy the gimmick; trends expire, fundamentals do not (L9; Mod6 att.).
   - Text-only input (no footage): be as specific as the input allows. For anything you can't observe (exact timestamps, camera distance, music details), write "not observable from input" instead of guessing. Specific means specific to what you were given, never invented (inference).
   - Claims flag: if the video relies on made-up first-person claims or results, add a "Claims flag" line under Synthesis for the creator. Don't rule on it (OPEN, `../../DEFAULTS.md` section 5).

## Output
`../../templates/ugc-video-analysis-worksheet.md`, filled: header (link, engagement, niche, format), first instinct, Layers 1-3, positioning (one of 3 buckets), synthesis, replicate-test verdict.

- Keeper reference: pass to `ugc-hook-rebuild`.
- the creator's own video: also pass the failure point to `../../checklists/ugc-post-mortem.md`.

## Done when
- Every answer would fail the "could this describe any video?" test.
- The hook is transcribed verbatim and the emotion trigger words are named.
- Positioning is exactly one bucket with a reason.
- Synthesis is one sentence, plus one actionable takeaway.
- All four replicate boxes are marked yes/no, with a verdict. If no Creator Identity Summary exists yet, mark the persona-dependent boxes "undetermined: run `ugc-creator-identity` first" and give a provisional verdict.
- When analysing a new video, use the examples for depth and order only. Don't let their conclusions anchor yours.

## Not included / agency-specific
- The daily-scroll study routine and "one deep analysis per day" (L9; Mod6 att.) are a habit, not part of this skill; see `ugc-reference-scout`.
- An earlier tool-specific analysis feeding this skill is an inference and unverified.
- Sound-off and eyes-closed force single-channel attention; the frames-only and transcript-only passes are the agent equivalent (inference).
- Source examples (Hinge/professor, WhisperFlow, Clank.World) are the instructor's client brands with made-up first-person stories; use them for structure only. No disclosure or claims policy is defined (OPEN, `../../DEFAULTS.md` section 5).
- L21's live analyses exist only as transcript; the example file is a write-up of them.
