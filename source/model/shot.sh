# Bundles the scene and draws the still pictures (used before the 3D loads, in print, and without WebGL).
cd "$(dirname "$0")"
npx esbuild scene.js --bundle --minify --format=iife --target=es2020 --legal-comments=none --outfile=../../people.js --log-level=warning
CH="/c/Program Files/Google/Chrome/Application/chrome.exe"
one(){ # name scene width height
  printf '<!doctype html><style>*{margin:0}body{background:transparent}div{width:%spx;height:%spx}canvas{display:block}</style><div data-scene="%s" data-still></div><script src="../../people.js"></script>' $3 $4 $2 > still-$1.html
  "$CH" --headless=new --user-data-dir="$TEMP/javab-shot-$1" --allow-file-access-from-files --use-angle=swiftshader --enable-unsafe-swiftshader --hide-scrollbars --default-background-color=00000000 --window-size=$3,$4 --virtual-time-budget=4000 --screenshot="$(cygpath -m "$PWD/../../a/$1.png")" "file:///$(cygpath -m "$PWD/still-$1.html")" >/dev/null 2>&1
}
one both both 1600 640 & one both-m both 800 740 & one ali-3d ali 900 1000 & one mehrshad-3d mehrshad 900 1000 & wait
rm -f still-*.html; ls -la ../../a/*.png ../../people.js
