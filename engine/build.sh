#!/bin/bash
# Usage: engine/build.sh <slug> [voice|stills|render|all]
# Needs stories/<slug>/{lines.txt,meta.json,shots.py,sound.py}. Output: out/<slug>.mp4
set -e
ROOT=$(cd "$(dirname "$0")/.." && pwd); SLUG=$1; STEP=${2:-all}
D=$ROOT/stories/$SLUG; cd "$D"
SPEED=$(python3 -c "import json;print(json.load(open('meta.json')).get('speed',1.25))")
if [ "$STEP" = voice ] || [ "$STEP" = all ]; then
  python3 "$ROOT/engine/tts.py" am_michael "$SPEED" 2>&1 | tail -1
fi
cat "$ROOT/engine/head.py" shots.py "$ROOT/engine/tail.py" > render.py
if [ "$STEP" = stills ]; then
  mkdir -p stills
  TIMES=$(python3 -c "import json;d=json.load(open('timing_am_michael.json'));print(','.join(f'{(x[\"start\"]+x[\"end\"])/2+0.6:.1f}' for x in d))")
  python3 render.py stills "$TIMES" 540
  python3 - "$TIMES" <<'PY'
import sys
from PIL import Image
fs=sys.argv[1].split(',')
for n in range(0,len(fs),8):
    g=fs[n:n+8]; s=Image.new('RGB',(270*len(g),480))
    for i,t in enumerate(g): s.paste(Image.open(f'stills/s_{t}.png').resize((270,480)),(i*270,0))
    s.save(f'stills/sheet{n//8}.jpg',quality=85)
print('sheets in', 'stills/')
PY
  exit 0
fi
if [ "$STEP" = render ] || [ "$STEP" = all ]; then
  N=$(nproc); [ "$N" -gt 4 ] && N=4
  rm -f part*.mp4 list.txt
  for i in $(seq 0 $((N-1))); do python3 render.py video $i/$N 1440 > r$i.log 2>&1 & done
  python3 "$ROOT/engine/audio.py" | tail -1
  wait
  for i in $(seq 0 $((N-1))); do [ -f part$i.mp4 ] || { echo "render part $i failed"; cat r$i.log; exit 1; }; echo "file 'part$i.mp4'" >> list.txt; done
  ffmpeg -y -loglevel error -f concat -i list.txt -c copy video.mp4
  mkdir -p "$ROOT/out"
  ffmpeg -y -loglevel error -i video.mp4 -i mix.wav -map 0:v:0 -map 1:a:0 -c:v copy -c:a aac -b:a 192k \
    -af loudnorm=I=-14:TP=-1.5:LRA=11 -shortest "$ROOT/out/$SLUG.mp4"
  rm -f part*.mp4 video.mp4
  ffprobe -v error -show_entries format=duration,size -of compact "$ROOT/out/$SLUG.mp4"
fi
