#!/usr/bin/env bash
# Build every file in the kit. Needs python-pptx, LibreOffice (soffice), Poppler (pdftoppm) and rsvg-convert.
# Install the fonts in ../fonts first, or the preview pictures will use another font.
set -euo pipefail
cd "$(dirname "$0")"; B=../_build; T=../templates; mkdir -p $B $T/google-sans
render() { rm -rf "$B/$2"; mkdir -p "$B/$2"; soffice --headless --convert-to pdf --outdir $B "$1" >/dev/null 2>&1; pdftoppm -r 110 -png "$B/$(basename "${1%.*}").pdf" "$B/$2/slide"; }
python3 build_library.py $B/Studio_Library.pptx; render $B/Studio_Library.pptx r          # first pass, for the zoom pictures
python3 build_library.py $B/Studio_Library.pptx $B/r; render $B/Studio_Library.pptx r
cp $B/Studio_Library.pptx $T/; cp $B/Studio_Library.pdf ../previews/Studio_Library.pdf
for p in "Orange (default)" Green Blue Plum; do python3 build_starter.py "$T/Studio_Starter_${p%% *}" "$p"; done
python3 google_sans.py $T $T/google-sans
python3 export_rest.py .. $B/r $B/Studio_Library.pptx.json $B/Studio_Library.pptx
python3 interactive.py $T/Studio_Library.pptx | tail -1
