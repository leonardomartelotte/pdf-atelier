<p align="center"><img src="store/icon-512.png" alt="" width="112"></p>

<h1 align="center">PDF Atelier</h1>

<p align="center">A simple, fully offline toolbox for PDF files, for Linux.</p>

<p align="center">
<a href="https://snapcraft.io/pdf-atelier"><img src="https://img.shields.io/snapcraft/v/pdf-atelier/latest/stable?label=Snap%20Store&color=FFD60A&labelColor=000" alt="Snap Store"></a>
<a href="https://github.com/leonardomartelotte/pdf-atelier/actions/workflows/snap.yml"><img src="https://github.com/leonardomartelotte/pdf-atelier/actions/workflows/snap.yml/badge.svg?branch=main" alt="CI"></a>
<a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-FFD60A?labelColor=000" alt="MIT"></a>
</p>

<p align="center"><b>English</b> · <a href="README.pt-BR.md">Português</a></p>

<p align="center"><img src="store/screenshots/en-organize.png" alt="Organize pages: thumbnails of a PDF with two pages selected" width="820"></p>

Pick a tool, drop your files, press **Run**. PDF Atelier has 15 tools in one window, and it never changes your originals: every result is saved as a new file.

- **Private.** No account, no ads, no tracking. Files are processed on your computer, and the snap does not request network access.
- **Visual where it matters.** Reorder pages by dragging thumbnails, and write or sign directly on the page.
- **Bilingual.** The interface is in English and Portuguese and follows your system language.

**Contents:** [Install](#install) · [Tools](#tools) · [Page ranges](#page-ranges) · [Keyboard shortcuts](#keyboard-shortcuts) · [Output files](#output-files) · [Privacy](#privacy) · [Development](#development) · [License](#license)

## Install

### Snap (recommended)

```bash
sudo snap install pdf-atelier
```

It is also in the Ubuntu App Center, for amd64 and arm64. To work with files on USB drives or external disks, allow access once:

```bash
sudo snap connect pdf-atelier:removable-media
```

### From source

Clone the repository first:

```bash
git clone https://github.com/leonardomartelotte/pdf-atelier.git && cd pdf-atelier
```

| System | Command | What it does |
|---|---|---|
| Ubuntu | `./install.sh` | Installs the dependencies with apt and adds the app to your menu |
| macOS | `./run-mac.sh` | Installs the dependencies with [Homebrew](https://brew.sh) and opens the app (meant for quick testing) |

## Tools

### Organize pages

See every page as a thumbnail, as in the image at the top. Drag to reorder, rotate, delete, or insert another PDF after the selection. **Save selection** exports only the selected pages. Every change can be undone.

### Write on PDF

<p align="center"><img src="store/screenshots/en-write.png" alt="Write on PDF: a form filled in, with a signature" width="820"></p>

Fill in form fields (text, check boxes and lists), click anywhere on the page to type, and add images. Font size and color are adjustable, and items can be moved, resized or deleted.

### Sign

<p align="center"><img src="store/screenshots/en-sign.png" alt="Signature menu with a saved signature, and the signature placed on the page" width="820"></p>

In Write on PDF, the **Signature** button keeps your signatures ready to reuse with a click. Draw one with a mouse, pen or finger, or import a photo or scan: a paper background becomes transparent.

<p align="center"><img src="store/screenshots/en-signature-pad.png" alt="Box for drawing a signature" width="520"></p>

> This places an image of your signature on the page. It is not a certificate-based digital signature.

<table>
<tr>
<td width="50%" valign="top">

### Merge

<a href="store/screenshots/en-merge.png"><img src="store/screenshots/en-merge.png" alt="Merge"></a>

Combine several PDFs into one. Use ↑ and ↓ to set the order.

</td>
<td width="50%" valign="top">

### Split

<a href="store/screenshots/en-split.png"><img src="store/screenshots/en-split.png" alt="Split"></a>

Save one page per file, or set custom ranges. Separate the files with `;`.

</td>
</tr>
<tr>
<td width="50%" valign="top">

### Compress

<a href="store/screenshots/en-compress.png"><img src="store/screenshots/en-compress.png" alt="Compress"></a>

Three ready-made levels, or **Custom** to set image resolution, JPEG quality and grayscale. It can also optimize for the web and remove metadata and bookmarks. If the result would be larger, no file is created.

</td>
<td width="50%" valign="top">

### Extract pages

<a href="store/screenshots/en-extract.png"><img src="store/screenshots/en-extract.png" alt="Extract pages"></a>

Create a PDF with only the pages you choose, in the order you type them.

</td>
</tr>
<tr>
<td width="50%" valign="top">

### Delete pages

<a href="store/screenshots/en-delete.png"><img src="store/screenshots/en-delete.png" alt="Delete pages"></a>

Remove the pages you choose and keep the rest.

</td>
<td width="50%" valign="top">

### Rotate

<a href="store/screenshots/en-rotate.png"><img src="store/screenshots/en-rotate.png" alt="Rotate"></a>

Turn every page, or only some, by 90°, 180° or 270°.

</td>
</tr>
<tr>
<td width="50%" valign="top">

### Protect

<a href="store/screenshots/en-protect.png"><img src="store/screenshots/en-protect.png" alt="Protect"></a>

Add a password with AES-256 encryption. Keep it safe: it cannot be recovered.

</td>
<td width="50%" valign="top">

### Unlock

<a href="store/screenshots/en-unlock.png"><img src="store/screenshots/en-unlock.png" alt="Unlock"></a>

Remove the password from a PDF. You need to know the current one.

</td>
</tr>
<tr>
<td width="50%" valign="top">

### PDF to images

<a href="store/screenshots/en-to-images.png"><img src="store/screenshots/en-to-images.png" alt="PDF to images"></a>

Turn each page into a PNG or JPEG at 72, 150 or 300 dpi.

</td>
<td width="50%" valign="top">

### Images to PDF

<a href="store/screenshots/en-from-images.png"><img src="store/screenshots/en-from-images.png" alt="Images to PDF"></a>

Combine PNG, JPEG, WebP and BMP images into a PDF, one per page.

</td>
</tr>
<tr>
<td width="50%" valign="top">

### Page numbers

<a href="store/screenshots/en-numbers.png"><img src="store/screenshots/en-numbers.png" alt="Page numbers"></a>

Six positions and three formats (`1`, `1 / 10`, `Page 1`). Choose the first number and which pages get one.

</td>
<td width="50%" valign="top">

### Watermark

<a href="store/screenshots/en-watermark.png"><img src="store/screenshots/en-watermark.png" alt="Watermark"></a>

Print translucent text across the pages, diagonal or horizontal, with your choice of color and opacity.

</td>
</tr>
<tr>
<td width="50%" valign="top">

### Recognize text (OCR)

<a href="store/screenshots/en-ocr.png"><img src="store/screenshots/en-ocr.png" alt="Recognize text (OCR)"></a>

Make a scanned PDF searchable, in English, Portuguese or both, without changing how it looks. Pages that already have text are skipped.

</td>
</tr>
</table>

## Page ranges

| You type | You get |
|---|---|
| `1-3,5` | Pages 1, 2, 3 and 5 |
| `8-` | From page 8 to the end |
| `-4` | From the start to page 4 |
| `5-1` | Pages 5 to 1, in reverse order (in Extract and Split) |
| `1-3;4-6;7-` | Three files (in Split) |

## Keyboard shortcuts

| Where | Keys | Action |
|---|---|---|
| Organize and Write | <kbd>Ctrl</kbd>+<kbd>Z</kbd> | Undo |
| Organize and Write | <kbd>Ctrl</kbd>+<kbd>Shift</kbd>+<kbd>Z</kbd> or <kbd>Ctrl</kbd>+<kbd>Y</kbd> | Redo |
| Organize and Write | <kbd>Delete</kbd> | Delete the selection |
| Organize | <kbd>Ctrl</kbd> or <kbd>Shift</kbd> + click | Select several pages |
| Organize | <kbd>Alt</kbd>+<kbd>←</kbd> / <kbd>→</kbd> | Move the selected pages |
| Write | Arrow keys | Nudge the selected item |
| Write | <kbd>Tab</kbd> / <kbd>Shift</kbd>+<kbd>Tab</kbd> | Next or previous text field, while typing in one |
| Write | <kbd>Esc</kbd> | Finish typing, or clear the selection |

## Output files

Results go next to the original unless you choose another folder with the **Save next to the original** button. The name says what was done, such as `Report-compressed.pdf` or `Report-numbered.pdf`. To pick another one, type it in the name field before running; with several files in a tool that handles them one by one, each keeps its own name. If that name is taken, a number is added, so nothing is overwritten.

## Privacy

PDF Atelier does not collect or send any data. Signatures you save stay on your computer, in the app's own folder, and can be removed at any time from the Signature menu.

## Development

The whole app is one Python file, [`pdf_atelier.py`](pdf_atelier.py), built with GTK 4.

| Component | Used for |
|---|---|
| [pypdf](https://github.com/py-pdf/pypdf) and cryptography | Reading, writing and encrypting PDFs |
| [Ghostscript](https://ghostscript.com) | Compression |
| [Poppler](https://poppler.freedesktop.org) | Page previews, PDF to images |
| [Tesseract](https://github.com/tesseract-ocr/tesseract) | Text recognition |
| [Pillow](https://python-pillow.org) | Images to PDF, imported signatures |

With the dependencies installed, run the app, choosing the language if you like (`en` or `pt`):

```bash
PDF_ATELIER_LANG=en python3 pdf_atelier.py
```

Run the tests, which open the window and exercise every tool:

```bash
mkdir -p /tmp/atelier && python3 tests/smoke.py pdf_atelier.py /tmp/atelier
```

Build the snap:

```bash
snapcraft pack
```

Each push to `main` builds the snap for amd64 and arm64, tests it under strict confinement and uploads it to the `edge` channel. The release steps are in [STORE.md](STORE.md) (in Portuguese).

Found a bug or have an idea? [Open an issue](https://github.com/leonardomartelotte/pdf-atelier/issues).

## License

[MIT](LICENSE) © Leonardo Martelotte.

The snap bundles Ghostscript (AGPL-3.0), Poppler (GPL) and Tesseract (Apache-2.0), which run as separate programs.
