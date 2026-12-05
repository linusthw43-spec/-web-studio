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
<header class="top"><div class="wrap nav"><a class="logo" href="./index.html">web<span>·</span>studio</a><nav><a href="#demos">Entwürfe</a><a href="#ablauf">Ablauf</a><a class="pill" href="#kontakt">Kontakt</a></nav></div></header>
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

<section id="ablauf" class="steps"><div class="wrap">
  <div class="sec-head reveal"><h2>So läuft’s ab</h2></div>
  <ol class="step-list">
    <li class="reveal"><span>01</span><h3>Kostenloser Entwurf</h3><p>Wir bauen einen ersten Entwurf mit Ihren echten Infos – ohne Risiko.</p></li>
    <li class="reveal" style="--d:.08s"><span>02</span><h3>Feinschliff</h3><p>Ihre Fotos, Texte und Wünsche kommen rein. Sie entscheiden das Design.</p></li>
    <li class="reveal" style="--d:.16s"><span>03</span><h3>Online auf Ihre Domain</h3><p>Die Domain läuft auf Ihren Namen – bei Ihrem Anbieter (z. B. STRATO oder IONOS).</p></li>
    <li class="reveal" style="--d:.24s"><span>04</span><h3>Gepflegt &amp; aktuell</h3><p>Neue Preise, Ferienzeiten, Speisekarte? Eine Nachricht genügt.</p></li>
  </ol>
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
