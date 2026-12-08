#!/usr/bin/env bash
# Set up a working folder for one video.
# Usage: bash new_project.sh <folder> <voice.mp3> [sketch|chalk|notebook] [card images...]
# Card images (9:16 backgrounds) are copied in as c_1.jpg, c_2.jpg, ... in the order given.
set -e
HERE="$(cd "$(dirname "$0")" && pwd)"; ROOT="$(dirname "$HERE")"
D="$1"; V="$2"; STYLE="${3:-sketch}"; shift 3 || shift $#
mkdir -p "$D/vo" "$D/chk"
cp "$V" "$D/vo/rec.mp3"
cp "$HERE"/engine.py "$HERE"/helpers.py "$HERE"/common.py "$HERE"/music.py "$HERE"/srt_cues.py "$D/"
case "$STYLE" in
  chalk)    cp "$HERE/doodle_chalk.py" "$D/doodle.py"; cp "$ROOT/assets/chalk.png" "$D/chalk.png" ;;
  notebook) cp "$HERE/doodle_notebook.py" "$D/doodle.py"; cp "$ROOT/assets/pencil.png" "$D/pencil.png" ;;
  *)        cp "$HERE/doodle.py" "$D/doodle.py"; cp "$ROOT/assets/pencil.png" "$D/pencil.png" ;;
esac
# fonts and white card for the logo end card
mkdir -p "$HOME/.fonts"; for f in "$ROOT"/assets/fonts/*.ttf; do [ -f "$HOME/.fonts/$(basename "$f")" ] || cp "$f" "$HOME/.fonts/"; done
fc-cache -f >/dev/null 2>&1 || true
cp "$ROOT/assets/c_white.jpg" "$D/c_white.jpg"
cp "$ROOT"/assets/cards/c_*.jpg "$D/"   # the channel card templates, always available
i=1; for img in "$@"; do cp "$img" "$D/c_$i.jpg"; i=$((i+1)); done
[ -f "$D/c_1.jpg" ] && cp "$D/c_1.jpg" "$D/bg.jpg"
echo "ready: $D (style $STYLE)"
