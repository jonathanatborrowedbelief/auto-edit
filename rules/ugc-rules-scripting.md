# UGC rules: scripting (G1)

Purpose: standing constraints that apply to every UGC hook, script and shot-cued script, whichever skill writes it. Each rule is one imperative, its source citation(s) (key per `../README.md`), and a short "Why".

Loaded by: `ugc-hook-rebuild`, `ugc-script-reconstruct`, `ugc-script-from-framework`, `ugc-shot-plan`.

Defaults applied (see `../DEFAULTS.md`): emotion and hook must land within the first 3 s (2.2); the 3-5 s span is what you transcribe word for word when analysing. Claims/disclosure policy is OPEN (#5).

## Hook

- **S1. Spend about 80% of scripting effort on the hook.** (L6, Mod3 att.) Why: "A strong hook with a mediocre body will still get views. A weak hook with a brilliant body will get nothing."
- **S2. Every hook has a call out (who is this for) and a value condition (why stay).** (Mod3 att., L6, HMF) Why: miss either one and the viewer is gone.
- **S3. Make the emotion and the hook land within the first 3 seconds.** (HMF, Mod6 att., DEFAULTS 2.2) Why: scrollers are in an emotional state, not a logical one; feel first, think second (Mod3 att., L6).
- **S4. Plant exactly one specific open loop that only this video can close.** (Mod3 att., HMF CGOVE "Clarity" and "Curiosity Gap") Why: "ONE SPECIFIC question".
- **S5. No dead opening words.** Cut "Today I'm going to...", "Hey guys, welcome back...", "I wanted to share...". (Mod3 att., L6) Why: "assume the viewer does not care about you."
- **S6. Do not over-explain in the hook.** No context, background or setup; it kills the curiosity gap. (Mod3 att., L6)
- **S7. Do not bury the lead.** The most compelling part comes first, not third and not after context. (Mod3 att.)
- **S8. Run every rebuilt hook through CGOVE (Clarity, Curiosity Gap, Originality, Value, Emotion) before it enters a script.** (HMF, L11) Why: all five must pass; otherwise revise.
- **S9. Text hook and verbal hook must differ.** Text calls out the viewer or teases the payoff and opens a curiosity gap; the voice deepens it. Text appears from frame 1 and is readable in under 1 s. (Mod3 att., L6)

## Body

- **S10. Always pay off the hook's promise.** Every claim the hook makes is paid off in the body; every gap opened is closed. (Mod3 att., L6) Why: a hook that promises and doesn't deliver is "the most damaging mistake".
- **S11. "There is no neutral."** Every sentence earns attention or loses it; delete neutral sentences. (Mod3 att., L6)
- **S12. Rule of less: each sentence must (a) be introduced by the previous one, (b) add new information, (c) connect back to the hook.** If you can remove it and the script still works, remove it. (Mod3 att., L6)
- **S13. Put the payoff as late as possible and drip breadcrumbs.** Each few sentences give a small reward so staying feels worth it; full payoff lands in the final moments. (Mod3 att., L6, Mod6 att.) Why: delivering it early "gives the viewer permission to leave".
- **S14. Keep it simple and short: if a 10-year-old couldn't follow it without a question, simplify.** (Mod3 att., L6)
- **S15. Inject personality: phrases the creator/persona really says, an opinion, humour if natural.** (Mod3 att., L6) Why: a neutral voice is "the worst thing possible". For an AI avatar/persona this means the persona's defined voice from `ugc-creator-identity` (inference).
- **S16. Use specific results (numbers, timeframes, before/after), not vague ones; one USP, not a feature list.** (SRF) Why: "Vague results are unconvincing"; the USP is "the one thing that solves their exact problem".

## Plug and CTA

- **S17. The plug comes only after the problem is felt and it must make sense on mute.** The product shown must visibly solve the pain point already built up; never demo with zero context. (Mod3 att., L6, SRF)
- **S18. Pass the three plug tests: relates to the previous sentence, feels seamless when read aloud, actually solves the stated problem.** (Mod3 att.)
- **S19. CTA is a soft sell; the comment section beats the link in bio.** (Mod3 att., L6) Why: hard sells "erode the trust you built".
- **S20. Add a follow CTA only for a series.** (Mod3 att.)

## Final checks

- **S21. Read the script out loud before it is final (not optional); rewrite anything that reads as written rather than spoken.** (SRF, L12) Final questions: does it sound like the creator/persona, would the IVP feel it was made for them, does the plug feel like part of the story. For AI voice, read it as a spoken line (inference).
- **S22. Re-read hook to CTA in one pass using the thesis test: keep the hook at the top, every sentence must support, advance or pay it off.** (Mod3 att.)
- **S23. Made-up first-person claims in references/examples (e.g. "applied to 10M jobs") are not to be copied by default: flag for the creator.** The claims/disclosure policy is OPEN (DEFAULTS #5); no policy is set here. (Examples are made-up stories: Example SR; plan section 4.)

## Dropped or adjusted

- Plan G1 "10-year-old test": kept; sources Mod3 att. and L6 ("if a 10 year old can't follow your video…"). Citation fixed after the spot-check.
- Plan G1 "Follow CTA only for series": kept (Mod3 att. only).
- No plan G1 items were dropped for lack of source. The "Hey guys, welcome back" example appears in the course's own hook mistakes (Mod3 att., L6), although L20 opens with that phrase.

## Conflicts noted

- **Word-for-word hook reuse.** L15 says "I'm going to steal the exact same hook" (and L17 "copying this guy's hook"). Against: L5, Mod2 att., HMF, L11, SRF, L12 ("the exact words are not" transferable). Count 6 vs 1; chosen: do not reuse verbatim (see O1 in `ugc-rules-originality-and-fit.md`).
