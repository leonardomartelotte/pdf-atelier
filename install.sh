#!/usr/bin/env bash
set -e
cd "$(dirname "$0")"
sudo apt update
sudo apt install -y python3-gi python3-gi-cairo gir1.2-gtk-4.0 python3-pypdf python3-cryptography python3-pil ghostscript poppler-utils tesseract-ocr tesseract-ocr-por tesseract-ocr-eng
D="$HOME/.local/share/pdf-atelier"
mkdir -p "$D" "$HOME/.local/share/applications" "$HOME/.local/share/icons/hicolor/scalable/apps"
cp pdf_atelier.py "$D/"; chmod +x "$D/pdf_atelier.py"
cp snap/gui/pdf-atelier.svg "$HOME/.local/share/icons/hicolor/scalable/apps/pdf-atelier.svg"
cat > "$HOME/.local/share/applications/pdf-atelier.desktop" <<EOT
[Desktop Entry]
Type=Application
Name=PDF Atelier
Comment=Ferramentas de PDF
Exec=python3 $D/pdf_atelier.py
Icon=pdf-atelier
Categories=Office;Utility;
MimeType=application/pdf;
EOT
echo "Pronto! Abra o PDF Atelier pelo menu de aplicativos."
