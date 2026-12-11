# -*- coding: utf-8 -*-
"""Genera el sitio estático en dist/. Uso: npm install && python3 build.py (o run.py)"""
import json, os, re, shutil, html, datetime
from urllib.parse import quote
import content as C, hashlib, img

# Galerías por rubro (galerias.py usa C.TRABAJOS)
_g = {"C": C}
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "galerias.py"), encoding="utf-8").read(), _g)
C.GALERIAS = _g["GALERIAS"]

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "dist")
ASSET_V = {}  # hashes de los archivos ya generados en dist/assets
TODAY = datetime.date.today().isoformat()

def _lastmod():
    """Fecha del último commit (no la del build), para que el sitemap no cambie en cada deploy."""
    try:
        import subprocess
        d = subprocess.run(["git", "log", "-1", "--format=%cs"], cwd=os.path.dirname(os.path.abspath(__file__)),
                           capture_output=True, text=True, timeout=5).stdout.strip()
        return d or TODAY
    except Exception:
        return TODAY

LASTMOD = _lastmod()
e = html.escape

def wa_link(text):
    return f"https://wa.me/{C.WA}?text={quote(text)}"

WA_DEFAULT = wa_link("Hola Miqueas, vi tu web y quiero pedir un presupuesto.")

LOGO = ('<svg class="mark" viewBox="0 0 40 28" aria-hidden="true" focusable="false">'
        '<rect x="0" y="0" width="19" height="8" rx="1"/><rect x="21" y="0" width="19" height="8" rx="1"/>'
        '<rect x="0" y="10" width="9" height="8" rx="1"/><rect x="11" y="10" width="18" height="8" rx="1"/>'
        '<rect x="31" y="10" width="9" height="8" rx="1"/>'
        '<rect x="0" y="20" width="19" height="8" rx="1"/><rect x="21" y="20" width="19" height="8" rx="1"/>'
        '<line class="chalk" x1="-2" y1="15" x2="42" y2="13"/></svg>')

WA_PATH = ('<path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2Zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.2-.4.7-1.4.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2-.1-.1-.3-.2-.5-.3Z"/>')
WA_SPRITE = '<svg width="0" height="0" style="position:absolute" aria-hidden="true"><symbol id="wa" viewBox="0 0 24 24">' + WA_PATH + '</symbol></svg>'
WA_ICON = '<svg class="ico" aria-hidden="true" focusable="false"><use href="#wa"/></svg>'

def ver(f):
    """Hash del archivo tal como se publica (dist/assets/...), para romper la caché cuando cambia."""
    if f not in ASSET_V:
        ASSET_V[f] = hashlib.md5(open(os.path.join(OUT, "assets", f), "rb").read()).hexdigest()[:8]
    return ASSET_V[f]

def url(slug):
    return f"{C.BASE_URL}/" + (f"{slug}/" if slug else "")

def href(slug):
    return "/" + (f"{slug}/" if slug else "")

# ---------- Schema ----------
def business_schema():
    return {
        "@type": ["HomeAndConstructionBusiness", "Electrician", "Plumber", "HousePainter"],
        "@id": f"{C.BASE_URL}/#negocio",
        "name": C.NAME,
        "alternateName": "Blockedilix",
        "url": f"{C.BASE_URL}/",
        "telephone": C.PHONE_E164,
        "image": [f"{C.BASE_URL}/og.png"] + [f"{C.BASE_URL}/trabajos/{f}.webp" for f, _, _, _ in C.TRABAJOS],
        "logo": f"{C.BASE_URL}/logo.png",
        "description": C.HOME["desc"],
        "founder": {"@type": "Person", "name": C.PERSON},
        "address": {"@type": "PostalAddress", "addressLocality": "Loma Verde",
                    "addressRegion": "Buenos Aires", "addressCountry": "AR"},
        "areaServed": [{"@type": "City", "name": z} for z in C.ZONAS_ESCOBAR + C.ZONAS_CERCA],
        "knowsLanguage": "es-AR",
        "makesOffer": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": n,
                        "url": url(s)}} for s, n, _ in C.SERVICIOS],
        "contactPoint": [{"@type": "ContactPoint", "telephone": C.PHONE_E164, "name": "Miqueas",
                         "contactType": "customer service", "availableLanguage": "es"},
                         {"@type": "ContactPoint", "telephone": C.PAPA_E164, "name": C.PAPA,
                         "contactType": "customer service", "availableLanguage": "es"}],
    }

def faq_schema(faqs):
    return {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}

def crumbs_schema(items):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": url(s)} for i, (n, s) in enumerate(items)]}

def ld(graph):
    data = {"@context": "https://schema.org", "@graph": graph}
    return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False).replace("</", "<\\/") + "</script>"

# ---------- Partes ----------
# Marca que hay JS y, si hay animaciones, oculta el hero hasta que arranquen (máx. 2,5 s)
HEAD_JS = ("<script>document.documentElement.className+=' js';"
           "if(!matchMedia('(prefers-reduced-motion: reduce)').matches){document.documentElement.className+=' fx-wait';"
           "setTimeout(function(){document.documentElement.classList.remove('fx-wait')},2500)}</script>")
def head(title, desc, slug, schema):
    return f"""<!doctype html>
<html lang="es-AR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url(slug)}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="theme-color" content="#24282C">
<meta property="og:type" content="website">
<meta property="og:locale" content="es_AR">
<meta property="og:site_name" content="{C.NAME}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url(slug)}">
<meta property="og:image" content="{C.BASE_URL}/og.png">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="geo.region" content="AR-B"><meta name="geo.placename" content="Escobar, Buenos Aires">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/og-icon.png">
<link rel="manifest" href="/site.webmanifest">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..900&display=swap">
<link rel="stylesheet" href="/assets/site.min.css?v={ver('site.min.css')}">
{HEAD_JS}
{ld(schema)}
</head>
<body>
{WA_SPRITE}
<a class="skip" href="#contenido">Ir al contenido</a>
<header class="top">
  <div class="wrap top-in">
    <a class="brand" href="/"><img class="logo" src="/logo.png" width="90" height="60" alt="Blockedilix, Miqueas Block: electricidad, plomería, pintura y albañilería"></a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="nav-principal"><span class="menu-ico" aria-hidden="true"></span><span class="menu-txt">Menú</span></button>
    <nav class="nav" id="nav-principal" aria-label="Principal">
      <a href="/#servicios">Servicios</a><a href="/#trabajos">Trabajos</a><a href="/#zonas">Zonas</a><a href="/#preguntas">Preguntas</a><a href="/#contacto">Contacto</a>
    </nav>
    <a class="btn btn-wa btn-sm" href="{WA_DEFAULT}" rel="noopener">{WA_ICON}<span>WhatsApp</span></a>
  </div>
</header>
<main id="contenido">
"""

def foot():
    serv = "".join(f'<li><a href="{href(s)}">{e(n)} en Escobar</a></li>' for s, n, _ in C.SERVICIOS)
    year = datetime.date.today().year
    return f"""</main>
<footer class="foot">
  <div class="wrap foot-in">
    <div>
      <p class="brand brand-foot"><span>Blockedilix</span></p>
      <p>{C.NAME} y su papá, {C.PAPA}: electricidad, plomería, pintura, albañilería y herrería.<br>Desde {C.BASE_TOWN}, Escobar.</p>
      <p>Miqueas: <a class="nowrap" href="{WA_DEFAULT}" rel="noopener">WhatsApp {C.PHONE_SHOW}</a><br>{C.PAPA} (papá): <a class="nowrap" href="https://wa.me/{C.PAPA_WA}" rel="noopener">WhatsApp {C.PAPA_SHOW}</a></p>
    </div>
    <div><p class="foot-h">Servicios</p><ul>{serv}</ul></div>
    <div><p class="foot-h">Zonas</p><ul><li><a href="/">Belén de Escobar y Loma Verde</a></li><li><a href="/zonas/garin-maschwitz/">Garín e Ingeniero Maschwitz</a></li><li><a href="/#zonas">Matheu, Maquinista Savio y alrededores</a></li></ul></div>
  </div>
  <div class="wrap foot-legal"><p>© {year} {C.NAME}. Visita y presupuesto sin cargo.</p><p>Web hecha por <a href="https://www.instagram.com/raiku.webs/" rel="noopener">Raiku</a></p></div>
</footer>
<a class="wa-bar" href="{WA_DEFAULT}" rel="noopener">{WA_ICON}<span>Pedir presupuesto por WhatsApp</span></a>
<script src="/assets/site.js?v={ver('site.js')}" defer></script>
<script src="/assets/vendor/lenis.min.js?v={ver('vendor/lenis.min.js')}" defer></script>
<script src="/assets/vendor/gsap.min.js?v={ver('vendor/gsap.min.js')}" defer></script>
<script src="/assets/vendor/ScrollTrigger.min.js?v={ver('vendor/ScrollTrigger.min.js')}" defer></script>
<script src="/assets/fx.js?v={ver('fx.js')}" defer></script>
</body>
</html>
"""

def wall():
    s = {slug: (n, d) for slug, n, d in C.SERVICIOS}
    def blk(slug):
        n, d = s[slug]
        return f'<a class="blk" href="{href(slug)}"><strong>{e(n)}</strong><span>{e(d)}</span></a>'
    order = [blk(s) for s, _, _ in C.SERVICIOS] + [
             f'<a class="blk blk-wa" href="{WA_DEFAULT}" rel="noopener"><strong>Visita sin cargo</strong><span>Escribinos por WhatsApp</span></a>']
    return '<div class="wall" id="servicios">' + "".join(order) + '</div>'

def obras(h="Trabajos que hicimos", lista=None):
    if not lista:
        return ""
    items = "".join(f'<figure class="obra"><img src="/trabajos/{f}.webp" width="{w}" height="{hh}" loading="lazy" decoding="async" alt="{e(t)}"><figcaption>{e(t)}</figcaption></figure>' for f, w, hh, t in lista)
    return f'<section class="sec" id="trabajos"><div class="wrap"><h2>{e(h)}</h2><div class="obras obras-n{len(lista)}">{items}</div></div></section>'

def trust():
    items = "".join(f"<li><strong>{e(t)}</strong><span>{e(d)}</span></li>" for t, d in C.CONFIANZA)
    return f'<ul class="trust">{items}</ul>'

def faq_html(faqs, h="Preguntas frecuentes"):
    items = "".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in faqs)
    return f'<section class="sec" id="preguntas"><div class="wrap narrow"><h2>{h}</h2>{items}</div></section>'

def contact(service=""):
    opts = "".join(f"<option>{e(n)}</option>" for _, n, _ in C.SERVICIOS)
    sel = f' data-default="{e(service)}"' if service else ""
    zonas = "".join(f"<option>{e(z)}</option>" for z in C.ZONAS_ESCOBAR + C.ZONAS_CERCA) + "<option>Otra zona</option>"
    return f"""<section class="sec sec-dark" id="contacto"><div class="wrap contact">
  <div>
    <h2>Pedí tu visita y presupuesto sin cargo</h2>
    <p>Contanos qué necesitás y, si podés, mandá fotos o un video del lugar. Con eso te pasamos el precio o coordinamos para verlo.</p>
    <p class="contact-direct"><a class="btn btn-wa" href="{WA_DEFAULT}" rel="noopener">{WA_ICON}<span>Escribir por WhatsApp</span></a>
    <a class="btn btn-line" href="tel:{C.PHONE_E164}">Llamar al {C.PHONE_SHOW}</a></p>
    <p class="otro">También podés escribirle a {C.PAPA}, el papá de Miqueas: <a href="https://wa.me/{C.PAPA_WA}?text={quote('Hola Marcos, vi la web y quiero pedir un presupuesto.')}" rel="noopener" class="nowrap">WhatsApp {C.PAPA_SHOW}</a></p>
  </div>
  <form class="form" id="wa-form" action="https://wa.me/{C.WA}" method="get"{sel}><input type="hidden" name="text" value="Hola Miqueas, vi tu web y quiero pedir un presupuesto.">
    <label>Tu nombre<input name="nombre" autocomplete="given-name" required></label>
    <label>Qué necesitás<select name="servicio">{opts}<option>Varias cosas</option></select></label>
    <label>Zona<select name="zona">{zonas}</select></label>
    <label>Contanos el trabajo<textarea name="detalle" rows="3" placeholder="Ej.: se corta la luz en la cocina cuando prendo el microondas"></textarea></label>
    <button class="btn btn-wa" type="submit">{WA_ICON}<span>Enviar por WhatsApp</span></button>
    <p class="form-note">Se abre WhatsApp con tu mensaje listo para enviar.</p>
  </form>
</div></section>"""

def zonas_html():
    esc = "".join(f"<li>{e(z)}</li>" for z in C.ZONAS_ESCOBAR)
    cer = "".join(f"<li>{e(z)}</li>" for z in C.ZONAS_CERCA)
    return f"""<section class="sec" id="zonas"><div class="wrap">
  <h2>Dónde trabajamos</h2>
  <div class="zonas">
    <div><h3>Partido de Escobar</h3><ul class="chips">{esc}</ul>
    <p>Vivimos en Loma Verde, dentro del mismo partido. Más info para <a href="/zonas/garin-maschwitz/">Garín e Ingeniero Maschwitz</a>.</p></div>
    <div><h3>También vamos a</h3><ul class="chips">{cer}</ul>
    <p>Para otras zonas de Buenos Aires, consultanos.</p></div>
  </div>
</div></section>"""

def related(cur):
    items = "".join(f'<li><a href="{href(s)}">{e(n)}</a></li>' for s, n, _ in C.SERVICIOS if s != cur)
    return f'<section class="sec"><div class="wrap"><h2>Lo hacemos todo</h2><p>Si tu trabajo necesita más de un oficio, no hace falta llamar a nadie más.</p><ul class="related">{items}</ul></div></section>'

def crumbs_html(items):
    parts = []
    for i, (n, s) in enumerate(items):
        if i < len(items) - 1:
            parts.append(f'<a href="{href(s)}">{e(n)}</a>')
        else:
            parts.append(f'<span aria-current="page">{e(n)}</span>')
    return '<nav class="crumbs" aria-label="Ruta">' + " / ".join(parts) + "</nav>"

TEXT_LINKS = {"ver página de techos": "impermeabilizacion-de-techos-escobar",
              "ver página de pisos": "colocacion-de-pisos-escobar"}

def links(t):
    for txt, slug in TEXT_LINKS.items():
        t = t.replace(txt, f'<a href="{href(slug)}">{txt}</a>')
    return t

def body_sections(sections):
    out = []
    for h2, blocks in sections:
        inner = ""
        for b in blocks:
            if isinstance(b, list):
                inner += '<ul class="ticks">' + "".join(f"<li>{links(e(x))}</li>" for x in b) + "</ul>"
            else:
                inner += f"<p>{e(b)}</p>"
        out.append(f"<h2>{e(h2)}</h2>{inner}")
    return "".join(out)

# ---------- Páginas ----------
def mini(doc):
    doc = re.sub(r">\s+<", "><", doc)
    return re.sub(r"\n\s*", "\n", doc)

def write(slug, doc):
    doc = mini(doc)
    path = os.path.join(OUT, slug, "index.html") if slug else os.path.join(OUT, "index.html")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w", encoding="utf-8").write(doc)

def page_home():
    H = C.HOME
    schema = [business_schema(), {"@type": "WebSite", "@id": f"{C.BASE_URL}/#web", "url": f"{C.BASE_URL}/",
              "name": C.NAME, "inLanguage": "es-AR"}, faq_schema(H["faqs"])]
    valor = "".join(f"<li><strong>{e(t)}</strong><span>{e(d)}</span></li>" for t, d in C.VALORAN)
    doc = head(H["title"], H["desc"], "", schema) + f"""
<section class="hero"><div class="wrap">
  <h1>{e(H["h1"])}</h1>
  <p class="lead">{e(H["lead"])}</p>
  <p class="cta-row"><a class="btn btn-wa" href="{WA_DEFAULT}" rel="noopener">{WA_ICON}<span>Pedir presupuesto por WhatsApp</span></a>
  <a class="btn btn-line" href="tel:{C.PHONE_E164}">Llamar al {C.PHONE_SHOW}</a></p>
  {wall()}
</div></section>
<section class="sec"><div class="wrap">{trust()}</div></section>
{obras(lista=C.TRABAJOS)}
<section class="sec"><div class="wrap split">
  <div><h2>Un solo contacto para toda la casa</h2>
  <p>La mayoría de los arreglos tocan más de un oficio. Una pérdida de agua termina en un revoque y una pared pintada. Un baño nuevo lleva cañerías, cables, cerámicos y pintura. Cuando lo hacen varias personas distintas, cada una espera a la otra.</p>
  <p>Nosotros somos padre e hijo y hacemos todo: arrancamos, seguimos en orden y te entregamos el trabajo terminado y limpio.</p></div>
  <div><h2>Lo que más valoran nuestros clientes</h2><ul class="valor">{valor}</ul></div>
</div></section>
<section class="sec recorrido"><div class="wrap">
  <h2>Cómo pedir un trabajo</h2>
  <ol class="steps">
    <li><strong>Escribinos por WhatsApp</strong><span>Contanos qué pasa y mandá fotos o un video.</span></li>
    <li><strong>Te pasamos el presupuesto</strong><span>Sin cargo, con visita incluida si hace falta verlo.</span></li>
    <li><strong>Hacemos el trabajo</strong><span>El día acordado, con la casa cuidada y limpia al terminar.</span></li>
  </ol>
</div></section>
{zonas_html()}
{faq_html(H["faqs"])}
{contact()}
""" + foot()
    write("", doc)

def page_service(slug, P, is_zone=False):
    trail = [("Inicio", ""), (P["short"], slug)]
    schema = [business_schema(), crumbs_schema(trail), faq_schema(P["faqs"])]
    if not is_zone:
        schema.append({"@type": "Service", "name": f'{P["service"]} en Escobar', "serviceType": P["service"],
                       "url": url(slug), "description": P["desc"], "provider": {"@id": f"{C.BASE_URL}/#negocio"},
                       "areaServed": [{"@type": "City", "name": z} for z in C.ZONAS_ESCOBAR]})
    first = P["short"]
    if is_zone:
        msg = wa_link("Hola Miqueas, vi tu web. Necesito un presupuesto en Garín/Maschwitz.")
        btn = "Pedir presupuesto por WhatsApp"
    else:
        msg = wa_link(f"Hola Miqueas, vi tu web. Necesito presupuesto de {first.lower()}.")
        btn = f"Pedir presupuesto de {first.lower()}"
    doc = head(P["title"], P["desc"], slug, schema) + f"""
<section class="hero hero-sm"><div class="wrap">
  {crumbs_html(trail)}
  <h1>{e(P["h1"])}</h1>
  <p class="lead">{e(P["lead"])}</p>
  <p class="cta-row"><a class="btn btn-wa" href="{msg}" rel="noopener">{WA_ICON}<span>{e(btn)}</span></a>
  <a class="btn btn-line" href="tel:{C.PHONE_E164}">Llamar al {C.PHONE_SHOW}</a></p>
</div></section>
<section class="sec"><div class="wrap">{trust()}</div></section>
<section class="sec"><div class="wrap narrow prose">{body_sections(P["sections"])}
{"" if is_zone else f'<h2>Zonas</h2><p>Trabajamos en {", ".join(C.ZONAS_ESCOBAR[:-1])} y {C.ZONAS_ESCOBAR[-1]}. También en Pilar, Tigre, Nordelta, Campana y alrededores. Ver <a href="/zonas/garin-maschwitz/">Garín e Ingeniero Maschwitz</a>.</p>'}
</div></section>
{obras("Trabajos de " + P["short"].lower(), C.GALERIAS.get(slug))}
{faq_html(P["faqs"])}
{related(slug)}
{contact("" if is_zone else first)}
""" + foot()
    write(slug, doc)

def page_404():
    doc = head("Página no encontrada | " + C.NAME, "La página que buscás no existe.", "", [])
    doc = doc.replace('<meta name="robots" content="index, follow, max-image-preview:large">', '<meta name="robots" content="noindex">')
    doc = re.sub(r'<link rel="canonical"[^>]*>\n?', '', doc)
    doc = re.sub(r'<meta property="og:url"[^>]*>\n?', '', doc)
    doc += f"""<section class="hero hero-sm"><div class="wrap"><h1>Esta página no existe</h1>
<p class="lead">Puede que el enlace esté mal escrito. Volvé al inicio o escribinos directo.</p>
<p class="cta-row"><a class="btn btn-line" href="/">Ir al inicio</a><a class="btn btn-wa" href="{WA_DEFAULT}" rel="noopener">{WA_ICON}<span>Escribir por WhatsApp</span></a></p>
</div></section>""" + foot()
    open(os.path.join(OUT, "404.html"), "w", encoding="utf-8").write(mini(doc))

def extras():
    slugs = [""] + [s for s, _, _ in C.SERVICIOS] + [C.ZONA["slug"]]
    urls = "".join(f"<url><loc>{url(s)}</loc><lastmod>{LASTMOD}</lastmod></url>" for s in slugs)
    open(os.path.join(OUT, "sitemap.xml"), "w", encoding="utf-8").write(
        f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
    open(os.path.join(OUT, "robots.txt"), "w", encoding="utf-8").write(f"User-agent: *\nAllow: /\n\nSitemap: {C.BASE_URL}/sitemap.xml\n")
    open(os.path.join(OUT, "site.webmanifest"), "w", encoding="utf-8").write(json.dumps({
        "name": C.NAME, "short_name": "Miqueas Block", "start_url": "/", "display": "browser",
        "background_color": "#E6E4DF", "theme_color": "#24282C",
        "icons": [{"src": "/favicon.svg", "sizes": "any", "type": "image/svg+xml"},
                  {"src": "/og-icon.png", "sizes": "512x512", "type": "image/png"}]}))
    # llms.txt: resumen para buscadores con IA
    lines = [f"# {C.NAME}", "", f"> {C.HOME['desc']}", "",
             f"- WhatsApp Miqueas: +54 9 {C.PHONE_SHOW}", f"- WhatsApp {C.PAPA} (papá): +54 9 {C.PAPA_SHOW}", "- Base: Loma Verde, partido de Escobar, Buenos Aires, Argentina",
             "- Seguro para ingresar a barrios cerrados. Visita y presupuesto sin cargo.",
             "- Padre e hijo: 20 y 5 años de oficio.", "", "## Servicios"]
    lines += [f"- [{n} en Escobar]({url(s)}): {d}" for s, n, d in C.SERVICIOS]
    lines += ["", "## Zonas", "- " + ", ".join(C.ZONAS_ESCOBAR + C.ZONAS_CERCA)]
    open(os.path.join(OUT, "llms.txt"), "w", encoding="utf-8").write("\n".join(lines) + "\n")


def main():
    if os.path.exists(OUT):
        shutil.rmtree(OUT)
    os.makedirs(OUT)
    shutil.copytree(os.path.join(ROOT, "static"), OUT, dirs_exist_ok=True)
    css = open(os.path.join(OUT, "assets", "site.css"), encoding="utf-8").read() + open(os.path.join(OUT, "assets", "extra.css"), encoding="utf-8").read()
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    css = re.sub(r"\s*\n\s*", "", css)
    open(os.path.join(OUT, "assets", "site.min.css"), "w", encoding="utf-8").write(css)
    os.remove(os.path.join(OUT, "assets", "site.css")); os.remove(os.path.join(OUT, "assets", "extra.css"))
    img.make(OUT)
    vend = os.path.join(OUT, "assets", "vendor"); os.makedirs(vend, exist_ok=True)
    nm = os.path.join(ROOT, "node_modules")
    for src in ["gsap/dist/gsap.min.js", "gsap/dist/ScrollTrigger.min.js", "lenis/dist/lenis.min.js"]:
        js = open(os.path.join(nm, src), encoding="utf-8").read()
        js = re.sub(r"\n?//# sourceMappingURL=\S+\s*$", "\n", js)  # el .map no se publica
        open(os.path.join(vend, os.path.basename(src)), "w", encoding="utf-8").write(js)
    page_home()
    for slug, P in C.PAGES.items():
        page_service(slug, P)
    page_service(C.ZONA["slug"], C.ZONA, is_zone=True)
    page_404()
    extras()
    print("ok", sum(len(f) for _, _, f in os.walk(OUT)), "archivos")

if __name__ == "__main__":
    main()
