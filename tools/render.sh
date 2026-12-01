#!/bin/sh
# render.sh DIR : converte cada .svg do DIR em .png (2x) com o Chrome headless
CH="/c/Program Files/Google/Chrome/Application/chrome.exe"
for f in "$1"/*.svg; do
  w=$(grep -o 'width="[0-9]*"' "$f" | head -1 | grep -o '[0-9]*')
  h=$(grep -o 'height="[0-9]*"' "$f" | head -1 | grep -o '[0-9]*')
  out="${f%.svg}.png"; rm -f "$out"
  "$CH" --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=2 \
    --default-background-color=ffffffff --window-size="$w,$h" \
    --screenshot="$(cygpath -w "$out")" "file:///$(cygpath -m "$f")" >/dev/null 2>&1
done
ls -la "$1"/*.png | wc -l
