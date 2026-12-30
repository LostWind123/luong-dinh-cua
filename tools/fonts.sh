#!/bin/sh
# Subset the two fonts to the characters the book uses. usage: fonts.sh <dir with ss.ttf, anton.ttf> <project_dir> (needs fonttools + brotli)
set -e
T=$(mktemp -d)
python3 - "$2" "$T" <<'P'
import sys,pathlib
r=pathlib.Path(sys.argv[1]); t=(r/'text/book.txt').read_text()+(r/'site/data/meta.json').read_text()+(r/'site/index.html').read_text()+(r/'site/app.js').read_text()
c=set(t)|{chr(i) for i in range(32,127)}|set('–—…“”‘’²₂₄·')
(pathlib.Path(sys.argv[2])/'c.txt').write_text(''.join(sorted(x for x in c if x>' ')))
(pathlib.Path(sys.argv[2])/'u.txt').write_text(''.join(sorted({x.upper() for x in c if x.isalpha()}|set('0123456789 -,.:/()*'))))
P
fonttools varLib.instancer "$1/ss.ttf" opsz=14 wght=400:700 -o "$T/ss.ttf" -q
pyftsubset "$T/ss.ttf" --text-file="$T/c.txt" --flavor=woff2 --layout-features=kern,liga,mark,mkmk,ccmp,locl --output-file="$2/site/fonts/serif.woff2"
pyftsubset "$1/anton.ttf" --text-file="$T/u.txt" --flavor=woff2 --output-file="$2/site/fonts/title.woff2"
ls -la "$2/site/fonts"
