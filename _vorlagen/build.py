# -*- coding: utf-8 -*-
"""Erzeugt die statischen Demo-Seiten unter <repo>/demos/<slug>-a|b/.
Aufruf: python3 build.py /pfad/zum/repo
Kein Build-Step für GitHub Pages nötig – das Ergebnis sind reine HTML/CSS/JS-Dateien."""
import os, sys, html, urllib.parse, shutil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content import BUSINESSES

HERE = os.path.dirname(os.path.abspath(__file__))
FONT_SRC = os.path.join(HERE, "fonts")
# Lokal gehostete Schriften (Fontsource, SIL Open Font License) – keine Verbindung zu Google Fonts
FONTS = {
  "Fraunces": ("fraunces-latin-wght-normal.woff2", "100 900"),
  "Inter": ("inter-latin-wght-normal.woff2", "100 900"),
  "Bricolage Grotesque": ("bricolage-grotesque-latin-wght-normal.woff2", "200 800"),
  "DM Sans": ("dm-sans-latin-wght-normal.woff2", "100 1000"),
  "Cormorant Garamond": ("cormorant-garamond-latin-wght-normal.woff2", "300 700"),
  "Manrope": ("manrope-latin-wght-normal.woff2", "200 800"),
  "Unbounded": ("unbounded-latin-wght-normal.woff2", "200 900"),
  "Space Grotesk": ("space-grotesk-latin-wght-normal.woff2", "300 700"),
  "Playfair Display": ("playfair-display-latin-wght-normal.woff2", "400 900"),
  "Source Sans 3": ("source-sans-3-latin-wght-normal.woff2", "200 900"),
  "Archivo Black": ("archivo-black-latin-400-normal.woff2", "400"),
  "Archivo": ("archivo-latin-wght-normal.woff2", "100 900"),
}
def families(t):
    out = []
    for stack in (t["display"], t["body"]):
        for part in stack.split(","):
            n = part.strip().strip("'\"")
            if n in FONTS and n not in out:
                out.append(n)
    return out
def fontface_css(t):
    return "".join(f"@font-face{{font-family:'{n}';font-style:normal;font-weight:{FONTS[n][1]};font-display:swap;src:url('./fonts/{FONTS[n][0]}') format('woff2')}}\n" for n in families(t))
REPO = sys.argv[1] if len(sys.argv) > 1 else "."
E = html.escape

ICONS = {
 "phone": '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/>',
 "wa": '<path d="M3 21l1.6-4.7A9 9 0 1 1 8 19.5z"/><path d="M9 9.5c0 3 2.5 5.5 5.5 5.5l1.2-1.3-1.9-1-0.9.8a4 4 0 0 1-2.4-2.4l.8-.9-1-1.9z"/>',
 "pin": '<path d="M12 22s7-6.1 7-12a7 7 0 1 0-14 0c0 5.9 7 12 7 12z"/><circle cx="12" cy="10" r="2.6"/>',
 "clock": '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 "mail": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
 "insta": '<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r=".8" fill="currentColor"/>',
 "route": '<path d="M3 11l18-8-8 18-2-8z"/>',
 "leaf": '<path d="M5 21c0-9 6-15 16-16-1 10-7 16-16 16z"/><path d="M5 21l7-7"/>',
 "cash": '<rect x="2" y="6" width="20" height="12" rx="2"/><circle cx="12" cy="12" r="2.5"/><path d="M6 10v4M18 10v4"/>',
 "sun": '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>',
 "parking": '<rect x="3" y="3" width="18" height="18" rx="4"/><path d="M9 17V7h4a3 3 0 0 1 0 6H9"/>',
 "bus": '<rect x="4" y="3" width="16" height="15" rx="3"/><path d="M4 11h16M8 21v-3M16 21v-3"/><circle cx="8" cy="14.5" r=".8" fill="currentColor"/><circle cx="16" cy="14.5" r=".8" fill="currentColor"/>',
 "tv": '<rect x="2" y="5" width="20" height="13" rx="2"/><path d="M8 21h8M12 18v3"/>',
 "users": '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20a6.5 6.5 0 0 1 13 0"/><path d="M16 4.5a3.5 3.5 0 0 1 0 7M18 14a6 6 0 0 1 4 6"/>',
 "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
}
def icon(name):
    return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>'

def addr_q(b):
    return urllib.parse.quote_plus(f"{b['legal_name']}, {b['street']}, {b['zip_city']}")
def route_url(b):
    return "https://www.google.com/maps/dir/?api=1&destination=" + urllib.parse.quote_plus(f"{b['street']}, {b['zip_city']}")
def map_src(b):
    return "https://maps.google.com/maps?q=" + urllib.parse.quote_plus(f"{b['street']}, {b['zip_city']}") + "&z=16&output=embed"
def wa_url(b):
    return f"https://wa.me/{b['wa']}?text=" + urllib.parse.quote(f"Hallo {b['name']}, ich habe eine Frage:")

def theme_css(t, variant):
    if variant == "a":
        return (":root{"
          f"--font-display:{t['display']};--font-body:{t['body']};--display-weight:{t['weight']};"
          f"--bg:{t['bg']};--ink:{t['ink']};--muted:{t['muted']};--soft:{t['soft']};--line:{t['line']};"
          f"--accent:{t['accent']};--on-accent:{t['on_accent']};--accent-light:{t['accent_light']};--radius:{t['radius']}"
          "}\n")
    return (":root{"
      f"--font-display:{t['display']};--font-body:{t['body']};--display-weight:{t['weight']};--display-case:{t['case']};"
      f"--bg:{t['bg']};--ink:{t['ink']};--soft:{t['soft']};--line:{t['line']};"
      f"--accent:{t['accent']};--on-accent:{t['on_accent']};--accent-2:{t['accent2']};--radius:{t['radius']}"
      "}\n")

# ---------------------------------------------------------------- Bausteine
def head(b, v, title, desc):
    t = b["theme_a"] if v == "a" else b["theme_b"]
    preloads = "".join(f'<link rel="preload" href="./fonts/{FONTS[n][0]}" as="font" type="font/woff2" crossorigin>\n' for n in families(t))
    return f"""<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<meta name="robots" content="noindex, nofollow">
<meta name="theme-color" content="{t['ink'] if v == 'a' else t['accent']}">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:image" content="{b['img_hero']}">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='16' fill='{urllib.parse.quote(t['accent'])}'/%3E%3Ctext x='32' y='44' font-size='34' text-anchor='middle' fill='white' font-family='Georgia'%3E{E(b['name'][0])}%3C/text%3E%3C/svg%3E">
{preloads}<link rel="stylesheet" href="./style.css">
</head>
"""

def nav_items(b):
    return [("index.html", "Start"), (b["karte_file"], b["karte_label"]), ("ueber-uns.html", "Über uns"), ("kontakt.html", "Kontakt")]

def demo_bar(b):
    return (f'<div class="demo-bar">Unverbindlicher Design-Entwurf – nicht die offizielle Website von {E(b["legal_name"])}. '
            f'<a href="../../index.html">Zur Übersicht</a></div>')

def header(b, v, active, transparent=False):
    links = "".join(
        f'<li><a href="./{f}"{" aria-current=\"page\"" if f == active else ""}>{E(l)}</a></li>' for f, l in nav_items(b))
    if v == "a":
        cls = "site-header is-transparent" if transparent else "site-header"
        return f"""<a class="skip" href="#main">Zum Inhalt springen</a>
<header class="{cls}">
{demo_bar(b)}
<div class="container nav">
  <a class="brand" href="./index.html">{E(b['name'])}<small>{E(b['sub'])}</small></a>
  <ul class="nav-links" id="menu">{links}</ul>
  <a class="btn btn-primary nav-cta" href="tel:{b['tel']}">{icon('phone')} {E(b['phone'])}</a>
  <button class="nav-toggle" aria-label="Menü öffnen" aria-expanded="false" aria-controls="menu"><span></span><span></span><span></span></button>
</div>
</header>
"""
    return f"""<a class="skip" href="#main">Zum Inhalt springen</a>
{demo_bar(b)}
<header class="site-header">
<div class="container">
 <div class="nav">
  <a class="brand" href="./index.html"><span class="brand-dot">{E(b['name'][0])}</span>{E(b['name'])}</a>
  <ul class="nav-links" id="menu">{links}</ul>
  <a class="btn btn-primary nav-cta" href="tel:{b['tel']}">{icon('phone')} Anrufen</a>
  <button class="nav-toggle" aria-label="Menü öffnen" aria-expanded="false" aria-controls="menu"><span></span><span></span><span></span></button>
 </div>
</div>
</header>
"""

def action_bar(b):
    return f"""<nav class="action-bar" aria-label="Schnellkontakt">
  <a href="tel:{b['tel']}">{icon('phone')}Anrufen</a>
  <a href="{wa_url(b)}" target="_blank" rel="noopener">{icon('wa')}WhatsApp</a>
  <a href="{route_url(b)}" target="_blank" rel="noopener">{icon('route')}Route</a>
</nav>
"""

def hours_table(b):
    rows = "".join(f'<tr data-day="{d}"><th scope="row">{E(l)}</th><td>{E(t)}</td></tr>' for l, t, d in b["hours_rows"])
    return f'<table class="hours"><caption class="sr-only" style="position:absolute;left:-9999px">Öffnungszeiten</caption>{rows}</table>'

def contact_list(b):
    items = [
        f'<li>{icon("pin")}<span>{E(b["street"])}<br>{E(b["zip_city"])}</span></li>',
        f'<li>{icon("phone")}<a href="tel:{b["tel"]}">{E(b["phone"])}</a></li>',
        f'<li>{icon("wa")}<a href="{wa_url(b)}" target="_blank" rel="noopener">WhatsApp schreiben</a></li>',
    ]
    if not b["email_is_placeholder"]:
        items.append(f'<li>{icon("mail")}<a href="mailto:{b["email"]}">{E(b["email"])}</a></li>')
    if b["instagram"]:
        items.append(f'<li>{icon("insta")}<a href="{b["instagram"]}" target="_blank" rel="noopener">Instagram</a></li>')
    return '<ul class="contact-list">' + "".join(items) + "</ul>"

def map_block(b):
    return f"""<div class="map" data-src="{E(map_src(b))}">
  <div class="map-consent">
    <div class="map-pin">{icon('pin')}</div>
    <strong>{E(b['street'])}, {E(b['zip_city'])}</strong>
    <p>Mit Klick auf „Karte laden“ wird Google Maps geladen. Dabei werden Daten an Google übertragen (siehe Datenschutz).</p>
    <div class="btn-row" style="justify-content:center">
      <button class="btn btn-primary js-map-load" type="button">Karte laden</button>
      <a class="btn btn-ghost" href="{route_url(b)}" target="_blank" rel="noopener">Route planen</a>
    </div>
  </div>
</div>"""

def footer(b, v):
    hours = "".join(f"<li>{E(l)}: {E(t)}</li>" for l, t, _ in b["hours_rows"])
    nav = "".join(f'<li><a href="./{f}">{E(l)}</a></li>' for f, l in nav_items(b))
    legal = '<li><a href="./impressum.html">Impressum</a></li><li><a href="./datenschutz.html">Datenschutz</a></li>'
    bottom = (f'<div class="footer-bottom"><span>© <span class="js-year">2026</span> {E(b["legal_name"])} · Fotos: Unsplash (Platzhalter)</span>'
              f'<span>Webdesign: web-studio · <a href="../../index.html">Alle Entwürfe</a></span></div>')
    if v == "a":
        return f"""<footer class="site-footer">
<div class="container">
 <div class="footer-grid">
  <div><a class="brand" href="./index.html">{E(b['name'])}<small>{E(b['sub'])}</small></a><p style="margin-top:1rem">{E(b['street'])}<br>{E(b['zip_city'])}<br><a href="tel:{b['tel']}">{E(b['phone'])}</a></p></div>
  <div><h4>Öffnungszeiten</h4><ul>{hours}</ul></div>
  <div><h4>Seiten</h4><ul>{nav}</ul></div>
  <div><h4>Rechtliches</h4><ul>{legal}</ul></div>
 </div>
 {bottom}
</div>
</footer>
"""
    return f"""<footer class="site-footer">
<div class="container">
 <div class="footer-top"><div class="footer-word">{E(b['name'])}</div><a class="btn btn-primary" href="tel:{b['tel']}">{icon('phone')} {E(b['phone'])}</a></div>
 <div class="footer-grid">
  <div><h4>Adresse</h4><ul><li>{E(b['street'])}</li><li>{E(b['zip_city'])}</li><li><a href="{route_url(b)}" target="_blank" rel="noopener">Route planen →</a></li></ul></div>
  <div><h4>Öffnungszeiten</h4><ul>{hours}</ul></div>
  <div><h4>Seiten</h4><ul>{nav}{legal}</ul></div>
 </div>
 {bottom}
</div>
</footer>
"""

def end(b):
    return action_bar(b) + '<script src="./script.js" defer></script>\n</body>\n</html>\n'

def body_open(b):
    return f"<body data-hours='{b['hours_json']}'>\n"

def menu_items_html(items):
    out = []
    for name, desc, price, tag in items:
        t = f'<span class="tag">{E(tag)}</span>' if tag else ""
        p = f'<span class="price">{E(price)}</span>' if price else '<span></span>'
        d = f"<p>{E(desc)}</p>" if desc else ""
        out.append(f'<li class="menu-item"><h3>{E(name)}{t}</h3>{p}{d}</li>')
    return "".join(out)

def menu_page_body(b):
    chips = "".join(f'<li><a href="#{s["id"]}">{E(s["title"])}</a></li>' for s in b["menu"])
    secs = ""
    for s in b["menu"]:
        intro = f'<p class="menu-intro">{E(s["intro"])}</p>' if s["intro"] else ""
        secs += f'<section class="menu-section" id="{s["id"]}"><div class="container reveal"><h2>{E(s["title"])}</h2>{intro}<ul class="menu-list">{menu_items_html(s["items"])}</ul></div></section>'
    return f"""<nav class="menu-nav" aria-label="Kategorien"><div class="container"><ul>{chips}</ul></div></nav>
{secs}
<div class="container"><div class="callout reveal" style="margin:3rem 0 5rem"><strong>Gut zu wissen:</strong> {E(b['menu_note'])}</div></div>
"""

def form_html(b):
    lbl, opts = b["form_select"]
    o = "".join(f"<option>{E(x)}</option>" for x in opts)
    return f"""<form class="form" data-mailto="{E(b['email'])}" data-subject="{E(b['form_subject'])}">
  <div class="form-row"><label>Name<input name="Name" required autocomplete="name"></label><label>Telefon<input name="Telefon" type="tel" autocomplete="tel"></label></div>
  <label>{E(lbl)}<select name="Anliegen">{o}</select></label>
  <label>Nachricht<textarea name="Nachricht" rows="5" required></textarea></label>
  <label style="display:flex;gap:.6rem;align-items:flex-start;font-weight:400"><input type="checkbox" name="consent" required style="margin-top:.3rem"> <span>Ich habe die <a href="./datenschutz.html">Datenschutzerklärung</a> gelesen und bin einverstanden, dass meine Angaben zur Bearbeitung der Anfrage verwendet werden.</span></label>
  <button class="btn btn-primary" type="submit">Anfrage senden {icon('arrow')}</button>
  <small>Hinweis zum Entwurf: Das Formular öffnet aktuell Ihr E-Mail-Programm. Vor Livegang wird die Ziel-Adresse mit dem Betrieb abgestimmt.</small>
</form>"""

# ---------------------------------------------------------------- Rechtstexte
def impressum_body(b):
    P = lambda s: f'<span class="placeholder">[{E(s)}]</span>'
    return f"""<div class="narrow legal" style="padding:4rem 0 6rem">
<div class="callout"><strong>Platzhalter:</strong> Dieses Impressum ist eine Vorlage für den Entwurf. Vor dem Livegang müssen alle markierten Angaben vom Betrieb geprüft und ergänzt werden. Die Angaben beziehen sich auf den Betrieb als Seitenbetreiber.</div>
<h2>Angaben gemäß § 5 DDG</h2>
<p>{E(b['legal_name'])}<br>Inhaber/in: {P('Vor- und Nachname')}<br>{E(b['street'])}<br>{E(b['zip_city'])}</p>
<h2>Kontakt</h2>
<p>Telefon: {E(b['phone'])}<br>E-Mail: {P('E-Mail-Adresse')}</p>
<h2>Umsatzsteuer-ID</h2>
<p>Umsatzsteuer-Identifikationsnummer gemäß § 27a UStG: {P('USt-IdNr., falls vorhanden')}</p>
<h2>Berufsrechtliche Angaben</h2>
<p>{P('Falls zutreffend: Handwerkskammer, Berufsbezeichnung, zuständige Aufsichtsbehörde')}</p>
<h2>Verantwortlich für den Inhalt nach § 18 Abs. 2 MStV</h2>
<p>{P('Vor- und Nachname')}, Anschrift wie oben</p>
<h2>Verbraucherstreitbeilegung</h2>
<p>Wir sind nicht bereit oder verpflichtet, an Streitbeilegungsverfahren vor einer Verbraucherschlichtungsstelle teilzunehmen.</p>
<h2>Haftung für Inhalte und Links</h2>
<p>Die Inhalte dieser Seiten wurden mit größter Sorgfalt erstellt. Für die Richtigkeit, Vollständigkeit und Aktualität der Inhalte können wir jedoch keine Gewähr übernehmen. Für Inhalte externer Links sind ausschließlich deren Betreiber verantwortlich.</p>
<h2>Bildnachweise</h2>
<p>Platzhalter-Fotos: Unsplash (unsplash.com, Unsplash-Lizenz). {P('Später: eigene Fotos des Betriebs')}</p>
<h2>Webdesign</h2>
<p>{P('Name und Anschrift des Dienstleisters / Rechnungsstellers')}</p>
</div>"""

def datenschutz_body(b):
    P = lambda s: f'<span class="placeholder">[{E(s)}]</span>'
    return f"""<div class="narrow legal" style="padding:4rem 0 6rem">
<div class="callout"><strong>Platzhalter:</strong> Diese Datenschutzerklärung ist eine Vorlage für den Entwurf und ersetzt keine Rechtsberatung. Vor dem Livegang wird sie an Hosting, eingebundene Dienste und den Betrieb angepasst (z. B. mit einem Datenschutz-Generator).</div>
<h2>1. Verantwortlicher</h2>
<p>{E(b['legal_name'])}, {P('Inhaber/in')}, {E(b['street'])}, {E(b['zip_city'])}, Telefon {E(b['phone'])}, E-Mail {P('E-Mail-Adresse')}</p>
<h2>2. Allgemeines</h2>
<p>Wir verarbeiten personenbezogene Daten nur, soweit dies zur Bereitstellung dieser Website und unserer Leistungen erforderlich ist. Rechtsgrundlagen sind insbesondere Art. 6 Abs. 1 lit. a, b und f DSGVO.</p>
<h2>3. Hosting</h2>
<p>Diese Website wird bei {P('Hosting-Anbieter, z. B. STRATO / IONOS')} gehostet. Beim Aufruf werden technisch notwendige Daten (z. B. IP-Adresse, Datum, Uhrzeit, Browser) in Server-Logfiles verarbeitet. Rechtsgrundlage: Art. 6 Abs. 1 lit. f DSGVO.</p>
<h2>4. Kontaktaufnahme</h2>
<p>Wenn Sie uns per Telefon, E-Mail, Kontaktformular oder WhatsApp kontaktieren, verarbeiten wir Ihre Angaben zur Bearbeitung der Anfrage (Art. 6 Abs. 1 lit. b DSGVO).</p>
<h3>WhatsApp</h3>
<p>Bei Kontakt über WhatsApp gelten zusätzlich die Datenschutzbestimmungen der WhatsApp Ireland Ltd. Bitte senden Sie dort keine sensiblen Daten.</p>
<h2>5. Google Maps</h2>
<p>Die Karte wird erst geladen, wenn Sie aktiv auf „Karte laden“ klicken (Einwilligung, Art. 6 Abs. 1 lit. a DSGVO). Dann werden Daten wie Ihre IP-Adresse an Google Ireland Limited übertragen.</p>
<h2>6. Schriftarten</h2>
<p>Diese Website verwendet Schriftarten, die lokal auf unserem Server gespeichert sind. Beim Aufruf wird keine Verbindung zu Servern von Google oder anderen Schrift-Anbietern aufgebaut.</p>
<h2>7. Ihre Rechte</h2>
<p>Sie haben das Recht auf Auskunft, Berichtigung, Löschung, Einschränkung der Verarbeitung, Datenübertragbarkeit und Widerspruch sowie das Recht, eine erteilte Einwilligung zu widerrufen. Zudem können Sie sich bei einer Aufsichtsbehörde beschweren, z. B. beim Landesbeauftragten für den Datenschutz Baden-Württemberg.</p>
<h2>8. Stand</h2>
<p>{P('Datum')}</p>
</div>"""

# ---------------------------------------------------------------- Layout A
def page_hero_a(b, title, lead, crumb):
    return f"""<section class="page-hero"><div class="container">
<p class="crumbs reveal"><a href="./index.html">Start</a> / {E(crumb)}</p>
<h1 class="reveal" style="--d:.05s">{E(title)}</h1>
<p class="lead reveal" style="--d:.12s">{E(lead)}</p>
</div></section>
"""

def home_a(b):
    feats = "".join(f"""<article class="card reveal" style="--d:{i*0.1:.1f}s"><div class="card-img"><img src="{b[img]}" alt="" loading="lazy"></div><div class="card-body"><h3>{E(t)}</h3><p>{E(d)}</p></div></article>""" for i, (t, d, img) in enumerate(b["features"]))
    facts = "".join(f'<div class="fact"><strong>{E(a)}</strong><span>{E(c)}</span></div>' for a, c in b["facts"])
    quotes = "".join(f'<blockquote class="quote reveal" style="--d:{i*0.1:.1f}s"><p>{E(q)}</p><footer>{E(s)}</footer></blockquote>' for i, (q, s) in enumerate(b["review_themes"]))
    paras = "".join(f"<p>{E(p)}</p>" for p in b["intro_paras"])
    return head(b, "a", f"{b['name']} – {b['sub']}", b["hero_lead"]) + body_open(b) + header(b, "a", "index.html", transparent=True) + f"""
<main id="main">
<section class="hero" style="padding:0">
  <div class="hero-media"><img src="{b['img_hero']}" alt="" fetchpriority="high"></div>
  <div class="container hero-inner">
    <span class="status js-status reveal">Öffnungszeiten</span><br>
    <span class="eyebrow reveal" style="--d:.05s">{E(b['eyebrow'])}</span>
    <h1 class="reveal" style="--d:.1s">{E(b['hero_title'])}</h1>
    <p class="lead reveal" style="--d:.2s">{E(b['hero_lead'])}</p>
    <div class="btn-row reveal" style="--d:.3s;margin-top:2rem">
      <a class="btn btn-primary" href="tel:{b['tel']}">{icon('phone')} Jetzt anrufen</a>
      <a class="btn btn-wa" href="{wa_url(b)}" target="_blank" rel="noopener">{icon('wa')} WhatsApp</a>
      <a class="btn btn-ghost" href="./{b['karte_file']}">{E(b['karte_label'])} ansehen</a>
    </div>
  </div>
  <span class="scroll-hint" aria-hidden="true"></span>
</section>

<section>
  <div class="container split">
    <div class="reveal">
      <span class="eyebrow">Willkommen</span>
      <h2>{E(b['intro_title'])}</h2>
      {paras}
      <div class="facts">{facts}</div>
    </div>
    <div class="frame reveal" style="--d:.15s">
      <img src="{b['img_intro']}" alt="" loading="lazy">
      <div class="frame-badge"><strong>{E(b['rating'])} ★</strong>{E(b['rating_note'])}</div>
    </div>
  </div>
</section>

<section class="bg-soft">
  <div class="container">
    <div class="section-head center reveal"><span class="eyebrow">Was uns ausmacht</span><h2>Darum kommen unsere Gäste wieder</h2></div>
    <div class="cards">{feats}</div>
    <p style="text-align:center;margin-top:2.5rem" class="reveal"><a class="btn btn-ghost" href="./{b['karte_file']}">Zur {E(b['karte_label'])} {icon('arrow')}</a></p>
  </div>
</section>

<section class="bg-ink">
  <div class="container">
    <div class="rating-big reveal"><strong>{E(b['rating'])}</strong><div><div class="stars">★★★★★</div><span>{E(b['rating_note'])}</span></div></div>
    <div class="quotes">{quotes}</div>
    <p class="note">{E(b['rating_src'])}</p>
  </div>
</section>

<section id="besuch">
  <div class="container info-grid">
    <div class="reveal">
      <span class="eyebrow">Besuchen Sie uns</span>
      <h2>Öffnungszeiten &amp; Anfahrt</h2>
      <span class="status status-light js-status">Öffnungszeiten</span>
      {hours_table(b)}
      <p class="note">{E(b['hours_note'])}</p>
      {contact_list(b)}
    </div>
    <div class="reveal" style="--d:.15s">{map_block(b)}</div>
  </div>
</section>

<section class="cta-band">
  <div class="container reveal">
    <h2>Wir freuen uns auf Ihren Besuch.</h2>
    <p>{E(b['street'])} · {E(b['zip_city'])}</p>
    <div class="btn-row">
      <a class="btn btn-primary" href="tel:{b['tel']}">{icon('phone')} {E(b['phone'])}</a>
      <a class="btn btn-wa" href="{wa_url(b)}" target="_blank" rel="noopener">{icon('wa')} WhatsApp</a>
    </div>
  </div>
</section>
</main>
""" + footer(b, "a") + end(b)

def karte_a(b):
    return head(b, "a", f"{b['karte_label']} – {b['name']}", b["menu_lead"]) + body_open(b) + header(b, "a", b["karte_file"]) + "<main id=\"main\">" + \
        page_hero_a(b, b["menu_title"], b["menu_lead"], b["karte_label"]) + menu_page_body(b) + "</main>" + footer(b, "a") + end(b)

def about_a(b):
    paras = "".join(f"<p>{E(p)}</p>" for p in b["about_paras"])
    vals = "".join(f'<div class="value reveal" style="--d:{i*0.1:.1f}s"><span class="num">{E(n)}</span><h3>{E(t)}</h3><p style="margin:0">{E(d)}</p></div>' for i, (n, t, d) in enumerate(b["values"]))
    gal = "".join(f'<img class="reveal" style="--d:{i*0.06:.2f}s" src="{b[k]}" alt="" loading="lazy">' for i, k in enumerate(["img_intro", "img_2", "img_3", "img_city", "img_5", "img_6"]))
    return head(b, "a", f"Über uns – {b['name']}", b["about_paras"][0]) + body_open(b) + header(b, "a", "ueber-uns.html") + "<main id=\"main\">" + \
        page_hero_a(b, b["about_title"], b["sub"], "Über uns") + f"""
<section><div class="container split">
  <div class="reveal">{paras}<div class="values">{vals}</div></div>
  <div class="frame reveal" style="--d:.15s"><img src="{b['img_4']}" alt="" loading="lazy"></div>
</div></section>
<section class="bg-soft"><div class="container">
  <div class="section-head reveal"><span class="eyebrow">Eindrücke</span><h2>Ein Blick zu uns</h2><p class="lead">Platzhalter-Fotos – werden mit Erlaubnis durch eigene Bilder ersetzt.</p></div>
  <div class="gallery">{gal}</div>
</div></section>
</main>""" + footer(b, "a") + end(b)

def kontakt_a(b):
    extra = "".join(f'<li>{icon(i)}<span>{E(t)}</span></li>' for i, t in b["extra_info"])
    return head(b, "a", f"Kontakt – {b['name']}", f"Adresse, Öffnungszeiten und Kontakt: {b['street']}, {b['zip_city']}") + body_open(b) + header(b, "a", "kontakt.html") + "<main id=\"main\">" + \
        page_hero_a(b, "Kontakt & Anfahrt", "Anrufen, WhatsApp schreiben oder einfach vorbeikommen.", "Kontakt") + f"""
<section><div class="container">
  <div class="contact-cards">
    <a class="contact-card reveal" href="tel:{b['tel']}">{icon('phone')}<strong>Anrufen</strong><span>{E(b['phone'])}</span></a>
    <a class="contact-card reveal" style="--d:.1s" href="{wa_url(b)}" target="_blank" rel="noopener">{icon('wa')}<strong>WhatsApp</strong><span>Schnell &amp; unkompliziert</span></a>
    <a class="contact-card reveal" style="--d:.2s" href="{route_url(b)}" target="_blank" rel="noopener">{icon('route')}<strong>Route planen</strong><span>{E(b['street'])}</span></a>
  </div>
  <div class="info-grid">
    <div class="reveal">
      <h2>Öffnungszeiten</h2>
      <span class="status status-light js-status">Öffnungszeiten</span>
      {hours_table(b)}
      <p class="note">{E(b['hours_note'])}</p>
      <ul class="contact-list">{extra}</ul>
    </div>
    <div class="reveal" style="--d:.15s">{map_block(b)}</div>
  </div>
</div></section>
<section class="bg-soft"><div class="narrow reveal">
  <span class="eyebrow">Nachricht</span><h2>Schreiben Sie uns</h2>
  {form_html(b)}
</div></section>
</main>""" + footer(b, "a") + end(b)

def legal_a(b, which):
    title = "Impressum" if which == "impressum" else "Datenschutzerklärung"
    body = impressum_body(b) if which == "impressum" else datenschutz_body(b)
    return head(b, "a", f"{title} – {b['name']}", title) + body_open(b) + header(b, "a", "") + "<main id=\"main\">" + \
        page_hero_a(b, title, b["legal_name"], title) + body + "</main>" + footer(b, "a") + end(b)

# ---------------------------------------------------------------- Layout B
def page_hero_b(b, title, lead, crumb):
    return f"""<section class="page-hero"><div class="container">
<p class="crumbs"><a href="./index.html">Start</a> / {E(crumb)}</p>
<h1 class="reveal">{E(title)}</h1>
<p class="lead reveal" style="--d:.1s">{E(lead)}</p>
</div></section>
"""

def tile_img(b, spec, cls):
    img, t, d = spec
    return f'<article class="tile img {cls} reveal"><img src="{b[img]}" alt="" loading="lazy"><h3>{E(t)}</h3><p>{E(d)}</p></article>'

def home_b(b):
    words = []
    for i, w in enumerate(b["hero_title_b"]):
        cls = ' class="hl"' if i == b["hero_hl_b"] else ""
        words.append(f'<span class="word"><span{cls} style="--d:{0.08 + i*0.09:.2f}s">{E(w)}</span></span>')
    h1 = " ".join(words)
    mq = "".join(f"<span>{E(w)}</span>" for w in b["marquee"] * 2)
    bt = b["bento"]
    bento = (tile_img(b, bt["big"], "big") +
             f'<article class="tile accent2 reveal" style="--d:.08s"><div class="big-num">{E(bt["num"][0])}</div><p>{E(bt["num"][1])}</p></article>' +
             f'<article class="tile accent reveal" style="--d:.16s"><div class="icon">{icon(bt["icon"][0])}</div><h3>{E(bt["icon"][1])}</h3><p>{E(bt["icon"][2])}</p></article>' +
             tile_img(b, bt["wide"], "wide") +
             f'<article class="tile dark wide reveal" style="--d:.08s"><div class="icon">{icon(bt["dark"][0])}</div><h3>{E(bt["dark"][1])}</h3><p>{E(bt["dark"][2])}</p></article>' +
             f'<article class="tile reveal" style="--d:.16s"><h3>{E(b["features"][0][0])}</h3><p>{E(b["features"][0][1])}</p></article>' +
             f'<article class="tile reveal" style="--d:.24s"><h3>{E(b["features"][2][0])}</h3><p>{E(b["features"][2][1])}</p></article>')
    prev_items = []
    for s in b["menu"]:
        if s["id"] in b["preview_ids"]:
            for name, desc, price, tag in s["items"][:3]:
                prev_items.append((name, desc or s["title"], price))
    preview = "".join(f'<a class="preview-item reveal" style="--d:{(i%2)*0.08:.2f}s" href="./{b["karte_file"]}"><span><strong>{E(n)}</strong><small>{E(d)}</small></span><span class="price">{E(p) if p else "→"}</span></a>' for i, (n, d, p) in enumerate(prev_items[:6]))
    reviews = "".join(f'<blockquote class="review reveal" style="--d:{i*0.1:.1f}s"><div class="stars">★★★★★</div><p>{E(q)}</p><footer>{E(s)}</footer></blockquote>' for i, (q, s) in enumerate(b["review_themes"]))
    return head(b, "b", f"{b['name']} – {b['sub']}", b["hero_lead"]) + body_open(b) + header(b, "b", "index.html") + f"""
<main id="main">
<section class="hero">
 <div class="container hero-grid">
  <div>
    <span class="status js-status">Öffnungszeiten</span><br>
    <span class="eyebrow">{icon('pin')} {E(b['district'])} · Freiburg</span>
    <h1>{h1}</h1>
    <p class="lead reveal" style="--d:.4s">{E(b['hero_lead'])}</p>
    <div class="btn-row reveal" style="--d:.5s;margin-top:2rem">
      <a class="btn btn-primary" href="tel:{b['tel']}">{icon('phone')} Anrufen</a>
      <a class="btn btn-wa" href="{wa_url(b)}" target="_blank" rel="noopener">{icon('wa')} WhatsApp</a>
      <a class="btn btn-ghost" href="./{b['karte_file']}">{E(b['karte_label'])}</a>
    </div>
  </div>
  <div class="collage reveal" style="--d:.2s">
    <img class="c1" src="{b['img_hero']}" alt="" fetchpriority="high">
    <img class="c2" src="{b['img_intro']}" alt="" loading="lazy">
    <div class="sticker"><span><strong>{E(b['rating'])}★</strong>Bewertung</span></div>
  </div>
 </div>
</section>
<div class="marquee-wrap" aria-hidden="true"><div class="marquee"><div class="marquee-track">{mq}</div></div></div>

<section>
 <div class="container">
  <div class="section-head"><h2 class="reveal">{E(b['intro_title'])}</h2><p class="lead reveal" style="--d:.1s">{E(b['intro_paras'][0])}</p></div>
  <div class="bento">{bento}</div>
 </div>
</section>

<section class="bg-soft">
 <div class="container">
  <div class="section-head"><h2 class="reveal">Aus der <span class="hl-box">{E(b['karte_label'])}</span></h2><a class="btn btn-ghost reveal" href="./{b['karte_file']}">Alles ansehen {icon('arrow')}</a></div>
  <div class="preview">{preview}</div>
 </div>
</section>

<section class="bg-ink">
 <div class="container">
  <div class="section-head"><h2 class="reveal">{E(b['rating'])}★ – {E(b['rating_note'])}</h2></div>
  <div class="reviews">{reviews}</div>
  <p class="note">{E(b['rating_src'])}</p>
 </div>
</section>

<section>
 <div class="container">
  <div class="section-head"><h2 class="reveal">Komm vorbei.</h2><p class="lead reveal">{E(b['street'])}, {E(b['zip_city'])}</p></div>
  <div class="info-grid">
   <div class="info-card accent reveal">
     <h3>Öffnungszeiten</h3>
     <span class="status js-status">Öffnungszeiten</span>
     {hours_table(b)}
     <p class="note">{E(b['hours_note'])}</p>
     {contact_list(b)}
   </div>
   <div class="reveal" style="--d:.12s">{map_block(b)}</div>
  </div>
 </div>
</section>

<section class="bg-accent cta-big">
 <div class="container reveal">
  <h2>Fragen? Einfach anrufen.</h2>
  <a class="phone-xl" href="tel:{b['tel']}">{E(b['phone'])}</a>
  <div class="btn-row"><a class="btn btn-ghost" href="{wa_url(b)}" target="_blank" rel="noopener">{icon('wa')} Lieber per WhatsApp</a><a class="btn btn-ghost" href="./kontakt.html">Kontaktformular</a></div>
 </div>
</section>
</main>
""" + footer(b, "b") + end(b)

def karte_b(b):
    return head(b, "b", f"{b['karte_label']} – {b['name']}", b["menu_lead"]) + body_open(b) + header(b, "b", b["karte_file"]) + "<main id=\"main\">" + \
        page_hero_b(b, b["menu_title"], b["menu_lead"], b["karte_label"]) + menu_page_body(b) + "</main>" + footer(b, "b") + end(b)

def about_b(b):
    paras = "".join(f"<p>{E(p)}</p>" for p in b["about_paras"])
    vals = "".join(f'<div class="value reveal" style="--d:{i*0.1:.1f}s"><span class="num">{E(n)}</span><h3>{E(t)}</h3><p style="margin:0">{E(d)}</p></div>' for i, (n, t, d) in enumerate(b["values"]))
    gal = "".join(f'<img class="reveal" style="--d:{(i%3)*0.08:.2f}s" src="{b[k]}" alt="" loading="lazy">' for i, k in enumerate(["img_2", "img_3", "img_4", "img_5", "img_6", "img_intro"]))
    return head(b, "b", f"Über uns – {b['name']}", b["about_paras"][0]) + body_open(b) + header(b, "b", "ueber-uns.html") + "<main id=\"main\">" + \
        page_hero_b(b, b["about_title"], b["sub"], "Über uns") + f"""
<section><div class="container split">
  <div class="reveal">{paras}</div>
  <div class="reveal" style="--d:.15s"><img src="{b['img_city']}" alt="" loading="lazy"></div>
</div></section>
<section class="bg-soft"><div class="container"><div class="values">{vals}</div></div></section>
<section><div class="container">
  <div class="section-head"><h2 class="reveal">Eindrücke</h2><p class="lead reveal">Platzhalter-Fotos – werden mit Erlaubnis durch eigene Bilder ersetzt.</p></div>
  <div class="gallery">{gal}</div>
</div></section>
</main>""" + footer(b, "b") + end(b)

def kontakt_b(b):
    extra = "".join(f'<li>{icon(i)}<span>{E(t)}</span></li>' for i, t in b["extra_info"])
    return head(b, "b", f"Kontakt – {b['name']}", f"Adresse, Öffnungszeiten und Kontakt: {b['street']}, {b['zip_city']}") + body_open(b) + header(b, "b", "kontakt.html") + "<main id=\"main\">" + \
        page_hero_b(b, "Kontakt & Anfahrt", "Anrufen, WhatsApp schreiben oder einfach vorbeikommen.", "Kontakt") + f"""
<section><div class="container">
  <div class="contact-cards">
    <a class="contact-card reveal" href="tel:{b['tel']}">{icon('phone')}<strong>Anrufen</strong><span>{E(b['phone'])}</span></a>
    <a class="contact-card reveal" style="--d:.1s" href="{wa_url(b)}" target="_blank" rel="noopener">{icon('wa')}<strong>WhatsApp</strong><span>Schnell &amp; unkompliziert</span></a>
    <a class="contact-card reveal" style="--d:.2s" href="{route_url(b)}" target="_blank" rel="noopener">{icon('route')}<strong>Route planen</strong><span>{E(b['street'])}</span></a>
  </div>
  <div class="info-grid">
    <div class="info-card accent reveal">
      <h3>Öffnungszeiten</h3>
      <span class="status js-status">Öffnungszeiten</span>
      {hours_table(b)}
      <p class="note">{E(b['hours_note'])}</p>
      <ul class="contact-list">{extra}</ul>
    </div>
    <div class="reveal" style="--d:.12s">{map_block(b)}</div>
  </div>
</div></section>
<section class="bg-soft"><div class="narrow reveal">
  <h2>Schreib uns</h2>
  {form_html(b)}
</div></section>
</main>""" + footer(b, "b") + end(b)

def legal_b(b, which):
    title = "Impressum" if which == "impressum" else "Datenschutz"
    body = impressum_body(b) if which == "impressum" else datenschutz_body(b)
    return head(b, "b", f"{title} – {b['name']}", title) + body_open(b) + header(b, "b", "") + "<main id=\"main\">" + \
        page_hero_b(b, title, b["legal_name"], title) + body + "</main>" + footer(b, "b") + end(b)

# ---------------------------------------------------------------- Schreiben
def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)

def main():
    css = {v: open(os.path.join(HERE, f"style_{v}.css"), encoding="utf-8").read() for v in "ab"}
    js = open(os.path.join(HERE, "script.js"), encoding="utf-8").read()
    for b in BUSINESSES:
        for v in "ab":
            d = os.path.join(REPO, "demos", f"{b['slug']}-{v}")
            t = b["theme_a"] if v == "a" else b["theme_b"]
            write(os.path.join(d, "style.css"), f"/* {b['legal_name']} · Variante {v.upper()} */\n" + fontface_css(t) + theme_css(t, v) + css[v])
            os.makedirs(os.path.join(d, "fonts"), exist_ok=True)
            for n in families(t):
                shutil.copy(os.path.join(FONT_SRC, FONTS[n][0]), os.path.join(d, "fonts", FONTS[n][0]))
            shutil.copy(os.path.join(FONT_SRC, "OFL-LIZENZ.txt"), os.path.join(d, "fonts", "OFL-LIZENZ.txt"))
            write(os.path.join(d, "script.js"), js)
            if v == "a":
                pages = {"index.html": home_a(b), b["karte_file"]: karte_a(b), "ueber-uns.html": about_a(b),
                         "kontakt.html": kontakt_a(b), "impressum.html": legal_a(b, "impressum"), "datenschutz.html": legal_a(b, "datenschutz")}
            else:
                pages = {"index.html": home_b(b), b["karte_file"]: karte_b(b), "ueber-uns.html": about_b(b),
                         "kontakt.html": kontakt_b(b), "impressum.html": legal_b(b, "impressum"), "datenschutz.html": legal_b(b, "datenschutz")}
            for name, content in pages.items():
                write(os.path.join(d, name), content)
            print("ok", d)

if __name__ == "__main__":
    main()
