# Einheitliche Vorschauen ohne LTR-/RTL-Aufteilung

**2. Dezember 2026 · alle 69 aktuellen FIG-/PNG-Ausgaben erneut erzeugt und nativ gegengeprüft.** Die Vorschauen zeigen eine einheitliche LTR-Ausprägung mit gleicher Light-/Dark-Matrix. Separate Richtungsspalten, Richtungslabel samt Trennern und zusätzliche RTL-Beispiele entfallen. In 48 Komponenten gab es solche Inhalte; 21 hatten bereits keine entsprechende Zusatzdarstellung.

[Ausgaben und Hashes](results.json) · [Prüfprovenienz](verification.json) · [Aktuelle Anleitung](../../../skills/OPENPENCIL-PREVIEW.md#einheitliche-richtung-in-vorschauen) · [Vorherige Paritätsmigration](../LIGHT-DARK-PARITY-2026-12-02/README.md).

## Was geändert wurde

- Zentrale Vorlage: `directionPresentation: ltr-only/1`; native Preview-Receipts binden diese Auswahlregel ausdrücklich.
- Der Bestandsrenderer entfernt ausdrücklich markierte RTL-Varianten/-Instanzen, Richtungslabel und eigenständige RTL-Beispielabschnitte aus der dargestellten Originalmatrix. Quellnamen werden von LTR-Zusätzen bereinigt. Verbleibende Layouts werden mit den gespeicherten Layoutinformationen verdichtet.
- Der Gegenprüfer liest die gespeicherte FIG, lehnt verbliebene getrennte Richtungsausprägungen ab und vergleicht deren Inhalt mit derselben ausdrücklich ausgewählten Projektion des gebundenen Originals. Der vollständige Original-Quellenumfang wird nicht als vollständig dargestellt behauptet.
- Für neue Präsentationen bleiben funktionale RTL-Stories in den Originalquellen erhalten, werden jedoch nicht als zusätzliche Vorschaukarten verlangt. Normale fremdsprachige Nutzdaten sind kein allgemeines Löschkriterium.

Die 98 Light-/Dark-Paare bleiben erhalten: 33 einzelne Muster in Button/Checkbox/Input/Switch und 65 vollständige Übersichtsblöcke. Eine Übersicht enthält mehrere Beispiele; die Blockanzahl ist keine fachliche Gesamtzahl aller Komponentenvarianten.

## Tatsächliche Prüfungen

- 69/69 Complete-Ordnerchecks mit tatsächlichem FIG-Lesetest bestanden; alle dargestellten Light-/Dark-Gegenstücke stimmen nach Inhalt, Geometrie, Reihenfolge und Beschriftung überein.
- 41 Präsentationstests und 123 Bibliotheksregressionen bestanden.
- Zusätzliche Gegenfälle: Richtungslabel mit dekorativen Trennern; RTL-Überschrift und Beispiel als separate Geschwisterrahmen; Erhalt normaler fremdsprachiger Daten; funktionale RTL-Stories bleiben in der Definition erhalten.
- Quellen-/Dateiabdeckung in einer isolierten Kopie mit den neuen Ausgaben geprüft, ohne den alten Quellenbericht zu überschreiben: PASS_LIMITED, keine Fehler.

Bei der ersten Probe verschwand zunächst nur die RTL-Überschrift, während der getrennt gespeicherte Beispielrahmen erhalten blieb. Die Sichtprüfung am Accordion machte das sichtbar. Die Auswahlregel wurde um zusammengehörige Geschwisterrahmen bis zur nächsten Abschnittsüberschrift ergänzt und mit einem Gegenfall abgesichert. Ein weiterer Gegenfall verhindert, dass dekorative Trenner leerer Richtungsspalten zurückbleiben. Frühere Kandidaten liegen nur lokal und wurden nicht als endgültige Ausgaben übernommen.

## Quellen und Grenzen

Die Änderung betrifft die Präsentation. CEM, DTCG/CSS, SCXML, HTML/ARIA, ursprüngliche Figma-Beobachtungen und funktionale RTL-Verträge bleiben unverändert. Der veröffentlichte Tag `v0.1.0` und sein Manifest wurden nicht verschoben oder angepasst. Die ältere Paritätsstudie bleibt der dokumentierte erste Stand; ihre Ausgabehashes beziehen sich auf die vorherigen lokalen Kandidaten, nicht auf diese Nachfolgeversion.

Wie bei der vorherigen Migration enthalten die neuen FIGs editierbare native Formen und Texte; nicht alle importierten Master-/Instanzverknüpfungen werden materialisiert nachgebildet. Die unveränderten Originaldateien bleiben im gebundenen Release abrufbar. Keine allgemeine Browser-, Interaktions-, Accessibility- oder Pixelabnahme. Der normale Complete-Check prüft FIG-Struktur und Datei-/Hashbindungen; er rendert die PNG nicht bei jedem Lauf erneut.

Vollständige Protokolle und vorherige Kandidaten: lokal unter `.runtime/theme-parity-2026-12-02/`. Keine zusätzlichen Presentation-Ausgabeordner oder Evidence-ZIPs im Repository.

## Aktuelle Ausgaben

„Entfernte Wurzeln“ zählt ausgewählte Richtungs-/Label-/Beispielwurzeln je Modus, nicht einzelne fachliche Zustände oder sämtliche entfernten Nachfahren.

| Komponente | Light / Dark-Blöcke | Entfernte Wurzeln je Modus | Native Prüfung |
| --- | ---: | ---: | --- |
| [accordion](../../../../libraries/shadcn/components/accordion/preview.png) | 1 / 1 | 21 | PASS_LIMITED |
| [alert](../../../../libraries/shadcn/components/alert/preview.png) | 1 / 1 | 8 | PASS_LIMITED |
| [alert-dialog](../../../../libraries/shadcn/components/alert-dialog/preview.png) | 1 / 1 | 10 | PASS_LIMITED |
| [aspect-ratio](../../../../libraries/shadcn/components/aspect-ratio/preview.png) | 1 / 1 | 2 | PASS_LIMITED |
| [attachment](../../../../libraries/shadcn/components/attachment/preview.png) | 1 / 1 | 5 | PASS_LIMITED |
| [avatar](../../../../libraries/shadcn/components/avatar/preview.png) | 1 / 1 | 13 | PASS_LIMITED |
| [badge](../../../../libraries/shadcn/components/badge/preview.png) | 1 / 1 | 3 | PASS_LIMITED |
| [breadcrumb](../../../../libraries/shadcn/components/breadcrumb/preview.png) | 1 / 1 | 10 | PASS_LIMITED |
| [bubble](../../../../libraries/shadcn/components/bubble/preview.png) | 1 / 1 | 0 | PASS_LIMITED |
| [button](../../../../libraries/shadcn/components/button/preview.png) | 8 / 8 | 0 | PASS_LIMITED |
| [button-group](../../../../libraries/shadcn/components/button-group/preview.png) | 1 / 1 | 4 | PASS_LIMITED |
| [calendar](../../../../libraries/shadcn/components/calendar/preview.png) | 1 / 1 | 9 | PASS_LIMITED |
| [card](../../../../libraries/shadcn/components/card/preview.png) | 1 / 1 | 14 | PASS_LIMITED |
| [carousel](../../../../libraries/shadcn/components/carousel/preview.png) | 1 / 1 | 0 | PASS_LIMITED |
| [chart](../../../../libraries/shadcn/components/chart/preview.png) | 1 / 1 | 0 | PASS_LIMITED |
| [chart-area](../../../../libraries/shadcn/components/chart-area/preview.png) | 1 / 1 | 0 | PASS_LIMITED |
| [chart-bar](../../../../libraries/shadcn/components/chart-bar/preview.png) | 1 / 1 | 0 | PASS_LIMITED |
| [chart-line](../../../../libraries/shadcn/components/chart-line/preview.png) | 1 / 1 | 0 | PASS_LIMITED |
| [chart-pie](../../../../libraries/shadcn/components/chart-pie/preview.png) | 1 / 1 | 0 | PASS_LIMITED |
| [chart-radar](../../../../libraries/shadcn/components/chart-radar/preview.png) | 1 / 1 | 0 | PASS_LIMITED |
| [chart-radial](../../../../libraries/shadcn/components/chart-radial/preview.png) | 1 / 1 | 0 | PASS_LIMITED |
| [chart-tooltip](../../../../libraries/shadcn/components/chart-tooltip/preview.png) | 1 / 1 | 0 | PASS_LIMITED |
| [checkbox](../../../../libraries/shadcn/components/checkbox/preview.png) | 6 / 6 | 0 | PASS_LIMITED |
| [code-block](../../../../libraries/shadcn/components/code-block/preview.png) | 1 / 1 | 16 | PASS_LIMITED |
| [collapsible](../../../../libraries/shadcn/components/collapsible/preview.png) | 1 / 1 | 12 | PASS_LIMITED |
| [combobox](../../../../libraries/shadcn/components/combobox/preview.png) | 1 / 1 | 37 | PASS_LIMITED |
| [command](../../../../libraries/shadcn/components/command/preview.png) | 1 / 1 | 24 | PASS_LIMITED |
| [context-menu](../../../../libraries/shadcn/components/context-menu/preview.png) | 1 / 1 | 22 | PASS_LIMITED |
| [data-table](../../../../libraries/shadcn/components/data-table/preview.png) | 1 / 1 | 12 | PASS_LIMITED |
| [date-picker](../../../../libraries/shadcn/components/date-picker/preview.png) | 1 / 1 | 3 | PASS_LIMITED |
| [dialog](../../../../libraries/shadcn/components/dialog/preview.png) | 1 / 1 | 16 | PASS_LIMITED |
| [drawer](../../../../libraries/shadcn/components/drawer/preview.png) | 1 / 1 | 5 | PASS_LIMITED |
| [dropdown-menu](../../../../libraries/shadcn/components/dropdown-menu/preview.png) | 1 / 1 | 27 | PASS_LIMITED |
| [empty](../../../../libraries/shadcn/components/empty/preview.png) | 1 / 1 | 3 | PASS_LIMITED |
| [field](../../../../libraries/shadcn/components/field/preview.png) | 1 / 1 | 15 | PASS_LIMITED |
| [hover-card](../../../../libraries/shadcn/components/hover-card/preview.png) | 1 / 1 | 10 | PASS_LIMITED |
| [input](../../../../libraries/shadcn/components/input/preview.png) | 7 / 7 | 0 | PASS_LIMITED |
| [input-group](../../../../libraries/shadcn/components/input-group/preview.png) | 1 / 1 | 53 | PASS_LIMITED |
| [input-otp](../../../../libraries/shadcn/components/input-otp/preview.png) | 1 / 1 | 3 | PASS_LIMITED |
| [item](../../../../libraries/shadcn/components/item/preview.png) | 1 / 1 | 15 | PASS_LIMITED |
| [kbd](../../../../libraries/shadcn/components/kbd/preview.png) | 1 / 1 | 3 | PASS_LIMITED |
| [label](../../../../libraries/shadcn/components/label/preview.png) | 1 / 1 | 3 | PASS_LIMITED |
| [marker](../../../../libraries/shadcn/components/marker/preview.png) | 1 / 1 | 0 | PASS_LIMITED |
| [menubar](../../../../libraries/shadcn/components/menubar/preview.png) | 1 / 1 | 13 | PASS_LIMITED |
| [message](../../../../libraries/shadcn/components/message/preview.png) | 1 / 1 | 0 | PASS_LIMITED |
| [message-scroller](../../../../libraries/shadcn/components/message-scroller/preview.png) | 1 / 1 | 0 | PASS_LIMITED |
| [native-select](../../../../libraries/shadcn/components/native-select/preview.png) | 1 / 1 | 16 | PASS_LIMITED |
| [navigation-menu](../../../../libraries/shadcn/components/navigation-menu/preview.png) | 1 / 1 | 13 | PASS_LIMITED |
| [pagination](../../../../libraries/shadcn/components/pagination/preview.png) | 1 / 1 | 2 | PASS_LIMITED |
| [popover](../../../../libraries/shadcn/components/popover/preview.png) | 1 / 1 | 10 | PASS_LIMITED |
| [progress](../../../../libraries/shadcn/components/progress/preview.png) | 1 / 1 | 2 | PASS_LIMITED |
| [questionnaire](../../../../libraries/shadcn/components/questionnaire/preview.png) | 1 / 1 | 6 | PASS_LIMITED |
| [radio-group](../../../../libraries/shadcn/components/radio-group/preview.png) | 1 / 1 | 11 | PASS_LIMITED |
| [scroll-area](../../../../libraries/shadcn/components/scroll-area/preview.png) | 1 / 1 | 2 | PASS_LIMITED |
| [select](../../../../libraries/shadcn/components/select/preview.png) | 1 / 1 | 10 | PASS_LIMITED |
| [separator](../../../../libraries/shadcn/components/separator/preview.png) | 1 / 1 | 2 | PASS_LIMITED |
| [sheet](../../../../libraries/shadcn/components/sheet/preview.png) | 1 / 1 | 11 | PASS_LIMITED |
| [sidebar](../../../../libraries/shadcn/components/sidebar/preview.png) | 1 / 1 | 0 | PASS_LIMITED |
| [skeleton](../../../../libraries/shadcn/components/skeleton/preview.png) | 1 / 1 | 0 | PASS_LIMITED |
| [slider](../../../../libraries/shadcn/components/slider/preview.png) | 1 / 1 | 2 | PASS_LIMITED |
| [spinner](../../../../libraries/shadcn/components/spinner/preview.png) | 1 / 1 | 4 | PASS_LIMITED |
| [switch](../../../../libraries/shadcn/components/switch/preview.png) | 12 / 12 | 0 | PASS_LIMITED |
| [table](../../../../libraries/shadcn/components/table/preview.png) | 1 / 1 | 55 | PASS_LIMITED |
| [tabs](../../../../libraries/shadcn/components/tabs/preview.png) | 1 / 1 | 22 | PASS_LIMITED |
| [textarea](../../../../libraries/shadcn/components/textarea/preview.png) | 1 / 1 | 11 | PASS_LIMITED |
| [toast](../../../../libraries/shadcn/components/toast/preview.png) | 1 / 1 | 0 | PASS_LIMITED |
| [toggle-group](../../../../libraries/shadcn/components/toggle-group/preview.png) | 1 / 1 | 4 | PASS_LIMITED |
| [tooltip](../../../../libraries/shadcn/components/tooltip/preview.png) | 1 / 1 | 2 | PASS_LIMITED |
| [trace](../../../../libraries/shadcn/components/trace/preview.png) | 1 / 1 | 0 | PASS_LIMITED |
