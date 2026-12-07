# SRT Whiteboard Animation

A Claude skill (and a small Python toolkit) that turns a voice recording into a
vertical 9:16 whiteboard explainer video. A pencil draws text and doodles in
time with the voice, guided by an `.srt` subtitle file.

Made for the channel **I Listen: Listen. Reflect. Grow.**

## What it does

- Makes an `.srt` from your voice, either matched to your script (exact text)
  or guessed with offline speech recognition.
- Draws scenes in three styles: coloured sketchbook, notebook and marker, or chalkboard.
- Lets each scene sit on its own 9:16 card background, with a page-swipe between scenes.
- Adds Like, Subscribe, Share and Comment buttons and a branded end card.
- Mixes the voice with soft background music and exports an mp4 for
  YouTube Shorts, TikTok and Facebook Reels.

## Quick start

```bash
pip install -r requirements.txt        # plus ffmpeg and the Comic Relief font
bash scripts/new_project.sh work/demo voice.mp3 sketch card1.jpg card2.jpg
python3 scripts/make_srt.py work/demo/vo/rec.mp3 work/demo/voice.srt script.txt
python3 scripts/srt_cues.py work/demo/voice.srt        # timing sheet
# write work/demo/render.py (see examples/ and SKILL.md)
cd work/demo && python3 render.py video.mp4 && cd -
bash scripts/finish.sh work/demo 120 My_Video.mp4
```

## Use as a Claude skill

Add this folder as a skill. `SKILL.md` tells Claude the full workflow: timing,
scene planning, the drawing API, layout rules and checks.

## Folder layout

```
SKILL.md                  instructions for Claude
scripts/make_srt.py       voice (+ script) -> .srt
scripts/srt_cues.py       read .srt, print timing sheet
scripts/new_project.sh    set up a working folder
scripts/doodle.py         sketchbook engine (card backgrounds + swipe)
scripts/doodle_notebook.py, doodle_chalk.py   other styles
scripts/engine.py, helpers.py, common.py      shapes, figures, buttons, end card
scripts/music.py          soft background music
scripts/finish.sh         mix audio and export
scripts/sheet.sh          contact sheet for checking layout
assets/                   pencil and chalk sprites
examples/                 two full render scripts
```
