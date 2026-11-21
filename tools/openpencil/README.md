# Gepinnte OpenPencil-Werkzeuge

Diese Umgebung enthält Originalpakete für die Erzeugung und Prüfung editierbarer Designdokumente. Sie enthält keine Vorlage für das Autocomplete und keine führenden Komponentenregeln.

```sh
cd tools/openpencil
npm ci --ignore-scripts
npm run openpencil -- --help
```

Die Paketversionen und transitiven Abhängigkeiten stehen in package.json und package-lock.json. Bibliotheken liegen unter `libraries/<id>/`; die Bibliothek muss im Auftrag ausdrücklich gewählt sein. Komponentenbezogene Designausgaben folgen der Ablageregel in [Komponentenordner-Konvention](../../libraries/README.md#komponentenordner). Die FIG und PNG liegen neben `component.json`, der Prüfnachweis unter `validation/`. Beispiele und Forschungsaufträge verwenden ihren vorgesehenen Ausgabeordner. Die automatische Installation von Paket-Lifecycle-Skripten ist zunächst deaktiviert; notwendige zusätzliche Schritte müssen explizit begründet werden.

Beim Erschliessen vorhandener Designs: [Design-Rückweg](../../skills/ui-contracts/references/reverse-design.md). Der Reader liefert native Beobachtungen; unbekanntes Verhalten bleibt im [Draftcheck](../completeness/README.md) offen.

### Native shadcn-Familienausschnitte

`export-shadcn-families.mjs [slug ...]` arbeitet quellgesteuert für die 65 neuen Draftfamilien. Es extrahiert native Dokumentationsrahmen samt benötigten Varianten, Komponenten, Variablen und Bildern, schreibt kanonische FIG/PNG/Previewbelege und liest FIG editierbar zurück. Vorhandene Ausgabe-Hashes werden geprüft; die vier früheren dedizierten Exporte bleiben erhalten. `refresh-shadcn-previews.mjs [slug ...]` rendert die tatsächlichen FIG-Readbacks mit den in `shadcn-rendering.mjs` registrierten lokalen Inter-/Geist-Schriften und Noto Naskh Arabic als Fallback. `shadcn-preview-sheets.mjs` erstellt lokale Kontaktbögen zur Sichtprüfung.

Der [visuelle Bericht](../../libraries/shadcn/validation/visual-review.json) nennt offene Vektor-/Instanzartefakte. Editierbarer Roundtrip und passende Rahmengrösse belegen keine identische Figma-Darstellung oder ausführbare Webkomponente.


Die vier historischen shadcn-Rekonstruktionsexporte lesen die unveränderten nativen Tokenbeobachtungen unter `libraries/shadcn/figma/token-observations.json` und die getrennten `figma/source-specimens.json`. Das hält statische FIG-Belege unabhängig von semantischen Laufzeit-Tokens und nutzbaren Contract-Fixtures. Der gemeinsame native Familienexport verwendet ebenfalls das erhaltene Quellmuster-Inventar, wenn es getrennt vorliegt. Bestehende FIG/PNG/Receipts bleiben erhalten.
