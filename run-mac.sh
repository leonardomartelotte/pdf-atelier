#!/usr/bin/env bash
# Teste rápido no macOS (requer Homebrew: https://brew.sh)
set -e
cd "$(dirname "$0")"
brew install gtk4 pygobject3 ghostscript poppler tesseract tesseract-lang
PY="$(brew --prefix)/bin/python3"
[ -d .venv ] || "$PY" -m venv --system-site-packages .venv
.venv/bin/pip install -q pypdf cryptography pillow
.venv/bin/python pdf_atelier.py
