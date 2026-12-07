#!/usr/bin/env bash
# Contact sheet of frames for checking layout.
# Usage: bash sheet.sh <folder> t1 t2 t3 ...   -> <folder>/chk/sheet.png
d=$1; shift
mkdir -p $d/chk; rm -f $d/chk/a_*.png
for t in "$@"; do ffmpeg -v error -y -ss $t -i $d/video.mp4 -frames:v 1 -vf scale=270:-1 $d/chk/a_$t.png; done
python3 -c "
from PIL import Image;import glob
fs=sorted(glob.glob('$d/chk/a_*.png'),key=lambda f:float(f.split('a_')[1][:-4]))
n=len(fs);c=Image.new('RGB',(270*5,480*((n+4)//5)),'white')
for i,f in enumerate(fs): c.paste(Image.open(f),((i%5)*270,(i//5)*480))
c.save('$d/chk/sheet.png')"
