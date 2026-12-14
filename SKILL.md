---
name: "srt-whiteboard-animation"
description: Turn a voice recording (and its script or .srt subtitles) into a 9:16 whiteboard / doodle explainer video where a pencil draws text and simple figures in time with the voice. Use for short vertical reflection or psychology explainers for YouTube Shorts, TikTok and Facebook, in sketchbook, notebook or chalkboard style, with optional photo card backgrounds that swipe between scenes.
---

# SRT Whiteboard Animation

Makes a vertical (1080x1920, 30 fps) hand-drawn explainer from a voice-over.
A pencil (or chalk) sprite draws every stroke and word, timed to the voice by
an .srt file. No hand is shown. Everything runs offline with Python + ffmpeg.

## Inputs

- **Voice recording** (mp3/m4a/wav). Required.
- **Script text** (recommended) or a ready **.srt**. If an .srt is given, use it.
  If not, make one from the voice (step 2).
- **Style**: `sketch` (coloured sketchbook, default), `notebook` (ruled paper,
  highlighter) or `chalk` (green board). Pick what suits the topic if the user
  leaves it open, and rotate styles across a series.
- **Card backgrounds** (optional, sketch style only): 9:16 images. Each scene can
  use a different card; scenes change with a page-swipe.

## Requirements

`pip install pycairo numpy pillow pocketsphinx` and `ffmpeg` on PATH.
Font: Comic Relief (Google Fonts) installed system-wide. For Tamil/Sinhala text
use PIL with raqm and Noto Sans Tamil/Sinhala (cairo toy text cannot shape them).

## Required in EVERY video (the channel owner's standing rule)

1. **Channel branding at the start**. For Shorts/Reels (the default): the voice's
   hook sentence plays first, then the 3-second logo sting `assets/brand/sting.mp4`
   is cut in, then the rest. Pass the hook time to finish.sh (the pause right after
   the first sentence: `(C[0][1] + C[1][0]) / 2`). Trim any silence before the first
   word of the recording first (`ffmpeg -ss <t> -i orig.mp3 rec.mp3`) so the hook
   starts at once. The full 26.5 s intro (`assets/brand/intro.mp4`, `--intro`) is
   only for long YouTube videos (6+ minutes) and the channel trailer.
2. **The user's card templates as backgrounds**: always the sketch engine with the
   cards in `assets/cards/` (copied into every project by new_project.sh). Switch
   cards scene by scene, pick by mood, and keep every item inside the free area
   (1080x1920 coordinates):

   | card | picture | free area for drawing |
   |---|---|---|
   | c_hands | two hands holding, hearts (support, kindness) | y 240-1180, full width |
   | c_desk | laptop, mug, plant on a desk (work, study, habits) | y 240-1330, full width |
   | c_jog | young man jogging, bottom right (habits, health, effort) | y 240-1230 full width; x < 600 down to 1800 |
   | c_sprout | sprout in a clay pot, bottom left (growth, change) | y 240-1330 full width; x > 540 down to 1800 |
   | c_study | open notebook, glasses, books, bottom right (research, theory) | y 240-1400 full width; x < 430 down to 1800 |
   | c_sunrise | sunrise over hills and a path (fresh start, hope) | y 240-1150, full width |
   | c_books | watercolour book stool (research) | y 240-960 full width; x 600-1020 to 1700 |
   | c_friends | two friends talking (relationships, CTA) | y 240-840 full width |
   | c_mirror | girl hugging herself at a mirror (self-worth) | y 240-940 full width |
   | c_sad | girl looking down, right side (struggle, pain) | x 50-700 (cx 370, maxw 600) |
   | c_frame | lace frame | x 130-950, y 300-1610 |
   | c_torn | torn old paper with tape | x 130-940, y 330-1590 |
   | c_gift | gift box and pen, white sheet (mid-video CTA) | x 110-960, y 350-1580, avoid x < 400 below y 1300 |
   | c_petal | card among rose petals (comment CTA) | x 170-905, y 460-1475 |
   | c_lace | lace top and bottom | y 300-1570 |
   | c_drip | pink paint drip (title) | full |
   | c_ladder | wooden ladder on lilac wall (goals, step by step, climbing) | y 240-920 full width; x 460-980 down to 1500. Dark ink only |
   | c_tree | potted green tree on beige wall (calm, steady growth, rest) | y 240-560 full width; x 470-980 down to 1500 |
   | c_umbrella | beach umbrella, two deck chairs (rest, two people, relationships) | y 240-950, full width |
   | c_castle | sandcastle, bucket and ball (building something, effort, fragile plans) | y 240-890, full width |
   | c_palms | two palms with a hammock (rest, balance, slowing down) | y 240-920, full width |
   | c_boy | boy building sandcastles (childhood, learning, play, patience) | y 240-950, full width |

   Prefer the newer cards (hands, desk, jog, sprout, study, sunrise, and the six added in December: ladder, tree, umbrella, castle, palms, boy) and use
   each card at most once or twice per video. Chalk/notebook papers are not used
   unless the user asks.
3. **Logo end card last**: `logo_endcard` on `c_white.jpg`. Never use `endcard_drip`
   (the old drawn ear), even when copying an older render.py.
4. **Watermark**: `finish.sh` overlays `assets/brand/watermark.png` (eye icon +
   @I-listenOfficial) top-left at (36, 124) for the whole main video. Keep the area
   x < 480, y < 240 empty in every scene; `shift(items, dy)` moves a scene's items down.

Check all four in the contact sheet before delivering.

## Workflow

1. **Set up a project folder**
   `bash scripts/new_project.sh work/<name> voice.mp3 sketch card1.jpg card2.jpg ...`
   Cards become `c_1.jpg`, `c_2.jpg`, ... in the folder.

2. **Get the timing (.srt)**
   - With script: `python3 scripts/make_srt.py work/<name>/vo/rec.mp3 work/<name>/voice.srt script.txt`
     (matches script words to recognised words, so the text is exact and the times are close).
   - Without script: `python3 scripts/make_srt.py work/<name>/vo/rec.mp3 work/<name>/voice.srt`
     (pocketsphinx guesses words; read and correct them before use).
   - Then print the timing sheet: `python3 scripts/srt_cues.py work/<name>/voice.srt`
   Never put a word on screen you are unsure the speaker said. Ask the user instead.

3. **Plan scenes from the cues.** One scene per idea, usually 5 to 20 s, 8 to 12
   scenes for a 2-minute video. Typical arc: title, everyday situation, theory
   (name + year tag), second theory or study, mid-video call to action
   (Like / Subscribe / Share buttons), practical takeaways, comment question
   with buttons, end card.
   Each item starts on the cue where its words are spoken (use the cue start,
   plus a small offset for words late in a long cue).

4. **Write `render.py`** in the project folder (see `examples/`). Skeleton:
   ```python
   from common import *
   from srt_cues import load
   C = load("voice.srt")          # C[i] = (start, end, text)
   scn(0, C[1][0] - 0.2, [T_("Title *word*", 800, 0.3, 1.0, 90, accent=PLUM)], "c_1.jpg")
   ...
   TOTAL = C[-1][0] + 8.0         # the logo end card needs about 8 s after "Grow."
   scn(C[-3][0] - 0.5, TOTAL, logo_endcard(0, C[-3][0], C[-2][0], C[-1][0]), "c_white.jpg")
   finish(TOTAL, "video.mp4")
   ```
   Then `cd work/<name> && python3 render.py video.mp4` (about 1 min per minute of video).

5. **Check the layout**: `bash scripts/sheet.sh work/<name> 3.5 17 30 ...` with
   times just before each scene ends, then look at `chk/sheet.png`. Fix overlaps,
   text running into the card's illustration, cut-off words, and items drawn
   too late. Re-render.

6. **Mix and finish**: `bash scripts/finish.sh work/<name> <TOTAL> Title_Of_Video.mp4 <HOOK>`
   (voice cleaned and loudness-normalised to -16 LUFS, soft synth music at 0.2,
   2 s fade-out, watermark added, and the logo sting cut in at HOOK seconds).
   Use `--intro` instead of HOOK for long videos. Deliver the mp4.
   If the recording has no spoken sign-off, still end with `logo_endcard`, timing
   its three words about 0.8 s apart after the last line.

## Drawing API (in render.py)

Times are absolute seconds in the video; `scn()` converts them per scene.

- `scn(t0, t1, items, bg_image, cx=540, cy=960)`: a scene with gentle zoom and
  a page-swipe in from the previous one. Use `scene(...)` for chalk/notebook.
- `T_(text, y, t0, dur, size, cx=540, maxw=820, accent=COLOR, color=INK)`: text
  written left to right. Wrap key words in `*stars*` to colour them with
  `accent`; keep punctuation inside the stars (`*help.*`).
- `SH(paths, t0, dur, color=INK, w=8, fill=None, pop=False, pulse=0, bob=0)`:
  strokes drawn by the pencil; `pop=True` makes it appear with a bounce.
- Shapes (from engine): `circ, arc, bez, rect, rrect, heart, arrow, cloud, sun,
  zigzag, burst, wave, sparkle, xmark`.
- Ready items: `fig` (stick person), `person` (elder with hair/glasses/cane),
  `face`, `phone`, `bub` (speech bubble), `heartp`, `star`, `check`, `xmk`,
  `sticky`, `tag` (label pill, good for "Author, Year"), `ear_s`, `plantb_s`.
- Calls to action: `btn(cx, cy, t0, label, icon, fill, pulse)` with `like_icon`,
  `sub_icon`, `share_icon`, `comment_icon`. Pulse the main one (0.06 to 0.07).
- End card (use in EVERY video, all styles): `logo_endcard(0, a, b, c)` on
  `c_white.jpg`. It redraws the channel logo: "Listen. Reflect. Grow." in blue
  script (each word on its voice cue a, b, c) with a gold-orange-red brush line,
  then the black serif "I" with the eye inside it (teal iris, heart in the pupil),
  "Listen" in blue serif with a red heart as the i-dot, the blue ear with sound
  waves, and "Follow for more reflections". Fonts (DM Serif Display, Courgette)
  are in assets/fonts and installed by new_project.sh. In chalk/notebook use
  `scene(..., fade=False, bg="c_white.jpg")`. `endcard_drip` is the old version.
- Colours: `INK, RED, BLUE, DEEP, PLUM, GOLD, GOLDT, GREEN, GREENT, GREY, PINK,
  CARD1, CREAM, ORANGE, TEAL, LAV, BROWN, SKIN`. Chalk adds `CYEL, CPINK, CBLUE,
  CGREEN, CORANGE, CGREY, WHITE`.

## Layout rules

- Canvas is 1080x1920. Keep text inside x 100 to 980; minimum text size 34,
  body text 44 to 60, titles 60 to 110.
- On a card background, measure the empty area first (scale the image to
  1080x1920) and keep every item inside it. Use a narrower `maxw` and a shifted
  `cx` when the illustration fills one side.
- Use darker ink and deeper accents (DEEP, PLUM, RED) on pink or beige cards.
- One idea per scene; avoid more than about six text lines in a scene.
- Draw something as each sentence is spoken, so the screen is never still for
  long, and finish each item before the scene's last half second.

## Script guidance (when asked to write the voice-over too)

About 270 to 300 words for 2 minutes. Open with an ordinary, current-day
situation, name one psychological and one behavioural theory with author and
year, give two or three practical takeaways, place one short mid-video line
("If you'd like more reflections like this, like, subscribe and share it with
someone who..."), end with a comment question plus "like and subscribe", then
the channel's sign-off. Add references in APA style. Plain, warm language.
