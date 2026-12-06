# web-studio

Portfolio und Demo-Websites für lokale Betriebe in Freiburg. Gehostet über GitHub Pages, ohne Build-Step.

- `index.html` – Portfolio-Übersicht mit allen Entwürfen
- `demos/<betrieb>-a/` und `demos/<betrieb>-b/` – je zwei Design-Varianten pro Betrieb (eigene `index.html`, `style.css`, `script.js` plus Unterseiten)
- `_vorlagen/` – Generator und Vorlagen, mit denen die Demos erstellt wurden (`python3 _vorlagen/build.py .` und `python3 _vorlagen/build_root.py .`). Wird von GitHub Pages nicht ausgeliefert.

Alle Pfade sind relativ, damit die Seiten in Unterordnern funktionieren. Die Demo-Seiten sind mit `noindex` markiert und tragen einen Hinweis „Unverbindlicher Design-Entwurf“.

## Impressum, Datenschutz & Kontakt ausfüllen

Die Seiten `impressum.html`, `datenschutz.html` sowie der Kontaktbereich und die Sektion „Über mich“ in `index.html` (`[NAME]`, `[N]` als Initiale) enthalten Platzhalter in eckigen Klammern (z. B. `[VORNAME NACHNAME]`, `[STRASSE HAUSNUMMER]`, `[PLZ ORT]`, `[TELEFON]`, `[TELEFON-LINK]`, `[E-MAIL]`).

1. Datei auf github.com öffnen und oben rechts auf das Stift-Symbol klicken.
2. Mit Strg+F (Mac: Cmd+F) nach `[` suchen und jeden Platzhalter samt Klammern ersetzen.
3. In Impressum und Datenschutz den Block zwischen `HINWEIS-BOX START` und `HINWEIS-BOX ENDE` löschen.
4. „Commit changes…“ klicken. Nach etwa einer Minute ist die Änderung live.

Die Schriften der Übersichtsseite liegen lokal unter `assets/fonts/` (keine Verbindung zu Google Fonts).

## Über mich & Vorher-Nachher

- **Foto in „Über mich“:** Bild als `assets/ich.jpg` hochladen und in `index.html` die Zeile mit `about-initial` durch `<img src="./assets/ich.jpg" alt="Portrait">` ersetzen (Anleitung steht auch als Kommentar im HTML).
- **Vorher-Nachher:** Texte und Mockups stehen in `_vorlagen/build_root.py` (Liste `COMPARE`). „Heute“ ist bewusst ein neutrales, schematisches Mockup und kein Screenshot der echten Seite (Urheberrecht).
