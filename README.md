# PDF Atelier

**EN** — A simple, offline PDF toolbox: write on PDFs (fill in forms, add text and images), merge, split, compress (with fine control), extract/delete/rotate pages, password protect/unlock, PDF ⇄ images. UI in English and Portuguese (follows your system language; force with `PDF_ATELIER_LANG=en` or `pt`).

**PT** — Caixa de ferramentas de PDF simples e offline: escrever no PDF (preencher formulários, adicionar texto e imagens), agrupar, dividir, comprimir (com controle fino), extrair/remover/girar páginas, proteger/desbloquear com senha, PDF ⇄ imagens. Interface em português e inglês (segue o idioma do sistema; force com `PDF_ATELIER_LANG=en` ou `pt`).

![screenshot](store/screenshots/en-compress.png)

## Run from source / Executar pelo código
- Ubuntu: `./install.sh` · macOS (Homebrew): `./run-mac.sh`
- Snap: `snapcraft` then `sudo snap install --dangerous ./pdf-atelier_*.snap` (see STORE.md)

License: MIT

Third-party / Terceiros: the snap bundles [Ghostscript](https://ghostscript.com) (AGPL-3.0) and [Poppler](https://poppler.freedesktop.org) (GPL), run as separate programs.
