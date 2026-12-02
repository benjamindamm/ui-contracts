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

## Light-/Dark-Abnahme

Die [zentrale Präsentationsregel](../../docs/skills/OPENPENCIL-PREVIEW.md#verbindliche-light-dark-paare-für-complete) verlangt für Complete identische dargestellte Fälle in beiden Modi. `theme-pairs.mjs` prüft Identitäten/Inhalte/Anordnung; `verify-theme-pairs.mjs` liest die tatsächliche FIG unabhängig zurück. Die normale Python-Ordnerprüfung ruft diesen Gegencheck auf. `test_theme_pairs.mjs` enthält native positive Fälle und Gegenfälle mit gleichen Zählern, aber falschen Identitäten.

`rebuild-theme-pairs.mjs NEUER_RUNTIME_ORDNER [slug ...]` ist der ausdrücklich gewählte Shadcn-Migrationsweg ab `v0.1.0`, kein allgemeiner neuer Autorenstandard. Er schreibt nur neue Kandidaten. Aktuelle Quellenrahmen werden über ihren gebundenen Namen und ihre Maße gewählt; die erste importierte Seite kann lediglich eine Abhängigkeit enthalten. Die Materialisierung bewahrt editierbare Formen/Texte, aber nicht sämtliche importierten Master-/Instanzverknüpfungen. Der Originalstand bleibt unter dem gebundenen Git-Commit erhalten. [Migration und tatsächliche Nachweise](../../docs/research/analyses/LIGHT-DARK-PARITY-2026-12-02/README.md).
