#!/usr/bin/env python3
"""PDF Atelier – ferramentas de PDF (GTK4). Interface em português e inglês."""
import os, shutil, subprocess, sys, threading
VERSION = "1.0.1"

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
}
def _(s): return s if LANG == "pt" else EN.get(s, s)
def _f(s, **k): return _(s).format(**k)

if "--version" in sys.argv:
    print("PDF Atelier", VERSION); sys.exit(0)

import gi
gi.require_version("Gtk", "4.0")
from gi.repository import Gtk, Gdk, Gio, GLib, Pango
from pypdf import PdfReader, PdfWriter

APP = "PDF Atelier"

# ───────────── utilidades ─────────────
def hum(n):
    for u in ("B", "KB", "MB", "GB"):
        if n < 1024 or u == "GB":
            return f"{n:.0f} {u}" if u == "B" else f"{n:.1f} {u}"
        n /= 1024

def stem(f): return os.path.splitext(os.path.basename(f))[0]

def uniq(od, name):
    p = os.path.join(od, name); b, e = os.path.splitext(p); i = 2
    while os.path.exists(p):
        p = f"{b}-{i}{e}"; i += 1
    return p

def save(w, p):
    with open(p, "wb") as fh: w.write(fh)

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
    p = uniq(od, "unido.pdf" if LANG == "pt" else "merged.pdf"); save(w, p)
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
            w = PdfWriter()
            for i in g: w.add_page(r.pages[i])
            save(w, uniq(od, f"{stem(f)}-{'parte' if LANG == 'pt' else 'part'}{k}.pdf")); n += 1
    return _f("{n} arquivos criados", n=n)

def pick(keep):
    def run(fs, o, od):
        for f in fs:
            r = PdfReader(f); N = len(r.pages); sel = parse_ranges(o["paginas"], N)
            idx = sel if keep else [i for i in range(N) if i not in set(sel)]
            if not idx: raise ValueError(_("Nenhuma página restaria no arquivo"))
            w = PdfWriter()
            for i in idx: w.add_page(r.pages[i])
            save(w, uniq(od, f"{stem(f)}-{'extracted' if keep else 'edited'}.pdf"))
        return _("Pronto")
    return run

def rotate(fs, o, od):
    a = int(o["angulo"].rstrip("°"))
    for f in fs:
        r = PdfReader(f); N = len(r.pages)
        sel = set(parse_ranges(o["paginas"], N)) if o["paginas"].strip() else set(range(N))
        w = PdfWriter()
        for i, p in enumerate(r.pages):
            if i in sel: p.rotate(a)
            w.add_page(p)
        save(w, uniq(od, f"{stem(f)}-rotated.pdf"))
    return _("Pronto")

Q = {"Máxima (menor arquivo)": "/screen", "Equilibrada": "/ebook", "Alta qualidade": "/printer", "Personalizada": None}
def compress(fs, o, od):
    if not shutil.which("gs"): raise RuntimeError(_("Ghostscript não encontrado. Instale o pacote ghostscript."))
    out = []
    for f in fs:
        p = uniq(od, f"{stem(f)}-compressed.pdf")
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
        save(w, uniq(od, f"{stem(f)}-protected.pdf"))
    return _("Pronto")

def unlock(fs, o, od):
    for f in fs:
        r = PdfReader(f)
        if r.is_encrypted and r.decrypt(o["senha"]) == 0:
            raise ValueError(_f("Senha incorreta para {name}", name=os.path.basename(f)))
        w = PdfWriter()
        for p in r.pages: w.add_page(p)
        save(w, uniq(od, f"{stem(f)}-unlocked.pdf"))
    return _("Pronto")

def to_images(fs, o, od):
    if not shutil.which("pdftoppm"): raise RuntimeError(_("Poppler não encontrado. Instale o pacote poppler-utils."))
    for f in fs:
        d = uniq(od, stem(f) + "-images"); os.makedirs(d)
        subprocess.run(["pdftoppm", "-r", o["dpi"].split()[0], "-" + o["fmt"], f, os.path.join(d, "page")], check=True)
    return _f("Imagens salvas em {name}", name=os.path.basename(d))

def from_images(fs, o, od):
    from PIL import Image
    ims = [Image.open(f).convert("RGB") for f in fs]
    p = uniq(od, "images.pdf"); ims[0].save(p, save_all=True, append_images=ims[1:])
    return _f("Criado {name}", name=os.path.basename(p))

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
]
EXT = {"pdf": (".pdf",), "img": (".png", ".jpg", ".jpeg", ".webp", ".bmp")}

# ───────────── estilo: branco, cinza, preto e amarelo ─────────────
CSS = """
window { background: #F4F4F2; color: #000; }
.rail { background: #000; padding: 24px 0; }
.brand { color: #fff; font-size: 26px; font-weight: 800; padding: 0 24px 28px 24px; }
button.tool { background: none; background-image: none; border: none; box-shadow: none; border-radius: 0;
              color: #A8A8A5; padding: 12px 24px; font-weight: 600; }
button.tool:hover { color: #fff; background: #1D1D1D; }
button.tool.on { color: #000; background: #FFD60A; font-weight: 800; }
.title { font-size: 44px; font-weight: 800; background-image: linear-gradient(to top, #FFD60A 36%, transparent 36%); }
.desc { color: #6E6E6B; font-size: 15px; }
.lab { font-weight: 700; margin-top: 6px; }
.zone { background: #fff; border: 2px dashed #B9B9B6; padding: 18px; }
.zone.hot { border-color: #000; background: #FFF1A8; }
.files { background: #fff; border: 1px solid #DCDCD9; }
.row { padding: 8px 12px; border-bottom: 1px solid #ECECEA; }
.dim { color: #8A8A87; }
button.mini { background: none; background-image: none; border: none; box-shadow: none; min-width: 28px; padding: 2px; color: #555; }
button.mini:hover { background: #FFD60A; color: #000; }
button.pick { background: #fff; background-image: none; border: 2px solid #000; border-radius: 0; box-shadow: none; padding: 8px 16px; font-weight: 700; }
button.pick:hover { background: #E4E4E2; }
button.go { background: #000; background-image: none; color: #FFD60A; border: none; border-radius: 0; box-shadow: none;
            padding: 14px 36px; font-size: 16px; font-weight: 800; }
button.go:hover { background: #FFD60A; color: #000; }
button.go:disabled { background: #B9B9B6; color: #fff; }
entry { border: 2px solid #000; border-radius: 0; background: #fff; box-shadow: none; padding: 8px 10px; min-height: 22px; }
entry:focus-within { border-color: #000; background: #FFF9D6; }
dropdown > button { background: #fff; background-image: none; border: 2px solid #000; border-radius: 0; box-shadow: none; padding: 6px 10px; }
.ok { color: #000; font-weight: 700; background: #FFD60A; padding: 6px 10px; }
.err { color: #fff; font-weight: 700; background: #000; padding: 6px 10px; }
scale:disabled { opacity: 0.4; }
scale trough { background: #CFCFCC; min-height: 6px; border-radius: 0; }
scale highlight { background: #000; border-radius: 0; }
scale slider { background: #FFD60A; border: 2px solid #000; border-radius: 0; min-width: 18px; min-height: 18px; box-shadow: none; }
checkbutton check { border: 2px solid #000; border-radius: 0; background: #fff; box-shadow: none; -gtk-icon-shadow: none; }
checkbutton check:checked { background: #FFD60A; color: #000; }
"""

# ───────────── interface ─────────────
class Win(Gtk.ApplicationWindow):
    def __init__(s, app):
        super().__init__(application=app, title=APP, default_width=1040, default_height=820)
        s.files, s.fields, s.outdir = [], {}, None
        css = Gtk.CssProvider()
        try: css.load_from_string(CSS)
        except AttributeError: css.load_from_data(CSS.encode())
        Gtk.StyleContext.add_provider_for_display(Gdk.Display.get_default(), css, Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION)

        root = Gtk.Box(); s.set_child(root)
        rail = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, css_classes=["rail"]); rail.set_size_request(230, -1)
        rail.append(Gtk.Label(label=f'{APP}<span foreground="#FFD60A">.</span>', use_markup=True, xalign=0, css_classes=["brand"]))
        s.btns = []
        for i, t in enumerate(TOOLS):
            b = Gtk.Button(css_classes=["tool"]); b.set_child(Gtk.Label(label=_(t[0]), xalign=0))
            b.connect("clicked", lambda _b, i=i: s.select(i)); rail.append(b); s.btns.append(b)
        root.append(rail)

        s.main = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=14, hexpand=True)
        for m in ("top", "bottom", "start", "end"): getattr(s.main, f"set_margin_{m}")(36)
        root.append(s.main)
        s.title = Gtk.Label(xalign=0, halign=Gtk.Align.START, css_classes=["title"])
        s.desc = Gtk.Label(xalign=0, css_classes=["desc"])
        s.main.append(s.title); s.main.append(s.desc)

        s.zone = Gtk.Box(spacing=14, css_classes=["zone"])
        s.zone.append(Gtk.Label(label=_("Solte os arquivos aqui ou"), hexpand=True, xalign=0))
        pb = Gtk.Button(label=_("Escolher arquivos"), css_classes=["pick"]); pb.connect("clicked", s.choose_files)
        s.zone.append(pb); s.main.append(s.zone)

        s.lb = Gtk.ListBox(selection_mode=Gtk.SelectionMode.NONE)
        s.lb.set_placeholder(Gtk.Label(label=_("Nenhum arquivo ainda"), css_classes=["dim"], margin_top=24, margin_bottom=24))
        sw = Gtk.ScrolledWindow(vexpand=True, min_content_height=120, css_classes=["files"]); sw.set_child(s.lb)
        s.main.append(sw)

        s.opts = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=4); s.main.append(s.opts)

        foot = Gtk.Box(spacing=12)
        s.outb = Gtk.Button(label=_("Salvar ao lado do original"), css_classes=["pick"]); s.outb.connect("clicked", s.choose_out)
        s.status = Gtk.Label(hexpand=True, xalign=0, ellipsize=Pango.EllipsizeMode.END)
        s.go = Gtk.Button(label=_("Executar"), css_classes=["go"]); s.go.connect("clicked", s.run)
        foot.append(s.outb); foot.append(s.status); foot.append(s.go); s.main.append(foot)

        dt = Gtk.DropTarget.new(Gdk.FileList, Gdk.DragAction.COPY)
        dt.connect("enter", lambda *a: (s.zone.add_css_class("hot"), Gdk.DragAction.COPY)[1])
        dt.connect("leave", lambda *a: s.zone.remove_css_class("hot"))
        dt.connect("drop", s.drop); s.main.add_controller(dt)
        s.select(0)

    def select(s, i):
        s.idx = i; T = TOOLS[i]
        for k, b in enumerate(s.btns):
            (b.add_css_class if k == i else b.remove_css_class)("on")
        s.title.set_label(_(T[0])); s.desc.set_label(_(T[1]))
        s.files = []; s.refresh(); s.say("")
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
                    w = Gtk.Entry(placeholder_text=extra, visibility=(kind != "password"))
            s.opts.append(w); s.fields[key] = (kind, extra, w)
            if len(fld) > 4: deps.append((w, fld[4]))
        def sync(*_a):
            for w, (k, v) in deps:
                _k, ex, c = s.fields[k]; w.set_sensitive(ex[c.get_selected()] == v)
        for k in {d[1][0] for d in deps}: s.fields[k][2].connect("notify::selected", sync)
        sync()

    def say(s, msg, cls=None):
        for c in ("ok", "err"): s.status.remove_css_class(c)
        s.status.set_label(msg)
        if cls: s.status.add_css_class(cls)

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

    def choose_out(s, _b):
        d = Gtk.FileChooserNative.new(_("Pasta de destino"), s, Gtk.FileChooserAction.SELECT_FOLDER, _("Escolher"), _("Cancelar"))
        def resp(d, r):
            if r == Gtk.ResponseType.ACCEPT:
                s.outdir = d.get_file().get_path(); s.outb.set_label(_f("Pasta: {name}", name=os.path.basename(s.outdir)))
        d.connect("response", resp); s._d2 = d; d.show()

    def refresh(s):
        while (c := s.lb.get_first_child()): s.lb.remove(c)
        for i, f in enumerate(s.files):
            r = Gtk.Box(spacing=8, css_classes=["row"])
            r.append(Gtk.Label(label=os.path.basename(f), xalign=0, hexpand=True, ellipsize=Pango.EllipsizeMode.MIDDLE))
            r.append(Gtk.Label(label=hum(os.path.getsize(f)), css_classes=["dim"]))
            for t, fn in (("↑", lambda i=i: s.move(i, -1)), ("↓", lambda i=i: s.move(i, 1)), ("✕", lambda i=i: s.rm(i))):
                b = Gtk.Button(label=t, css_classes=["mini"]); b.connect("clicked", lambda _b, fn=fn: fn()); r.append(b)
            s.lb.append(r)

    def move(s, i, d):
        j = i + d
        if 0 <= j < len(s.files): s.files[i], s.files[j] = s.files[j], s.files[i]; s.refresh()

    def rm(s, i): s.files.pop(i); s.refresh()

    def run(s, _b):
        if not s.files: return s.say(_("Adicione ao menos um arquivo."), "err")
        T = TOOLS[s.idx]; opt = {}
        for k, (kind, extra, w) in s.fields.items():
            if kind == "choice": opt[k] = extra[w.get_selected()]
            elif kind == "scale": opt[k] = w.get_value()
            elif kind == "check": opt[k] = w.get_active()
            else: opt[k] = w.get_text()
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
