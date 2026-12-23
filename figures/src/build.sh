#!/bin/bash
# Rebuild every figure as a PDF of its exact printed size (text stays at 10 pt in the paper).
#   PY=<python with matplotlib> CHROME=<chrome or chromium> bash build.sh [png folder]
set -e
cd "$(dirname "$0")"
PY=${PY:-python3}; CHROME=${CHROME:-chromium}; PNG=${1:-}
"$PY" gain_split.py ${PNG:+"$PNG/gain_split.png"}; "$PY" make_overview.py
for f in case overview channels; do
  [ -f "$f.html" ] || continue
  "$CHROME" --headless --no-sandbox --disable-gpu --allow-file-access-from-files --no-pdf-header-footer \
    --virtual-time-budget=3000 --print-to-pdf="../$f.pdf" "file://$PWD/$f.html" 2>/dev/null
  if [ -n "$PNG" ]; then
    read -r w h < <(grep -oE 'data-size="[0-9]+ [0-9]+"' "$f.html" | tr -dc '0-9 ') || true
    "$CHROME" --headless --no-sandbox --disable-gpu --allow-file-access-from-files --hide-scrollbars \
      --virtual-time-budget=3000 --force-device-scale-factor=3 --window-size="$w,$h" \
      --screenshot="$PNG/$f.png" "file://$PWD/$f.html" 2>/dev/null
  fi
done
