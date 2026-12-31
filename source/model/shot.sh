# Bundles the scene and draws the still pictures (used before the 3D loads, in print, and without WebGL).
cd "$(dirname "$0")"
npx esbuild scene.js --bundle --minify --format=iife --target=es2020 --legal-comments=none --outfile=../../people.js --log-level=warning
CH="/c/Program Files/Google/Chrome/Application/chrome.exe"
one(){ # name scene width height
  printf '<!doctype html><style>*{margin:0}body{background:transparent}div{width:%spx;height:%spx}canvas{display:block}</style><div data-scene="%s" data-still></div><script src="../../people.js"></script>' $3 $4 $2 > still-$1.html
  "$CH" --headless=new --user-data-dir="$TEMP/javab-shot-$1" --allow-file-access-from-files --use-angle=swiftshader --enable-unsafe-swiftshader --hide-scrollbars --default-background-color=00000000 --window-size=$3,$4 --virtual-time-budget=4000 --screenshot="$(cygpath -m "$PWD/../../a/$1.png")" "file:///$(cygpath -m "$PWD/still-$1.html")" >/dev/null 2>&1
}
one both both 1600 640 & one both-m both 800 740 & one ali-3d ali 900 1000 & one mehrshad-3d mehrshad 900 1000 & wait
# the climbing strip of each one: five frames side by side, 100 x 164 each
strip(){ { printf '<!doctype html><style>*{margin:0}body{background:transparent;display:flex}div{width:160px;height:224px;margin:-44px 0 0 -36px}canvas{display:block}</style>'; for i in 0 1 2 3 4; do printf '<p><div data-scene="%s" data-still data-step="%s"></div></p>' $1 $i | sed 's/<p>/<section style="width:100px;height:164px;overflow:hidden">/;s/<\/p>/<\/section>/'; done; printf '<script src="../../people.js"></script>'; } > still-climb-$1.html
  "$CH" --headless=new --user-data-dir="$TEMP/javab-shot-climb-$1" --allow-file-access-from-files --use-angle=swiftshader --enable-unsafe-swiftshader --hide-scrollbars --default-background-color=00000000 --window-size=500,164 --virtual-time-budget=20000 --screenshot="$(cygpath -m "$PWD/../../a/climb-$1.png")" "file:///$(cygpath -m "$PWD/still-climb-$1.html")" >/dev/null 2>&1
}
strip ali & strip mehrshad & wait
npx esbuild faces.js --bundle --platform=node --outfile=faces.out.cjs --log-level=warning && node faces.out.cjs ../../a && rm -f faces.out.cjs
# the site uses them as webp, a third of the size
python - <<'PY'
from PIL import Image
import os
for n in ("both", "both-m", "ali-3d", "mehrshad-3d", "climb-ali", "climb-mehrshad"):
    f = f"../../a/{n}.png"
    Image.open(f).save(f[:-3] + "webp", quality=88, method=6, alpha_quality=95)
    os.remove(f)
PY
rm -f still-*.html; ls -la ../../a/*.webp ../../people.js
