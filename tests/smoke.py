"""Abre a janela, executa as 10 ferramentas e preenche um PDF no editor. Uso: smoke.py <pdf_atelier.py> <pasta de trabalho>"""
import importlib.util, os, shutil, subprocess, sys, time, traceback
src, work = sys.argv[1:3]
sys.argv = ["pdf-atelier"]
spec = importlib.util.spec_from_file_location("app", src)
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
from gi.repository import GLib
from PIL import Image
from pypdf import PdfReader, PdfWriter
from pypdf.generic import (ArrayObject, DecodedStreamObject, DictionaryObject, FloatObject, NameObject,
                           NumberObject, TextStringObject)

W = os.path.join(work, "100% teste é"); shutil.rmtree(W, ignore_errors=True); os.makedirs(W)
ims = [Image.effect_noise((2400, 3300), 12).convert("RGB") for _ in range(4)]
PNG, JPG, PDF = (os.path.join(W, n) for n in ("a.png", "b.jpg", "a.pdf"))
ims[0].save(PNG); ims[1].save(JPG)
ims[0].save(PDF, save_all=True, append_images=ims[1:], quality=95, resolution=300)
TEXT = {"Dividir": {"intervalos": "1-2;3-4"}, "Extrair páginas": {"paginas": "1-3"}, "Remover páginas": {"paginas": "2"},
        "Proteger": {"senha": "abc"}, "Desbloquear": {"senha": "abc"}}
failed = []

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

def editor(w, ctx, rot):
    def until(cond):
        end = time.time() + 60
        while not cond():
            if time.time() > end: raise TimeoutError(e.status.get_label())
            ctx.iteration(False); time.sleep(0.005)
    def type_(text): e.tv.get_buffer().set_text(text); e.finish()
    def center(f): return f["x"] + f["w"] / 2, f["y"] + f["h"] / 2
    src = os.path.join(W, f"form{rot}.pdf"); form_pdf(src, rot); e = w.editor
    w.select(m.WRITE); e.open(src); assert e.doc, e.status.get_label()
    until(lambda: e.img)
    assert e.page["w"] == (400 if rot in (0, 180) else 600), e.page["w"]
    name, box, uf = e.page["fields"]
    e.click(*center(name)); type_("João Ação")
    e.click(*center(box)); e.doc.values[uf["key"]] = "SP"
    e.click(60, 300); type_("Olá, çãé Ω")
    e.click(60, 340); type_("   ")  # texto vazio não vira item
    e.add_image(PNG, 300, 60); e.add_image(JPG, 200, 350)
    assert [i["kind"] for i in e.page["items"]] == ["text", "image", "image"]
    e.delete(); assert len(e.page["items"]) == 2
    before = set(os.listdir(W)); e.save(); until(e.go.get_sensitive)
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

def check(app):
    w = m.Win(app); w.present(); ctx = GLib.MainContext.default()
    for i, tool in enumerate(m.TOOLS):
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
    for rot in (0, 90, 180, 270):
        try: print("OK  ", "Escrever no PDF", f"({rot}°)", "-", editor(w, ctx, rot), flush=True)
        except Exception as e:
            traceback.print_exc(); print("FAIL", "Escrever no PDF", f"({rot}°)", "-", repr(e), flush=True); failed.append("Escrever")
    app.quit()

class App(m.App):
    def do_activate(s): check(s)

App().run()
sys.exit(1 if failed else 0)
