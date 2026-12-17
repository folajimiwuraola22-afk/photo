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
# Dependencies: curl, and Python 3 with Pillow (python3 -m pip install pillow).
# Windows: run from Git Bash (the shell bundled with Git for Windows), or from
# PowerShell via "bash scripts/fetch-fullres.sh" once Git Bash is installed.
# If your Python launcher is only available as `py`, run:
#     PYTHON="py -3" bash scripts/fetch-fullres.sh
#
# Safety:
#   - Only the 13 files listed below are ever written under images/; nothing
#     else in the repository is touched.
#   - Every download is validated as a real image BEFORE any file in images/
#     is replaced, and a failing download aborts the whole swap with a clear
#     message (images/ is left untouched).
#
# All photos are Pexels License (free for commercial use) — see
# content/image-credits.md for photo pages and licensing.
# ---------------------------------------------------------------------------
set -euo pipefail
cd "$(dirname "$0")/.."

PYTHON="${PYTHON:-}"
command -v curl >/dev/null 2>&1 || { echo "ERROR: curl is required (Git Bash / WSL / macOS include it; on Windows use Git Bash)"; exit 1; }

# Resolve the Python 3 interpreter: honour $PYTHON (may be multi-word, e.g.
# "py -3"), else try python3, then python, then the Windows `py -3` launcher.
if [ -n "$PYTHON" ]; then
  read -r -a PY <<< "$PYTHON"
elif command -v python3 >/dev/null 2>&1; then PY=(python3)
elif command -v python >/dev/null 2>&1; then PY=(python)
elif command -v py >/dev/null 2>&1; then PY=(py -3)
else
  echo "ERROR: Python 3 not found. Install Python 3 (python.org) or set PYTHON=..."; exit 1
fi
command -v "${PY[0]}" >/dev/null 2>&1 || { echo "ERROR: Python launcher '${PY[0]}' not found. Install Python 3 or set PYTHON=..."; exit 1; }
"${PY[@]}" -c "import sys; sys.exit(0 if sys.version_info[0] >= 3 else 1)" 2>/dev/null || { echo "ERROR: Python 3 required."; exit 1; }
"${PY[@]}" -c "import PIL" 2>/dev/null || { echo "ERROR: Pillow missing. Install with: ${PY[*]} -m pip install pillow"; exit 1; }

TMP=".fullres-tmp"
rm -rf "$TMP"; mkdir -p "$TMP"
trap 'rm -rf "$TMP"' EXIT

fetch() {  # fetch <target-name> <pexels-photo-id>
  local name="$1" id="$2"
  echo "downloading $name <- pexels photo $id"
  if ! curl -fsSL --retry 3 --retry-delay 2 --connect-timeout 20 \
      "https://images.pexels.com/photos/${id}/pexels-photo-${id}.jpeg?auto=compress&cs=tinysrgb&w=2400" \
      -o "$TMP/${name}.jpg"; then
    echo "ERROR: download failed for $name (photo id $id). No files in images/ were changed."
    exit 1
  fi
}

# target name : pexels photo id of the EXACT photo already in use (verified
# against the Pexels photo pages; see content/image-credits.md)
fetch hero-1               38968336   # Vibrant market scene in Lagos, Nigeria
fetch hero-2               35845537   # Traditional gathering of men, Nigeria
fetch hero-3               12903133   # Employees at desk brainstorming in office
fetch about-team           7792761    # Office working, smiling on meeting
fetch about-main           12903101   # Employees sitting at table discussing
fetch service-market       40045541   # African market stall with fresh produce
fetch service-consumer     36827828   # African street market with shoppers
fetch service-qualitative  30690397   # Two women in conversation, Lagos
fetch service-quantitative 5792867    # Man working on laptop
fetch service-social       7490944    # Two women on leather sofa in conversation
fetch service-monitoring   3894375    # Women sitting on a couch (business discussion)
fetch service-fieldwork    36827830   # Market street scene
fetch coverage-africa      30541313   # Tea plantation worker

"${PY[@]}" - <<'PYEOF'
# Validate ALL downloads first, then re-apply the site's processing:
# aspect-preserving crop + web optimisation. Only the 13 named files in
# images/ are written.
from PIL import Image
import os, sys

PLAN = {  # name: (aspect w,h, mode)
 'hero-1': (16,9,'hero'), 'hero-2': (16,9,'hero'), 'hero-3': (16,9,'hero'),
 'about-team': (4,3,'content'), 'about-main': (4,3,'content'),
 'service-market': (4,3,'content'), 'service-consumer': (4,3,'content'),
 'service-qualitative': (4,3,'content'), 'service-quantitative': (4,3,'content'),
 'service-social': (4,3,'content'), 'service-monitoring': (4,3,'content'),
 'service-fieldwork': (4,3,'content'), 'coverage-africa': (4,3,'content'),
}

# ---- pass 1: validate every download before touching images/ -------------
for name in PLAN:
    src = f'.fullres-tmp/{name}.jpg'
    try:
        im = Image.open(src)
        im.verify()
    except Exception as e:
        print(f'ERROR: {src} is not a valid image ({e}). No files in images/ were changed.')
        sys.exit(1)

# ---- pass 2: process and install ---------------------------------------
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
    out = f'images/{name}.jpg'
    if mode == 'hero':
        tw = 1920; th = int(tw * ah / aw)
        if im.size[0] != tw:
            im = im.resize((tw, th), Image.LANCZOS)
        im.save(out, 'JPEG', quality=80, optimize=True, progressive=True)
    else:
        cap = 1200
        if im.size[0] > cap:
            im = im.resize((cap, int(cap * ah / aw)), Image.LANCZOS)
        im.save(out, 'JPEG', quality=82, optimize=True, progressive=True)
    print(f'{name:22s} {im.size[0]}x{im.size[1]}  {os.path.getsize(out)//1024}KB')
PYEOF

echo "done — full-resolution photos installed under images/"
