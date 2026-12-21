# UGC mood tables (reference, plan E3)

Pure lookup tables: decide the mood first, then read across. The course's pre-take question is "What mood am I going for?" and it says to decide intentionally, not leave it to chance. (L7), (Mod4 att.)
The column "AI generation phrasing (inference)" is NOT from the course. It is a prompt-ready phrase written for AI shot generation (for `ugc-shot-plan`) and for music selection (for `ugc-edit-pass`). Treat every phrase there as `(inference)`.
Citation keys: see `../README.md`. Conflict rule: `../DEFAULTS.md`.

Mood words used in the tables: exciting / high-energy; calm / educational; emotional / serious; entertaining / comedic; angry / provocative; sad; friendly / approachable; happy / uplifting. These are the course's own mood labels.

---

## 1. Mood -> lighting setup and tiers

### 1a. Three lighting tiers (how the light is built)

| Tier | Setup | Notes | AI generation phrasing (inference) |
|---|---|---|---|
| 1. Natural light (easiest, $0) | Camera in front of a window with bright, natural, direct light on the face. Film in the day. Never have the window behind you (silhouette). (L7), (Mod4 att.) | Face clearly defined and distinct from the background. (L7) | "bright natural window light falling directly on the face, window in front of the subject, face clearly defined against the background" |
| 2. Two-point (recommended) | Bright key light directly in front of the face (ring light, softbox, or a laptop screen on a bright white page) plus a secondary LED behind you in a contrasting colour. Match the LED colour to the video's mood. (L7), (Mod4 att.) L16 adds: the back light is the duller one, the front light the brighter one. | Easiest at night, and the background colour helps establish mood. (L7) Face outlined; something in the background gives the viewer stimulus. (L16) | "bright soft key light on the face, dimmer [COLOUR] LED glow in the background behind the subject, face clearly outlined and separated from the background" |
| 3. Three-point (advanced) | Key light in front, a dimmer fill light on the opposite side (reduces harsh shadows), and a backlight behind for a clean outline. (L7), (Mod4 att.) | The professional standard; best-looking; most setup time. (L7), (Mod4 att.) | "three-point lighting: key light on the face, softer fill from the opposite side, rim backlight giving a clean outline, bright vivid look" |

### 1b. Lighting by mood (the tone of the light)

| Mood | Lighting | Source | AI generation phrasing (inference) |
|---|---|---|---|
| Exciting / high-energy | Bright, warm lighting with high contrast | (L7), (Mod4 att.) | "bright warm lighting, high contrast, vivid" |
| Calm / educational | Soft, even tones; soft, even lighting with minimal shadows | (L7), (Mod4 att.) | "soft even lighting, minimal shadows, calm" |
| Emotional / serious | Slightly dimmer, cooler tones; in L7 "an ominous background, cooler tones, dimmer" | (L7), (Mod4 att.) | "slightly dim, cool-toned lighting, moody background" |
| Entertaining / comedic | Bright and even, keeps energy high; "bright and matches the energy" | (L7), (Mod4 att.) | "bright even lighting, high-energy, playful" |

The instructor adds: these are reference points, "not the end all be all"; colour theory can deepen it. (L7)

### 1c. Lighting quality (apply to every mood)

| Rule | Source | AI generation phrasing (inference) |
|---|---|---|
| Bad lighting kills videos; good lighting is a baseline, not a viral guarantee | (L7), (Mod4 att.) | -- |
| Good: face very clearly defined, background light sets mood and gives something to look at | (L16) | "face clearly defined, background light visible behind" |
| Bad: visible shadows, features not defined, half the face dark and half bright | (L16) | negative prompt: "harsh shadows on the face, half the face in darkness, undefined features" |
| Rule of thumb: put the light right in front of you | (L16) | "light source directly in front of the subject, even on the face" |
| Product demo: the instructor stops using the front light so the product stands out; product in motion and in shot | (L16) (the transcript does not say exactly which light; read as the face light, which is an assumption) | "lighting favours the product in the frame, product in motion and clearly in shot" (inference) |
| Background clear of the window; no cluttered or messy background | (L7), (Mod4 att.) | "clean, intentional background, no clutter, no window behind the subject" |

---

## 2. Mood -> light / background colour

| Mood | Colour | Source | AI generation phrasing (inference) |
|---|---|---|---|
| Intensity, anger, provocative | Red | (L7) "red background for intensity"; (Mod4 att.) "red for intensity"; (L16) "red typically communicates something angry, something provocative" (the instructor chose red for a provocative script so the viewer feels it before a word is said); (L20) "Red is something more angry, something more emotional" | "red LED backlight glowing behind the subject, intense, provocative mood" |
| Sadness, depressed, emotional | Blue | (L7) "blue for sadness"; (L16) "blue gives off something that's much more depressed, something much more emotional"; (Mod4 att.) "blue for calm or sadness" | "blue LED backlight behind the subject, sad, emotional mood" |
| Calm (variant) | Blue (1 source only) | (Mod4 att.) "calm or sadness" | "soft blue backlight, calm mood" (use only when calm is wanted; sadness is the main reading) |
| Friendly, approachable | Yellow (chosen) / warm white (accepted alternative) | (L7) "a bright yellow to be friendly and approachable"; (Mod4 att.) "warm white for approachable and friendly" | "bright yellow LED glow behind the subject, friendly and approachable" or, for the alternative, "warm white LED glow behind the subject, friendly and approachable" |
| Happy, uplifting | Pink | (L20) "pink lighting ... is something that's just a lot happier, a lot more uplifting" (one source) | "pink backlight behind the subject, happy and uplifting mood" |

Rules that apply to colour:
- The LED is a secondary light behind you "in a contrasting color" and it must match the colour/mood of the video. (L7), (Mod4 att.)
- With no mood colour at all, the shot "just looks like a very general shot". (L16)
- Colour tells the viewer something before the voice does ("how is the lighting conveying a certain piece of information to me"). (L20)
- Mod6 att. Layer 1 asks viewers to read lighting too: "bright natural lighting versus a dark room with a red background means two completely different things". (L9)

### Conflict (a): friendly backlight colour

| Version | Source | Count |
|---|---|---|
| "a bright yellow to be friendly and approachable" | (L7) | 1 |
| "warm white for approachable and friendly" (and "blue for calm or sadness") | (Mod4 att.) | 1 |

Checked the other course files for "yellow" and "warm white": only these two. Tie, so the DEFAULTS rule (stricter or more specific) applies: yellow is a named, contrasting hue; "warm white" is a light temperature and may not contrast with the key light. **Chosen: bright yellow**, with warm white listed as the accepted alternative. Flag for the creator if he prefers warm white.
Related, same table: blue = sadness appears in 3 sources (L7, L16, Mod4 att.); "calm" appears in 1 (Mod4 att.). **Chosen: sadness / emotional, calm as a noted variant.**

---

## 3. Mood -> expression cues (face and body)

Source for the face table: (Mod4 att.) section 5 and (L7). Expression must match and amplify the words. If you say you are excited but look bored, the viewer feels the contradiction and loses trust. (L7), (Mod4 att.)

| Mood / expression | Cues | Source | AI generation phrasing (inference) |
|---|---|---|---|
| Excited / enthusiastic | Eyebrows raised, eyes wide, genuine smile, leaning slightly forward ("full of energy", like telling friends news) | (Mod4 att.), (L7) | "eyebrows raised, eyes wide, genuine smile, leaning slightly toward the camera, high energy" |
| Serious / authoritative | Neutral but stern; mouth neutral, steady eye contact, face still but tense with intention. Chosen: "stern, tense, still" | (L7) "neutral but stern ... very tense"; (Mod4 att.) "neutral mouth, steady eye contact, still face with intention" | "neutral stern expression, steady eye contact, still face, confident" |
| Confused / surprised | Eyebrows arched, forehead wrinkled, slight head tilt | (Mod4 att.), (L7) | "eyebrows arched, forehead wrinkled, slight head tilt, puzzled" |
| Empathetic / warm | Soft eyes, slight smile, open, relaxed expression | (Mod4 att.), (L7) | "soft eyes, slight warm smile, relaxed open expression" |
| Inquisitive / curious (hook take) | Eyebrows moving a lot, a very inquisitive look; repeat the hook take until it carries that feeling | (L16) | "inquisitive curious look, eyebrows moving, questioning expression" |
| Disappointment (line take) | A disappointed sound and look recorded as its own line | (L16) (the transcript only shows the sound "ah" and the instructor's "disappointment" label) | "disappointed, deflated expression, slight head drop" (inference) |

Delivery and body (mood-neutral rules): (Mod4 att.), (L7)
- Blink less, especially in the hook: frequent blinking reads as nervousness or uncertainty; steady eye contact reads confident and credible. (Mod4 att.), (L7)
- Hand gestures used naturally; vary pace between fast and slow; vary intonation (up/down, louder/softer). (Mod4 att.), (L7)
- Open posture; slouching signals low energy and low confidence. (Mod4 att.), (L7)
- Physical energy must match the topic's energy. With the sound off the viewer should still feel it. (Mod4 att.), (L7)
- You should be able to tell the mood from the voice energy alone. (L7)
- Voice mood also reads in the hook: happy, sad, anxious, nervous. (L20)
- Target energy: FaceTime energy, like talking to a close friend on a video call. (Mod4 att.), (L7)

AI generation phrasing (inference) for the delivery rules: "natural gestures, confident open posture, steady eye contact, minimal blinking, lively varied expression matching the line".

---

## 4. Mood -> camera distance

| Mood / aim | Distance | Source | AI generation phrasing (inference) |
|---|---|---|---|
| Intimate, relatable, FaceTime energy | Camera very close, right in the creator's face; "as close as possible" gives the face-on effect | (L20), (L7), (Mod4 att.) | "extreme close framing, face fills the frame, FaceTime-style selfie camera distance" |
| Detached, observational, "movie feel" | Farther away; long shot where the creator starts about 10 feet from the camera and is observed "in its habitat" | (L20) "10 feet"; (L7), (Mod4 att.) "detached" | "wide shot, subject about 10 feet from the camera, cinematic observational framing" |
| Standard talking head (default) | Mid-chest to top of head, eyes around two-thirds height; keep the distance consistent | (L7), (Mod4 att.) | "medium close-up, mid-chest to top of head, eyes at about two-thirds of frame height, centered" |
| Relatable brain-rot / peer content | Very close (L21 reads a very close distance as "FaceTime relatable type of content") | (L21) | "very close selfie-style framing, casual, relatable" |

Framing constraints at every distance: face centred and not cut off; clear of the platform UI (the bottom third and the side panel carry captions and buttons, so keep the face toward the top left); stable camera; vertical 9:16. (L7), (Mod4 att.) AI phrasing (inference): "vertical 9:16, subject centered, upper-left safe area, nothing covering the face, steady camera".

---

## 5. Mood -> music (and sound effects)

| Mood | Music | Source | AI generation phrasing (inference) |
|---|---|---|---|
| High-energy / upbeat | Fast tempo; driving beat that creates forward momentum | (L8) "fast tempo"; (Mod5 att.) "fast tempo, driving beat" | "fast tempo, driving beat, instrumental, upbeat" |
| Emotional / personal storytelling | Slower, with more melody; warmth or vulnerability | (L8), (Mod5 att.) | "slow melodic instrumental, warm, vulnerable" |
| Serious / authoritative | Minimal, understated; "very little to no music, honestly" (stricter: little or none) | (L8), (Mod5 att.) | "minimal understated bed or no music" |
| Entertaining / comedic | Playful, recognizable; something the viewer already knows from memes | (L8), (Mod5 att.) | "playful, meme-style, recognizable, instrumental" |

Selection rules (all moods): (L8), (Mod5 att.)
1. Match the mood, not the trend. Trending audio only helps through familiarity; it must fit the mood.
2. Music without lyrics (instrumental, lo-fi, ambient). Lyrics compete with the voice.
3. Volume under the voice, never louder. Audible when nobody speaks, fades back when the voice comes in.
4. Familiar sounds lower the viewer's guard (popular sound that matches the emotion maximises it).

AI generation phrasing (inference) for selection: "instrumental only, no vocals, mixed low under the voiceover".

Sound effects: 1 to 2 per video (Mod5 att.; DEFAULTS 2.5). L8 says "less is always more" and that every 2 to 3 seconds feels gimmicky and cheap. Use them to punctuate: vine boom for a punchline, bell ding for a revelation. Match the tone (no comedy effect in a serious video). Master them last. (L8), (Mod5 att.)
AI generation phrasing (inference): "one short vine-boom hit on the punchline", "single bell ding on the reveal".

Music in analysis: check what mood the music creates, how it matches the content, and whether it competes with the voice. (L9), (Mod6 att.) Music and sound effects can also add emphasis, as in a mouse click when a picture appears. (L20)

Creator warm-up songs (own state, not the video's soundtrack): fast, hype music before high-energy content; slow, grounding (e.g. classical) before calm content. (L7), (Mod4 att.) Not needed for AI generation.

---

## 6. Conflicts found while building this file

| # | Conflict | A | B | Count | Chosen |
|---|---|---|---|---|---|
| a | Friendly backlight colour | (L7) bright yellow | (Mod4 att.) warm white | 1 vs 1 (tie) | Yellow (more specific, contrasting); warm white as alternative |
| c1 | Blue means | (L7), (L16), (Mod4 att.) sadness / depressed / emotional | (Mod4 att.) calm | 3 vs 1 | Sadness; calm as variant |
| c2 | Serious-face description | (L7) "very tense" | (Mod4 att.) "still face with intention" | 1 vs 1 (tie) | "Neutral, stern, tense, still" (stricter) |
| c3 | Serious/authoritative music | (L8) "very little to no music" | (Mod5 att.) "minimal, understated" | 1 vs 1 | Minimal to none (stricter). Not a hard contradiction |
| c4 | Red meaning | (L7), (Mod4 att.) intensity | (L16) angry/provocative; (L20) angry, emotional | consistent | Both kept as one row |
| c5 | Distance wording | (L7), (Mod4 att.) detached | (L20) "movie feel" | consistent | Both kept |

Uncertain or single-source items, flagged: pink = happy (L20 only); the product-demo light turned off in L16 (the transcript does not name which light); disappointment cue (L16 only as a sound).
