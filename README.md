# PDF Atelier

**EN** — A simple, offline PDF toolbox: organize pages visually (reorder, rotate, delete, insert), write on PDFs (fill in forms, add text, images and a reusable signature), recognize text in scans (OCR), page numbers, watermark, merge, split, compress (with fine control), extract/delete/rotate pages, password protect/unlock, PDF ⇄ images. UI in English and Portuguese (follows your system language; force with `PDF_ATELIER_LANG=en` or `pt`).

**PT** — Caixa de ferramentas de PDF simples e offline: organizar páginas visualmente (reordenar, girar, apagar, inserir), escrever no PDF (preencher formulários, adicionar texto, imagens e uma assinatura reutilizável), reconhecer texto em PDFs escaneados (OCR), numerar páginas, marca d'água, agrupar, dividir, comprimir (com controle fino), extrair/remover/girar páginas, proteger/desbloquear com senha, PDF ⇄ imagens. Interface em português e inglês (segue o idioma do sistema; force com `PDF_ATELIER_LANG=en` ou `pt`).

![screenshot](store/screenshots/en-organize.png)

## Run from source / Executar pelo código
- Ubuntu: `./install.sh` · macOS (Homebrew): `./run-mac.sh`
- Snap: `snapcraft` then `sudo snap install --dangerous ./pdf-atelier_*.snap` (see STORE.md)

License: MIT

Third-party / Terceiros: the snap bundles [Ghostscript](https://ghostscript.com) (AGPL-3.0), [Poppler](https://poppler.freedesktop.org) (GPL) and [Tesseract](https://github.com/tesseract-ocr/tesseract) (Apache-2.0), run as separate programs.
