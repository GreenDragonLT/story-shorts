#!/bin/bash
# Usage: engine/review.sh <slug>
# Slow QA pass on a finished render: every 0.5 s of out/<slug>.mp4 as timestamped frames,
# tiled 16 per sheet (8x2) into qa/<slug>/sheet_XX.jpg. Read EVERY sheet before publishing.
set -e
ROOT=$(cd "$(dirname "$0")/.." && pwd); SLUG=$1
D=$ROOT/qa/$SLUG; rm -rf "$D"; mkdir -p "$D/f"
ffmpeg -loglevel error -i "$ROOT/out/$SLUG.mp4" -vf "fps=2,scale=240:-1" "$D/f/f_%03d.png"
python3 - "$D" <<'PY'
import sys, glob
from PIL import Image, ImageDraw
D = sys.argv[1]; fs = sorted(glob.glob(f'{D}/f/f_*.png'))
for n in range(0, len(fs), 16):
    g = fs[n:n+16]; sh = Image.new('RGB', (240*8, 427*2), 'black'); d = ImageDraw.Draw(sh)
    for i, f in enumerate(g):
        x, y = (i % 8)*240, (i//8)*427; sh.paste(Image.open(f), (x, y)); d.text((x+4, y+4), f'{(n+i)*0.5:.1f}s', fill=(255, 0, 0))
    sh.save(f'{D}/sheet_{n//16:02d}.jpg', quality=80)
print(len(fs), 'frames ->', D)
PY
