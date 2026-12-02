# Contracts → native editierbare Designs

Nur für diesen Hinweg lesen. Führend bleiben die gewählten CEM-, DTCG/CSS-, SCXML- und HTML/ARIA-Quellen. Kein allgemeiner CSS-Compiler und kein Laufzeit-/Accessibilitynachweis durch statische Frames.

## Quellen und Zustände binden

- SCXML-Modell und Ereignisfolgen bestimmen Werte und Zustände. Ein schwebender Dialog darf einen vorgeschlagenen Wert nicht als bereits übernommen zeigen.
- HTML/ARIA liefert Teile, Texte und explizite Semantik. CSS nach Selektor, Zustand, Vererbung und Reihenfolge auflösen; Tokenaliase bis zum konkreten Wert verfolgen. Verschiedene Controls erben nicht automatisch dieselbe Höhe.
- Fehlende Texte, Anatomiebindungen und freie Layoutentscheidungen benennen. Vorhandene explizite Stilregeln sind keine Wahlfreiheit. Für ein benanntes Icon den tatsächlichen SVG-/Vektorquellteil mitliefern oder die fehlende Quelle melden.

## Abbildung gezielt prüfen

Für Ausrichtung, Icons, Disabled/Alpha und Fokus die [Abbildungsdetails](design-properties.md) vor Umsetzung dieser Eigenschaften laden. Für Ausgabe/Präsentation die [native Ausgabekarte](native-output.md); Geometriehilfe nur bei berechneten Pfaden.

## Vor der Übergabe

1. Zielkontrollen und benötigte normale, deaktivierte und fokussierte Fälle vorab benennen. Messwerte und Toleranzen aus den ausgewählten Quellen festlegen, nicht aus alten Bildern.
2. Native Baseline speichern und tatsächlich dekodieren. Eine kleine Zuordnung der gespeicherten Control-, Text-, Icon- und Ringknoten zu Quellselektor und Fixture ablegen. Generatorwerte allein sind kein Readback.
3. Die vier Eigenschaften an diesen Knoten prüfen und echte Exporte ansehen. Native Editierbarkeit und sichtbare Übereinstimmung getrennt bewerten. Fontfamilien-Verfügbarkeit beweist keine identischen Fontbytes.
4. Bei einer Abweichung die Erstlieferung erhalten, gezielt eine neue Ausgaberevision reparieren und dieselben Quellenprüfungen erneut ausführen. Quellen nicht passend machen. Eine verbleibende nicht unterstützte Abbildung als `partial` oder `blocked` melden.

Ein eigenständiges Projekt braucht die tatsächlich benötigten Quellen, Assets und technischen Abhängigkeiten lokal. Fehlende Produktrepo-Renderer nicht heimlich nachladen; einen begrenzten lokalen Adapter ausdrücklich kennzeichnen.
