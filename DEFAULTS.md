# Defaults chosen (change any of these)

Each default lists where it comes from. "Conflict rule" = prefer the version found in more sources; if tied, prefer the stricter one.

## 1. Bundle shape
The `ugc-` content-creation skills live in `skills/` next to `auto-edit`. Their shared files
(`DEFAULTS.md`, `rules/`, `reference/`, `templates/`, `checklists/`, `examples/`) sit at the repo root,
so every relative path inside a skill (`../../rules/...`) resolves without changes.

## 2. Source conflicts (plan §5)
Conflict rule: more sources wins; if tied, the stricter version wins. Counts come from grep over `transcripts/` (byte-identical `10 - Creator Identity Framework - …` copies not double-counted).

| # | Conflict | Version A (sources, count) | Version B (sources, count) | Chosen |
|---|---|---|---|---|
| 2.1 | Viral threshold for a reference | **1M+ views OR 50K+ likes**: L5, L9, Mod2 att. (×2), Mod6 att. = 4 sources | 100K likes or 1M views: L14 = 1 (plan §5; L14 shows an 800K-view pick) | **A: 1M+ views or 50K+ likes** (4 vs 1) |
| 2.2 | Hook length | "first 3–5 seconds" is the hook span: L6, Mod3 att., Mod2 att., VAF, Example VA = 5 | "first 3 seconds" (emotion must land / multi-take hook): HMF, Example HM, Mod6 att., VAF (Emotion row), Example VA, L19 = 6. ("5 s" attributed to L20 in the plan; L20 actually says "the first couple seconds") | **Emotion and hook must land within the first 3 s** (more sources and stricter). The 3–5 s span is still what you transcribe word for word when analysing. |
| 2.3 | Positioning buckets | **3: mentor/teacher, peer/best friend, entertainer**: L9, Mod6 att., VAF, Example VA = 4 | 4 incl. aspirational and/or brain rot: L20 (relatable / mentor / aspirational / brain rot), Mod2 att. (mentor / best friend / aspirational / entertainment) = 2 | **A: 3 buckets** (4 vs 2). L20's "relatable" maps to peer and "brain rot" to entertainer. "Aspirational" is kept as a noted flavour only, not a canonical bucket. |
| 2.4 | Daily study time | 15–30 min: L5, L14 = 2 (plan §5) | 1 hour: Mod2 att., Mod6 att. (and L9 per plan) = 2–3 | **B: 1 hour** (tie or more, and stricter). Only relevant to the parked research cadence. |
| 2.5 | Sound effects count | 1–2 per video: Mod5 att. = 1 | no number; "not every 2–3 seconds": L8 = 1 | **1–2 per video** (stricter; L8 doesn't contradict it) |
| 2.6+ | Backlight colour, Mod6 "hero positioning" vs "visual pacing", editing workflow order, and others | see section 2b | | |

## 2b. Conflicts resolved during the build
Same rule. Counts come from the build agents' reads and greps, and I checked them.

| # | Conflict | Version A (sources, count) | Version B (sources, count) | Chosen |
|---|---|---|---|---|
| 2b-1 | Backlight colour for "friendly" | "a bright yellow to be friendly and approachable": L7 = 1 | "warm white for approachable and friendly": Mod4 att. = 1 | Tie → more specific: **bright yellow**, with warm white as the accepted alternative (`reference/ugc-mood-tables.md`) |
| 2b-2 | Mod6 viral patterns: "hero positioning" vs "visual pacing" | visual pacing (~every 3 s) in the pattern list: Mod6 att. body, L9 = 2 | "hero positioning" in the takeaways bullet: Mod6 att. takeaways = 1 | **A: visual pacing**. Hero positioning is noted as an observation, not a pattern. |
| 2b-3 | Editing workflow order | 7 steps: Mod5 att. (import/review → rough cut → dead space → captions → music → b-roll → final review) | ~8 steps: L8 (adds face zooms with b-roll and the doom-scroll re-watch). Core order (cut → captions → music → b-roll → review) is the same in L8, Mod5 att. and L17 = 3 | **Mod5 att. 7-step skeleton**, plus L8's zoom placement, plus the doom-scroll re-watch (stricter) |
| 2b-4 | Reusing the reference hook word for word | never copy word for word: L5, Mod2 att., HMF, L11, SRF, L12 = 6 | "steal the exact same hook": L15, Inspo, L17 = 3 | **A: no verbatim reuse.** Light mode keeps the hook's mechanism and may keep only generic phrasing; distinctive hooks go through `ugc-hook-rebuild`. |
| 2b-5 | Caption words on screen | 2–4 words at a time: Mod5 att., L8, L13 / Example VA = 3 | one word at a time: L19 = 1 | **A: 2–4 words.** L19's word-by-word style is kept only in its own recipe example. |
| 2b-6 | Blue light meaning | sadness: L7, L16, Mod4 att. = 3 | "calm or sadness": Mod4 att. = 1 | **sadness**; calm is a variant |
| 2b-7 | "Serious" expression | "very tense": L7 = 1 | "still face with intention": Mod4 att. = 1 | Tie → stricter: **stern, tense and still** (both) |
| 2b-8 | Music for serious content | "very little to no music": L8 | "minimal, understated": Mod5 att. | **minimal to none** (stricter; not a true contradiction) |
| 2b-9 | Term: value condition vs value proposition | "value condition": L6, Mod3 att. body, HMF, L9 = 4 | "value proposition": Mod3 att. takeaways = 1 | **value condition** |
| 2b-10 | Emotion list for hooks | 4 (curiosity, shock, relatability, excitement): L6, Mod3 att. 5-questions = 2 | 8 (curiosity, shock, relatability, aspiration, fear, humor, outrage, warmth): Mod3 att. list = 1 | **4 as the core check**; the 8-item list is kept as extended reference |
| 2b-11 | Number of script frameworks | "these two": L6 = 1 | three frameworks written out: Mod3 att. = 1 | **3** (only Mod3 att. defines them; L6 doesn't go through them) |
| 2b-12 | CTA style | comment-section CTA "always more effective": Mod3 att. | hard sells allowed "sometimes": L6 | **Soft / comment-section CTA by default** (stricter) |
| 2b-13 | Re-run the creator identity | "every week": CIF = 1 | "every week or maybe every other week": L10 = 1 | Tie → stricter: **every week** |
| 2b-14 | SFX count | 1–2 per video: Mod5 att. | 3 in one L19 example | **1–2** (see 2.5) |
| 2b-15 | Warmup details: link-in-bio timing (Day 3 vs after day-2 warmup), story-comment cadence (every 4th vs 3rd), fallback email (Yahoo vs temp email), delete vs archive videos | Warmup Guide | L2 | **Not resolved.** Both versions are listed in the conditional checklist as (agency-specific). |
| 2b-16 | Text-hook height and duration ("around two thirds", "five to 10 seconds") | L6 audio only = 1 | Mod3 att. silent (only "under one second" to read) | **L6 numbers used**, single-source, flagged in the hook library |

## 3. Language
English by default. Change it here if the creator records in another language (also update `retake_markers` in `config.json`).

## 4. Rule loading
Rules live with the ugc skills and are loaded by them by relative path. No always-on CLAUDE.md lines.
(This replaces the plan's §G "recommended placement (inference)" suggestion of a few CLAUDE.md lines.)

## 5. OPEN: campaign shape, on camera vs avatar, disclosure/claims policy
- Campaign shape (promoting the sponsor's product itself vs using that product to make UGC for other brands): **OPEN**. The skills take product, plug and IVP as inputs.
- On camera (the creator) vs AI avatar: **OPEN**. Every skill is written to work for either ("creator/avatar").
- Disclosure/claims policy: **OPEN. No policy invented.** The course examples use made-up first-person claims; the skills flag such claims for the creator to decide and don't rule on them.
- AI label / disclosure: follow the creator's own policy or the sponsor's rules for each post; ask if unknown.

## 6. Editing
`ugc-edit-pass` is a standalone procedure. It is NOT wired into reel-pipeline or any other pipeline. Tool-agnostic (CapCut, an AI video editor or other). Button-level steps are not included.

## 7. Warmup
`checklists/ugc-account-warmup.md` is optional and conditional ("only if creating new accounts").
Decide per account whether the course's "never put UGC/AI in the bio" advice applies (it does not fit an account whose niche is AI).

## 8. Glossary choices
- IVP is never expanded in the course. Only Inspo says "ICP", once ("Creator fits his ICP"); Mod3 att. says IVP throughout. (The plan said Mod3 att. used ICP; grep shows it doesn't.) The bundle uses **IVP** and glosses it as "ideal viewer persona (the target viewer)". This gloss is an inference.
- Product-name spellings: "Clank.World" (majority: L14, L16, L17, Inspo; Whisper also gives "Clink") and "WhisperFlow" (Example CI spells it "wispr flow") are client brands of the instructor and are kept only in examples. Real spellings are unverified.

## 9. Missing inputs (bundle default, inference)
When an input is missing (Creator Identity Summary, engagement numbers, mood, footage) and nobody can be asked: proceed, tag the gap visibly ("provisional", "unverified", "not observable from input", "assumed mood: X; confirm"), and never pad with invented facts. This came from the holdout tests (VERIFICATION.md).

## 10. Claims in examples
The course examples contain made-up first-person claims and numbers that don't add up (see the flags in `examples/ugc-example-script-reconstruction-tomo.md`). They are flagged in the example files and are structure-only. The skills flag such claims for the creator and don't rule on them (see 5).

## Permanent Rule: Plain-Language & Natural Spoken Flow ("3rd/4th Grader or Drunk Grandma" Test)
- **Mandatory on every spoken line AND every on-screen text hook (permanent rule):** Every line must pass the **"3rd/4th grader or drunk grandma" test**—everyday spoken English that the creator actually says out loud, flowing smoothly in one natural breath with zero stiff, formal, or essay-style words.
- **Cut stiff/written words immediately:** Never use words like "mockery", "mock", "folks", "howled", "stand down", "criticism", "feedback", or literary phrasing that sounds written instead of spoken. Swap them for plain spoken equivalents ("talk trash", "make fun of", "real advice", "fight back", "haters", etc.) while still maintaining 0 reused content words vs. the reference transcript and ±1 word rhythm alignment.
- **Read-aloud gate before delivering:** Read every line and the on-screen text hook out loud; if any phrase makes you stumble or sounds like a blog post instead of a guy talking to a friend, rewrite it before QC.
