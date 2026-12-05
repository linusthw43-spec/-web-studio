# web-studio

Portfolio und Demo-Websites für lokale Betriebe in Freiburg. Gehostet über GitHub Pages, ohne Build-Step.

- `index.html` – Portfolio-Übersicht mit allen Entwürfen
- `demos/<betrieb>-a/` und `demos/<betrieb>-b/` – je zwei Design-Varianten pro Betrieb (eigene `index.html`, `style.css`, `script.js` plus Unterseiten)
- `_vorlagen/` – Generator und Vorlagen, mit denen die Demos erstellt wurden (`python3 _vorlagen/build.py .` und `python3 _vorlagen/build_root.py .`). Wird von GitHub Pages nicht ausgeliefert.

Alle Pfade sind relativ, damit die Seiten in Unterordnern funktionieren. Die Demo-Seiten sind mit `noindex` markiert und tragen einen Hinweis „Unverbindlicher Design-Entwurf“.
