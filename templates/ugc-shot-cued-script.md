# UGC Shot-Cued Script (blank form)

**Source:** Inspo ("My UGC Script" section; format `line [talking head] [show the product here]`) and L15 (how the script is cued). Extra columns marked (inference) are adaptations for AI generation, not course material. Plan ID D4 (part 2 of 2; the reconstruction tables are `ugc-reconstruction-table.md`).
**Used by:** `ugc-script-reconstruct` (D1), `ugc-script-from-framework` (D2); feeds `ugc-shot-plan` (E1).

## The course format (Inspo)
Each line of the script is followed on the next line by bracketed shot/performance cues. Inspo's cue vocabulary:
- `[talking head]` the creator speaking to camera
- `[show the product here]` cut to the product (Inspo: the plug line)
- `[show the conversation]` product demo/screen content (Inspo example)
- `[look disappointed]`, `[look sad]`, `[sigh]`, `[nod your head]` expression/performance cues
Several cues can follow one line (e.g. `[talking head] [look disappointed]`).

L15's process around the format: take the proven hook, write the follow-up lines, find the plug moment, then check "does this script have a good plug and can we make it any simpler?" and mark each line with its shot. Lines that are just the creator speaking are `[talking head]`; the product moment is `[show the product here]`.

---

## 1. Original script (from the reference, optional)
*Inspo keeps the reference's "Original Script" above "My UGC Script" for comparison.*

>

## 2. My UGC Script (course format)

```
[Line 1: hook]
[talking head]

[Line 2]
[talking head]

[Line 3]
[talking head]

[Line 4: expression / sound cue]
[sigh] [nod your head]

[Line 5]
[talking head] [look ___]

[Line 6: plug line, product named]
[show the product here]

[Line 7]
[show the conversation / demo]

[Line 8: close]
[talking head] [look ___]
```

(The bracket layout above is the Inspo format with placeholder text; fill with your own lines and cues.)

## 3. Plug check before filming (L15, Mod3 att. section 7)
- [ ] The plug line follows a sentence that makes the viewer think about the exact problem the product solves.
- [ ] If the video were muted at the plug moment, the viewer would still understand why the product is relevant (Mod3 att.).
- [ ] The script cannot be made simpler (L15).

---

## 4. (inference) Extended shot table for AI generation
Optional. The course format above is the source of truth; this table only adds columns an AI-generation workflow needs. All added columns are (inference). The course supports the ideas behind them (one line per clip, mood drives colour/lighting, text hook on screen: L16 and L7 as summarized in PLAN_skills_rules.md and not re-read for this file; Mod3 att. read directly), but the columns are not a course form.

| Clip # (inference) | Line (course) | Shot cue (course brackets) | Mood (inference) | On-screen text (inference) |
|---|---|---|---|---|
| 1 | | [talking head] | | |
| 2 | | | | |
| 3 | | | | |
| 4 | | | | |
| 5 | | | | |
| 6 | | | | |
| 7 | | | | |

Column notes:
- **Clip #:** one generation per line, so a bad take can be regenerated alone (inference; mirrors L16 "one line per clip, redo the hook until the emotion lands" as summarized in PLAN E1).
- **Shot cue:** copy the Inspo bracket cues verbatim. Add framing/setting detail only in `ugc-shot-plan`.
- **Mood:** the emotion the clip must land (e.g. disappointed, sad); drives expression, lighting colour and music (inference; see `reference/ugc-mood-tables.md` if present).
- **On-screen text:** title text on clip 1 and any caption emphasis (Mod3 att.: text hook readable in under 1 second, creates a curiosity gap, appears the moment the video starts).
