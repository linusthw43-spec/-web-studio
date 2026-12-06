# -*- coding: utf-8 -*-
import os, sys, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content import BUSINESSES
E = html.escape
REPO = sys.argv[1]

WHY = {
 "eis-paniccia": "Hausgemachtes Gelato in der Wiehre: Eiskarte mit Kategorien, Live-Öffnungsstatus, WhatsApp- und Anruf-Button.",
 "friseur-ganter": "Familiensalon in Kappel: komplette Preisliste, Terminanfrage, Parken & Bus auf einen Blick.",
 "goldener-anker": "Badisches Gasthaus: Speisekarte zum Durchscrollen statt Bild, Biergarten, SC-Spieltage und Reservierungsanfrage.",
}
STYLE = {"a": "Variante A · Editorial – ruhig, hochwertig, klassisch", "b": "Variante B · Bold – kräftig, modern, verspielt"}

cards = ""
for i, b in enumerate(BUSINESSES):
    vs = ""
    for v in "ab":
        t = b["theme_a"] if v == "a" else b["theme_b"]
        c2 = t.get("accent2", t.get("accent_light"))
        vs += f'''<a class="variant" href="./demos/{b['slug']}-{v}/index.html">
  <span class="sw"><i style="background:{t['bg']}"></i><i style="background:{t['ink']}"></i><i style="background:{t['accent']}"></i><i style="background:{c2}"></i></span>
  <span class="vt"><strong>Variante {v.upper()}</strong><small>{E(STYLE[v].split(' · ')[1])}</small></span>
  <span class="go">Öffnen →</span>
</a>'''
    cards += f'''<article class="project reveal" style="--d:{i*0.08:.2f}s">
  <div class="p-img"><img src="{b['img_hero'].replace('w=2000','w=1000')}" alt="" loading="lazy"><span class="p-branch">{E(b['branch'])}</span></div>
  <div class="p-body">
    <p class="p-meta">{E(b['district'])} · {E(b['street'])}</p>
    <h3>{E(b['legal_name'])}</h3>
    <p class="p-why">{E(WHY[b['slug']])}</p>
    <div class="variants">{vs}</div>
  </div>
</article>'''


# ---------- Vorher-Nachher-Vergleich ----------
# Keine Screenshots der echten Seiten (Urheberrecht): "Heute" ist ein neutrales, schematisches Mockup.
BY = {b["slug"]: b for b in BUSINESSES}
COMPARE = [
 dict(slug="friseur-ganter", label="Friseur", today="eigene Website",
  before_mock="""<div class="m-bar"><span class="m-burger"><i></i><i></i><i></i></span><span class="m-line w40"></span></div>
<div class="m-img"></div><span class="m-line w80"></span><span class="m-line w60"></span>
<div class="m-menu"><span>Startseite</span><span>Leistungen ▸</span><span>Preise ▸</span><span>Kontakt ▸</span></div>
<div class="m-dup"><span class="m-btn">Termin buchen</span><span class="m-btn">Online-Termin</span></div>
<span class="m-tag t1">Preise &amp; Zeiten im Menü</span><span class="m-tag t2">2 Buchungswege</span>""",
  before=["Preise und Öffnungszeiten liegen in Untermenüs, mobil braucht man mehrere Klicks.",
          "Zwei verschiedene Links zur Terminbuchung: man weiß nicht sofort, welcher gilt.",
          "Anrufen heißt: Nummer suchen und abtippen."],
  after=["Komplette Preisliste und Öffnungszeiten direkt auf der Startseite.",
         "Ein klarer Weg zum Termin: Anruf, WhatsApp oder Anfrage-Formular.",
         "Parken und Bushaltestelle auf einen Blick, Karte direkt eingebunden."],
  rows=[("Waschen, Schneiden", "37,00 €"), ("Waschen, Schneiden, Föhnen", "47,00 €")]),
 dict(slug="goldener-anker", label="Gasthaus", today="eigene Website",
  before_mock="""<div class="m-bar"><span class="m-line w40"></span><span class="m-burger"><i></i><i></i><i></i></span></div>
<div class="m-img"></div><span class="m-line w70"></span>
<div class="m-photo"><span>Getränkekarte.jpg</span><i></i><i></i><i></i><i></i><i></i></div>
<div class="m-cookie"><code>{title}</code><span class="m-line w80"></span><span class="m-btn">OK</span></div>
<span class="m-tag t1" style="top:150px">Karte nur als Bild</span><span class="m-tag t2">Cookie-Hinweis ohne Text</span>""",
  before=["Der Cookie-Hinweis zeigt einen technischen Platzhalter („{title}“) statt eines Textes.",
          "Die Getränkekarte ist ein Bild: auf dem Handy klein, nicht durchsuchbar, für Google unsichtbar.",
          "Reservieren geht nur telefonisch, auch wenn gerade niemand rangehen kann."],
  after=["Sauberer Auftritt ohne fehlerhafte Einblendungen.",
         "Speise- und Getränkekarte als echter Text: scrollbar, gut lesbar, von Google gefunden.",
         "Reservierungsanfrage per Formular oder WhatsApp, rund um die Uhr."],
  rows=[("Schnitzel Wiener Art", "17,90 €"), ("Badischer Wurstsalat", "11,90 €")]),
 dict(slug="eis-paniccia", label="Eisdiele", today="nur Social Media",
  before_mock="""<div class="m-bar"><span class="m-avatar"></span><span class="m-line w40"></span></div>
<span class="m-line w60"></span><span class="m-line w40"></span>
<div class="m-grid"><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i></div>
<span class="m-tag t1">Keine eigene Website</span><span class="m-tag t2" style="top:200px">Infos nur in Beiträgen</span>""",
  before=["Online gibt es nur ein Social-Media-Profil, keine eigene Website.",
          "Öffnungszeiten, Sorten und Adresse muss man sich aus Beiträgen zusammensuchen.",
          "Wer kein Konto bei der Plattform hat, sieht oft nur einen Teil."],
  after=["Eigene Adresse im Netz, bei Google mit allen Infos gut auffindbar.",
         "Eiskarte nach Kategorien und ein Live-Status „Jetzt geöffnet“.",
         "Ein Tipp auf Anrufen, WhatsApp oder Route, fertig."],
  rows=[("2 Kugeln", "3,50 €"), ("Spaghetti-Eis", "7,50 €")]),
]

def after_mock(b, c):
    t = b["theme_a"]
    rows = "".join(f'<span class="a-row"><span>{E(n)}</span><span>{E(p)}</span></span>' for n, p in c["rows"])
    return (f'<div class="a-mock" style="--bg:{t["bg"]};--ink:{t["ink"]};--ac:{t["accent"]};--on:{t["on_accent"]};--soft:{t.get("soft", t["bg"])}">'
            f'<div class="a-bar"><strong>{E(b["legal_name"])}</strong></div>'
            f'<p class="a-h">{E(b["hero_title"])}</p>'
            '<div class="a-cta"><span>Anrufen</span><span>WhatsApp</span></div>'
            '<span class="a-open"><i></i>Jetzt geöffnet</span>'
            f'<div class="a-card">{rows}</div>'
            '<span class="a-map">Route &amp; Karte</span></div>')

compare = ""
for i, c in enumerate(COMPARE):
    b = BY[c["slug"]]
    li_b = "".join(f"<li>{E(x)}</li>" for x in c["before"])
    li_a = "".join(f"<li>{E(x)}</li>" for x in c["after"])
    name = E(b["legal_name"])
    compare += f"""<article class="ba-item reveal" style="--d:{i*0.08:.2f}s">
  <div class="ba" style="--pos:50%">
    <div class="ba-pane ba-before" aria-hidden="true"><div class="phone m-mock">{c['before_mock']}</div></div>
    <div class="ba-pane ba-after" aria-hidden="true"><div class="phone">{after_mock(b, c)}</div></div>
    <span class="ba-lbl l">Heute</span><span class="ba-lbl r">Entwurf</span>
    <span class="ba-handle" aria-hidden="true"></span>
    <input class="ba-range" type="range" min="0" max="100" value="50" aria-label="Vorher-Nachher-Regler {name}">
  </div>
  <div class="ba-text">
    <p class="p-meta">{E(c['label'])} · heute: {E(c['today'])}</p>
    <h3>{name}</h3>
    <div class="ba-cols">
      <div><h4>Heute</h4><ul class="ba-list minus">{li_b}</ul></div>
      <div><h4>Im Entwurf</h4><ul class="ba-list plus">{li_a}</ul></div>
    </div>
    <a class="ba-link" href="./demos/{c['slug']}-a/index.html">Entwurf ansehen →</a>
  </div>
</article>"""


page = f'''<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>web-studio – Moderne One-Pager für lokale Betriebe in Freiburg</title>
<meta name="description" content="Portfolio: schnelle, moderne Websites für Gastronomie, Friseure, Handwerk und Vereine in Freiburg und Umgebung.">
<meta name="theme-color" content="#0f0f10">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='16' fill='%23d4ff4f'/%3E%3Ctext x='32' y='44' font-size='34' text-anchor='middle' fill='%230f0f10' font-family='Arial' font-weight='bold'%3Ew%3C/text%3E%3C/svg%3E">
<link rel="preload" href="./assets/fonts/inter.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="./style.css">
</head>
<body>
<header class="top"><div class="wrap nav"><a class="logo" href="./index.html">web<span>·</span>studio</a><nav><a href="#demos">Entwürfe</a><a href="#vergleich">Vorher/Nachher</a><a href="#ueber-mich">Über mich</a><a class="pill" href="#kontakt">Kontakt</a></nav></div></header>
<main>
<section class="hero"><div class="wrap">
  <p class="kicker reveal">Webdesign für lokale Betriebe · Freiburg</p>
  <h1 class="reveal" style="--d:.08s">Websites, die <em>Kundschaft</em> bringen – nicht nur gut aussehen.</h1>
  <p class="lead reveal" style="--d:.16s">Schnelle, moderne One-Pager für Gastronomie, Friseure, Handwerk und Vereine. Mobil perfekt, mit Anruf- und WhatsApp-Button, Google Maps und Öffnungszeiten auf einen Blick.</p>
  <div class="stats reveal" style="--d:.24s"><div><strong>{len(BUSINESSES)}</strong><span>Betriebe</span></div><div><strong>{len(BUSINESSES)*2}</strong><span>Entwürfe</span></div><div><strong>&lt;1&nbsp;s</strong><span>Ladezeit-Ziel</span></div><div><strong>100&nbsp;%</strong><span>mobil optimiert</span></div></div>
</div></section>

<section id="demos" class="demos"><div class="wrap">
  <div class="sec-head reveal"><h2>Aktuelle Entwürfe</h2><p>Pro Betrieb zwei Design-Richtungen – zum Durchklicken vor Ort. Alle Entwürfe sind unverbindlich und nicht die offiziellen Seiten der Betriebe.</p></div>
  <div class="projects">{cards}</div>
</div></section>

<section id="vergleich" class="compare"><div class="wrap">
  <div class="sec-head reveal"><h2>Vorher – Nachher</h2><p>Gute Betriebe verdienen einen Online-Auftritt, der mithält. Was uns beim heutigen Auftritt aufgefallen ist und wie der Entwurf es löst. Regler ziehen zum Vergleichen.</p></div>
  <div class="ba-items">{compare}</div>
  <p class="ba-note reveal">„Heute“ ist eine vereinfachte, schematische Darstellung und kein Screenshot. Stand der Beobachtungen: Dezember 2026. Die Betriebe leisten hervorragende Arbeit, hier geht es nur um ihre Website.</p>
</div></section>

<section id="ablauf" class="steps"><div class="wrap">
  <div class="sec-head reveal"><h2>So läuft’s ab</h2></div>
  <ol class="step-list">
    <li class="reveal"><span>01</span><h3>Kostenloser Entwurf</h3><p>Wir bauen einen ersten Entwurf mit Ihren echten Infos – ohne Risiko.</p></li>
    <li class="reveal" style="--d:.08s"><span>02</span><h3>Feinschliff</h3><p>Ihre Fotos, Texte und Wünsche kommen rein. Sie entscheiden das Design.</p></li>
    <li class="reveal" style="--d:.16s"><span>03</span><h3>Online auf Ihre Domain</h3><p>Die Domain läuft auf Ihren Namen – bei Ihrem Anbieter (z. B. STRATO oder IONOS).</p></li>
    <li class="reveal" style="--d:.24s"><span>04</span><h3>Gepflegt &amp; aktuell</h3><p>Neue Preise, Ferienzeiten, Speisekarte? Eine Nachricht genügt.</p></li>
  </ol>
</div></section>

<section id="ueber-mich" class="about"><div class="wrap about-grid">
  <!-- Foto: eigenes Bild als assets/ich.jpg hochladen und die Zeile mit about-initial ersetzen durch: <img src="./assets/ich.jpg" alt="Portrait"> -->
  <div class="about-photo reveal"><span class="about-initial">[N]</span><span class="about-badge">aus Freiburg</span></div>
  <div class="about-text">
    <p class="kicker reveal">Über mich</p>
    <h2 class="reveal" style="--d:.08s">Hallo, ich bin <em>[NAME]</em>.</h2>
    <p class="lead reveal" style="--d:.16s">Ich bin junger Webdesigner aus Freiburg und baue Websites für Betriebe, bei denen ich selbst gern Kunde bin: das Eiscafé um die Ecke, den Friseur im Viertel, das Gasthaus mit Biergarten.</p>
    <p class="about-p reveal" style="--d:.2s">Kein Callcenter, kein Baukasten, keine Agentur mit Ticketsystem. Ich komme persönlich vorbei, höre zu und zeige Ihnen einen fertigen Entwurf, bevor Sie sich entscheiden.</p>
    <ul class="about-points">
      <li class="reveal" style="--d:.24s"><strong>Persönlich vor Ort</strong><span>Besprechung bei Ihnen im Laden statt Warteschleife am Telefon.</span></li>
      <li class="reveal" style="--d:.28s"><strong>Ein fester Ansprechpartner</strong><span>Änderungen per WhatsApp oder Anruf, meist am selben Tag erledigt.</span></li>
      <li class="reveal" style="--d:.32s"><strong>Alles bleibt Ihres</strong><span>Domain und Zugänge laufen auf Ihren Namen, ohne Knebelvertrag.</span></li>
    </ul>
  </div>
</div></section>

<section id="kontakt" class="contact"><div class="wrap reveal">
  <h2>Lust auf eine neue Website?</h2>
  <!-- Platzhalter ersetzen: [TELEFON] wie man sie liest (z. B. 0761 123456), [TELEFON-LINK] ohne Leerzeichen mit +49 und ohne 0 (z. B. +49761123456), [E-MAIL] zweimal. -->
  <p class="contact-lines"><a href="tel:[TELEFON-LINK]">[TELEFON]</a><a href="mailto:[E-MAIL]">[E-MAIL]</a></p>
</div></section>
</main>
<footer class="foot"><div class="wrap"><span>© <span class="js-year">2026</span> web-studio · Freiburg</span><span class="foot-links"><a href="./impressum.html">Impressum</a><a href="./datenschutz.html">Datenschutz</a></span></div></footer>
<script src="./script.js" defer></script>
</body>
</html>
'''
open(os.path.join(REPO, "index.html"), "w", encoding="utf-8").write(page)
print("root ok")
