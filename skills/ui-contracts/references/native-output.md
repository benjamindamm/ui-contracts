# Native Ausgabe und Präsentation

Für Contracts → editierbares Design die [Projektion](forward-design.md) nutzen; konkrete CSS-/Icon-/Fokusabbildung über deren Detailkarte prüfen. Nur gespeicherte Ergebnisse als Readback ausweisen.

Für OpenPencil-Zustandsübersichten `tools/openpencil/preview.mjs` im dokumentierten Umfang nutzen. Bibliotheks-ID, Komponentenschlüssel, eigene Eingabe-FIG und vorgesehene Ausgabe angeben. Anleitung `docs/skills/OPENPENCIL-PREVIEW.md` im gewählten Repository gezielt laden. Ergebnis: `<komponente>.fig`, `preview.png` und Receipt im Komponentenordner, kein presentation-Unterordner. `layout.mjs` ordnet an, repariert keine Komponente.

Zentrale Vorlage: `tools/openpencil/templates/presentation.json`, vom Renderer gelesen und per Hash gebunden; keine lokale Kopie je Komponente. Vollständige Vorschauen zeigen definierte Fälle paarweise Light/Dark, mit gebundenen Bibliotheks-Hintergrundtokens (`--case-themes`); keine Farben/Varianten aus Namen erraten. Ohne Zuordnung ist eine helle Karte kein Darkmode-Nachweis. Gemeinsame LTR-Präsentation ohne zusätzliche Richtungsvarianten; funktionale RTL-Regeln bleiben im Contract. Benötigte Fälle müssen tatsächlich in der FIG vorhanden sein.

Erstlieferung und historische Forschung nicht überschreiben; keine alten Beispielbilder als Vorlage nachladen. Berechnete Kurven/Chartsektoren über [Geometriehilfe](geometry.md), einfache Buttons/Kreise/Ellipsen nativ.
