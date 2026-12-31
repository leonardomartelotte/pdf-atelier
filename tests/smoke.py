"""Abre a janela, executa as ferramentas e testa o editor e o organizador.
Uso: smoke.py <pdf_atelier.py> <pasta de trabalho> [partes]   partes: ferramentas,camadas,editor,organizar (padrão: todas)"""
import importlib.util, io, os, shutil, subprocess, sys, time, traceback
src, work = sys.argv[1:3]
PARTS = (sys.argv[3] if len(sys.argv) > 3 else "ferramentas,camadas,editor,organizar").split(",")
sys.argv = ["pdf-atelier"]
spec = importlib.util.spec_from_file_location("app", src)
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
from gi.repository import Gdk, GLib
from PIL import Image, ImageDraw, ImageFont
from pypdf import PdfReader, PdfWriter
from pypdf.generic import (ArrayObject, DecodedStreamObject, DictionaryObject, FloatObject, NameObject,
                           NumberObject, TextStringObject)

W = os.path.join(work, "100% teste é"); shutil.rmtree(W, ignore_errors=True); os.makedirs(W)
ims = [Image.effect_noise((2400, 3300), 12).convert("RGB") for _ in range(4)]
PNG, JPG, PDF = (os.path.join(W, n) for n in ("a.png", "b.jpg", "a.pdf"))
ims[0].save(PNG); ims[1].save(JPG)
ims[0].save(PDF, save_all=True, append_images=ims[1:], quality=95, resolution=300)
TEXT = {"Dividir": {"intervalos": "1-2;3-4"}, "Extrair páginas": {"paginas": "1-3"}, "Remover páginas": {"paginas": "2"},
        "Proteger": {"senha": "abc"}, "Desbloquear": {"senha": "abc"}, "Marca d'água": {"texto": "RASCUNHO"}, "Numerar páginas": {"inicio": "7"}}
failed = []
m.sign_dir = lambda d=os.path.join(W, "assinaturas"): (os.makedirs(d, exist_ok=True), d)[1]  # não toca nas do usuário
try: ImageFont.truetype("DejaVuSans.ttf", 60); FONT = True
except OSError: FONT = False

def form_pdf(path, rot):
    """Formulário com texto, caixa de seleção e lista, em uma página com recorte e rotação."""
    N, w = NameObject, PdfWriter(); pg = w.add_blank_page(500, 700)
    pg[N("/CropBox")] = ArrayObject(FloatObject(v) for v in (50, 40, 450, 640)); pg[N("/Rotate")] = NumberObject(rot)
    def field(rect, **kw):
        d = DictionaryObject({N("/Type"): N("/Annot"), N("/Subtype"): N("/Widget"), N("/F"): NumberObject(4),
                              N("/Rect"): ArrayObject(FloatObject(v) for v in rect),
                              N("/MK"): DictionaryObject({N("/R"): NumberObject(rot), N("/BC"): ArrayObject([FloatObject(0)])})})
        d.update({N("/" + k): v for k, v in kw.items()}); return w._add_object(d)
    def ap(code):
        st = DecodedStreamObject(); st.set_data(code)
        st.update({N("/Subtype"): N("/Form"), N("/BBox"): ArrayObject(FloatObject(v) for v in (0, 0, 20, 20))}); return w._add_object(st)
    states = DictionaryObject({N("/N"): DictionaryObject({N("/Sim"): ap(b"2 2 16 16 re f"), N("/Off"): ap(b"2 2 16 16 re S")})})
    wide = (100, 500, 300, 520) if rot in (0, 180) else (100, 300, 120, 500)
    fs = [field(wide, FT=N("/Tx"), T=TextStringObject("nome"), DA=TextStringObject("/Helv 0 Tf 0 g")),
          field((100, 440, 120, 460), FT=N("/Btn"), T=TextStringObject("aceito"), AP=states, AS=N("/Off"), V=N("/Off")),
          field((200, 400, 320, 420), FT=N("/Ch"), Ff=NumberObject(1 << 17), T=TextStringObject("uf"), DA=TextStringObject("/Helv 10 Tf 0 g"),
                Opt=ArrayObject([ArrayObject([TextStringObject("SP"), TextStringObject("São Paulo")])]))]
    pg[N("/Annots")] = ArrayObject(fs)
    w._root_object[N("/AcroForm")] = w._add_object(DictionaryObject({N("/Fields"): ArrayObject(fs), N("/XFA"): TextStringObject("x")}))
    with open(path, "wb") as fh: w.write(fh)

def until(ctx, cond, what=""):
    end = time.time() + 60
    while not cond():
        if time.time() > end: raise TimeoutError(what)
        ctx.iteration(False); time.sleep(0.005)

def text(path, *a): return subprocess.run(["pdftotext", *a, path, "-"], capture_output=True, text=True).stdout

def pages_pdf(path, names, size=(400, 600)):
    """PDF em que cada página traz o seu nome escrito."""
    import cairo
    sf = cairo.PDFSurface(path, *size); cr = cairo.Context(sf); cr.set_font_size(40)
    for n in names: cr.move_to(60, 100); cr.show_text(n); cr.show_page()
    sf.finish()

def layers():
    """Numeração, marca d'água e OCR em páginas giradas e recortadas: texto certo, no lugar certo, sem mexer no original."""
    P = os.path.join; o = {"say": lambda _m: None, "paginas": ""}
    searchable, numbered, watermarked = ("pesquisavel", "numerado", "marcado") if m.LANG == "pt" else ("searchable", "numbered", "watermarked")
    # página escaneada, guardada deitada e exibida em pé pela rotação
    im = Image.new("RGB", (1240, 1754), "white"); d = ImageDraw.Draw(im)
    for y, s in ((200, "Relatório anual"), (1500, "Assinatura do responsável")):
        d.text((150, y), s, fill="black", font=ImageFont.truetype("DejaVuSans.ttf", 60) if FONT else ImageFont.load_default(60))
    for rot in (0, 90, 180, 270):
        scan = P(W, f"scan{rot}.pdf"); im.rotate(rot, expand=True).save(scan, resolution=150)
        r = PdfReader(scan); w = PdfWriter(); w.add_page(r.pages[0]); w.pages[0].rotate(rot); w.write(scan)
        m.ocr([scan], {**o, "idioma": "Português e inglês"}, W); out = P(W, f"scan{rot}-{searchable}.pdf")
        assert "Relatório anual" in text(out) and "responsável" in text(out), text(out)
        top = text(out, "-x", "0", "-y", "0", "-W", "600", "-H", "300", "-layout")
        assert "Relatório" in top and "responsável" not in top, ("posição", rot, top)
        assert m.render_png(scan, 0, 50) == m.render_png(out, 0, 50), "a aparência mudou"
        assert "pesquis" in m.ocr([out], {**o, "idioma": "Inglês"}, W) or "searchable text" in m.ocr([out], {**o, "idioma": "Inglês"}, W)
    src = P(W, "n.pdf"); pages_pdf(src, "ABCDE")
    r = PdfReader(src); w = PdfWriter()
    for i, p in enumerate(r.pages): w.add_page(p); w.pages[i].rotate(90 * (i % 4))
    w.write(src)
    m.number([src], {**o, "posicao": "No alto, à direita", "formato": "1 / 10", "inicio": "3", "paginas": "2-4"}, W)
    out = P(W, f"n-{numbered}.pdf")
    got = [text(out, "-f", str(k), "-l", str(k), "-x", "%d" % (pw * .7), "-y", "0", "-W", "300", "-H", "60").strip().split("\n")[0].replace(" ", "")
           for k, pw in zip(range(1, 6), (400, 600, 400, 600, 400))]
    assert got == ["", "3/5", "4/5", "5/5", ""], got
    m.watermark([src], {**o, "texto": "RASCUNHO", "direcao": "Horizontal", "cor": "Vermelho", "opacidade": 20}, W)
    out = P(W, f"n-{watermarked}.pdf"); assert text(out).count("RASCUNHO") == 5, text(out)
    px = Image.open(io.BytesIO(m.render_png(out, 0, 72))).convert("RGB").crop((60, 270, 340, 330)); lo = min(px.getdata(), key=lambda c: c[1])
    assert 190 < lo[1] < 225 and lo[0] > 240, ("opacidade", lo)
    for bad in ({"inicio": "x", "posicao": "Embaixo, no centro", "formato": "1"},):
        try: m.number([src], {**o, **bad}, W); raise AssertionError("aceitou número inválido")
        except ValueError: pass

def organizer(w, ctx):
    g = w.organizer; w.select(m.ORGANIZE); src, extra = os.path.join(W, "org.pdf"), os.path.join(W, "extra.pdf")
    pages_pdf(src, "ABCDEF"); pages_pdf(extra, ["X", "Y"], (700, 300)); g.open(src); assert g.path, g.status.get_label()
    def pick(*ix):
        g.model.unselect_all()
        for i in ix: g.model.select_item(i, False)
    def names(): return "".join("XY"[l.n] if l.path == extra else "ABCDEF"[l.n] for l in g.state())
    until(ctx, lambda: len(g.thumbs.cache) >= 6, "miniaturas"); assert all(g.thumbs.cache.values())
    assert not g.dirty and not g.undo.get_sensitive()
    pick(0, 2); g.move_to(5); assert names() == "BDEACF" and g.picked() == [3, 4], (names(), g.picked())
    g.shift(1); assert names() == "BDEFAC"; g.shift(-1); assert names() == "BDEACF"
    pick(1); g.turn(90); pick(2); g.delete(); assert names() == "BDACF"
    pick(0); g.insert([extra]); assert names() == "BXYDACF" and g.picked() == [1, 2]
    g.step(-1); assert names() == "BDACF"; g.step(-1); g.step(-1); g.step(-1); assert names() == "BDEFAC", names()
    for _i in range(9): g.step(1)
    assert names() == "BXYDACF" and g.dirty and not g.redo.get_sensitive()
    pick(1); g.turn(270)
    pick(*range(7)); g.delete(); assert names() == "BXYDACF", "não pode apagar tudo"
    def saved(fn):
        before = set(os.listdir(W)); fn(); until(ctx, g.go.get_sensitive); assert g.status.has_css_class("ok"), g.status.get_label()
        return os.path.join(W, (set(os.listdir(W)) - before).pop())
    pick(0, 3); part = saved(g.save_selection); assert "".join(text(part).split()) == "BD" and g.dirty
    out = saved(g.save); r = PdfReader(out)
    assert "".join(text(out).split()) == "BXYDACF", text(out)
    assert [p.rotation for p in r.pages] == [0, 270, 0, 90, 0, 0, 0] and not g.dirty, [p.rotation for p in r.pages]
    pick(0); g.insert([src]); again = saved(g.save); assert "".join(text(again).split()) == "BABCDEFXYDACF"  # o mesmo arquivo duas vezes
    organize_form(w, ctx, g, pick, saved); tool_forms()
    g.dirty = False
    return os.path.basename(out)

def group_pdf(path):
    """Três páginas com campo simples, campos agrupados por nome e um grupo de opções espalhado pelas páginas."""
    N, T, D = NameObject, TextStringObject, DictionaryObject; w = PdfWriter(); pgs = [w.add_blank_page(400, 600) for _i in range(3)]
    def ap(code):
        st = DecodedStreamObject(); st.set_data(code)
        st.update({N("/Subtype"): N("/Form"), N("/BBox"): ArrayObject(FloatObject(v) for v in (0, 0, 20, 20))}); return w._add_object(st)
    def wid(i, y, **kw):
        d = D({N("/Type"): N("/Annot"), N("/Subtype"): N("/Widget"), N("/F"): NumberObject(4), N("/P"): pgs[i].indirect_reference,
               N("/Rect"): ArrayObject(FloatObject(v) for v in (50, y, 250 if "FT" in kw else 70, y + 20))})
        d.update({N("/" + k): v for k, v in kw.items()}); r = w._add_object(d); pgs[i].setdefault(N("/Annots"), ArrayObject()).append(r); return r
    one = wid(0, 500, FT=N("/Tx"), T=T("nome"), V=T("Ana")); person = w._add_object(D({N("/T"): T("pessoa")}))
    person.get_object()[N("/Kids")] = ArrayObject([wid(0, 450, FT=N("/Tx"), T=T("rua"), Parent=person), wid(1, 450, FT=N("/Tx"), T=T("cep"), V=T("SEGREDO"), Parent=person)])
    radio = w._add_object(D({N("/T"): T("op"), N("/FT"): N("/Btn"), N("/Ff"): NumberObject(1 << 15), N("/V"): N("/S1")}))
    radio.get_object()[N("/Kids")] = ArrayObject([wid(i, 400, Parent=radio, AS=N("/S1" if i == 1 else "/Off"), AP=D({N("/N"): D({
        N(f"/S{i}"): ap(b"2 2 16 16 re f"), N("/Off"): ap(b"2 2 16 16 re S")})})) for i in range(3)])
    w._root_object[N("/AcroForm")] = w._add_object(D({N("/Fields"): ArrayObject([one, person, radio]), N("/DA"): T("/Helv 12 Tf 0 g")})); w.write(path)

def form_fields(path):
    """Nome completo → valor de cada campo; confere se todo campo está em uma página e aponta para ela."""
    r = PdfReader(path); at = {a.idnum: p.indirect_reference.idnum for p in r.pages for a in m.dget(p, "/Annots") or []}; out = {}
    def walk(refs, pre):
        for ref in refs:
            f = ref.get_object(); n = pre + str(f.get("/T", ""))
            if "/Kids" in f and any("/T" in k.get_object() for k in f["/Kids"]): walk(f["/Kids"], n + "."); continue
            assert n not in out, ("nome repetido", n); out[n] = f.get("/V"); assert m.inherited(f, "/FT") != "/Tx" or m.inherited(f, "/DA"), n
            for k in f.get("/Kids", [ref]): assert at[k.idnum] == k.get_object().raw_get("/P").idnum, n
    walk(m.dget(m.dget(r.trailer["/Root"], "/AcroForm"), "/Fields"), ""); return out

def tool_forms():
    """As ferramentas que copiam páginas também mantêm os campos editáveis."""
    src = os.path.join(W, "ferr.pdf"); group_pdf(src); P = lambda n: os.path.join(W, n); full = {"nome": "Ana", "pessoa.rua": None, "pessoa.cep": "SEGREDO", "op": "/S1"}
    def run(fn, name, want, **o):
        fn([src if name != "ferr-protected-unlocked.pdf" else P("ferr-protected.pdf")], o, W); got = form_fields(P(name)); assert got == want, (name, got)
    m.pick(True)([src], {"paginas": "3,1"}, W); assert form_fields(P("ferr-extracted.pdf")) == {"nome": "Ana", "pessoa.rua": None, "op": "/Off"}
    run(m.pick(False), "ferr-edited.pdf", {"pessoa.cep": "SEGREDO", "op": "/S1"}, paginas="1")
    run(m.rotate, "ferr-rotated.pdf", full, angulo="90°", paginas="2"); assert [p.rotation for p in PdfReader(P("ferr-rotated.pdf")).pages] == [0, 90, 0]
    part = "parte" if m.LANG == "pt" else "part"
    run(m.split, f"ferr-{part}2.pdf", {"pessoa.cep": "SEGREDO", "op": "/S1"}, modo="Uma página por arquivo", intervalos="")
    assert form_fields(P(f"ferr-{part}1.pdf")) == {"nome": "Ana", "pessoa.rua": None, "op": "/Off"}
    m.protect([src], {"senha": "abc"}, W); run(m.unlock, "ferr-protected-unlocked.pdf", full, senha="abc")
    assert not PdfReader(P("ferr-protected-unlocked.pdf")).is_encrypted

def organize_form(w, ctx, g, pick, saved):
    """Os campos continuam editáveis depois de organizar, e nada das páginas apagadas fica no arquivo."""
    src = os.path.join(W, "grupo.pdf"); group_pdf(src); g.open(src)
    pick(2); g.move_to(0); out = saved(g.save)
    assert form_fields(out) == {"nome": "Ana", "pessoa.rua": None, "pessoa.cep": "SEGREDO", "op": "/S1"}, form_fields(out)
    e = w.editor; w.select(m.WRITE); e.open(out); e.go_page(1); f = e.page["fields"]; assert len(f) == 3, f  # preenche o arquivo organizado
    e.click(f[1]["x"] + 5, f[1]["y"] + 5); e.tv.get_buffer().set_text("Rua Nova"); e.finish(); f = e.page["fields"][2]; e.click(f["x"] + 5, f["y"] + 5)
    before = set(os.listdir(W)); e.save(); until(ctx, e.go.get_sensitive); assert e.status.has_css_class("ok"), e.status.get_label()
    got = form_fields(os.path.join(W, (set(os.listdir(W)) - before).pop())); assert (got["pessoa.rua"], got["op"]) == ("Rua Nova", "/S0"), got
    w.select(m.ORGANIZE); g.open(src); pick(1); g.delete(); out = saved(g.save)
    assert form_fields(out) == {"nome": "Ana", "pessoa.rua": None, "op": "/Off"}, form_fields(out)
    r = PdfReader(out); assert "SEGREDO" not in "".join(str(r.get_object(i)) for i in range(1, int(r.trailer["/Size"])))
    g.open(src); pick(2); g.insert([src]); got = form_fields(saved(g.save))
    assert got == {k + s if "." not in k else k.replace(".", s + "."): v for s in ("", "-2") for k, v in
                   (("nome", "Ana"), ("pessoa.rua", None), ("pessoa.cep", "SEGREDO"), ("op", "/S1"))}, got
    for rot in (0, 90):  # formulário com recorte, giro e XFA: a aparência não muda
        f = os.path.join(W, f"of{rot}.pdf"); form_pdf(f, rot); g.open(f); g.insert([src]); out = saved(g.save)
        assert m.render_png(f, 0, 72) == m.render_png(out, 0, 72) and {"nome", "nome-2", "aceito", "uf"} <= set(form_fields(out)), form_fields(out)
    e.dirty = False

def history(w, ctx):
    """Desfazer/refazer e assinaturas no editor."""
    e = w.editor; w.select(m.WRITE); src = os.path.join(W, "hist.pdf"); pages_pdf(src, "AB"); e.open(src); until(ctx, lambda: e.img, "página")
    def items(): return [i.get("text", "img") for p in e.doc.pages for i in p["items"]]
    e.click(60, 300); e.tv.get_buffer().set_text("um"); e.finish(); assert e.undo.get_sensitive()
    e.go_page(1); e.click(60, 300); e.tv.get_buffer().set_text("dois"); e.finish(); assert items() == ["um", "dois"]
    e.step(-1); assert items() == ["um"] and e.n == 1; e.step(-1); assert items() == [] and e.n == 0 and not e.dirty
    e.step(1); assert items() == ["um"] and e.dirty
    e.select(e.page["items"][0]); x = e.sel["x"]
    for _i in range(5): e.key(None, Gdk.KEY_Right, 0, 0)
    e.size.set_value(30); assert e.page["items"][0]["size"] == 30
    e.step(-1); assert e.page["items"][0]["size"] == 12 and e.page["items"][0]["x"] == x + 5
    e.step(-1); assert e.page["items"][0]["x"] == x, "setas seguidas são um passo só"
    e.select(e.page["items"][0]); e.delete(); assert items() == []; e.step(-1); assert items() == ["um"]
    assert m.signatures() == [], m.signatures()
    pad = m.SignPad(e); pad.begin(None, 50, 50)
    for k in range(1, 40): pad.move(None, k * 5, (k % 7) * 6)
    pad.save(); assert items() == ["um", "img"] and len(m.signatures()) == 1
    photo = Image.new("RGB", (900, 600), (228, 224, 215)); ImageDraw.Draw(photo).line((200, 300, 500, 250, 700, 340), fill=(20, 30, 90), width=9)
    p = os.path.join(W, "foto.jpg"); photo.save(p); e.import_signature(p); assert len(m.signatures()) == 2, e.status.get_label()
    im = Image.open(m.signatures()[0] if Image.open(m.signatures()[0]).width < 600 else m.signatures()[1])
    assert 480 < im.width < 530 and im.size[1] < 120 and im.getpixel((2, 2))[3] == 0, im.size
    assert all(os.stat(s).st_mode & 0o77 == 0 for s in m.signatures())
    blank = os.path.join(W, "vazia.png"); Image.new("RGB", (300, 200), "white").save(blank); e.import_signature(blank)
    assert e.status.has_css_class("err") and len(m.signatures()) == 2
    e.dirty = False

def editor(w, ctx, rot):
    def type_(text): e.tv.get_buffer().set_text(text); e.finish()
    def center(f): return f["x"] + f["w"] / 2, f["y"] + f["h"] / 2
    src = os.path.join(W, f"form{rot}.pdf"); form_pdf(src, rot); e = w.editor
    w.select(m.WRITE); e.open(src); assert e.doc, e.status.get_label()
    until(ctx, lambda: e.img)
    assert e.page["w"] == (400 if rot in (0, 180) else 600), e.page["w"]
    name, box, uf = e.page["fields"]
    e.click(*center(name)); type_("João Ação")
    e.click(*center(box)); e.doc.values[uf["key"]] = "SP"
    e.click(60, 300); type_("Olá, çãé Ω")
    e.click(60, 340); type_("   ")  # texto vazio não vira item
    e.add_image(PNG, 300, 60); e.add_image(JPG, 200, 350)
    assert [i["kind"] for i in e.page["items"]] == ["text", "image", "image"]
    e.delete(); assert len(e.page["items"]) == 2
    before = set(os.listdir(W)); e.save(); until(ctx, e.go.get_sensitive)
    assert e.status.has_css_class("ok"), e.status.get_label()
    out = os.path.join(W, (set(os.listdir(W)) - before).pop()); r = PdfReader(out); pg = r.pages[0]
    vals = {a.get_object()["/T"]: a.get_object() for a in pg["/Annots"]}
    assert (vals["nome"]["/V"], vals["aceito"]["/AS"], vals["uf"]["/V"]) == ("João Ação", "/Sim", "SP"), vals
    assert "/XFA" not in r.trailer["/Root"]["/AcroForm"]
    txt = subprocess.run(["pdftotext", "-cropbox", "-layout", out, "-"], capture_output=True, text=True).stdout
    for t in ("Olá, çãé Ω", "João Ação", "São Paulo"): assert t in txt, (t, txt)
    # o arquivo salvo tem de ficar igual ao que a tela mostra
    a = m.render_page(out, 0, 72); assert (a.get_width(), a.get_height()) == (e.page["w"], e.page["h"])
    def dark(x, y, ww, hh):
        d, st = bytes(a.get_data()), a.get_stride()
        return any(d[j * st + i * 4] < 110 for j in range(int(y), int(y + hh)) for i in range(int(x), int(x + ww)))
    t = e.page["items"][0]
    assert dark(t["x"], t["y"], *m.item_size(t)) and dark(box["x"] + 6, box["y"] + 6, 8, 8), "posição"
    e.dirty = False
    return os.path.basename(out)

def names(w, ctx):
    """Nome escolhido antes de gravar: nas ferramentas, no editor e no organizador; nunca sobrescreve."""
    def new_files(fn, view):
        before = set(os.listdir(W)); fn(); until(ctx, view.go.get_sensitive); return set(os.listdir(W)) - before
    def tool(name, files, typed, **fields):
        w.select([t[0] for t in m.TOOLS].index(name)); w.add_paths(files); w.fname.entry.set_text(typed)
        for k, v in fields.items(): w.fields[k][2].set_text(v)
        return new_files(lambda: w.run(None), w)
    one, two = os.path.join(W, "nomes-1.pdf"), os.path.join(W, "nomes-2.pdf"); pages_pdf(one, "AB"); pages_pdf(two, "CD")
    assert tool("Agrupar", [one, two], "  Meu relatório.PDF ") == {"Meu relatório.pdf"}, w.status.get_label()
    assert new_files(lambda: w.run(None), w) == {"Meu relatório-2.pdf"}
    w.fname.entry.set_text("a/b"); assert new_files(lambda: w.run(None), w) == set() and w.status.has_css_class("err")
    part = "parte" if m.LANG == "pt" else "part"
    assert tool("Dividir", [one], "cap") == {f"cap-{part}1.pdf", f"cap-{part}2.pdf"}, w.status.get_label()
    assert tool("PDF em imagens", [one], "fotos v1.2") == {"fotos v1.2"}
    assert new_files(lambda: w.run(None), w) == {"fotos v1.2-2"}, "pasta repetida"
    assert tool("Girar", [one], "") == {"nomes-1-rotated.pdf"}
    w.select([t[0] for t in m.TOOLS].index("Girar")); w.add_paths([one]); w.fname.entry.set_text("ignorado"); w.add_paths([two])
    assert not w.fname.entry.get_sensitive()  # vários arquivos: cada um usa o próprio nome
    assert new_files(lambda: w.run(None), w) == {"nomes-1-rotated-2.pdf", "nomes-2-rotated.pdf"}
    g = w.organizer; w.select(m.ORGANIZE); g.open(one); g.model.select_item(0, True); g.turn(90); g.fname.entry.set_text("ordem final")
    assert new_files(g.save, g) == {"ordem final.pdf"}, g.status.get_label()
    e = w.editor; w.select(m.WRITE); e.open(one); e.click(60, 300); e.tv.get_buffer().set_text("oi"); e.finish(); e.fname.entry.set_text("assinado")
    assert new_files(e.save, e) == {"assinado.pdf"}, e.status.get_label()
    g.dirty = e.dirty = False

def check(app):
    w = m.Win(app); w.present(); ctx = GLib.MainContext.default()
    for i, tool in enumerate(m.TOOLS if "ferramentas" in PARTS else []):
        for custom in ((False, True) if tool[0] == "Comprimir" else (False,)):
            w.select(i)
            before = set(os.listdir(W))
            w.add_paths([PNG, JPG] if tool[2] == "img" else
                        [os.path.join(W, "a-protected.pdf")] if tool[0] == "Desbloquear" else [PDF])
            for k, v in TEXT.get(tool[0], {}).items(): w.fields[k][2].set_text(v)
            if custom:
                w.fields["nivel"][2].set_selected(3)
                for k in ("cinza", "web", "meta"): w.fields[k][2].set_active(True)
            try:
                w.run(None); end = time.time() + 90
                while not w.go.get_sensitive() and time.time() < end:
                    ctx.iteration(False); time.sleep(0.005)
                ok = w.status.has_css_class("ok") and set(os.listdir(W)) != before
                msg = w.status.get_label()
            except Exception as e:
                ok, msg = False, repr(e)
            print("OK  " if ok else "FAIL", tool[0], "(personalizada)" if custom else "", "-", msg, flush=True)
            if not ok: failed.append(tool[0])
    jobs = [("ferramentas", "Nomes escolhidos", lambda: names(w, ctx)), ("camadas", "Camadas", layers)] + [("editor", f"Escrever no PDF ({r}°)", lambda r=r: editor(w, ctx, r)) for r in (0, 90, 180, 270)]
    jobs += [("editor", "Desfazer e assinaturas", lambda: history(w, ctx)), ("organizar", "Organizar páginas", lambda: organizer(w, ctx))]
    for part, name, fn in jobs:
        if part not in PARTS: continue
        try: print("OK  ", name, "-", fn() or "", flush=True)
        except Exception as e:
            traceback.print_exc(); print("FAIL", name, "-", repr(e), flush=True); failed.append(name)
    app.quit()

class App(m.App):
    def do_activate(s): check(s)

App().run()
sys.exit(1 if failed else 0)
