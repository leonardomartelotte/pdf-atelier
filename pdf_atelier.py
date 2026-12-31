#!/usr/bin/env python3
"""PDF Atelier – ferramentas de PDF (GTK4). Interface em português e inglês."""
import copy, io, math, os, re, shutil, subprocess, sys, threading
from collections import OrderedDict
VERSION = "1.3.0"

# ───────────── idioma (pt / en) ─────────────
def _detect():
    for v in ("PDF_ATELIER_LANG", "LC_ALL", "LC_MESSAGES", "LANGUAGE", "LANG"):
        x = os.environ.get(v, "")
        if x: return "pt" if x.lower().startswith("pt") else "en"
    return "en"
LANG = _detect()

EN = {
 "Agrupar": "Merge", "Dividir": "Split", "Comprimir": "Compress", "Extrair páginas": "Extract pages",
 "Remover páginas": "Delete pages", "Girar": "Rotate", "Proteger": "Protect", "Desbloquear": "Unlock",
 "PDF em imagens": "PDF to images", "Imagens em PDF": "Images to PDF",
 "Une vários PDFs em um só. Use ↑ e ↓ para definir a ordem.": "Combine several PDFs into one. Use ↑ and ↓ to set the order.",
 "Separa um PDF em vários arquivos.": "Split a PDF into several files.",
 "Reduz o tamanho do arquivo.": "Make the file smaller.",
 "Cria um PDF só com as páginas escolhidas.": "Create a PDF with only the pages you choose.",
 "Apaga as páginas escolhidas.": "Remove the pages you choose.",
 "Gira todas as páginas ou só as que você indicar.": "Rotate every page or only the ones you pick.",
 "Adiciona senha ao PDF (AES-256).": "Add a password to the PDF (AES-256).",
 "Remove a senha de um PDF.": "Remove a PDF's password.",
 "Converte cada página em uma imagem.": "Turn each page into an image.",
 "Junta imagens em um PDF, uma por página.": "Combine images into a PDF, one per page.",
 "Como dividir": "How to split", "Uma página por arquivo": "One page per file", "Por intervalos": "By ranges",
 "Intervalos (separe os arquivos com ;)": "Ranges (separate files with ;)",
 "Nível": "Level", "Máxima (menor arquivo)": "Maximum (smallest file)", "Equilibrada": "Balanced",
 "Alta qualidade": "High quality", "Personalizada": "Custom",
 "Resolução das imagens": "Image resolution", "Manter original": "Keep original",
 "Qualidade JPEG (menor = arquivo menor)": "JPEG quality (lower = smaller file)",
 "Converter para tons de cinza": "Convert to grayscale", "Otimizar para visualização na web": "Optimize for web viewing",
 "Remover metadados e marcadores": "Remove metadata and bookmarks",
 "Páginas (ex.: 1-3,5,8-)": "Pages (e.g. 1-3,5,8-)", "Páginas (vazio = todas)": "Pages (empty = all)",
 "Ângulo": "Angle", "Senha": "Password", "Senha atual": "Current password", "Formato": "Format", "Resolução": "Resolution",
 "Solte os arquivos aqui ou": "Drop files here or", "Escolher arquivos": "Choose files",
 "Nenhum arquivo ainda": "No files yet", "Salvar ao lado do original": "Save next to the original",
 "Pasta: {name}": "Folder: {name}", "Executar": "Run", "Arquivos compatíveis": "Supported files",
 "Abrir": "Open", "Cancelar": "Cancel", "Pasta de destino": "Output folder", "Escolher": "Choose",
 "Adicione ao menos um arquivo.": "Add at least one file.", "Escolha uma pasta de destino.": "Choose an output folder.",
 "Sem permissão para ler o arquivo.": "No permission to read the file.", "Processando…": "Working…", "Erro: {msg}": "Error: {msg}",
 "Criado {name}": "Created {name}", "{n} arquivos criados": "{n} files created", "Pronto": "Done",
 "{a} para {b} (-{pct}%)": "{a} to {b} (-{pct}%)",
 "{name} já está otimizado (o resultado ficaria maior)": "{name} is already optimized (the result would be larger)",
 "Imagens salvas em {name}": "Images saved in {name}",
 "Informe as páginas, por exemplo 1-3,5": "Enter the pages, e.g. 1-3,5",
 "Página {p} fora do intervalo (1 a {n})": "Page {p} is out of range (1 to {n})",
 "Informe os intervalos, por exemplo 1-3;4-6": "Enter the ranges, e.g. 1-3;4-6",
 "Nenhuma página restaria no arquivo": "No pages would be left in the file",
 "Ghostscript não encontrado. Instale o pacote ghostscript.": "Ghostscript not found. Please install the ghostscript package.",
 "Poppler não encontrado. Instale o pacote poppler-utils.": "Poppler not found. Please install the poppler-utils package.",
 "Ghostscript falhou: {msg}": "Ghostscript failed: {msg}", "Defina uma senha": "Enter a password",
 "Senha incorreta para {name}": "Wrong password for {name}",
 "Escrever no PDF": "Write on PDF",
 "Preencha formulários, escreva em qualquer lugar e adicione imagens.": "Fill in forms, type anywhere and add images.",
 "Solte um PDF aqui ou": "Drop a PDF here or", "Escolher PDF": "Choose PDF", "Abrir outro": "Open another",
 "Clique na página para escrever. Arraste para mover.": "Click the page to type. Drag to move.",
 "Página anterior": "Previous page", "Próxima página": "Next page", "Diminuir zoom": "Zoom out", "Aumentar zoom": "Zoom in",
 "Adicionar imagem": "Add image", "Imagem": "Image", "Tamanho da letra": "Font size", "Cor da letra": "Text color",
 "Preto": "Black", "Azul": "Blue", "Vermelho": "Red", "Apagar": "Delete", "Salvar PDF": "Save PDF",
 "Apagar o texto ou a imagem selecionada": "Delete the selected text or image",
 "Escreva algo ou adicione uma imagem antes de salvar.": "Type something or add an image before saving.",
 "Este PDF tem senha. Use Desbloquear primeiro.": "This PDF has a password. Use Unlock first.",
 "Abra um PDF primeiro.": "Open a PDF first.",
 "Descartar as alterações?": "Discard your changes?",
 "As alterações neste PDF ainda não foram salvas.": "The changes to this PDF have not been saved yet.",
 "Desfazer": "Undo", "Refazer": "Redo",
 "Numerar páginas": "Page numbers", "Escreve o número em cada página.": "Print a number on every page.",
 "Posição": "Position", "Embaixo, no centro": "Bottom center", "Embaixo, à direita": "Bottom right",
 "Embaixo, à esquerda": "Bottom left", "No alto, no centro": "Top center", "No alto, à direita": "Top right",
 "No alto, à esquerda": "Top left", "Página 1": "Page 1", "Página {n}": "Page {n}",
 "Começar em (vazio = 1)": "Start at (empty = 1)", "O número inicial deve ser inteiro.": "The starting number must be a whole number.",
 "Marca d'água": "Watermark", "Escreve um texto translúcido sobre as páginas.": "Print translucent text across the pages.",
 "Texto": "Text", "CONFIDENCIAL": "CONFIDENTIAL", "Direção": "Direction", "Diagonal": "Diagonal", "Horizontal": "Horizontal",
 "Cor": "Color", "Cinza": "Gray", "Opacidade (%)": "Opacity (%)", "Escreva o texto da marca d'água.": "Enter the watermark text.",
 "Reconhecer texto": "Recognize text",
 "Deixa um PDF escaneado pesquisável (OCR), sem mudar a aparência.": "Make a scanned PDF searchable (OCR) without changing how it looks.",
 "Idioma do documento": "Document language", "Português e inglês": "Portuguese and English", "Português": "Portuguese", "Inglês": "English",
 "Tesseract não encontrado. Instale o pacote tesseract-ocr.": "Tesseract not found. Please install the tesseract-ocr package.",
 "Tesseract falhou: {msg}": "Tesseract failed: {msg}", "Lendo a página {p} de {n}…": "Reading page {p} of {n}…",
 "{name} já tem texto pesquisável": "{name} already has searchable text",
 "Organizar páginas": "Organize pages",
 "Veja as páginas e mude a ordem, gire, apague ou junte outro PDF.": "See the pages and reorder, rotate, delete or add another PDF.",
 "Arraste para mudar a ordem. Use Ctrl ou Shift para selecionar várias.": "Drag to reorder. Use Ctrl or Shift to select several.",
 "Mover para cima": "Move up", "Mover para baixo": "Move down", "Tirar da lista": "Remove from the list",
 "Mover para trás": "Move back", "Mover para a frente": "Move forward",
 "Girar para a esquerda": "Rotate left", "Girar para a direita": "Rotate right",
 "Inserir PDF": "Insert PDF", "Inserir as páginas de outro PDF depois da seleção": "Insert another PDF's pages after the selection",
 "Apagar as páginas selecionadas": "Delete the selected pages", "Salvar seleção": "Save selection",
 "Salvar só as páginas selecionadas em um PDF novo": "Save only the selected pages as a new PDF",
 "{n} páginas": "{n} pages", "{k} de {n}": "{k} of {n}",
 "Mude algo antes de salvar.": "Change something before saving.",
 "Assinatura": "Signature", "Usar ou criar uma assinatura": "Use or create a signature", "Usar esta assinatura": "Use this signature",
 "Desenhar assinatura": "Draw signature", "Importar imagem": "Import image", "Remover esta assinatura": "Remove this signature",
 "Nenhuma assinatura salva": "No saved signatures", "Assine no quadro com o mouse, a caneta ou o dedo.": "Sign in the box with a mouse, pen or finger.",
 "Limpar": "Clear", "Salvar assinatura": "Save signature", "Não encontrei uma assinatura nesta imagem.": "Could not find a signature in this image.",
 "Descartar": "Discard", "(vazio)": "(empty)",
 "Nome do arquivo": "File name", "Nome base dos arquivos": "Base file name", "Nome da pasta": "Folder name",
 "Opcional": "Optional", "Opcional. Automático: {name}": "Optional. Default: {name}",
 "Com vários arquivos, cada um usa o próprio nome": "With several files, each one keeps its own name",
 "O nome não pode ter barras nem ser só pontos.": "The name cannot contain slashes or be only dots.",
}
def _(s): return s if LANG == "pt" else EN.get(s, s)
def _f(s, **k): return _(s).format(**k)

if "--version" in sys.argv:
    print("PDF Atelier", VERSION); sys.exit(0)

import gi
gi.require_version("Gtk", "4.0"); gi.require_version("PangoCairo", "1.0")
from gi.repository import Gtk, Gdk, Gio, GLib, GObject, Pango, PangoCairo
import cairo
from pypdf import PdfReader, PdfWriter
from pypdf.generic import (ArrayObject, BooleanObject, DecodedStreamObject, DictionaryObject, FloatObject, NameObject, TextStringObject)

APP = "PDF Atelier"

# ───────────── utilidades ─────────────
def hum(n):
    for u in ("B", "KB", "MB", "GB"):
        if n < 1024 or u == "GB":
            return f"{n:.0f} {u}" if u == "B" else f"{n:.1f} {u}"
        n /= 1024

def stem(f): return os.path.splitext(os.path.basename(f))[0]

def uniq(od, name):
    p = os.path.join(od, name); b, e = (p, "") if os.path.isdir(p) else os.path.splitext(p); i = 2
    while os.path.exists(p):
        p = f"{b}-{i}{e}"; i += 1
    return p

# nome automático (sem extensão) de cada ferramenta que parte de um único original: nome dele + este sufixo
SUFFIX = {"Comprimir": ("compressed",) * 2, "Extrair páginas": ("extracted",) * 2, "Remover páginas": ("edited",) * 2,
          "Girar": ("rotated",) * 2, "Proteger": ("protected",) * 2, "Desbloquear": ("unlocked",) * 2,
          "PDF em imagens": ("images",) * 2, "Numerar páginas": ("numerado", "numbered"), "Marca d'água": ("marcado", "watermarked"),
          "Reconhecer texto": ("pesquisavel", "searchable"),
          "Escrever no PDF": ("preenchido", "filled"), "Organizar páginas": ("organizado", "organized"), "seleção": ("selecao", "selection")}

def auto_name(tool, f=None):
    if tool == "Agrupar": return "unido" if LANG == "pt" else "merged"
    if tool == "Imagens em PDF": return "images"
    if tool == "Dividir": return stem(f)  # vira a base de nome-parte1, nome-parte2…
    return f"{stem(f)}-{SUFFIX[tool][LANG != 'pt']}"

def out_name(o, tool, f=None):
    """O nome escolhido pela pessoa ou, se ela não escolheu, o automático."""
    return o.get("nome") or auto_name(tool, f)

def clean_name(s):
    """Nome digitado, sem espaços nas pontas e sem o .pdf; vazio quer dizer automático."""
    s = s.strip()
    if s.lower().endswith(".pdf"): s = s[:-4].rstrip()
    if "/" in s or "\0" in s or s in (".", ".."): raise ValueError(_("O nome não pode ter barras nem ser só pontos."))
    return s

def save(w, p):
    with open(p, "wb") as fh: w.write(fh)

def open_pdf(path):
    r = PdfReader(path)
    if r.is_encrypted and r.decrypt("") == 0: raise ValueError(_("Este PDF tem senha. Use Desbloquear primeiro."))
    return r

def parse_ranges(s, n):
    pages = []
    for part in s.replace(" ", "").split(","):
        if not part: continue
        if "-" in part:
            a, b = part.split("-"); a = int(a or 1); b = int(b or n)
            pages += range(a, b + 1) if a <= b else range(a, b - 1, -1)
        else:
            pages.append(int(part))
    if not pages: raise ValueError(_("Informe as páginas, por exemplo 1-3,5"))
    for p in pages:
        if p < 1 or p > n: raise ValueError(_f("Página {p} fora do intervalo (1 a {n})", p=p, n=n))
    return [p - 1 for p in pages]

# ───────────── operações (as chaves das opções ficam em português; só o texto exibido é traduzido) ─────────────
def merge(fs, o, od):
    w = PdfWriter()
    for f in fs: w.append(f)
    p = uniq(od, out_name(o, "Agrupar") + ".pdf"); save(w, p)
    return _f("Criado {name}", name=os.path.basename(p))

def split(fs, o, od):
    n = 0
    for f in fs:
        r = PdfReader(f); N = len(r.pages)
        if o["modo"].startswith("Uma"):
            groups = [[i] for i in range(N)]
        else:
            groups = [parse_ranges(g, N) for g in o["intervalos"].split(";") if g.strip()]
            if not groups: raise ValueError(_("Informe os intervalos, por exemplo 1-3;4-6"))
        for k, g in enumerate(groups, 1):
            arrange([(f, i, 0) for i in g], uniq(od, f"{out_name(o, 'Dividir', f)}-{'parte' if LANG == 'pt' else 'part'}{k}.pdf"), {f: r}); n += 1
    return _f("{n} arquivos criados", n=n)

def pick(keep):
    tool = "Extrair páginas" if keep else "Remover páginas"
    def run(fs, o, od):
        for f in fs:
            r = PdfReader(f); N = len(r.pages); sel = parse_ranges(o["paginas"], N)
            idx = sel if keep else [i for i in range(N) if i not in set(sel)]
            if not idx: raise ValueError(_("Nenhuma página restaria no arquivo"))
            arrange([(f, i, 0) for i in idx], uniq(od, out_name(o, tool, f) + ".pdf"), {f: r})
        return _("Pronto")
    return run

def rotate(fs, o, od):
    a = int(o["angulo"].rstrip("°"))
    for f in fs:
        r = PdfReader(f); N = len(r.pages)
        sel = set(parse_ranges(o["paginas"], N)) if o["paginas"].strip() else set(range(N))
        arrange([(f, i, a if i in sel else 0) for i in range(N)], uniq(od, out_name(o, "Girar", f) + ".pdf"), {f: r})
    return _("Pronto")

Q = {"Máxima (menor arquivo)": "/screen", "Equilibrada": "/ebook", "Alta qualidade": "/printer", "Personalizada": None}
def compress(fs, o, od):
    if not shutil.which("gs"): raise RuntimeError(_("Ghostscript não encontrado. Instale o pacote ghostscript."))
    out = []
    for f in fs:
        p = uniq(od, out_name(o, "Comprimir", f) + ".pdf")
        a = ["gs", "-sDEVICE=pdfwrite", "-dCompatibilityLevel=1.5", "-dNOPAUSE", "-dBATCH", "-dQUIET",
             f"-dFastWebView={'true' if o['web'] else 'false'}"]
        gp = p.replace("%", "%%")  # o Ghostscript interpreta % no nome de saída
        tail = [f"-sOutputFile={gp}", f]
        if o["nivel"] != "Personalizada":
            a.append(f"-dPDFSETTINGS={Q[o['nivel']]}")
        else:
            down = not o["dpi"].startswith("Manter"); d = int(o["dpi"].split()[0]) if down else 0
            for t in ("Color", "Gray", "Mono"):
                a += [f"-dDownsample{t}Images={'true' if down else 'false'}", f"-d{t}ImageDownsampleType=/Bicubic"]
                if down: a.append(f"-d{t}ImageResolution={max(300, 2 * d) if t == 'Mono' else d}")
            a += ["-dAutoFilterColorImages=false", "-dAutoFilterGrayImages=false",
                  "-dColorImageFilter=/DCTEncode", "-dGrayImageFilter=/DCTEncode"]
            if o["cinza"]: a += ["-sColorConversionStrategy=Gray", "-dProcessColorModel=/DeviceGray"]
            qf = min(2.4, 0.15 + (100 - o["qual"]) * 0.0185)
            ps = (f"<< /ColorImageDict << /QFactor {qf:.2f} /Blend 1 /HSamples [2 1 1 2] /VSamples [2 1 1 2] >> "
                  f"/GrayImageDict << /QFactor {qf:.2f} /Blend 1 /HSamples [1 1 1 1] /VSamples [1 1 1 1] >> >> setdistillerparams")
            tail = [f"-sOutputFile={gp}", "-c", ps, "-f", f]
        r = subprocess.run(a + tail, capture_output=True, text=True)
        if r.returncode: raise RuntimeError(_f("Ghostscript falhou: {msg}", msg=(r.stderr or r.stdout)[-300:]))
        if o["meta"]:
            rd = PdfReader(p); w = PdfWriter()
            for pg in rd.pages: w.add_page(pg)
            save(w, p + ".tmp"); os.replace(p + ".tmp", p)
        x, y = os.path.getsize(f), os.path.getsize(p)
        if y >= x:
            os.remove(p); out.append(_f("{name} já está otimizado (o resultado ficaria maior)", name=os.path.basename(f)))
        else:
            out.append(_f("{a} para {b} (-{pct}%)", a=hum(x), b=hum(y), pct=100 - y * 100 // x))
    return "; ".join(out)

def protect(fs, o, od):
    if not o["senha"]: raise ValueError(_("Defina uma senha"))
    for f in fs:
        w = PdfWriter(); w.append(f); w.encrypt(o["senha"], algorithm="AES-256")
        save(w, uniq(od, out_name(o, "Proteger", f) + ".pdf"))
    return _("Pronto")

def unlock(fs, o, od):
    for f in fs:
        r = PdfReader(f)
        if r.is_encrypted and r.decrypt(o["senha"]) == 0:
            raise ValueError(_f("Senha incorreta para {name}", name=os.path.basename(f)))
        arrange([(f, i, 0) for i in range(len(r.pages))], uniq(od, out_name(o, "Desbloquear", f) + ".pdf"), {f: r})
    return _("Pronto")

def to_images(fs, o, od):
    if not shutil.which("pdftoppm"): raise RuntimeError(_("Poppler não encontrado. Instale o pacote poppler-utils."))
    for f in fs:
        d = uniq(od, out_name(o, "PDF em imagens", f)); os.makedirs(d)
        subprocess.run(["pdftoppm", "-r", o["dpi"].split()[0], "-" + o["fmt"], f, os.path.join(d, "page")], check=True)
    return _f("Imagens salvas em {name}", name=os.path.basename(d))

def from_images(fs, o, od):
    from PIL import Image
    ims = [Image.open(f).convert("RGB") for f in fs]
    p = uniq(od, out_name(o, "Imagens em PDF") + ".pdf"); ims[0].save(p, save_all=True, append_images=ims[1:])
    return _f("Criado {name}", name=os.path.basename(p))

def pages_or_all(o, n): return sorted(set(parse_ranges(o["paginas"], n))) if o["paginas"].strip() else list(range(n))

def number(fs, o, od):
    try: first = int(o["inicio"].strip() or 1)
    except ValueError: raise ValueError(_("O número inicial deve ser inteiro."))
    top, side = o["posicao"].startswith("No alto"), o["posicao"].split()[-1]
    for f in fs:
        r = open_pdf(f); sel = pages_or_all(o, len(r.pages)); last = first + len(sel) - 1
        def drawer(k):
            text = {"1": f"{k}", "1 / 10": f"{k} / {last}"}.get(o["formato"]) or _f("Página {n}", n=k)
            def draw(cr, w, h):
                l = text_layout(cr, text, 10); tw, th = layout_size(l); gap = min(28, w / 12, h / 12)
                x = {"centro": (w - tw) / 2, "direita": w - tw - gap, "esquerda": gap}[side]
                cr.move_to(x, gap - th / 2 if top else h - gap - th / 2); PangoCairo.show_layout(cr, l)
            return draw
        stamp(r, {i: drawer(first + k) for k, i in enumerate(sel)}, uniq(od, out_name(o, "Numerar páginas", f) + ".pdf"))
    return _("Pronto")

INKS = {"Cinza": (0.45, 0.45, 0.45), "Preto": (0, 0, 0), "Azul": (0.05, 0.2, 0.7), "Vermelho": (0.8, 0.05, 0.05)}
def watermark(fs, o, od):
    text = o["texto"].strip()
    if not text: raise ValueError(_("Escreva o texto da marca d'água."))
    def draw(cr, w, h):
        diag = o["direcao"] == "Diagonal"; tw, th = layout_size(text_layout(cr, text, 100))
        size = 100 * min((math.hypot(w, h) if diag else w) * 0.72 / tw, min(w, h) * 0.3 / th)
        l = text_layout(cr, text, size); tw, th = layout_size(l)
        cr.translate(w / 2, h / 2)
        if diag: cr.rotate(-math.atan2(h, w))
        cr.set_source_rgba(*INKS[o["cor"]], o["opacidade"] / 100); cr.move_to(-tw / 2, -th / 2); PangoCairo.show_layout(cr, l)
    for f in fs:
        r = open_pdf(f)
        stamp(r, {i: draw for i in pages_or_all(o, len(r.pages))}, uniq(od, out_name(o, "Marca d'água", f) + ".pdf"))
    return _("Pronto")

OCR = {"Português e inglês": "por+eng", "Português": "por", "Inglês": "eng"}
def ocr(fs, o, od):
    """Põe uma camada de texto invisível sobre as páginas que são só imagem; o resto do arquivo não muda."""
    if not shutil.which("tesseract"): raise RuntimeError(_("Tesseract não encontrado. Instale o pacote tesseract-ocr."))
    if not shutil.which("pdftoppm"): raise RuntimeError(_("Poppler não encontrado. Instale o pacote poppler-utils."))
    out = []
    for f in fs:
        r = open_pdf(f); N = len(r.pages)
        texts = subprocess.run(["pdftotext", f, "-"], capture_output=True, text=True, errors="replace").stdout.split("\f")
        # até 20 letras pode ser só um carimbo ou o número da página
        todo = [i for i in range(N) if i >= len(texts) or len("".join(texts[i].split())) < 20]
        if not todo: out.append(_f("{name} já tem texto pesquisável", name=os.path.basename(f))); continue
        w = PdfWriter(clone_from=r)
        for i in todo:
            o["say"](_f("Lendo a página {p} de {n}…", p=i + 1, n=N))
            W, H, m = geometry(w.pages[i]); ppi = max(1, int(min(300, 72 * 10000 / max(W, H))))
            t = subprocess.run(["tesseract", "stdin", "stdout", "-l", OCR[o["idioma"]], "--dpi", str(max(70, ppi)), "-c", "textonly_pdf=1", "pdf"],
                               input=render_png(f, i, ppi, "-gray"), capture_output=True)
            if t.returncode or not t.stdout: raise RuntimeError(_f("Tesseract falhou: {msg}", msg=t.stderr.decode(errors="replace")[-300:]))
            layer = PdfReader(io.BytesIO(t.stdout)).pages[0]
            put_form(w, w.pages[i], make_form(w, layer), m, W / float(layer.mediabox.width), H / float(layer.mediabox.height))
        p = uniq(od, out_name(o, "Reconhecer texto", f) + ".pdf"); save(w, p)
        out.append(_f("Criado {name}", name=os.path.basename(p)))
    return "; ".join(out)

PG = ("paginas", "Páginas (ex.: 1-3,5,8-)", "entry", "1-3,5")
CUSTOM = ("nivel", "Personalizada")
# nome, descrição, tipo de arquivo, campos, função, usa todos os arquivos juntos
TOOLS = [
    ("Agrupar", "Une vários PDFs em um só. Use ↑ e ↓ para definir a ordem.", "pdf", [], merge, True),
    ("Dividir", "Separa um PDF em vários arquivos.", "pdf",
     [("modo", "Como dividir", "choice", ["Uma página por arquivo", "Por intervalos"]),
      ("intervalos", "Intervalos (separe os arquivos com ;)", "entry", "1-3;4-6;7-")], split, False),
    ("Comprimir", "Reduz o tamanho do arquivo.", "pdf",
     [("nivel", "Nível", "choice", list(Q)),
      ("dpi", "Resolução das imagens", "choice",
       ["Manter original", "72 dpi", "100 dpi", "150 dpi", "200 dpi", "300 dpi"], CUSTOM),
      ("qual", "Qualidade JPEG (menor = arquivo menor)", "scale", (10, 100, 70), CUSTOM),
      ("cinza", "Converter para tons de cinza", "check", None, CUSTOM),
      ("web", "Otimizar para visualização na web", "check", None),
      ("meta", "Remover metadados e marcadores", "check", None)], compress, False),
    ("Extrair páginas", "Cria um PDF só com as páginas escolhidas.", "pdf", [PG], pick(True), False),
    ("Remover páginas", "Apaga as páginas escolhidas.", "pdf", [PG], pick(False), False),
    ("Girar", "Gira todas as páginas ou só as que você indicar.", "pdf",
     [("angulo", "Ângulo", "choice", ["90°", "180°", "270°"]),
      ("paginas", "Páginas (vazio = todas)", "entry", "")], rotate, False),
    ("Proteger", "Adiciona senha ao PDF (AES-256).", "pdf", [("senha", "Senha", "password", "")], protect, False),
    ("Desbloquear", "Remove a senha de um PDF.", "pdf", [("senha", "Senha atual", "password", "")], unlock, False),
    ("PDF em imagens", "Converte cada página em uma imagem.", "pdf",
     [("fmt", "Formato", "choice", ["png", "jpeg"]), ("dpi", "Resolução", "choice", ["72 dpi", "150 dpi", "300 dpi"])],
     to_images, False),
    ("Imagens em PDF", "Junta imagens em um PDF, uma por página.", "img", [], from_images, True),
    ("Numerar páginas", "Escreve o número em cada página.", "pdf",
     [("posicao", "Posição", "choice", ["Embaixo, no centro", "Embaixo, à direita", "Embaixo, à esquerda",
                                        "No alto, no centro", "No alto, à direita", "No alto, à esquerda"]),
      ("formato", "Formato", "choice", ["1", "1 / 10", "Página 1"]),
      ("inicio", "Começar em (vazio = 1)", "entry", "1"), ("paginas", "Páginas (vazio = todas)", "entry", "")], number, False),
    ("Marca d'água", "Escreve um texto translúcido sobre as páginas.", "pdf",
     [("texto", "Texto", "entry", "CONFIDENCIAL"), ("direcao", "Direção", "choice", ["Diagonal", "Horizontal"]),
      ("cor", "Cor", "choice", list(INKS)), ("opacidade", "Opacidade (%)", "scale", (5, 100, 20)),
      ("paginas", "Páginas (vazio = todas)", "entry", "")], watermark, False),
    ("Reconhecer texto", "Deixa um PDF escaneado pesquisável (OCR), sem mudar a aparência.", "pdf",
     [("idioma", "Idioma do documento", "choice", list(OCR))], ocr, False),
]
WRITE, ORGANIZE = len(TOOLS), len(TOOLS) + 1  # posições no menu das ferramentas que têm tela própria
EXT = {"pdf": (".pdf",), "img": (".png", ".jpg", ".jpeg", ".webp", ".bmp")}

# ───────────── escrever no PDF: modelo ─────────────
# Posições dos itens em pontos, a partir do canto superior esquerdo da página como ela aparece na tela (já girada).
COLORS = {"Preto": (0, 0, 0), "Azul": (0.05, 0.2, 0.7), "Vermelho": (0.8, 0.05, 0.05)}

def dget(o, k):
    v = o.get(k)
    return None if v is None else v.get_object()

def inherited(o, k):
    """Valor de k no objeto ou no ancestral mais próximo (campos e páginas herdam atributos)."""
    for _i in range(32):
        if o is None: return None
        v = dget(o, k)
        if v is not None: return v
        o = dget(o, "/Parent")

def holder(widget):
    """Objeto do campo que guarda o valor; um campo pode ter vários widgets filhos sem nome próprio."""
    return widget if "/T" in widget or "/Parent" not in widget else dget(widget, "/Parent")

def geometry(pg):
    """Largura e altura como exibidas e a matriz que leva (x, y para cima) da tela ao espaço da página."""
    m, c = [float(v) for v in pg.mediabox], [float(v) for v in pg.cropbox]
    m, c = ([min(b[0], b[2]), min(b[1], b[3]), max(b[0], b[2]), max(b[1], b[3])] for b in (m, c))
    x0, y0, x1, y1 = max(m[0], c[0]), max(m[1], c[1]), min(m[2], c[2]), min(m[3], c[3])
    if x1 <= x0 or y1 <= y0: x0, y0, x1, y1 = m
    w, h = x1 - x0, y1 - y0
    return {0: (w, h, (1, 0, 0, 1, x0, y0)), 90: (h, w, (0, 1, -1, 0, x1, y0)),
            180: (w, h, (-1, 0, 0, -1, x1, y1)), 270: (h, w, (0, -1, 1, 0, x0, y1))}[int(pg.rotation) % 360]

def read_fields(pg, W, H, m):
    out = []
    for k, ref in enumerate(dget(pg, "/Annots") or []):
        a = ref.get_object()
        if not isinstance(a, dict) or a.get("/Subtype") != "/Widget" or int(dget(a, "/F") or 0) & 2: continue
        kind, ff = inherited(a, "/FT"), int(inherited(a, "/Ff") or 0)
        if ff & 1 or kind not in ("/Tx", "/Btn", "/Ch") or (kind == "/Btn" and ff & 1 << 16) or (kind == "/Tx" and ff & 1 << 13):
            continue
        rc = [float(v) for v in dget(a, "/Rect")]
        pts = [(m[0] * (x - m[4]) + m[1] * (y - m[5]), H - m[2] * (x - m[4]) - m[3] * (y - m[5]))
               for x, y in ((rc[0], rc[1]), (rc[2], rc[3]))]
        x, y = min(p[0] for p in pts), min(p[1] for p in pts)
        w, h = abs(pts[0][0] - pts[1][0]), abs(pts[0][1] - pts[1][1])
        if w < 2 or h < 2: continue
        hd = holder(a); ir = hd.indirect_reference; mk = dget(a, "/MK") or {}
        da = re.search(r"([\d.]+)\s+Tf", str(inherited(a, "/DA") or ""))
        f = {"annot": k, "kind": kind, "key": ir.idnum if ir else id(hd), "x": x, "y": y, "w": w, "h": h,
             "size": float(da.group(1)) if da else 0, "align": int(inherited(a, "/Q") or 0), "multi": kind == "/Tx" and bool(ff & 1 << 12),
             "comb": int(inherited(a, "/MaxLen") or 0) if ff & 1 << 24 else 0, "max": int(inherited(a, "/MaxLen") or 0),
             "bg": color(dget(mk, "/BG")), "bc": color(dget(mk, "/BC")), "rot": int(dget(mk, "/R") or 0) % 360}
        v = inherited(a, "/V")
        if kind == "/Btn":
            states = dget(dget(a, "/AP") or {}, "/N")
            f["on"] = next((str(n) for n in states if n != "/Off"), None) if isinstance(states, dict) else None
            if not f["on"]: continue
            f["radio"] = bool(ff & 1 << 15); f["value"] = f["on"] if dget(a, "/AS") == f["on"] else "/Off"
        else:
            if isinstance(v, list): v = v[0].get_object() if v else ""
            f["value"] = v.replace("\r\n", "\n").replace("\r", "\n") if isinstance(v, str) else ""
            if kind == "/Ch":
                f["opts"] = [tuple(str(x.get_object()) for x in o[:2]) if isinstance(o, list) else (str(o), str(o))
                             for o in (q.get_object() for q in inherited(a, "/Opt") or [])]
        out.append(f)
    return out

def color(c):
    c = [float(v) for v in c or []]
    if len(c) == 1: return (c[0],) * 3
    if len(c) == 3: return tuple(c)
    if len(c) == 4: return tuple((1 - v) * (1 - c[3]) for v in c[:3])

class Doc:
    def __init__(s, path):
        s.path = path; r = open_pdf(path)
        s.pages = []; s.values = {}
        for pg in r.pages:
            W, H, m = geometry(pg); fs = read_fields(pg, W, H, m)
            s.pages.append({"w": W, "h": H, "m": m, "fields": fs, "items": []})
            for f in fs:
                if f["value"] != "/Off" or f["key"] not in s.values: s.values[f["key"]] = f["value"]
        s.original = dict(s.values)
    def changed(s, f): return s.values[f["key"]] != s.original[f["key"]]
    def has_work(s): return s.values != s.original or any(p["items"] for p in s.pages)

def text_layout(cr, text, size, width=None, align=0):
    l = PangoCairo.create_layout(cr); fo = cairo.FontOptions()
    fo.set_hint_metrics(cairo.HINT_METRICS_OFF); fo.set_hint_style(cairo.HINT_STYLE_NONE)
    PangoCairo.context_set_font_options(l.get_context(), fo); l.get_context().set_round_glyph_positions(False)
    d = Pango.FontDescription("Sans"); d.set_absolute_size(size * Pango.SCALE); l.set_font_description(d)
    l.set_text(text, -1)
    if width: l.set_width(int(width * Pango.SCALE)); l.set_wrap(Pango.WrapMode.WORD_CHAR)
    l.set_alignment((Pango.Alignment.LEFT, Pango.Alignment.CENTER, Pango.Alignment.RIGHT)[align if align in (1, 2) else 0])
    return l

def layout_size(l): e = l.get_extents()[1]; return e.width / Pango.SCALE, e.height / Pango.SCALE

def item_size(it):
    if it["kind"] == "image": return it["w"], it["h"]
    return layout_size(text_layout(cairo.Context(cairo.ImageSurface(cairo.FORMAT_A8, 1, 1)), it["text"] or " ", it["size"]))

def draw_item(cr, it):
    cr.save(); cr.translate(it["x"], it["y"])
    if it["kind"] == "image":
        im = it["surf"]; cr.scale(it["w"] / im.get_width(), it["h"] / im.get_height())
        cr.set_source_surface(im, 0, 0); cr.paint()
    else:
        cr.set_source_rgb(*it["color"]); PangoCairo.show_layout(cr, text_layout(cr, it["text"], it["size"]))
    cr.restore()

def field_size(f): return f["size"] or (min(12, f["h"] * 0.5) if f["multi"] else max(4, min(12, f["h"] * 0.65)))

def draw_field(cr, f, value, preview=False):
    """Desenha o campo com a origem no canto superior esquerdo; a mesma função serve para a tela e para o arquivo."""
    w, h = f["w"], f["h"]; cr.save(); cr.rectangle(0, 0, w, h); cr.clip()
    bg = f["bg"] or ((1, 1, 1) if preview else None)
    if bg: cr.set_source_rgb(*bg); cr.paint()
    if f["bc"]: cr.set_source_rgb(*f["bc"]); cr.set_line_width(1); cr.rectangle(0.5, 0.5, w - 1, h - 1); cr.stroke()
    cr.set_source_rgb(0, 0, 0)
    if f["kind"] == "/Btn":  # só na tela: no arquivo vale a aparência original do campo
        if value == f["on"]:
            r = min(w, h)
            if f["radio"]: cr.arc(w / 2, h / 2, r * 0.25, 0, 7); cr.fill()
            else:
                cr.set_line_width(r * 0.13); cr.move_to(w / 2 - r * .28, h / 2); cr.line_to(w / 2 - r * .06, h / 2 + r * .24)
                cr.line_to(w / 2 + r * .3, h / 2 - r * .26); cr.stroke()
        cr.restore(); return
    text = dict(f["opts"]).get(value, value) if f["kind"] == "/Ch" else value
    size = field_size(f)
    if f["comb"]:
        cell = w / f["comb"]
        for i, ch in enumerate(text[:f["comb"]]):
            l = text_layout(cr, ch, size); tw, th = layout_size(l)
            cr.move_to(i * cell + (cell - tw) / 2, (h - th) / 2); PangoCairo.show_layout(cr, l)
    else:
        while True:  # tamanho automático: diminui até caber
            l = text_layout(cr, text, size, w - 4 if f["multi"] else None, f["align"]); tw, th = layout_size(l)
            if f["size"] or size <= 4 or (th <= h - 2 if f["multi"] else tw <= w - 4): break
            size -= 0.5
        x = 2 if f["multi"] else {1: (w - tw) / 2, 2: w - tw - 2}.get(f["align"], 2)
        cr.move_to(x, 2 if f["multi"] else (h - th) / 2); PangoCairo.show_layout(cr, l)
    cr.restore()

def load_image(path):
    from PIL import Image, ImageOps
    im = Image.open(path); photo = im.format in ("JPEG", "WEBP")
    im = ImageOps.exif_transpose(im); im.thumbnail((3000, 3000))
    alpha = im.mode in ("RGBA", "LA", "PA") or "transparency" in im.info
    buf = bytearray(im.convert("RGBA").convert("RGBa").tobytes("raw", "BGRa"))
    sf = cairo.ImageSurface.create_for_data(buf, cairo.FORMAT_ARGB32 if alpha else cairo.FORMAT_RGB24, *im.size)
    if photo and not alpha:  # fotos entram no PDF como JPEG, sem inflar o arquivo
        b = io.BytesIO(); im.convert("RGB").save(b, "JPEG", quality=92); sf.set_mime_data(cairo.MIME_TYPE_JPEG, b.getvalue())
    return sf

def stream(data): st = DecodedStreamObject(); st.set_data(data); return st

def make_form(w, src_pg):
    """Transforma uma página de outro PDF em um objeto que pode ser desenhado nas páginas de w."""
    N = NameObject; c = src_pg.get_contents(); form = stream(c.get_data() if c is not None else b"").flate_encode()
    form.update({N("/Type"): N("/XObject"), N("/Subtype"): N("/Form"), N("/BBox"): ArrayObject(FloatObject(v) for v in src_pg.mediabox),
                 N("/Resources"): w._add_object((inherited(src_pg, "/Resources") or DictionaryObject()).clone(w))})
    if "/Group" in src_pg: form[N("/Group")] = w._add_object(dget(src_pg, "/Group").clone(w))
    return form

def put_form(w, pg, form, m, sx=1, sy=1):
    """Desenha form por cima da página, na posição em que ela aparece na tela."""
    N = NameObject; res = DictionaryObject(); res.update(dict((inherited(pg, "/Resources") or {}).items()))
    xo = DictionaryObject(); xo.update(dict((dget(res, "/XObject") or {}).items()))
    name = "/PdfAtelier"
    while name in xo: name += "x"
    xo[N(name)] = w._add_object(form); res[N("/XObject")] = xo; pg[N("/Resources")] = res
    old = pg.get("/Contents"); real = dget(pg, "/Contents")
    body = [] if real is None else list(real) if isinstance(real, list) else [old]
    cm = " ".join(f"{v:.4f}" for v in (m[0] * sx, m[1] * sx, m[2] * sy, m[3] * sy, m[4], m[5]))
    pg[N("/Contents")] = ArrayObject([w._add_object(stream(b"q\n")), *body, w._add_object(stream(f"\nQ\nq {cm} cm {name} Do Q\n".encode()))])

def stamp(reader, draws, dest):
    """Grava em dest o PDF com o desenho de draws[i](cr, largura, altura) sobre cada página i."""
    w = PdfWriter(clone_from=reader); buf = io.BytesIO(); sf = cairo.PDFSurface(buf, 10, 10); cr = cairo.Context(sf); geo = {}
    for i, draw in draws.items():
        W, H, geo[i] = geometry(w.pages[i]); sf.set_size(W, H); cr.save(); draw(cr, W, H); cr.restore(); cr.show_page()
    sf.finish(); drawn = PdfReader(buf)
    for k, i in enumerate(draws): put_form(w, w.pages[i], make_form(w, drawn.pages[k]), geo[i])
    save(w, dest)

def arrange(pages, dest, readers=None):
    """Grava em dest as páginas (arquivo, índice, giro) na ordem dada. readers: arquivos que já estão abertos."""
    readers = dict(readers or {}); w = PdfWriter(); forms = Forms(w)
    for path, n, rot in pages:
        if path not in readers: readers[path] = open_pdf(path)
        src = readers[path].pages[n]; pg = w.add_page(src); forms.add(path, readers[path], n, src, pg)
        if rot: pg.rotate(rot)
    forms.finish(); save(w, dest)

class Forms:
    """O pypdf copia as páginas sem o formulário a que os campos pertencem, e eles deixam de ser editáveis.
    Aqui o formulário é remontado só com os campos das páginas copiadas."""
    LINKS = ("/Parent", "/Kids", "/P")
    def __init__(s, w): s.w, s.fields, s.groups, s.names, s.count, s.dr, s.need = w, ArrayObject(), {}, {}, {}, {}, False

    def add(s, path, reader, n, src, pg):
        copy_n = s.count[path, n] = s.count.get((path, n), 0) + 1  # a mesma página pode entrar mais de uma vez
        af = dget(reader.trailer["/Root"], "/AcroForm"); old, new = dget(src, "/Annots"), dget(pg, "/Annots")
        if not af or not old or len(old) != len(new): return
        N = NameObject; annots = ArrayObject(); used = False
        for a, c in zip((x.get_object() for x in old), list(new)):
            if not isinstance(a, dict) or a.get("/Subtype") != "/Widget" or inherited(a, "/FT") in (None, "/Sig"):
                annots.append(c); continue  # uma assinatura digital não vale mais depois de mexer no arquivo
            d = DictionaryObject({k: v for k, v in c.get_object().items() if k not in s.LINKS}); ref = s.w._add_object(d)
            d[N("/P")] = pg.indirect_reference; annots.append(ref); s.attach(a, d, ref, (path, copy_n), af); used = True
        if not used: return
        pg[N("/Annots")] = annots; s.need |= bool(dget(af, "/NeedAppearances") or False)
        for kind, res in (dget(af, "/DR") or {}).items():
            res = res.get_object()
            if not isinstance(res, dict): continue
            have = s.dr.setdefault(kind, DictionaryObject())
            for k, v in res.items():
                if k not in have: have[N(k)] = v.clone(s.w)

    def attach(s, a, d, ref, origin, af):
        """Liga o campo d (cópia de a) à cópia do seu grupo, criada na primeira vez, ou à raiz do formulário."""
        N = NameObject; par = dget(a, "/Parent")
        if par is None:
            for k in ("/DA", "/Q"):
                if k not in d and k in af: d[N(k)] = dget(af, k).clone(s.w)
            name = base = str(dget(a, "/T") or "campo"); i = 2
            while name in s.names: name = f"{base}-{i}"; i += 1
            s.names[name] = True; d[N("/T")] = TextStringObject(name); s.fields.append(ref); return
        r = par.indirect_reference; key = (origin, r.idnum if r else id(par))
        if key not in s.groups:
            g = DictionaryObject({N(k): v.clone(s.w, False, s.LINKS) for k, v in par.items() if k not in s.LINKS}); g[N("/Kids")] = ArrayObject()
            s.groups[key] = gr = s.w._add_object(g); s.attach(par, g, gr, origin, af)
        d[N("/Parent")] = s.groups[key]; s.groups[key].get_object()["/Kids"].append(ref)

    def finish(s):
        if not s.fields: return
        N = NameObject
        for ref in s.groups.values():  # opção marcada que ficou em uma página apagada
            g = ref.get_object()
            if g.get("/FT") == "/Btn" and "/V" in g and all(k.get_object().get("/AS") != g["/V"] for k in g["/Kids"]): g[N("/V")] = N("/Off")
        af = DictionaryObject({N("/Fields"): s.fields, N("/DR"): DictionaryObject({N(k): v for k, v in s.dr.items()})})
        if s.need: af[N("/NeedAppearances")] = BooleanObject(True)
        s.w._root_object[N("/AcroForm")] = s.w._add_object(af)

def write_pdf(doc, dest):
    """Grava em dest o PDF original mais os itens e os campos preenchidos. Os campos continuam editáveis."""
    buf = io.BytesIO(); sf = cairo.PDFSurface(buf, 10, 10); cr = cairo.Context(sf); jobs = []
    for i, p in enumerate(doc.pages):
        if p["items"]:
            sf.set_size(p["w"], p["h"])
            for it in p["items"]: draw_item(cr, it)
            cr.show_page(); jobs.append((i, None))
        for f in p["fields"]:
            if f["kind"] != "/Btn" and doc.changed(f):
                sf.set_size(f["w"], f["h"]); draw_field(cr, f, doc.values[f["key"]]); cr.show_page(); jobs.append((i, f))
    sf.finish()
    src = PdfReader(doc.path)
    if src.is_encrypted: src.decrypt("")
    w = PdfWriter(clone_from=src); drawn = PdfReader(buf) if jobs else None
    N, A, F = NameObject, ArrayObject, FloatObject
    for k, (i, f) in enumerate(jobs):
        form = make_form(w, drawn.pages[k])
        pg = w.pages[i]
        if f:
            a = dget(pg, "/Annots")[f["annot"]].get_object()
            rot = {90: (0, 1, -1, 0), 180: (-1, 0, 0, -1), 270: (0, -1, 1, 0)}.get(f["rot"])
            if rot: form[N("/Matrix")] = A(F(v) for v in (*rot, 0, 0))
            a[N("/AP")] = DictionaryObject({N("/N"): w._add_object(form)})
            hd = holder(a); hd[N("/V")] = TextStringObject(doc.values[f["key"]])
            for o in (hd, a): o.pop("/RV", None); o.pop("/I", None)
            continue
        put_form(w, pg, form, doc.pages[i]["m"])
    for i, p in enumerate(doc.pages):
        for f in p["fields"]:
            if f["kind"] == "/Btn" and doc.changed(f):
                a = dget(w.pages[i], "/Annots")[f["annot"]].get_object(); v = doc.values[f["key"]]
                a[N("/AS")] = N(v if v == f["on"] else "/Off"); holder(a)[N("/V")] = N(v)
    if doc.values != doc.original:
        af = dget(w._root_object, "/AcroForm")
        if af is not None: af.pop("/XFA", None)  # a cópia XFA ficaria com os valores antigos
    save(w, dest)

def render_png(path, n, ppi, *extra):
    r = subprocess.run(["pdftoppm", "-png", "-cropbox", *extra, "-r", f"{ppi:.2f}", "-f", str(n + 1), "-l", str(n + 1), "-singlefile", path],
                       capture_output=True)
    if r.returncode or not r.stdout: raise RuntimeError(r.stderr.decode(errors="replace")[-300:])
    return r.stdout

def render_page(path, n, ppi): return cairo.ImageSurface.create_from_png(io.BytesIO(render_png(path, n, ppi)))

# ───────────── assinaturas guardadas (só neste computador) ─────────────
def sign_dir():
    d = os.path.join(GLib.get_user_data_dir(), "pdf-atelier", "signatures"); os.makedirs(d, mode=0o700, exist_ok=True); return d

def signatures(): d = sign_dir(); return sorted(os.path.join(d, n) for n in os.listdir(d) if n.endswith(".png"))

def keep_signature(png):
    p = uniq(sign_dir(), "signature.png")
    with open(os.open(p, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600), "wb") as fh: fh.write(png)
    return p

def ink(cr, strokes, rgb, width=2.6):
    cr.set_source_rgb(*rgb); cr.set_line_width(width); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.set_line_join(cairo.LINE_JOIN_ROUND)
    for st in strokes:
        cr.move_to(*st[0]); px, py = st[0]
        for (ax, ay), (bx, by) in zip(st[1:], st[2:]):  # curvas passando pelo meio dos pontos, para suavizar o traço
            mx, my = (ax + bx) / 2, (ay + by) / 2
            cr.curve_to(px + (ax - px) * 2 / 3, py + (ay - py) * 2 / 3, mx + (ax - mx) * 2 / 3, my + (ay - my) * 2 / 3, mx, my); px, py = mx, my
        cr.line_to(*st[-1]); cr.stroke()

def strokes_png(strokes, rgb):
    xs, ys = [p[0] for st in strokes for p in st], [p[1] for st in strokes for p in st]; pad, k = 4, 4
    sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, int((max(xs) - min(xs) + 2 * pad) * k) + 1, int((max(ys) - min(ys) + 2 * pad) * k) + 1)
    cr = cairo.Context(sf); cr.scale(k, k); cr.translate(pad - min(xs), pad - min(ys)); ink(cr, strokes, rgb)
    b = io.BytesIO(); sf.write_to_png(b); return b.getvalue()

def image_signature(path):
    """Recorta a assinatura de uma imagem; se o fundo for papel, ele fica transparente."""
    from PIL import Image, ImageOps
    im = ImageOps.exif_transpose(Image.open(path)); im.thumbnail((2000, 2000)); im = im.convert("RGBA")
    if im.getchannel("A").getextrema()[0] > 250:
        g = im.convert("L"); hist = g.histogram(); half = im.width * im.height / 2; acc = paper = 0
        while acc < half: acc += hist[paper]; paper += 1  # o papel ocupa a maior parte: a mediana é o tom dele
        lo, hi = paper * 0.45, paper * 0.8
        im.putalpha(g.point([round(255 * min(1, max(0, (hi - v) / max(1, hi - lo)))) for v in range(256)]))
    box = im.getchannel("A").point(lambda v: 255 if v > 40 else 0).getbbox()
    if not box: raise ValueError(_("Não encontrei uma assinatura nesta imagem."))
    b = io.BytesIO(); im.crop(box).save(b, "PNG"); return b.getvalue()

# ───────────── estilo: branco, cinza, preto e amarelo ─────────────
CSS = """
window { background: #F4F4F2; color: #000; }
.rail { background: #000; padding: 24px 0; }
.brand { color: #fff; font-size: 26px; font-weight: 800; padding: 0 24px 28px 24px; }
button.tool { background: none; background-image: none; border: none; box-shadow: none; border-radius: 0;
              color: #A8A8A5; padding: 9px 24px; font-weight: 600; }
button.tool:hover { color: #fff; background: #1D1D1D; }
button.tool.on { color: #000; background: #FFD60A; font-weight: 800; }
.title { font-size: 44px; font-weight: 800; background-image: linear-gradient(to top, #FFD60A 36%, transparent 36%); }
.desc { color: #4A4A47; font-size: 15px; }
.lab { font-weight: 700; margin-top: 6px; }
.namelab { font-weight: 700; }
.zone { background: #fff; border: 2px dashed #767673; padding: 18px; }
.zone.hot { border-color: #000; background: #FFF1A8; }
.files { background: #fff; border: 1px solid #A0A09D; }
.files list { background: #fff; color: #000; }
.row { padding: 8px 12px; border-bottom: 1px solid #DCDCD9; }
.dim { color: #5C5C59; }
button.pick { background: #fff; background-image: none; color: #000; border: 2px solid #000; border-radius: 0; box-shadow: none;
              padding: 8px 16px; font-weight: 700; }
button.pick:hover { background: #FFF1A8; }
button.pick:disabled { background: #F4F4F2; color: #6E6E6B; border-color: #6E6E6B; }
button.go { background: #000; background-image: none; color: #FFD60A; border: none; border-radius: 0; box-shadow: none;
            padding: 14px 36px; font-size: 16px; font-weight: 800; }
button.go:hover { background: #FFD60A; color: #000; }
button.go:disabled { background: #DCDCD9; color: #4A4A47; }
entry { border: 2px solid #000; border-radius: 0; background: #fff; color: #000; caret-color: #000; box-shadow: none;
        padding: 8px 10px; min-height: 22px; }
entry:focus-within { border-color: #000; background: #FFF9D6; }
entry:disabled { background: #F4F4F2; color: #6E6E6B; border-color: #6E6E6B; }
entry placeholder { color: #6E6E6B; opacity: 1; }
dropdown > button { background: #fff; background-image: none; color: #000; border: 2px solid #000; border-radius: 0; box-shadow: none; padding: 6px 10px; }
dropdown:disabled > button { color: #6E6E6B; border-color: #6E6E6B; background: #F4F4F2; }
popover > contents, popover > arrow { background: #fff; color: #000; border: 1px solid #000; }
popover listview, popover list { background: #fff; color: #000; }
popover row:hover, popover row:selected { background: #FFF1A8; color: #000; }
.ok { color: #000; font-weight: 700; background: #FFD60A; padding: 6px 10px; }
.err { color: #fff; font-weight: 700; background: #000; padding: 6px 10px; }
scale:disabled { opacity: 0.6; }
scale value { color: #4A4A47; }
scale trough { background: #83837F; min-height: 6px; border-radius: 0; }
scale highlight { background: #000; border-radius: 0; }
scale slider { background: #FFD60A; border: 2px solid #000; border-radius: 0; min-width: 18px; min-height: 18px; box-shadow: none; }
checkbutton check { border: 2px solid #000; border-radius: 0; background: #fff; box-shadow: none; -gtk-icon-shadow: none; }
checkbutton check:checked { background: #FFD60A; color: #000; }
checkbutton:disabled label { color: #6E6E6B; }
checkbutton:disabled check { border-color: #6E6E6B; }
.board { background: #DCDCD9; border: 1px solid #A0A09D; }
button.pick.small { padding: 4px 10px; min-width: 18px; border-width: 1px; }
.row button.pick.small { font-size: 17px; font-weight: 800; padding: 2px 8px; }
spinbutton { border: 1px solid #000; border-radius: 0; background: #fff; color: #000; box-shadow: none; min-height: 0; }
spinbutton button { color: #000; }
gridview { background: #DCDCD9; color: #000; padding: 10px; }
gridview > child { background: none; border: 3px solid transparent; border-radius: 0; padding: 8px; margin: 2px; }
gridview > child:hover { background: #CFCFCC; }
gridview > child:selected { background: #FFF1A8; border-color: #000; color: #000; }
.cell { border-left: 4px solid transparent; border-right: 4px solid transparent; }
.cell.before { border-left-color: #000; }
.cell.after { border-right-color: #000; }
.pad { background: #fff; border: 2px solid #000; }
button.sign { background: #fff; background-image: none; border: 1px solid #767673; border-radius: 0; box-shadow: none; padding: 6px; }
button.sign:hover { background: #FFF1A8; }
textview.inline, textview.inline text { background: rgba(255,214,10,0.25); padding: 0; }
textview.inline.field, textview.inline.field text { background: #FFF1A8; }
"""

# ───────────── escrever no PDF: interface ─────────────
def btn(label, fn, cls=("pick",), tip=None):
    b = Gtk.Button(label=label, css_classes=list(cls), valign=Gtk.Align.CENTER); b.connect("clicked", lambda _b: fn())
    if tip: b.set_tooltip_text(tip); b.update_property([Gtk.AccessibleProperty.LABEL], [tip])
    return b

class NameRow(Gtk.Box):
    """Linha opcional para escolher o nome antes de gravar; vazia, o nome é o automático, mostrado em cinza."""
    def __init__(s, run):
        super().__init__(spacing=10)
        s.label = Gtk.Label(xalign=0, css_classes=["namelab"])
        s.entry = Gtk.Entry(hexpand=True); s.entry.connect("activate", lambda _e: run())
        s.append(s.label); s.append(s.entry); s.update("")
    def update(s, auto, label="Nome do arquivo", enabled=True):
        s.label.set_label(_(label)); s.entry.set_sensitive(enabled)
        s.entry.set_placeholder_text(_f("Opcional. Automático: {name}", name=auto) if auto else _("Opcional"))
        s.entry.update_property([Gtk.AccessibleProperty.LABEL], [_(label)])

def set_status(lab, msg, cls=None):
    for c in ("ok", "err"): lab.remove_css_class(c)
    lab.set_label(msg); lab.set_tooltip_text(msg or None)
    if cls: lab.add_css_class(cls)

class View(Gtk.Box):
    """Base das telas próprias: cabeçalho, escolha de arquivos, desfazer/refazer e gravação.
    Quem herda define state(), restore(estado, página), sync(), open(caminho) e finish()."""
    SMALL = ("pick", "small")
    def __init__(s, win, title, desc):
        super().__init__(orientation=Gtk.Orientation.VERTICAL, spacing=14, hexpand=True)
        for m in ("top", "bottom", "start", "end"): getattr(s, f"set_margin_{m}")(36)
        s.win = win; s.dirty = s.busy = False; s.hist, s.pos, s.tag, s.saved = [], 0, None, None
        s.append(Gtk.Label(label=_(title), xalign=0, halign=Gtk.Align.START, css_classes=["title"]))
        s.desc = Gtk.Label(label=_(desc), xalign=0, css_classes=["desc"], hexpand=True, ellipsize=Pango.EllipsizeMode.END)
        s.top = Gtk.Box(spacing=6); s.top.append(s.desc); s.append(s.top)
        s.zone = Gtk.Box(spacing=14, css_classes=["zone"])
        s.zone.append(Gtk.Label(label=_("Solte um PDF aqui ou"), hexpand=True, xalign=0))
        s.zone.append(btn(_("Escolher PDF"), s.choose_pdf)); s.append(s.zone)
        s.undo = btn("↶", lambda: s.step(-1), s.SMALL, _("Desfazer")); s.redo = btn("↷", lambda: s.step(1), s.SMALL, _("Refazer"))
        s.outb = btn(_("Salvar ao lado do original"), lambda: win.choose_out(None))
        s.status = Gtk.Label(hexpand=True, xalign=0, ellipsize=Pango.EllipsizeMode.END)
        s.go = btn(_("Salvar PDF"), s.save, ("go",)); s.fname = NameRow(s.save)
        k = Gtk.EventControllerKey(); k.connect("key-pressed", s.shortcut); s.add_controller(k)

    def say(s, msg, cls=None): set_status(s.status, msg, cls)

    def choose(s, title, exts, cb):
        d = Gtk.FileChooserNative.new(title, s.win, Gtk.FileChooserAction.OPEN, _("Abrir"), _("Cancelar"))
        f = Gtk.FileFilter(); f.set_name(_("Arquivos compatíveis"))
        for e in exts: f.add_pattern("*" + e); f.add_pattern("*" + e.upper())
        d.add_filter(f); d.connect("response", lambda d, r: cb(d.get_file().get_path()) if r == Gtk.ResponseType.ACCEPT else None)
        s._d = d; d.show()

    def choose_pdf(s): s.choose(_("Escolher PDF"), EXT["pdf"], s.ask_open)

    def ask_open(s, path):
        s.finish(); s.win.confirm_discard(lambda: s.open(path), [s])

    # ── desfazer e refazer: cada passo guarda o estado inteiro e a página em que a mudança aconteceu ──
    def reset(s): s.saved = s.state(); s.hist, s.pos, s.tag, s.dirty = [(s.saved, 0)], 0, None, False

    def commit(s, tag=None, page=0):
        """Registra a mudança; passos seguidos com a mesma tag (ex.: setas do teclado) viram um só."""
        st = s.state(); s.dirty = st != s.saved
        if st == s.hist[s.pos][0]: return
        del s.hist[s.pos + 1:]
        if tag and tag == s.tag: s.hist[s.pos] = (st, page)
        else: s.hist.append((st, page)); del s.hist[:-200]
        s.pos = len(s.hist) - 1; s.tag = tag; s.sync()

    def step(s, d):
        if s.busy or not s.hist: return
        s.finish(); to = s.pos + d
        if not 0 <= to < len(s.hist): return
        page = s.hist[max(s.pos, to)][1]; s.pos, s.tag = to, None; s.restore(s.hist[to][0], page)
        s.dirty = s.hist[to][0] != s.saved; s.sync()

    def sync_history(s):
        s.undo.set_sensitive(s.pos > 0); s.redo.set_sensitive(s.pos < len(s.hist) - 1)

    def shortcut(s, _c, val, _code, mods):
        if not mods & (Gdk.ModifierType.CONTROL_MASK | Gdk.ModifierType.META_MASK): return False
        k = Gdk.keyval_to_lower(val)
        if k not in (Gdk.KEY_z, Gdk.KEY_y): return False
        s.step(1 if k == Gdk.KEY_y or mods & Gdk.ModifierType.SHIFT_MASK else -1); return True

    def write(s, path, kind, make, then, whole=True):
        """Roda make(destino) em segundo plano. Sem pasta gravável, pede uma e chama then de novo."""
        if s.busy: return
        try: name = clean_name(s.fname.entry.get_text())
        except ValueError as e: return s.say(_f("Erro: {msg}", msg=e), "err")
        od = s.win.outdir or os.path.dirname(path)
        if not s.win.outdir and (od.startswith("/run/") or not os.access(od, os.W_OK)): return s.win.choose_out(None, then)
        dest = uniq(od, (name or auto_name(kind, path)) + ".pdf"); s.busy = True; s.say(_("Processando…")); s.go.set_sensitive(False)
        if whole: s.saved = s.state(); s.dirty = False
        def work():
            try: make(dest); msg, cls = _f("Criado {name}", name=os.path.basename(dest)), "ok"
            except Exception as e: msg, cls = _f("Erro: {msg}", msg=e), "err"
            GLib.idle_add(done, msg, cls)
        def done(msg, cls):
            s.busy = False; s.go.set_sensitive(True); s.say(msg, cls)
            if cls == "err" and whole: s.saved = None; s.dirty = True
            return False
        threading.Thread(target=work, daemon=True).start()

class Editor(View):
    HANDLE = 12  # px
    def __init__(s, win):
        super().__init__(win, "Escrever no PDF", "Preencha formulários, escreva em qualquer lugar e adicione imagens.")
        s.doc, s.n, s.zoom, s.img, s.token = None, 0, 1.0, None, 0
        s.sel = s.editing = s.tv = s.drag = None

        s.bar = Gtk.Box(spacing=6); small = s.SMALL
        s.prev = btn("‹", lambda: s.go_page(s.n - 1), small, _("Página anterior")); s.where = Gtk.Label(width_chars=7)
        s.next = btn("›", lambda: s.go_page(s.n + 1), small, _("Próxima página"))
        s.size = Gtk.SpinButton.new_with_range(4, 144, 1); s.size.set_value(12); s.size.set_valign(Gtk.Align.CENTER)
        s.size.set_tooltip_text(_("Tamanho da letra")); s.size.connect("value-changed", s.restyle)
        s.col = Gtk.DropDown.new_from_strings([_(c) for c in COLORS]); s.col.set_valign(Gtk.Align.CENTER)
        s.col.set_tooltip_text(_("Cor da letra")); s.col.connect("notify::selected", s.restyle)
        s.signb = btn(_("Assinatura"), s.pick_signature, small, _("Usar ou criar uma assinatura"))
        s.delb = btn(_("Apagar"), s.delete, small, _("Apagar o texto ou a imagem selecionada"))
        s.tools = [s.undo, s.redo, btn("−", lambda: s.set_zoom(s.zoom / 1.25), small, _("Diminuir zoom")),
                   btn("+", lambda: s.set_zoom(s.zoom * 1.25), small, _("Aumentar zoom"))]
        for w in s.tools: s.top.append(w)
        for w in (s.prev, s.where, s.next, Gtk.Box(hexpand=True),
                  s.signb, btn(_("Imagem"), s.choose_image, small, _("Adicionar imagem")), s.size, s.col, s.delb): s.bar.append(w)
        s.append(s.bar)

        s.area = Gtk.DrawingArea(focusable=True); s.area.set_draw_func(s.draw)
        s.fixed = Gtk.Fixed(halign=Gtk.Align.CENTER, valign=Gtk.Align.START); s.fixed.put(s.area, 0, 0)
        s.sw = Gtk.ScrolledWindow(vexpand=True, min_content_height=200, css_classes=["board"]); s.sw.set_child(s.fixed)
        s.append(s.sw); s.append(s.fname)

        foot = Gtk.Box(spacing=12)
        s.only_open = [btn(_("Abrir outro"), s.choose_pdf), s.outb, s.go]
        for w in (*s.only_open[:2], s.status, s.go): foot.append(w)
        s.append(foot)
        s.blank = Gtk.Box(vexpand=True); s.append(s.blank)

        g = Gtk.GestureDrag(); g.connect("drag-begin", s.press); g.connect("drag-update", s.move); g.connect("drag-end", s.release)
        s.area.add_controller(g)
        k = Gtk.EventControllerKey(); k.connect("key-pressed", s.key); s.area.add_controller(k)
        dt = Gtk.DropTarget.new(Gdk.FileList, Gdk.DragAction.COPY); dt.connect("drop", s.drop); s.add_controller(dt)
        s.css = Gtk.CssProvider()
        Gtk.StyleContext.add_provider_for_display(Gdk.Display.get_default(), s.css, Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION + 1)
        s.sync()

    @property
    def page(s): return s.doc.pages[s.n]
    def state(s): return [[dict(i) for i in p["items"]] for p in s.doc.pages], dict(s.doc.values)
    def restore(s, st, page):
        for p, items in zip(s.doc.pages, st[0]): p["items"] = [dict(i) for i in items]
        s.doc.values = dict(st[1]); s.sel = None; s.area.queue_draw()
        if page != s.n: s.go_page(page)
    def commit(s, tag=None): super().commit(tag, s.n)

    def sync(s):
        on = s.doc is not None
        for w in (s.bar, s.sw, s.fname, *s.tools): w.set_visible(on)
        for w in (s.zone, s.blank): w.set_visible(not on)
        for w in s.only_open: w.set_visible(on)
        if not on: return
        s.sync_history(); s.fname.update(auto_name("Escrever no PDF", s.doc.path))
        s.desc.set_label(_("Clique na página para escrever. Arraste para mover."))
        s.where.set_label(f"{s.n + 1} / {len(s.doc.pages)}")
        s.prev.set_sensitive(s.n > 0); s.next.set_sensitive(s.n < len(s.doc.pages) - 1)
        s.delb.set_sensitive(s.sel is not None or (s.editing is not None and "kind" in s.editing and s.editing["kind"] == "text"))

    # ── abrir, páginas e zoom ──
    def choose_image(s): s.choose(_("Adicionar imagem"), EXT["img"], s.add_image)

    def open(s, path):
        try:
            if not shutil.which("pdftoppm"): raise RuntimeError(_("Poppler não encontrado. Instale o pacote poppler-utils."))
            doc = Doc(path)
        except Exception as e: return s.say(_f("Erro: {msg}", msg=e), "err")
        s.finish(); s.doc, s.sel = doc, None; s.reset(); s.say(""); s.fname.entry.set_text("")
        room = s.sw.get_width() or s.get_width(); s.zoom = min(2.0, max(0.3, ((room if room > 200 else 730) - 24) / doc.pages[0]["w"]))
        s.go_page(0)

    def go_page(s, n):
        if not s.doc or not 0 <= n < len(s.doc.pages): return
        s.finish(); s.n, s.sel, s.img = n, None, None; s.sw.get_vadjustment().set_value(0); s.reload()

    def set_zoom(s, z): s.finish(); s.zoom = min(5.0, max(0.2, z)); s.reload()

    def reload(s):
        p = s.page; s.area.set_content_width(round(p["w"] * s.zoom)); s.area.set_content_height(round(p["h"] * s.zoom))
        s.area.queue_draw(); s.sync(); s.token += 1
        tok, path, n, ppi = s.token, s.doc.path, s.n, min(400, 72 * s.zoom * s.get_scale_factor())
        def work():
            try: r = render_page(path, n, ppi)
            except Exception as e: r = e
            GLib.idle_add(done, r)
        def done(r):
            if tok == s.token:
                if isinstance(r, Exception): s.say(_f("Erro: {msg}", msg=r), "err")
                else: s.img = r; s.area.queue_draw()
            return False
        threading.Thread(target=work, daemon=True).start()

    def draw(s, _a, cr, _w, _h):
        if not s.doc: return
        p = s.page; cr.scale(s.zoom, s.zoom); cr.set_source_rgb(1, 1, 1); cr.rectangle(0, 0, p["w"], p["h"]); cr.fill()
        if s.img:
            cr.save(); cr.scale(p["w"] / s.img.get_width(), p["h"] / s.img.get_height())
            cr.set_source_surface(s.img, 0, 0); cr.paint(); cr.restore()
        for f in p["fields"]:
            cr.save(); cr.translate(f["x"], f["y"])
            if s.doc.changed(f): draw_field(cr, f, s.doc.values[f["key"]], True)
            cr.set_source_rgba(1, 0.84, 0.04, 0.22); cr.rectangle(0, 0, f["w"], f["h"]); cr.fill_preserve()
            cr.set_source_rgb(0.6, 0.47, 0); cr.set_line_width(1 / s.zoom); cr.stroke(); cr.restore()
        for it in p["items"]:
            if it is not s.editing: draw_item(cr, it)
        if s.sel:
            w, h = item_size(s.sel); x, y, z = s.sel["x"], s.sel["y"], s.zoom
            cr.set_source_rgb(0, 0, 0); cr.set_line_width(1.5 / z); cr.rectangle(x, y, w, h); cr.stroke()
            if s.sel["kind"] == "image":
                k = s.HANDLE / z; cr.rectangle(x + w - k / 2, y + h - k / 2, k, k)
                cr.set_source_rgb(1, 0.84, 0.04); cr.fill_preserve(); cr.set_source_rgb(0, 0, 0); cr.stroke()

    # ── mouse e teclado ──
    def hit(s, seq, x, y, size):
        for o in reversed(seq):
            w, h = size(o)
            if o["x"] <= x <= o["x"] + w and o["y"] <= y <= o["y"] + h: return o

    def press(s, _g, px, py):
        s.drag = None
        if not s.doc or s.busy: return
        s.finish(); s.area.grab_focus(); x, y = px / s.zoom, py / s.zoom
        had = s.sel; it = s.hit(s.page["items"], x, y, item_size); mode = "move"
        if had and had["kind"] == "image":
            k = s.HANDLE / s.zoom
            if abs(x - had["x"] - had["w"]) <= k and abs(y - had["y"] - had["h"]) <= k: it, mode = had, "resize"
        s.drag = {"it": it, "mode": mode, "x": x, "y": y, "had": had, "start": dict(it) if it else None, "moved": False}
        s.select(it)

    def move(s, _g, dx, dy):
        d = s.drag
        if not d or (not d["moved"] and abs(dx) + abs(dy) < 5): return
        d["moved"] = True; it, st, p = d["it"], d["start"], s.page
        if not it: return
        dx /= s.zoom; dy /= s.zoom
        if d["mode"] == "resize":
            k = max(8 / min(st["w"], st["h"]), (st["w"] + dx) / st["w"], (st["h"] + dy) / st["h"])
            it["w"], it["h"] = st["w"] * k, st["h"] * k
        else:
            w, h = item_size(it)
            it["x"] = min(max(st["x"] + dx, 8 - w), p["w"] - 8); it["y"] = min(max(st["y"] + dy, 8 - h), p["h"] - 8)
        s.dirty = True; s.area.queue_draw()

    def release(s, _g, dx, dy):
        d, s.drag = s.drag, None
        if d and not d["moved"]: s.click(d["x"], d["y"], d["it"], d["had"])
        elif d and d["it"]: s.commit()

    def click(s, x, y, it=None, had=None):
        if it:
            if it["kind"] == "text": s.edit(it)
            return
        f = s.hit(s.page["fields"], x, y, lambda f: (f["w"], f["h"]))
        if f: return s.use_field(f)
        if had and had["kind"] == "image": return  # o primeiro clique fora só tira a seleção da imagem
        size = s.size.get_value()
        it = {"kind": "text", "x": x, "y": y - size * 0.65, "text": "", "size": size, "color": s.color()}
        s.page["items"].append(it); s.edit(it)

    def key(s, _c, val, _code, _mods):
        if not s.sel: return False
        if val in (Gdk.KEY_Delete, Gdk.KEY_BackSpace): s.delete(); return True
        if val == Gdk.KEY_Escape: s.select(None); return True
        d = {Gdk.KEY_Left: (-1, 0), Gdk.KEY_Right: (1, 0), Gdk.KEY_Up: (0, -1), Gdk.KEY_Down: (0, 1)}.get(val)
        if not d: return False
        s.sel["x"] += d[0]; s.sel["y"] += d[1]; s.commit(("setas", id(s.sel))); s.area.queue_draw(); return True

    def color(s): return list(COLORS.values())[s.col.get_selected()]

    def select(s, it):
        s.sel = None
        if it and it["kind"] == "text": s.size.set_value(it["size"]); s.col.set_selected(list(COLORS.values()).index(it["color"]))
        s.sel = it; s.area.queue_draw(); s.sync()

    def restyle(s, *_a):
        it = s.sel or s.editing
        if not it or it["kind"] != "text": return
        it["size"], it["color"] = s.size.get_value(), s.color(); s.dirty = True
        if s.tv: s.style_tv(it["size"], it["color"]); s.grow(); s.tv.grab_focus()
        else: s.commit(("estilo", id(it)))
        s.area.queue_draw()

    def delete(s):
        it = s.sel or s.editing
        if it and it["kind"] in ("text", "image"):
            if s.editing is it: s.tv.get_buffer().set_text("")
            s.finish(); s.sel = None
            if it in s.page["items"]: s.page["items"].remove(it)
            s.commit(); s.area.queue_draw(); s.sync()

    # ── digitação na própria página ──
    def style_tv(s, size, rgb):
        c = "rgb(%d,%d,%d)" % tuple(round(v * 255) for v in rgb)
        css = f"textview.inline, textview.inline text {{ font-family: Sans; font-size: {size * s.zoom:.2f}px; color: {c}; caret-color: {c}; }}"
        try: s.css.load_from_string(css)
        except AttributeError: s.css.load_from_data(css.encode())

    def edit(s, o):
        """Abre um campo de digitação sobre um item de texto ou um campo do formulário."""
        field = "annot" in o; s.finish(); s.sel = None; s.editing = o
        size = field_size(o) if field else o["size"]; s.style_tv(size, (0, 0, 0) if field else o["color"])
        tv = Gtk.TextView(css_classes=["inline", "field"] if field else ["inline"], accepts_tab=False); s.tv = tv
        tv.get_buffer().set_text(s.doc.values[o["key"]] if field else o["text"])
        if field:
            tv.set_size_request(round(o["w"] * s.zoom), round(o["h"] * s.zoom)); tv.set_left_margin(round(2 * s.zoom))
            if o["multi"]: tv.set_wrap_mode(Gtk.WrapMode.WORD_CHAR); tv.set_top_margin(round(2 * s.zoom))
            else: tv.set_top_margin(max(0, round((o["h"] - size * 1.36) / 2 * s.zoom)))
            tv.get_buffer().connect("changed", s.limit, o["max"])
        else: tv.get_buffer().connect("changed", s.grow); s.grow()
        k = Gtk.EventControllerKey(propagation_phase=Gtk.PropagationPhase.CAPTURE); k.connect("key-pressed", s.tv_key); tv.add_controller(k)
        s.fixed.put(tv, o["x"] * s.zoom, o["y"] * s.zoom); tv.grab_focus(); s.area.queue_draw(); s.sync()

    def grow(s, *_a):
        """Aumenta a caixa junto com o texto (o Gtk.Fixed só dá ao filho o tamanho mínimo)."""
        b = s.tv.get_buffer(); it = s.editing
        w, h = item_size({**it, "text": b.get_text(b.get_start_iter(), b.get_end_iter(), False)})
        s.tv.set_size_request(round((max(w, it["size"] * 2) + it["size"]) * s.zoom), round(h * s.zoom))

    def limit(s, buf, n):
        if n and buf.get_char_count() > n: GLib.idle_add(lambda: (buf.delete(buf.get_iter_at_offset(n), buf.get_end_iter()), False)[1])

    def tv_key(s, _c, val, _code, mods):
        o = s.editing
        if not o: return False
        if val == Gdk.KEY_Escape:
            s.finish(); s.area.grab_focus()
            if o in s.page["items"]: s.select(o)  # continua selecionado para mudar cor e tamanho ou apagar
            return True
        if "annot" not in o: return False
        if val in (Gdk.KEY_Return, Gdk.KEY_KP_Enter) and not o["multi"]: s.finish(); s.area.grab_focus(); return True
        if val in (Gdk.KEY_Tab, Gdk.KEY_ISO_Left_Tab):  # Tab vai ao próximo campo de texto da página
            fs = [f for f in s.page["fields"] if f["kind"] == "/Tx"]
            s.edit(fs[(fs.index(o) + (-1 if val == Gdk.KEY_ISO_Left_Tab else 1)) % len(fs)]); return True
        return False

    def finish(s):
        """Guarda o que está sendo digitado."""
        if not s.tv: return
        tv, o = s.tv, s.editing; s.tv = s.editing = None
        b = tv.get_buffer(); text = b.get_text(b.get_start_iter(), b.get_end_iter(), False); s.fixed.remove(tv)
        if "annot" in o:
            if o["max"]: text = text[:o["max"]]
            if not o["multi"]: text = text.replace("\n", " ")
            if text != s.doc.values[o["key"]]: s.doc.values[o["key"]] = text; s.dirty = True
        elif text.strip():
            if text != o["text"]: o["text"] = text; s.dirty = True
        else:
            if o["text"]: s.dirty = True
            s.page["items"][:] = [i for i in s.page["items"] if i is not o]
        s.commit(); s.area.queue_draw(); s.sync()

    def use_field(s, f):
        if f["kind"] == "/Tx": return s.edit(f)
        def put(v):
            if v != s.doc.values[f["key"]]: s.doc.values[f["key"]] = v; s.commit(); s.area.queue_draw()
        if f["kind"] == "/Btn": return put("/Off" if s.doc.values[f["key"]] == f["on"] and not f["radio"] else f["on"])
        opts = [("", _("(vazio)"))] + f["opts"]; lb = Gtk.ListBox()
        for _v, t in opts: lb.append(Gtk.Label(label=t, xalign=0, margin_start=8, margin_end=8, margin_top=5, margin_bottom=5))
        sw = Gtk.ScrolledWindow(propagate_natural_height=True, propagate_natural_width=True, max_content_height=260,
                                hscrollbar_policy=Gtk.PolicyType.NEVER); sw.set_child(lb)
        pop = Gtk.Popover(); pop.set_child(sw); pop.set_parent(s.fixed); r = Gdk.Rectangle()
        r.x, r.y, r.width, r.height = (round(f[k] * s.zoom) for k in "xywh"); pop.set_pointing_to(r)
        lb.connect("row-activated", lambda _l, row: (put(opts[row.get_index()][0]), pop.popdown()))
        pop.connect("closed", lambda p: GLib.idle_add(lambda: (p.unparent(), False)[1])); pop.popup()

    # ── imagens, soltar arquivos e salvar ──
    def add_image(s, path, x=None, y=None):
        if not s.doc: return s.say(_("Abra um PDF primeiro."), "err")
        try: sf = load_image(path)
        except Exception as e: return s.say(_f("Erro: {msg}", msg=e), "err")
        s.finish(); p = s.page; iw, ih = sf.get_width(), sf.get_height()
        k = min(p["w"] / 3 / iw, p["h"] / 3 / ih); w, h = iw * k, ih * k
        if x is None:  # no meio da parte visível da página
            adj = s.sw.get_vadjustment(); x = p["w"] / 2; y = min(p["h"] - h / 2, (adj.get_value() + adj.get_page_size() / 2) / s.zoom)
        it = {"kind": "image", "x": x - w / 2, "y": max(0, y - h / 2), "w": w, "h": h, "surf": sf}
        p["items"].append(it); s.commit(); s.say(""); s.select(it); s.area.grab_focus()

    def drop(s, _t, val, x, y):
        for path in (f.get_path() for f in val.get_files()):
            if path and path.lower().endswith(EXT["pdf"]): s.ask_open(path); return True
            if path and path.lower().endswith(EXT["img"]):
                pos = s.translate_coordinates(s.area, x, y) if s.doc else None
                s.add_image(path, *([v / s.zoom for v in pos] if pos else [])); return True
        return False

    def save(s):
        s.finish()
        if not s.doc.has_work(): return s.say(_("Escreva algo ou adicione uma imagem antes de salvar."), "err")
        doc = s.doc; snap = copy.copy(doc); snap.values = dict(doc.values)
        snap.pages = [{**p, "items": [dict(i) for i in p["items"]]} for p in doc.pages]
        s.write(doc.path, "Escrever no PDF", lambda dest: write_pdf(snap, dest), s.save)

    # ── assinaturas ──
    def pick_signature(s):
        s.finish(); pop = Gtk.Popover(); box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=8); saved = signatures()
        def close(then=None): pop.popdown(); then and then()
        def remove(path, row): os.remove(path); box.remove(row)
        for path in saved:
            try: sf = load_image(path)
            except Exception: continue
            row = Gtk.Box(spacing=4); pic = Gtk.DrawingArea(content_width=200, content_height=56)
            pic.set_draw_func(lambda _a, cr, w, h, sf=sf: draw_fit(cr, sf, w, h))
            use = Gtk.Button(css_classes=["sign"], tooltip_text=_("Usar esta assinatura")); use.set_child(pic)
            use.connect("clicked", lambda _b, p=path: close(lambda: s.add_image(p)))
            row.append(use); row.append(btn("✕", lambda p=path, r=row: remove(p, r), s.SMALL, _("Remover esta assinatura"))); box.append(row)
        if not saved: box.append(Gtk.Label(label=_("Nenhuma assinatura salva"), css_classes=["dim"]))
        new = Gtk.Box(spacing=6, homogeneous=True)
        new.append(btn(_("Desenhar assinatura"), lambda: close(lambda: SignPad(s).present()), s.SMALL))
        new.append(btn(_("Importar imagem"), lambda: close(lambda: s.choose(_("Importar imagem"), EXT["img"], s.import_signature)), s.SMALL))
        box.append(new); pop.set_child(box); pop.set_parent(s.signb)
        pop.connect("closed", lambda p: GLib.idle_add(lambda: (p.unparent(), False)[1])); pop.popup(); s.pop = pop

    def import_signature(s, path):
        try: p = keep_signature(image_signature(path))
        except Exception as e: return s.say(_f("Erro: {msg}", msg=e), "err")
        s.add_image(p)

def draw_fit(cr, sf, w, h):
    k = min(w / sf.get_width(), h / sf.get_height(), 1); cr.translate((w - sf.get_width() * k) / 2, (h - sf.get_height() * k) / 2)
    cr.scale(k, k); cr.set_source_surface(sf, 0, 0); cr.paint()

class SignPad(Gtk.Window):
    """Quadro para desenhar a assinatura."""
    def __init__(s, editor):
        super().__init__(transient_for=editor.win, modal=True, title=_("Desenhar assinatura"), resizable=False)
        s.editor, s.strokes = editor, []; box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=14); s.set_child(box)
        for m in ("top", "bottom", "start", "end"): getattr(box, f"set_margin_{m}")(24)
        box.append(Gtk.Label(label=_("Assine no quadro com o mouse, a caneta ou o dedo."), xalign=0, css_classes=["desc"]))
        s.area = Gtk.DrawingArea(content_width=560, content_height=220, css_classes=["pad"]); s.area.set_draw_func(s.draw); box.append(s.area)
        g = Gtk.GestureDrag(); g.connect("drag-begin", s.begin); g.connect("drag-update", s.move); s.area.add_controller(g)
        foot = Gtk.Box(spacing=12); s.col = Gtk.DropDown.new_from_strings([_("Preto"), _("Azul")]); s.col.set_valign(Gtk.Align.CENTER)
        s.col.connect("notify::selected", lambda *_a: s.area.queue_draw()); s.go = btn(_("Salvar assinatura"), s.save, ("go",)); s.go.set_sensitive(False)
        for w in (s.col, btn(_("Limpar"), s.clear), Gtk.Box(hexpand=True), s.go): foot.append(w)
        box.append(foot)
    def rgb(s): return COLORS[("Preto", "Azul")[s.col.get_selected()]]
    def begin(s, _g, x, y): s.start = (x, y); s.strokes.append([(x, y)]); s.go.set_sensitive(True); s.area.queue_draw()
    def move(s, _g, dx, dy): s.strokes[-1].append((s.start[0] + dx, s.start[1] + dy)); s.area.queue_draw()
    def clear(s): s.strokes = []; s.go.set_sensitive(False); s.area.queue_draw()
    def draw(s, _a, cr, w, h):
        cr.set_source_rgb(0.52, 0.52, 0.5); cr.set_line_width(1); cr.move_to(30, h * 0.75); cr.line_to(w - 30, h * 0.75); cr.stroke()
        ink(cr, s.strokes, s.rgb())
    def save(s):
        try: p = keep_signature(strokes_png(s.strokes, s.rgb()))
        except Exception as e: s.editor.say(_f("Erro: {msg}", msg=e), "err")
        else: s.editor.add_image(p)
        s.close()

# ───────────── organizar páginas ─────────────
class Leaf(GObject.Object):
    """Uma página na grade. Nunca muda: girar cria outra, e assim desfazer é só voltar à lista anterior."""
    def __init__(s, path, n, w, h, rot=0): super().__init__(); s.path, s.n, s.w, s.h, s.rot = path, n, w, h, rot
    def turned(s, a): return Leaf(s.path, s.n, s.w, s.h, (s.rot + a) % 360)

class Thumbs:
    """Desenha miniaturas em segundo plano, só das páginas visíveis, e guarda as mais recentes."""
    def __init__(s, ready):
        s.ready, s.cache, s.want, s.cv = ready, OrderedDict(), [], threading.Condition()
        for _i in range(2): threading.Thread(target=s.work, daemon=True).start()
    def get(s, leaf, px):
        k = (leaf.path, leaf.n)
        if k in s.cache: s.cache.move_to_end(k); return s.cache[k]
        with s.cv:
            if all(j[0] != k for j in s.want): s.want.append((k, 72 * px / max(leaf.w, leaf.h))); del s.want[:-60]; s.cv.notify()
    def work(s):
        while True:
            with s.cv:
                while not s.want: s.cv.wait()
                k, ppi = s.want.pop()  # a mais recente primeiro: é a que está na tela
            try: r = render_page(*k, ppi)
            except Exception: r = False  # fica em branco, sem tentar de novo
            GLib.idle_add(s.done, k, r)
    def done(s, k, r):
        s.cache[k] = r
        while len(s.cache) > 400: s.cache.popitem(last=False)
        s.ready(); return False

class Organizer(View):
    BOX = 168  # px
    def __init__(s, win):
        super().__init__(win, "Organizar páginas", "Veja as páginas e mude a ordem, gire, apague ou junte outro PDF.")
        s.path = None; s.dragging = False; s.cells = {}; s.thumbs = Thumbs(s.redraw)
        s.store = Gio.ListStore(item_type=Leaf); s.model = Gtk.MultiSelection(model=s.store); s.model.connect("selection-changed", lambda *_a: s.sync())
        s.bar = Gtk.Box(spacing=6); small = s.SMALL; s.count = Gtk.Label(xalign=0, hexpand=True, css_classes=["dim"], margin_start=8, ellipsize=Pango.EllipsizeMode.END)
        s.back = btn("←", lambda: s.shift(-1), small, _("Mover para trás")); s.fwd = btn("→", lambda: s.shift(1), small, _("Mover para a frente"))
        s.left = btn("⟲", lambda: s.turn(270), small, _("Girar para a esquerda")); s.right = btn("⟳", lambda: s.turn(90), small, _("Girar para a direita"))
        s.delb = btn(_("Apagar"), s.delete, small, _("Apagar as páginas selecionadas"))
        s.part = btn(_("Salvar seleção"), s.save_selection, small, _("Salvar só as páginas selecionadas em um PDF novo"))
        for w in (s.undo, s.redo, s.back, s.fwd, s.left, s.right, s.count,
                  btn(_("Inserir PDF"), lambda: s.choose(_("Inserir PDF"), EXT["pdf"], lambda p: s.insert([p])), small,
                      _("Inserir as páginas de outro PDF depois da seleção")), s.part, s.delb): s.bar.append(w)
        s.append(s.bar)
        f = Gtk.SignalListItemFactory(); f.connect("setup", s.setup); f.connect("bind", s.bind); f.connect("unbind", lambda _f, li: s.cells.pop(li, None))
        s.grid = Gtk.GridView(model=s.model, factory=f, min_columns=2, max_columns=12)
        k = Gtk.EventControllerKey(); k.connect("key-pressed", s.key); s.grid.add_controller(k)
        s.sw = Gtk.ScrolledWindow(vexpand=True, min_content_height=200, css_classes=["board"]); s.sw.set_child(s.grid); s.append(s.sw); s.append(s.fname)
        foot = Gtk.Box(spacing=12); s.only_open = [btn(_("Abrir outro"), s.choose_pdf), s.outb, s.go]
        for w in (*s.only_open[:2], s.status, s.go): foot.append(w)
        s.append(foot); s.blank = Gtk.Box(vexpand=True); s.append(s.blank)
        dt = Gtk.DropTarget.new(Gdk.FileList, Gdk.DragAction.COPY); dt.connect("drop", s.drop_files); s.add_controller(dt)
        s.sync()

    def finish(s): pass
    def state(s): return tuple(s.store.get_item(i) for i in range(s.store.get_n_items()))
    def picked(s): return [i for i in range(s.store.get_n_items()) if s.model.is_selected(i)]

    def sync(s):
        on = s.path is not None
        for w in (s.bar, s.sw, s.fname, *s.only_open): w.set_visible(on)
        for w in (s.zone, s.blank): w.set_visible(not on)
        if not on: return
        s.sync_history(); sel, n = s.picked(), s.store.get_n_items()
        s.fname.update(auto_name("Organizar páginas", s.path))
        s.desc.set_label(_("Arraste para mudar a ordem. Use Ctrl ou Shift para selecionar várias."))
        s.count.set_label(_f("{k} de {n}", k=len(sel), n=n) if sel else _f("{n} páginas", n=n))
        for w in (s.left, s.right, s.part): w.set_sensitive(bool(sel))
        s.delb.set_sensitive(0 < len(sel) < n); s.back.set_sensitive(bool(sel) and sel != list(range(len(sel))))
        s.fwd.set_sensitive(bool(sel) and sel != list(range(n - len(sel), n)))

    # ── grade ──
    def setup(s, _f, li):
        box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=6, css_classes=["cell"]); a = Gtk.DrawingArea(content_width=s.BOX, content_height=s.BOX)
        a.set_draw_func(lambda _a, cr, w, h: s.draw(cr, w, h, li.get_item())); box.append(a); box.append(Gtk.Label()); li.set_child(box)
        src = Gtk.DragSource(actions=Gdk.DragAction.MOVE); src.connect("prepare", s.drag_prepare, li)
        src.connect("drag-end", lambda *_a: setattr(s, "dragging", False)); box.add_controller(src)
        dt = Gtk.DropTarget.new(GObject.TYPE_STRING, Gdk.DragAction.MOVE); mark = lambda c=None: [
            (box.add_css_class if c == k else box.remove_css_class)(k) for k in ("before", "after")]
        def motion(_t, x, _y):
            if not s.dragging: return Gdk.DragAction(0)
            mark("before" if x < box.get_width() / 2 else "after"); return Gdk.DragAction.MOVE
        def drop(_t, _v, x, _y):
            mark()
            if not s.dragging: return False
            s.move_to(li.get_position() + (x >= box.get_width() / 2)); return True
        dt.connect("enter", motion); dt.connect("motion", motion); dt.connect("leave", lambda _t: mark()); dt.connect("drop", drop); box.add_controller(dt)

    def bind(s, _f, li): s.cells[li] = li.get_child(); s.relabel(li); li.get_child().get_first_child().queue_draw()
    def relabel(s, li): li.get_child().get_last_child().set_label(str(li.get_position() + 1))
    def redraw(s):
        for c in s.cells.values(): c.get_first_child().queue_draw()

    def draw(s, cr, w, h, leaf):
        if not leaf: return
        side = leaf.rot % 180 == 90; pw, ph = (leaf.h, leaf.w) if side else (leaf.w, leaf.h); k = min((w - 4) / pw, (h - 4) / ph)
        cr.translate(w / 2, h / 2); cr.set_source_rgb(1, 1, 1); cr.rectangle(-pw * k / 2, -ph * k / 2, pw * k, ph * k); cr.fill()
        sf = s.thumbs.get(leaf, s.BOX * s.get_scale_factor()); cr.save()
        if sf:
            cr.rotate(math.radians(leaf.rot)); cr.scale(leaf.w * k / sf.get_width(), leaf.h * k / sf.get_height())
            cr.set_source_surface(sf, -sf.get_width() / 2, -sf.get_height() / 2); cr.paint()
        cr.restore(); cr.set_source_rgb(0.55, 0.55, 0.53); cr.set_line_width(1); cr.rectangle(-pw * k / 2, -ph * k / 2, pw * k, ph * k); cr.stroke()

    def drag_prepare(s, src, _x, _y, li):
        if s.busy: return None
        if not s.model.is_selected(li.get_position()): s.model.select_item(li.get_position(), True)
        s.dragging = True; src.set_icon(Gtk.WidgetPaintable.new(li.get_child().get_first_child()), 20, 20)
        return Gdk.ContentProvider.new_for_value("pdf-atelier")

    def key(s, _c, val, _code, mods):
        if val in (Gdk.KEY_Delete, Gdk.KEY_BackSpace): s.delete(); return True
        if mods & Gdk.ModifierType.ALT_MASK and val in (Gdk.KEY_Left, Gdk.KEY_Right): s.shift(-1 if val == Gdk.KEY_Left else 1); return True
        return False

    # ── mudanças ──
    def show(s, new, sel=()):
        """Troca só o trecho que mudou, para a grade não perder a posição da rolagem."""
        old = s.state(); a = 0; new = tuple(new)
        while a < min(len(old), len(new)) and old[a] is new[a]: a += 1
        b = 0
        while b < min(len(old), len(new)) - a and old[-1 - b] is new[-1 - b]: b += 1
        s.store.splice(a, len(old) - a - b, new[a:len(new) - b]); every, on = Gtk.Bitset.new_range(0, len(new)), Gtk.Bitset.new_empty()
        for i in sel: on.add(i)
        s.model.set_selection(on, every)
        for li in s.cells: s.relabel(li)
        s.sync()
    def restore(s, st, _page): s.show(st)
    def apply(s, new, sel=()):
        if not s.busy: s.say(""); s.show(new, sel); s.commit()

    def leaves(s, path):
        if not shutil.which("pdftoppm"): raise RuntimeError(_("Poppler não encontrado. Instale o pacote poppler-utils."))
        return [Leaf(path, i, *geometry(p)[:2]) for i, p in enumerate(open_pdf(path).pages)]

    def open(s, path):
        try: new = s.leaves(path)
        except Exception as e: return s.say(_f("Erro: {msg}", msg=e), "err")
        s.thumbs.cache.clear(); s.path = path; s.fname.entry.set_text(""); s.show(new); s.reset(); s.say(""); s.sync(); s.sw.get_vadjustment().set_value(0)

    def insert(s, paths):
        try: new = [l for p in paths for l in s.leaves(p)]
        except Exception as e: return s.say(_f("Erro: {msg}", msg=e), "err")
        old = s.state(); at = max(s.picked(), default=len(old) - 1) + 1
        s.apply(old[:at] + tuple(new) + old[at:], range(at, at + len(new)))

    def move_to(s, at):
        old, sel = s.state(), set(s.picked()); block = [old[i] for i in sorted(sel)]
        head = [l for i, l in enumerate(old) if i < at and i not in sel]; tail = [l for i, l in enumerate(old) if i >= at and i not in sel]
        s.apply(head + block + tail, range(len(head), len(head) + len(block)))

    def shift(s, d):
        sel = s.picked()
        if sel: s.move_to(max(0, sel[0] - 1) if d < 0 else min(s.store.get_n_items(), sel[-1] + 2))

    def turn(s, a):
        sel = s.picked()
        if sel: s.apply([l.turned(a) if i in sel else l for i, l in enumerate(s.state())], sel)

    def delete(s):
        sel, old = set(s.picked()), s.state()
        if 0 < len(sel) < len(old): s.apply([l for i, l in enumerate(old) if i not in sel])

    def drop_files(s, _t, val, _x, _y):
        ps = [p for p in (f.get_path() for f in val.get_files()) if p and p.lower().endswith(EXT["pdf"])]
        if not ps: return False
        if s.path: s.insert(ps)
        else:
            s.open(ps[0])
            if s.path and ps[1:]: s.insert(ps[1:])
        return True

    # ── salvar ──
    def save(s):
        if s.busy: return
        if s.state() == s.hist[0][0] and len(s.hist) <= 200: return s.say(_("Mude algo antes de salvar."), "err")
        s.output(s.state(), "Organizar páginas", s.save, True)
    def save_selection(s):
        st = s.state(); sel = [st[i] for i in s.picked()]
        if sel and not s.busy: s.output(sel, "seleção", s.save_selection, False)
    def output(s, ls, kind, then, whole):
        pages = [(l.path, l.n, l.rot) for l in ls]; s.write(s.path, kind, lambda dest: arrange(pages, dest), then, whole)

# ───────────── interface ─────────────
class Win(Gtk.ApplicationWindow):
    def __init__(s, app):
        super().__init__(application=app, title=APP, default_width=1040, default_height=820)
        s.files, s.fields, s.outdir = [], {}, None
        css = Gtk.CssProvider()
        try: css.load_from_string(CSS)
        except AttributeError: css.load_from_data(CSS.encode())
        Gtk.StyleContext.add_provider_for_display(Gdk.Display.get_default(), css, Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION)
        theme = Gtk.Settings.get_default(); theme.set_property("gtk-application-prefer-dark-theme", False)
        if hasattr(Gtk, "InterfaceColorScheme"):  # GTK 4.20+ segue o modo escuro do sistema por conta própria
            theme.set_property("gtk-interface-color-scheme", Gtk.InterfaceColorScheme.LIGHT)

        root = Gtk.Box(); s.set_child(root)
        rail = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, css_classes=["rail"]); rail.set_size_request(230, -1)
        rail.append(Gtk.Label(label=f'{APP}<span foreground="#FFD60A">.</span>', use_markup=True, xalign=0, css_classes=["brand"]))
        s.btns = []
        for i, t in enumerate(TOOLS):
            b = Gtk.Button(css_classes=["tool"]); b.set_child(Gtk.Label(label=_(t[0]), xalign=0))
            b.connect("clicked", lambda _b, i=i: s.select(i)); rail.append(b); s.btns.append(b)
        for i, name in ((WRITE, "Escrever no PDF"), (ORGANIZE, "Organizar páginas")):
            b = Gtk.Button(css_classes=["tool"]); b.set_child(Gtk.Label(label=_(name), xalign=0))
            b.connect("clicked", lambda _b, i=i: s.select(i)); rail.append(b); s.btns.append(b)
        rs = Gtk.ScrolledWindow(hscrollbar_policy=Gtk.PolicyType.NEVER); rs.set_child(rail)  # telas baixas
        root.append(rs); s.stack = Gtk.Stack(hexpand=True); root.append(s.stack)

        s.main = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=14, hexpand=True)
        for m in ("top", "bottom", "start", "end"): getattr(s.main, f"set_margin_{m}")(36)
        s.stack.add_child(s.main); s.editor, s.organizer = Editor(s), Organizer(s); s.views = (s.editor, s.organizer)
        for v in s.views: s.stack.add_child(v)
        s.title = Gtk.Label(xalign=0, halign=Gtk.Align.START, css_classes=["title"])
        s.desc = Gtk.Label(xalign=0, css_classes=["desc"])
        s.main.append(s.title); s.main.append(s.desc)

        s.zone = Gtk.Box(spacing=14, css_classes=["zone"])
        s.zone.append(Gtk.Label(label=_("Solte os arquivos aqui ou"), hexpand=True, xalign=0))
        pb = Gtk.Button(label=_("Escolher arquivos"), css_classes=["pick"]); pb.connect("clicked", s.choose_files)
        s.zone.append(pb); s.main.append(s.zone)

        s.lb = Gtk.ListBox(selection_mode=Gtk.SelectionMode.NONE)
        s.lb.set_placeholder(Gtk.Label(label=_("Nenhum arquivo ainda"), css_classes=["dim"], margin_top=24, margin_bottom=24))
        sw = Gtk.ScrolledWindow(vexpand=True, min_content_height=80, css_classes=["files"]); sw.set_child(s.lb)
        s.main.append(sw)

        s.opts = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=4); s.main.append(s.opts)
        s.fname = NameRow(lambda: s.run(None)); s.main.append(s.fname)

        foot = Gtk.Box(spacing=12)
        s.outb = Gtk.Button(label=_("Salvar ao lado do original"), css_classes=["pick"]); s.outb.connect("clicked", s.choose_out)
        s.status = Gtk.Label(hexpand=True, xalign=0, ellipsize=Pango.EllipsizeMode.END)
        s.go = Gtk.Button(label=_("Executar"), css_classes=["go"]); s.go.connect("clicked", s.run)
        foot.append(s.outb); foot.append(s.status); foot.append(s.go); s.main.append(foot)

        dt = Gtk.DropTarget.new(Gdk.FileList, Gdk.DragAction.COPY)
        dt.connect("enter", lambda *a: (s.zone.add_css_class("hot"), Gdk.DragAction.COPY)[1])
        dt.connect("leave", lambda *a: s.zone.remove_css_class("hot"))
        dt.connect("drop", s.drop); s.main.add_controller(dt)
        s.connect("close-request", s.closing); s.select(0)

    def confirm_discard(s, then, views):
        """Executa then, perguntando antes se houver algo não salvo nas telas dadas."""
        if not any(v.dirty for v in views): return then()
        d = Gtk.MessageDialog(transient_for=s, modal=True, text=_("Descartar as alterações?"),
                              secondary_text=_("As alterações neste PDF ainda não foram salvas."))
        d.add_button(_("Cancelar"), Gtk.ResponseType.CANCEL); d.add_button(_("Descartar"), Gtk.ResponseType.ACCEPT)
        def resp(d, r):
            d.destroy()
            if r != Gtk.ResponseType.ACCEPT: return
            for v in views: v.dirty = False
            then()
        d.connect("response", resp); d.present()

    def closing(s, _w):
        s.editor.finish()
        if not any(v.dirty for v in s.views): return False
        s.confirm_discard(s.close, s.views); return True

    def select(s, i):
        for k, b in enumerate(s.btns):
            (b.add_css_class if k == i else b.remove_css_class)("on")
        s.stack.set_visible_child({WRITE: s.editor, ORGANIZE: s.organizer}.get(i, s.main))
        if i >= WRITE: return
        s.idx = i; T = TOOLS[i]
        s.title.set_label(_(T[0])); s.desc.set_label(_(T[1]))
        s.files = []; s.fname.entry.set_text(""); s.refresh(); s.say("")
        while (c := s.opts.get_first_child()): s.opts.remove(c)
        s.fields = {}; deps = []
        for fld in T[3]:
            key, label, kind, extra = fld[:4]
            if kind == "check":
                w = Gtk.CheckButton(label=_(label))
            else:
                s.opts.append(Gtk.Label(label=_(label), xalign=0, css_classes=["lab"]))
                if kind == "choice":
                    w = Gtk.DropDown.new_from_strings([_(x) for x in extra]); w.set_selected(extra.index("150 dpi") if key == "dpi" else {"nivel": 1}.get(key, 0))
                elif kind == "scale":
                    w = Gtk.Scale.new_with_range(Gtk.Orientation.HORIZONTAL, extra[0], extra[1], 5)
                    w.set_value(extra[2]); w.set_draw_value(True); w.set_value_pos(Gtk.PositionType.RIGHT)
                else:
                    w = Gtk.Entry(placeholder_text=_(extra), visibility=(kind != "password"))
            s.opts.append(w); s.fields[key] = (kind, extra, w)
            if len(fld) > 4: deps.append((w, fld[4]))
        def sync(*_a):
            for w, (k, v) in deps:
                _k, ex, c = s.fields[k]; w.set_sensitive(ex[c.get_selected()] == v)
        for k in {d[1][0] for d in deps}: s.fields[k][2].connect("notify::selected", sync)
        sync()

    def say(s, msg, cls=None): set_status(s.status, msg, cls)

    def add_paths(s, paths):
        ok = EXT[TOOLS[s.idx][2]]
        bad = False
        for p in paths:
            if not p or not p.lower().endswith(ok) or p in s.files: continue
            if os.access(p, os.R_OK): s.files.append(p)
            else: bad = True
        s.refresh(); s.say(_("Sem permissão para ler o arquivo.") if bad else "", "err" if bad else None)

    def drop(s, tgt, val, x, y):
        s.zone.remove_css_class("hot"); s.add_paths([f.get_path() for f in val.get_files()]); return True

    def choose_files(s, _b):
        d = Gtk.FileChooserNative.new(_("Escolher arquivos"), s, Gtk.FileChooserAction.OPEN, _("Abrir"), _("Cancelar"))
        d.set_select_multiple(True); f = Gtk.FileFilter(); f.set_name(_("Arquivos compatíveis"))
        for e in EXT[TOOLS[s.idx][2]]: f.add_pattern("*" + e); f.add_pattern("*" + e.upper())
        d.add_filter(f)
        def resp(d, r):
            if r == Gtk.ResponseType.ACCEPT:
                l = d.get_files(); s.add_paths([l.get_item(i).get_path() for i in range(l.get_n_items())])
        d.connect("response", resp); s._d = d; d.show()

    def choose_out(s, _b, then=None):
        d = Gtk.FileChooserNative.new(_("Pasta de destino"), s, Gtk.FileChooserAction.SELECT_FOLDER, _("Escolher"), _("Cancelar"))
        def resp(d, r):
            if r == Gtk.ResponseType.ACCEPT:
                s.outdir = d.get_file().get_path()
                for b in (s.outb, *(v.outb for v in s.views)): b.set_label(_f("Pasta: {name}", name=os.path.basename(s.outdir)))
                if then: then()
        d.connect("response", resp); s._d2 = d; d.show()

    def name_row(s):
        """Com vários arquivos, só quem junta tudo em um aceita um nome; nas outras cada um usa o próprio."""
        T = TOOLS[s.idx]; tool, together = T[0], T[5]
        label = {"Dividir": "Nome base dos arquivos", "PDF em imagens": "Nome da pasta"}.get(tool, "Nome do arquivo")
        one = together or len(s.files) <= 1
        s.fname.update(auto_name(tool, s.files[0] if s.files else None) if one and (together or s.files) else "", label, one)
        if not one: s.fname.entry.set_placeholder_text(_("Com vários arquivos, cada um usa o próprio nome"))

    def refresh(s):
        s.name_row()
        while (c := s.lb.get_first_child()): s.lb.remove(c)
        for i, f in enumerate(s.files):
            r = Gtk.Box(spacing=8, css_classes=["row"])
            r.append(Gtk.Label(label=os.path.basename(f), xalign=0, hexpand=True, ellipsize=Pango.EllipsizeMode.MIDDLE))
            r.append(Gtk.Label(label=hum(os.path.getsize(f)), css_classes=["dim"]))
            for t, tip, fn in (("↑", "Mover para cima", lambda i=i: s.move(i, -1)), ("↓", "Mover para baixo", lambda i=i: s.move(i, 1)),
                               ("✕", "Tirar da lista", lambda i=i: s.rm(i))):
                r.append(btn(t, fn, View.SMALL, _(tip)))
            s.lb.append(r)

    def move(s, i, d):
        j = i + d
        if 0 <= j < len(s.files): s.files[i], s.files[j] = s.files[j], s.files[i]; s.refresh()

    def rm(s, i): s.files.pop(i); s.refresh()

    def run(s, _b):
        if not s.go.get_sensitive(): return
        if not s.files: return s.say(_("Adicione ao menos um arquivo."), "err")
        T = TOOLS[s.idx]; opt = {"say": lambda msg: GLib.idle_add(s.say, msg)}
        for k, (kind, extra, w) in s.fields.items():
            if kind == "choice": opt[k] = extra[w.get_selected()]
            elif kind == "scale": opt[k] = w.get_value()
            elif kind == "check": opt[k] = w.get_active()
            else: opt[k] = w.get_text()
        try: opt["nome"] = clean_name(s.fname.entry.get_text()) if s.fname.entry.get_sensitive() else ""
        except ValueError as e: return s.say(_f("Erro: {msg}", msg=e), "err")
        od = s.outdir or os.path.dirname(s.files[0]); files = list(s.files)
        # arquivos entregues pelo portal (/run/user/…/doc) ficam numa pasta virtual onde não dá para salvar
        if not s.outdir and (od.startswith("/run/") or not os.access(od, os.W_OK)):
            return s.say(_("Escolha uma pasta de destino."), "err")
        s.go.set_sensitive(False); s.say(_("Processando…"))
        def work():
            try: msg, cls = T[4](files, opt, od), "ok"
            except Exception as e: msg, cls = _f("Erro: {msg}", msg=e), "err"
            GLib.idle_add(done, msg, cls)
        def done(msg, cls): s.go.set_sensitive(True); s.say(msg, cls); return False
        threading.Thread(target=work, daemon=True).start()

class App(Gtk.Application):
    # NON_UNIQUE: não registra nome no D-Bus, o que o confinamento strict do snap bloquearia
    def __init__(s): super().__init__(application_id="io.github.pdfatelier", flags=Gio.ApplicationFlags.NON_UNIQUE)
    def do_activate(s): Win(s).present()

if __name__ == "__main__":
    GLib.set_prgname("pdf-atelier"); GLib.set_application_name(APP)
    App().run()
