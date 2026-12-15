"""Abre a janela e executa as 10 ferramentas. Uso: smoke.py <pdf_atelier.py> <pasta de trabalho>"""
import importlib.util, os, shutil, sys, time
src, work = sys.argv[1:3]
sys.argv = ["pdf-atelier"]
spec = importlib.util.spec_from_file_location("app", src)
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
from gi.repository import GLib
from PIL import Image

W = os.path.join(work, "100% teste é"); shutil.rmtree(W, ignore_errors=True); os.makedirs(W)
ims = [Image.effect_noise((2400, 3300), 12).convert("RGB") for _ in range(4)]
PNG, JPG, PDF = (os.path.join(W, n) for n in ("a.png", "b.jpg", "a.pdf"))
ims[0].save(PNG); ims[1].save(JPG)
ims[0].save(PDF, save_all=True, append_images=ims[1:], quality=95, resolution=300)
TEXT = {"Dividir": {"intervalos": "1-2;3-4"}, "Extrair páginas": {"paginas": "1-3"}, "Remover páginas": {"paginas": "2"},
        "Proteger": {"senha": "abc"}, "Desbloquear": {"senha": "abc"}}
failed = []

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
    app.quit()

class App(m.App):
    def do_activate(s): check(s)

App().run()
sys.exit(1 if failed else 0)
