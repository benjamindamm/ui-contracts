# Contracts → native editierbare Designs

Nur für diesen Hinweg lesen. Führend bleiben die gewählten CEM-, DTCG/CSS-, SCXML- und HTML/ARIA-Quellen. Kein allgemeiner CSS-Compiler und kein Laufzeit-/Accessibilitynachweis durch statische Frames.

## Quellen und Zustände binden

- SCXML-Modell und Ereignisfolgen bestimmen Werte und Zustände. Ein schwebender Dialog darf einen vorgeschlagenen Wert nicht als bereits übernommen zeigen.
- HTML/ARIA liefert Teile, Texte und explizite Semantik. CSS nach Selektor, Zustand, Vererbung und Reihenfolge auflösen; Tokenaliase bis zum konkreten Wert verfolgen. Verschiedene Controls erben nicht automatisch dieselbe Höhe.
- Fehlende Texte, Anatomiebindungen und freie Layoutentscheidungen benennen. Vorhandene explizite Stilregeln sind keine Wahlfreiheit. Für ein benanntes Icon den tatsächlichen SVG-/Vektorquellteil mitliefern oder die fehlende Quelle melden.

## Vier leicht verlorene Eigenschaften

| Eigenschaft | Native Abbildung | Prüfnachweis |
| --- | --- | --- |
| Zentrierter Buttoninhalt | Native Auto-Layout-Zentrierung oder zentrierte Textzeile im symmetrischen Inhaltsbereich. Border/Padding, Line-height und gegebenenfalls Icon plus Gap berücksichtigen. | Label-Linebox horizontal/vertikal zum Control ausgerichtet; bei breitem Textfeld auch Textausrichtung prüfen. Ein pauschaler linker Texteinsatz erfüllt `justify-content:center` nicht. |
| Select-Icon | Tatsächlichen SVG-/Vektorpfad in seiner ViewBox skalieren. Eigenen Iconrahmen, Endabstand, vertikale Mitte, Größe und reservierten Textbereich aus Quellen ableiten. | Native Vektoren/Line-Segmente mit Quellengeometrie, kein Unicode-Zeichen und kein eingebettetes Screenshoticon. Iconrahmen und tatsächliche Pfadgrenzen getrennt prüfen. |
| Disabled | Die CSS-Füllung mit ihrem Alpha erhalten und `opacity` am tatsächlich betroffenen Element/Wrapper setzen. Border, Text, Icon und Pseudoelemente behalten ihre eigenen Regeln. | Wirksames Paint-Alpha und Gruppenopazität getrennt nachweisen. Eltern-/Kind-Opazität nicht versehentlich doppelt reduzieren. Ein beliebiger hellgrauer Ersatz ist keine Abbildung der Vorgabe. |
| Fokus | `:focus-visible` als ausdrücklich benannten visuellen Testfall darstellen. Border, Outline, Offset, Shadow-Spread, Blur, Farbe und Alpha auseinanderhalten. Native Effekte oder geometrisch äquivalente editierbare Ringebenen verwenden. | Gespeicherte Breiten, Abstände und Farben gegen Quellen prüfen; äußere Ringe dürfen nicht abgeschnitten sein. Ein beliebiger Glow oder Fokusname ersetzt keinen Ring. |

`autofocus` allein ist kein universeller Beweis, dass `:focus-visible` aktiv ist. Für eine statische Fokusansicht die Tastatur-/Fokusannahme explizit setzen. Visuelle Disabled-Vergleiche, die nicht aus einem SCXML-Zustand stammen, als reine Stilproben kennzeichnen; keine neue Fachregel erfinden.

Gespeichertes Alpha allein beweist keine korrekte Darstellung. Im geprüften OpenPencil-0.16-SOLID-Pfad wurde `color.a` erhalten, vom Live-Renderer aber ignoriert; `Paint.opacity` bei Color-alpha 1 bildete es korrekt ab. Das ist eine Adaptergrenze, keine allgemeine Alpha-Regel. Wirksames Paint-Alpha, Gruppenopazität und einige tatsächlich exportierte Pixel auf bekanntem Hintergrund getrennt prüfen.

## Vor der Übergabe

1. Zielkontrollen und benötigte normale, deaktivierte und fokussierte Fälle vorab benennen. Messwerte und Toleranzen aus den ausgewählten Quellen festlegen, nicht aus alten Bildern.
2. Native Baseline speichern und tatsächlich dekodieren. Eine kleine Zuordnung der gespeicherten Control-, Text-, Icon- und Ringknoten zu Quellselektor und Fixture ablegen. Generatorwerte allein sind kein Readback.
3. Die vier Eigenschaften an diesen Knoten prüfen und echte Exporte ansehen. Native Editierbarkeit und sichtbare Übereinstimmung getrennt bewerten. Fontfamilien-Verfügbarkeit beweist keine identischen Fontbytes.
4. Bei einer Abweichung die Erstlieferung erhalten, gezielt eine neue Ausgaberevision reparieren und dieselben Quellenprüfungen erneut ausführen. Quellen nicht passend machen. Eine verbleibende nicht unterstützte Abbildung als `partial` oder `blocked` melden.

Ein eigenständiges Projekt braucht die tatsächlich benötigten Quellen, Assets und technischen Abhängigkeiten lokal. Fehlende Produktrepo-Renderer nicht heimlich nachladen; einen begrenzten lokalen Adapter ausdrücklich kennzeichnen.
