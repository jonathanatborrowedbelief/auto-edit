---
name: ugc-creator-identity
description: Use when defining or refreshing who the on-camera voice is (the creator or an AI avatar persona) before hooks or scripts, or when a hook/script skill needs the Creator Identity Summary. Produces the 5-field summary plus IVP sheet.
---

# ugc-creator-identity (F1)

## Purpose
Produce the **Creator Identity Summary** (unique edge, creator character, IVP, why the IVP trusts me, what the IVP needs to hear) so every hook and script is written for a specific voice and viewer.

- Authentic does not mean 100% yourself: the best creators amplify one true facet and play it as a character (L10; CIF).
- The easiest route to original content is to understand who you are, what you express naturally and who you are qualified to speak to (CIF).
- Every hook/script skill (`ugc-hook-rebuild`, `ugc-script-reconstruct`, `ugc-script-from-framework`) reads this summary first.

## Load first
- `../../DEFAULTS.md` (chosen defaults and source conflicts; missing-input policy: proceed, tag the gap, never pad)
- `../../templates/ugc-identity-summary-and-ivp-sheet.md` (output form)
- `../../examples/ugc-example-creator-identity.md` (few-shot for specificity, not tone)
- `../../reference/ugc-glossary.md` (IVP glossed as "ideal viewer persona"; an inference, `../../DEFAULTS.md` section 8)
- `../../rules/ugc-rules-originality-and-fit.md` (pick a positioning the creator or avatar can credibly hold)
- `../../reference/ugc-virality-and-positioning.md` (the 3 positioning buckets)

## Inputs
- Who the persona is: the creator on camera (your account) or an AI avatar persona. Generic; both supported (OPEN per `../../DEFAULTS.md` section 5).
- Niche or topic area and any campaign/product the content serves (campaign shape is OPEN; take as input).
- For a human: honest answers, ideally friends' answers. For an avatar: any design brief or look that exists.
- The prior summary, if re-running.

## Procedure
1. **Five creators you look up to.**
   - List five, regardless of platform or niche.
   - For each: (a) the specific qualities that draw you (energy, delivery, humour, format, relatability); (b) one sentence naming the mechanism that separates them, as a behaviour, not an adjective.
   - Weak: "She is really authentic and relatable." Strong: "She opens every video with a personal confession that makes the viewer feel in on a secret, which makes her product recommendations feel like advice from a friend rather than an ad" (CIF; L10).
   - Reject adjective-only answers and ask again. If you can't ask (non-interactive run), rewrite the answer as a specific behaviour from the person's own words, and mark it "(proposed; confirm with the creator)".
2. **Common thread.** State it as a specific behaviour or mechanism. It is the first signal of the unique edge: you are drawn to amplified versions of something already in you (CIF; L10).
3. **Your qualities and how they show up.**
   - Three strongest attributes, each with how it shows up when talking to people (that is how it will show on camera).
   - Three weakest, each with how it shows up on camera. Build around them; never construct a style on a weakness (CIF; L10).
   - Bad: "Funny / I make people laugh." Strong: "Self-deprecating humour / I make myself the butt of the joke first..." (CIF).
   - For a human, the course says ask close friends: their answer is usually more accurate than your own (CIF; L10).
4. **Unique edge and creator character.**
   - The overlap of the step 2 thread and the step 3 strengths is the unique edge.
   - Write one or two sentences for the creator character: a deliberate, consistent emphasis on the most natural quality, "turned up just enough that it reads clearly on a small screen" (CIF).
   - Check it never needs on-demand improvisation or any listed weakness (L10).
5. **Format experiments (optional).** Talking head, storytelling or skits. Formats are discovered by making and studying content, not decided in advance. Note which formats the five creators use and the first to try (CIF; L10).
6. **Presence on screen.** Answer (CIF; L20 for demographic and fit):
   - Age and how you come across; demographic/background and how it reads to a stranger.
   - Overall presence: authoritative, relatable, aspirational, entertaining (CIF wording).
   - Map it to one of the 3 canonical positioning buckets: mentor/teacher, peer/best friend or entertainer (DEFAULTS 2.3). "Aspirational" is a flavour on top of a bucket, not a bucket. Write the bucket into the **Creator character** field of the summary.
   - Topics a viewer would trust you on, and topics that would be hard to believe from you.
7. **IVP.**
   - Define the personal IVP as a real person, not a demographic: age, lifestyle, what they care about and struggle with now; what they want most; what they fear or are frustrated by (CIF).
   - Mod1 att. adds five IVP questions (biggest problems, dream outcome, limiting beliefs, lessons they need, tools/shortcuts you can teach), at least 5 answers each (L4; Mod1 att.). If the inputs give fewer, don't invent answers. Fill what the inputs support. Add at most one clearly labelled "(inference)" candidate per question, mark the rest "needs input", and list the gaps as questions for the creator.
   - Narrower is better: "broad content reaches nobody, specific content reaches everybody" (Mod1 att.; CIF).
8. **Why they trust me; what they need to hear.** Why this IVP trusts this persona (presence plus edge) and what they must hear to take action (CIF; L10).
9. **Write the Creator Identity Summary** with the five fields in the template. When re-running, show old and new side by side.
10. **Re-run cadence.** Revisit **every week** by default (CIF: "every week"; L10 allows "every week or maybe every other week"; tie resolved to the stricter weekly per DEFAULTS 2b-13) and update as clarity improves. Treat it as a prompt to re-check, not a hard rule.

### If the persona is an AI avatar (inference)
- Steps 1-2 stay with the creator's own taste (which creators and mechanisms to emulate).
- "Ask friends", "weaknesses on camera" and "how you look" become **persona design**: choose the strengths to amplify, the weaknesses to design around (e.g. a persona that never has to improvise), and the look, age and setting that make it credible to the IVP.
- A persona may only hold a positioning it can credibly carry (L20). Do not give it lived-experience claims the IVP would read as false; flag made-up first-person claims for the creator. No policy is set (`../../DEFAULTS.md` section 5).

## Output
`../../templates/ugc-identity-summary-and-ivp-sheet.md`, filled, with the 5-field Creator Identity Summary on top. One per persona (the creator, each avatar) or per brand IVP.

## Done when
- All five fields are filled with behaviour-level specifics (no bare adjectives).
- the creator character uses only strengths and avoids listed weaknesses.
- The IVP names a concrete person with a problem, a want and a fear.
- A hook-writing skill could open the summary and know who is speaking and to whom.

## Not included / agency-specific
- L10 and CIF frame the personal IVP as a slice of the broad IVP the brand assigns. That is agency-specific: the creator sets their own IVP for your account. For a brand campaign, take the brand IVP as an input and narrow it.
- The instructor's example is his own life (college student, WhisperFlow, revenge/cheating storylines; Example CI; L10). Use it for specificity, not content.
- No disclosure or claims policy is invented here (OPEN, `../../DEFAULTS.md` section 5).
