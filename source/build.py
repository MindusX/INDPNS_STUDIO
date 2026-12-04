#!/usr/bin/env python3
"""Builds the static site into ../site. Run: python3 build.py"""
import hashlib, html, json, shutil, pathlib
from c_services import S
from c_faq import F
from c_articles import A

ROOT = pathlib.Path(__file__).parent
OUT = ROOT.parent / "site"
BASE = "https://studio.indpns.com"
EN, FR, ES = {}, {}, {}

def key(t):
    k = "k" + hashlib.md5("|".join(t).encode()).hexdigest()[:9]
    EN[k], FR[k], ES[k] = t
    return k
def e(s): return html.escape(s, quote=True)
def el(tag, t, attrs=""):
    return f'<{tag} data-i18n="{key(t)}"{" " + attrs if attrs else ""}>{e(t[0])}</{tag}>'
def T(t): return el("span", t)
def at(name, t): return f'{name}="{e(t[0])}" data-i18n-{name}="{key(t)}"'
def same(s): return (s, s, s)

# ---------- icons ----------
ICONS = {
 "window":'<rect x="3" y="4" width="22" height="20" rx="2"/><path d="M3 10h22M7 7h.1M10 7h.1M8 15h8M8 19h12"/>',
 "grid":'<rect x="3" y="3" width="9" height="9" rx="1"/><rect x="16" y="3" width="9" height="9" rx="1"/><rect x="3" y="16" width="9" height="9" rx="1"/><path d="M20.500 16v9M16 20.500h9"/>',
 "layers":'<path d="M14 3 25 9 14 15 3 9zM3 14l11 6 11-6M3 19l11 6 11-6"/>',
 "spark":'<path d="M12 4c1 6 3 8 9 9-6 1-8 3-9 9-1-6-3-8-9-9 6-1 8-3 9-9zM22 3v6M19 6h6"/>',
 "bag":'<path d="M6 9h16l1.500 16h-19zM10 11V7a4 4 0 0 1 8 0v4"/>',
 "stalls":'<path d="M3 11 5 4h18l2 7M3 11a3.700 3.700 0 0 0 7.300 0 3.700 3.700 0 0 0 7.400 0 3.700 3.700 0 0 0 7.300 0M5 15v10h18V15M11 25v-6h6v6"/>',
 "card":'<rect x="3" y="6" width="22" height="16" rx="2"/><path d="M3 11h22M7 18h5"/>',
 "cloud":'<path d="M8 22a5 5 0 0 1-.500-10 7 7 0 0 1 13.500 1.500A4.300 4.300 0 0 1 20.500 22z"/>',
 "refresh":'<path d="M23 11A10 10 0 0 0 5 10M5 4v6h6M5 17a10 10 0 0 0 18 1M23 24v-6h-6"/>',
 "plug":'<path d="M10 3v6M18 3v6M7 9h14v4a7 7 0 0 1-14 0zM14 20v5"/>',
 "tool":'<path d="M18 4a6.500 6.500 0 0 0-7 8.500L3.500 20a2.800 2.800 0 0 0 4 4l7.500-7.500A6.500 6.500 0 0 0 23.500 9l-4 4-4-1-1-4z"/>',
 "doc":'<path d="M7 3h10l6 6v16H7zM17 3v6h6M11 15h8M11 19h8"/>',
 "globe":'<circle cx="14" cy="14" r="11"/><path d="M3 14h22M14 3c-7 7-7 15 0 22 7-7 7-15 0-22"/>',
}
def icon(n): return f'<svg class="ico" viewBox="0 0 28 28" aria-hidden="true">{ICONS[n]}</svg>'
LOGO = '<svg viewBox="0 0 32 32" aria-hidden="true"><path fill="#13A889" d="M16 2 30 9 16 16 2 9z"/><path fill="#21C7B7" d="m2 14.500 4-2 10 5 10-5 4 2-14 7z"/><path fill="#FF6B4A" d="m2 21 4-2 10 5 10-5 4 2-14 7z"/></svg>'

# ---------- shared strings ----------
START = ("Start a project","Démarrer un projet","Iniciar un proyecto")
WORK = ("Explore our work","Découvrir nos réalisations","Ver nuestro trabajo")
QUOTE = ("Request a quote","Demander un devis","Solicitar presupuesto")
HOME = ("Home","Accueil","Inicio")
NAV = [("services",("Services","Services","Servicios")),("solutions",("Solutions","Solutions","Soluciones")),
 ("portfolio",("Portfolio","Réalisations","Portafolio")),("process",("Process","Méthode","Proceso")),
 ("pricing",("Pricing","Tarifs","Precios")),("about",("About","À propos","Nosotros")),
 ("resources",("Resources","Ressources","Recursos")),("contact",("Contact","Contact","Contacto"))]
LABEL = dict(NAV); LABEL["faq"] = ("FAQ","FAQ","Preguntas frecuentes")
LABEL.update(privacy=("Privacy Policy","Politique de confidentialité","Política de privacidad"),
 legal=("Legal Notice","Mentions légales","Aviso legal"), terms=("Terms and Conditions","Conditions générales","Términos y condiciones"))
TAGLINE = ("International digital engineering, software development, AI solutions, SaaS engineering and business technology.",
 "Ingénierie numérique internationale, développement logiciel, solutions d'IA, ingénierie SaaS et technologies d'entreprise.",
 "Ingeniería digital internacional, desarrollo de software, soluciones de IA, ingeniería SaaS y tecnología empresarial.")

def header(cur):
    items = ""
    for slug, label in NAV:
        cp = ' aria-current="page"' if slug == cur else ""
        link = el("a", label, f'class="nl" href="/{slug}"{cp}')
        if slug == "services":
            subs = "".join("<li>" + el("a", s["name"], f'href="/services#{s["slug"]}"') + "</li>" for s in S)
            toggle = ("Show services list","Afficher la liste des services","Mostrar lista de servicios")
            items += f'<li class="has-sub">{link}<button type="button" class="sub-toggle" aria-expanded="false" aria-controls="sub" {at("aria-label",toggle)}>▾</button><ul class="dropdown" id="sub">{subs}</ul></li>'
        else:
            items += f"<li>{link}</li>"
    langs = "".join(f'<button type="button" data-lang="{c}" aria-pressed="{"true" if c=="en" else "false"}" aria-label="{n}" lang="{c}">{c.upper()}</button>' for c,n in (("en","English"),("fr","Français"),("es","Español")))
    return f'''<a class="skip" href="#main" data-i18n="{key(("Skip to content","Aller au contenu","Ir al contenido"))}">Skip to content</a>
<header class="header"><div class="wrap bar">
<a class="logo" href="/">{LOGO}<div><b>Studio</b> <span>INDPNS</span></div></a>
<button type="button" class="burger" aria-expanded="false" aria-controls="nav" {at("aria-label",("Menu","Menu","Menú"))}><i></i><i></i><i></i></button>
<nav class="nav" id="nav" {at("aria-label",("Main navigation","Navigation principale","Navegación principal"))}><ul>{items}</ul>
<div class="lang" role="group" aria-label="Language / Langue / Idioma">{langs}</div>
{el("a",START,'class="btn btn-primary" href="/contact"')}</nav>
</div></header>'''

def footer():
    def col(title, slugs):
        return "<div>" + el("h2", title) + "<ul>" + "".join("<li>" + el("a", LABEL[s], f'href="/{s}"') + "</li>" for s in slugs) + "</ul></div>"
    social = "".join(f'<li hidden><a data-social="{k}" rel="noopener" target="_blank">{n}</a></li>' for k,n in (("github","GitHub"),("linkedin","LinkedIn"),("x","X"),("facebook","Facebook")))
    return f'''<footer class="footer"><div class="wrap"><div class="cols">
<div><a class="logo" href="/">{LOGO}<div><b>Studio</b> <span>INDPNS</span></div></a>{el("p",TAGLINE)}
<ul><li>{el("a",QUOTE,'href="/contact"')}</li><li><a hidden data-email="show">Email</a></li><li><a hidden data-whatsapp rel="noopener" target="_blank">WhatsApp</a></li></ul>
<ul data-social-group hidden>{social}</ul></div>
{col(("Studio","Studio","Estudio"),["services","solutions","portfolio","process","pricing"])}
{col(("Company","Entreprise","Empresa"),["about","resources","faq","contact"])}
{col(("Legal","Informations légales","Legal"),["privacy","legal","terms"])}
</div><div class="legal-line"><span>© <span data-year>2026</span> Studio INDPNS</span><a href="https://indpns.com/" rel="noopener">indpns.com</a></div></div></footer>'''

def final_cta(title=("Have a project in mind?","Un projet en tête ?","¿Tiene un proyecto en mente?"),
              text=("Tell us what you want to build or improve. We will review it and reply with questions or a proposed next step.",
                    "Dites-nous ce que vous voulez créer ou améliorer. Nous l'étudierons et répondrons avec des questions ou une prochaine étape.",
                    "Cuéntenos qué quiere crear o mejorar. Lo revisaremos y responderemos con preguntas o un siguiente paso.")):
    return f'<section class="sec-dark final"><div class="wrap">{el("h2",title)}{el("p",text,"class=\"lead\"")}<div class="actions">{el("a",START,"class=\"btn btn-primary\" href=\"/contact\"")}{el("a",WORK,"class=\"btn btn-line\" href=\"/portfolio\"")}</div></div></section>'

def page_hero(h1, lead, crumbs):
    lis = "<li>" + el("a", HOME, 'href="/"') + "</li>"
    for label, url in crumbs:
        lis += "<li>" + (el("a", label, f'href="{url}"') if url else el("span", label, 'aria-current="page"')) + "</li>"
    return f'<section class="page-hero"><div class="wrap"><nav {at("aria-label",("Breadcrumb","Fil d’Ariane","Ruta de navegación"))}><ol class="crumbs">{lis}</ol></nav>{el("h1",h1)}{el("p",lead,"class=\"lead\"")}</div></section>'

def head_block(title, text=None):
    return '<div class="head">' + el("h2", title) + (el("p", text, 'class="lead"') if text else "") + "</div>"

PAGES = []
def write(path, title, desc, body, cur="", scripts=(), ld=(), noindex=False):
    url = BASE + ("/" if path == "index" else "/" + path)
    full = tuple((x + " | Studio INDPNS") if path != "index" else x for x in title)
    lds = "".join(f'<script type="application/ld+json">{json.dumps(d, ensure_ascii=False)}</script>' for d in ld)
    js = "".join(f'<script src="/assets/js/{n}.js" defer></script>' for n in ("config","translations","main","navigation","interactions",*scripts))
    robots = '<meta name="robots" content="noindex">' if noindex else f'<link rel="canonical" href="{url}">'
    doc = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{el("title",full)}
<meta name="description" {at("content",desc)}>
{robots}
<meta name="theme-color" content="#102B35">
<meta property="og:type" content="website"><meta property="og:site_name" content="Studio INDPNS">
<meta property="og:title" content="{e(full[0])}"><meta property="og:description" content="{e(desc[0])}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{BASE}/assets/images/og.png">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{e(full[0])}">
<meta name="twitter:description" content="{e(desc[0])}"><meta name="twitter:image" content="{BASE}/assets/images/og.png">
<link rel="icon" href="/assets/icons/favicon.svg" type="image/svg+xml">
<link rel="preload" href="/assets/fonts/dmsans.woff" as="font" type="font/woff" crossorigin>
<link rel="stylesheet" href="/assets/css/main.css">
<link rel="stylesheet" href="/assets/css/responsive.css">
<link rel="stylesheet" href="/assets/css/animations.css">
{lds}{js}
</head>
<body>
{header(cur)}
<main id="main">
{body}
</main>
{footer()}
</body>
</html>
'''
    f = OUT / (path + ".html"); f.parent.mkdir(parents=True, exist_ok=True); f.write_text(doc, encoding="utf-8")
    if not noindex: PAGES.append(url)

def crumbs_ld(label, path):
    return {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
        {"@type":"ListItem","position":1,"name":"Home","item":BASE+"/"},
        {"@type":"ListItem","position":2,"name":label,"item":BASE+"/"+path}]}

def qa(i, q, a, level="h3", opened=False):
    return f'<div class="qa"><{level}><button type="button" data-acc{" data-open" if opened else ""} aria-expanded="true" aria-controls="{i}">{T(q)}</button></{level}><div class="panel" id="{i}">{el("p",a)}</div></div>'

def ticks(items, cls="ticks"):
    return f'<ul class="{cls}">' + "".join(el("li", x) for x in items) + "</ul>"
def tags(items):
    return '<ul class="tags">' + "".join(el("li", x) for x in items) + "</ul>"

exec((ROOT / "pages.py").read_text(encoding="utf-8"))
