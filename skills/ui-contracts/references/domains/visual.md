# Visual · DTCG und CSS

DTCG führt typisierte Tokens, CSS Masse, Layout, Farben und Zustandsdarstellung. Typen, Einheiten und Aliase erhalten. CSS-Geometrie ist keine native Plattformabbildung.

Bei tatsächlichen Schriftdateien die optionale `fonts.json` der ausgewählten Bibliothek gezielt lesen. Family-Tokens allein belegen keine geladenen Fontbytes. `tools/fonts/check.py --library ID` prüft die begrenzt unterstützten Assetbindungen; `tools/fonts/preview.mjs` liefert einen getrennten lokalen Renderingnachweis. Formate, Quell-/Lizenz-/Dateihashes und Grenzen stehen in `docs/fonts/README.md`; keine automatische Bereitstellung im Live-Editor behaupten.

Eine separate Lizenzdatei für Fontassets ist keine technische Testvoraussetzung. Fehlt sie, den Nachweis als ungeprüft dokumentieren und technisch unabhängig weiterprüfen; keine Berechtigung erfinden oder deswegen eine zusätzliche Nutzerbestätigung verlangen. Ausdrücklich deklarierte Dateiverweise müssen dennoch stimmen.

Bibliotheksweite Tokens bleiben in `tokens.json` am Root (von einer Komponente aus `../../tokens.json`). Gemeinsame Fonts, Icons und Bilder liegen unter `assets/`; relative Pfade stets vom bindenden Dokument auflösen. Komponentenübergreifende Verweise innerhalb derselben Bibliothek bleiben relativ zwischen ihren Unterordnern. `library.json` führt die Pfade `components/<name>/component.json`.

Explizite CSS-Regeln nicht zur Wahlfreiheit umdeuten: Element, Pseudoelement und Vererbung getrennt auswerten. Eine eigene `::placeholder`-Farbe wird nicht durch die Inputfarbe von `:disabled` überschrieben. Bewusste Quellenabweichungen melden. Statische OpenPencil-Zustände sind keine interaktive Combobox-Implementierung; nur tatsächlich vorhandene Zieladapter verwenden.

Bei nativer Ausgabe die [Designprojektion](../forward-design.md) laden. Bei berechneten Kurven oder Chartsektoren die [Geometriehilfe](../geometry.md); normale Controls bleiben native Primitive.
