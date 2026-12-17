#!/usr/bin/env bash
# ---------------------------------------------------------------------------
# Swap the preview-resolution Pexels photos in images/ for full-resolution
# originals, preserving filenames, aspect ratios and optimisation settings.
#
# Run this on any machine with internet access (the build sandbox blocks
# images.pexels.com, which is why this step is scripted rather than done):
#
#     bash scripts/fetch-fullres.sh
#
# Requires: curl, Python 3 with Pillow (pip install pillow).
# All photos are Pexels License (free for commercial use) — see
# content/image-credits.md for photo pages and licensing.
# ---------------------------------------------------------------------------
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p .fullres-tmp

fetch() {  # fetch <target-name> <pexels-photo-id>
  local name="$1" id="$2"
  echo "downloading $name <- pexels photo $id"
  curl -fsSL "https://images.pexels.com/photos/${id}/pexels-photo-${id}.jpeg?auto=compress&cs=tinysrgb&w=2400" \
    -o ".fullres-tmp/${name}.jpg"
}

# target name : pexels photo id of the EXACT photo already in use
fetch hero-1               38968336   # Lagos market scene
fetch hero-2               35845537   # community meeting
fetch hero-3               12903133   # team meeting w/ documents (discussion-in-office series)
fetch about-team           7792761    # workshop team w/ whiteboard
fetch about-main           12903101   # collaboration around table
fetch service-market       40045541   # fruit vendor at stall
fetch service-consumer     36827828   # shoppers at market
fetch service-qualitative  30690397   # two women in conversation, Lagos
fetch service-quantitative 5792867    # analyst at laptop
fetch service-social       7490944    # two women in discussion
fetch service-monitoring   3894375    # group reviewing around laptop
fetch service-fieldwork    36827830   # market street scene
fetch coverage-africa      30541313   # tea plantation worker

python3 - <<'PYEOF'
# Re-apply the site's processing: aspect-preserving crop + web optimisation
from PIL import Image, ImageFilter
import os

PLAN = {  # name: (aspect w,h, mode)
 'hero-1': (16,9,'hero'), 'hero-2': (16,9,'hero'), 'hero-3': (16,9,'hero'),
 'about-team': (4,3,'content'), 'about-main': (4,3,'content'),
 'service-market': (4,3,'content'), 'service-consumer': (4,3,'content'),
 'service-qualitative': (4,3,'content'), 'service-quantitative': (4,3,'content'),
 'service-social': (4,3,'content'), 'service-monitoring': (4,3,'content'),
 'service-fieldwork': (4,3,'content'), 'coverage-africa': (4,3,'content'),
}

def crop_to(im, aw, ah):
    w, h = im.size
    target = aw / ah
    if w / h > target:
        nw = int(h * target); x = (w - nw) // 2
        im = im.crop((x, 0, x + nw, h))
    else:
        nh = int(w / target); y = int((h - nh) * 0.35)
        im = im.crop((0, y, w, y + nh))
    return im

for name, (aw, ah, mode) in PLAN.items():
    src = f'.fullres-tmp/{name}.jpg'
    im = Image.open(src).convert('RGB')
    im = crop_to(im, aw, ah)
    if mode == 'hero':
        tw = 1920; th = int(tw * ah / aw)
        if im.size[0] != tw:
            im = im.resize((tw, th), Image.LANCZOS)
        out = f'images/{name}.jpg'
        im.save(out, 'JPEG', quality=80, optimize=True, progressive=True)
    else:
        cap = 1200
        if im.size[0] > cap:
            im = im.resize((cap, int(cap * ah / aw)), Image.LANCZOS)
        out = f'images/{name}.jpg'
        im.save(out, 'JPEG', quality=82, optimize=True, progressive=True)
    print(f'{name:22s} {im.size[0]}x{im.size[1]}  {os.path.getsize(out)//1024}KB')
PYEOF

rm -rf .fullres-tmp
echo "done — full-resolution photos installed under images/"
