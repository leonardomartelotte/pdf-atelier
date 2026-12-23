#!/bin/sh
# Prepara o ambiente dentro do snap e inicia o PDF Atelier.
export PYTHONPATH="$SNAP/usr/lib/python3/dist-packages${PYTHONPATH:+:$PYTHONPATH}"
GI=""
for d in "$SNAP"/usr/lib/*/girepository-1.0; do [ -d "$d" ] && GI="$GI:$d"; done
export GI_TYPELIB_PATH="${GI#:}${GI_TYPELIB_PATH:+:$GI_TYPELIB_PATH}"
GSV=$(ls -d "$SNAP"/usr/share/ghostscript/[0-9]* 2>/dev/null | head -n1)
if [ -n "$GSV" ]; then
  export GS_LIB="$GSV/Resource/Init:$GSV/lib:$GSV/Resource"
  export GS_FONTPATH="$SNAP/usr/share/fonts/type1/urw-base35:$SNAP/usr/share/ghostscript/fonts"
fi
export TESSDATA_PREFIX="$SNAP/usr/share/tesseract-ocr/5/tessdata"
exec /usr/bin/python3 "$SNAP/usr/lib/pdf-atelier/pdf_atelier.py" "$@"
