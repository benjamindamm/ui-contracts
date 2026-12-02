# Native Abbildung: Ausrichtung, Icons, Disabled und Fokus

| Eigenschaft | Native Abbildung | Prüfnachweis |
| --- | --- | --- |
| Zentrierter Buttoninhalt | Native Auto-Layout-Zentrierung oder zentrierte Textzeile im symmetrischen Inhaltsbereich. Border/Padding, Line-height und gegebenenfalls Icon plus Gap berücksichtigen. | Label-Linebox horizontal/vertikal zum Control ausgerichtet; bei breitem Textfeld auch Textausrichtung prüfen. Ein pauschaler linker Texteinsatz erfüllt `justify-content:center` nicht. |
| Select-Icon | Tatsächlichen SVG-/Vektorpfad in seiner ViewBox skalieren. Eigenen Iconrahmen, Endabstand, vertikale Mitte, Größe und reservierten Textbereich aus Quellen ableiten. | Native Vektoren/Line-Segmente mit Quellengeometrie, kein Unicode-Zeichen und kein eingebettetes Screenshoticon. Iconrahmen und tatsächliche Pfadgrenzen getrennt prüfen. |
| Disabled | Die CSS-Füllung mit ihrem Alpha erhalten und `opacity` am tatsächlich betroffenen Element/Wrapper setzen. Border, Text, Icon und Pseudoelemente behalten ihre eigenen Regeln. | Wirksames Paint-Alpha und Gruppenopazität getrennt nachweisen. Eltern-/Kind-Opazität nicht versehentlich doppelt reduzieren. Ein beliebiger hellgrauer Ersatz ist keine Abbildung der Vorgabe. |
| Fokus | `:focus-visible` als ausdrücklich benannten visuellen Testfall darstellen. Border, Outline, Offset, Shadow-Spread, Blur, Farbe und Alpha auseinanderhalten. Native Effekte oder geometrisch äquivalente editierbare Ringebenen verwenden. | Gespeicherte Breiten, Abstände und Farben gegen Quellen prüfen; äußere Ringe dürfen nicht abgeschnitten sein. Ein beliebiger Glow oder Fokusname ersetzt keinen Ring. |

`autofocus` allein ist kein universeller Beweis, dass `:focus-visible` aktiv ist. Für eine statische Fokusansicht die Tastatur-/Fokusannahme explizit setzen. Visuelle Disabled-Vergleiche, die nicht aus einem SCXML-Zustand stammen, als reine Stilproben kennzeichnen; keine neue Fachregel erfinden.

Gespeichertes Alpha allein beweist keine korrekte Darstellung. Im geprüften OpenPencil-0.16-SOLID-Pfad wurde `color.a` erhalten, vom Live-Renderer aber ignoriert; `Paint.opacity` bei Color-alpha 1 bildete es korrekt ab. Das ist eine Adaptergrenze, keine allgemeine Alpha-Regel. Wirksames Paint-Alpha, Gruppenopazität und einige tatsächlich exportierte Pixel auf bekanntem Hintergrund getrennt prüfen.
