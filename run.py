# Agrega galerias por rubro y corre build.py
import os, sys
ROOT = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, ROOT)
import content as C
g = {"C": C}; exec(open(os.path.join(ROOT, "galerias.py"), encoding="utf-8").read(), g)
C.GALERIAS = g["GALERIAS"]
src = open(os.path.join(ROOT, "build.py"), encoding="utf-8").read()
for a, b in [
    ('def obras(h="Trabajos que hicimos"):\n    items = "".join(', 'def obras(h="Trabajos que hicimos", lista=None):\n    if not lista: return ""\n    items = "".join('),
    ('for f, w, hh, t in C.TRABAJOS)', 'for f, w, hh, t in lista)'),
    ('{obras()}', '{obras(lista=C.TRABAJOS)}'),
]:
    assert src.count(a) == 1, a
    src = src.replace(a, b)
import re
NEW = '{obras("Trabajos de " + P["short"].lower(), C.GALERIAS.get(slug))}'
src, n = re.subn(r'\{obras\([^\n]*?pintor-de-casas-escobar[^\n]*?\}', lambda m: NEW, src, count=1)
if n == 0:
    i = src.index("def page_service"); j = src.index('{faq_html(P["faqs"])}', i)
    src = src[:j] + NEW + "\n" + src[j:]
css = os.path.join(ROOT, "static", "assets", "extra.css")
with open(css, "a", encoding="utf-8") as f:
    f.write("\n.wall .half,.wall .chalkline{display:none!important}.wall{grid-template-columns:repeat(2,1fr)!important}.wall .blk{grid-column:auto!important;transform:none}@media(min-width:821px){.wall{grid-template-columns:repeat(4,1fr)!important}}\n")
ns = {"__name__": "__main__", "__file__": os.path.join(ROOT, "build.py")}
exec(compile(src, "build.py", "exec"), ns)
