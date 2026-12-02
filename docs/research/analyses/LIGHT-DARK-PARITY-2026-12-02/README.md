# Verbindliche Light-/Dark-Paarung

**2. Dezember 2026 · alle 69 aktuellen Komponenten-Vorschauen korrigiert und geprüft.** Die Vorschauen enthalten insgesamt **98 Light- und 98 Dark-Darstellungsblöcke**, mit zugeordneten Identitäten, gleichen Inhalten, Beschriftungen und Anordnungen. Für `complete` ist die native Paarprüfung jetzt Pflicht. Bloße Gleichheit der Gesamtanzahl genügt nicht.

[Einzelzahlen und Ausgabehashes](results.json) · [Prüfprovenienz](verification.json) · [Autorenanleitung](../../../skills/OPENPENCIL-PREVIEW.md#verbindliche-light-dark-paare-für-complete).

## Umfang und Ergebnis

Alle 69 derzeit unter `libraries/*/components/*/preview.png` registrierten Vorschauen gehören zu `shadcn` und wurden samt FIG und Preview-Receipt neu erstellt. Die vier früheren Spezialexporte enthalten 33 einzelne Musterpaare: Button 8, Checkbox 6, Input 7, Switch 12. Die übrigen 65 Familien haben jeweils eine vollständig paarige Quellenübersicht. Der rekursive Vergleich ihrer Inhalte stellt sicher, dass nicht lediglich zwei gleich große, aber unterschiedlich bestückte Rahmen verglichen werden.

Eine Übersicht ist ein Darstellungsblock mit vielen enthaltenen Varianten/Beispielen. **98 Blöcke sind deshalb keine Behauptung von genau 98 fachlichen Zuständen oder separaten Karten für sämtliche 540 semantischen Fixtures.** Die `example`-Bibliothek besitzt aktuell keine kanonischen Komponenten-Previewdateien; eingefrorene Forschungsoutputs wurden nicht umgeschrieben.

- 69/69 Complete-Ordnerchecks mit tatsächlichem FIG-Gegencheck bestanden; die Reports enthalten nun `previewThemePairing` pro Familie.
- 123 Bibliotheksregressionen und 35 Präsentationsregressionen bestanden, darunter echte FIG-Roundtrips und ein separater CLI-Lesetest.
- Native Quellen-/Dateiabdeckung in einer isolierten Kopie geprüft: 69 Familien, keine Fehler. Ursprüngliche aktive Forschungsbelege wurden dafür nicht überschrieben.
- Vier Kontaktbögen aller Ausgaben gesichtet; Button und Accordion zusätzlich groß betrachtet. Dies ist keine vollständige Pixelabnahme.

## Deterministische Regel

Der Prüfer liest die tatsächliche FIG: je Fall genau ein sichtbares Gegenstück in jedem Modus, gleiche innere Inhalte und Geometrie, passende Beschriftungen, gleiche Kartenmaße und Zeilenposition, Light links/Dark rechts, aufgelöste Hintergrundtokens und dunklerer Dark-Kartengrund. Zusätzliche Karten, falsche Zustandsidentitäten trotz gleicher Anzahlen, fehlende/ausgeblendete Gegenstücke und falsche Beschriftungen scheitern. Die bisherigen FIG-/PNG-Hashprüfungen bleiben bestehen.

Für neue Präsentationen werden die Fall-IDs aus `stories.json` abgeleitet und über `caseId` auf zwei vorbereitete native Gruppen gebunden. Für diese Bestandsmigration wird stattdessen die komplette bisher dargestellte Quellmatrix aus dem unveränderten Release-Commit `v0.1.0` abgeleitet. Der Gegenprüfer liest diese Ausgangsdatei selbst aus Git und prüft den SHA-256-Wert; eine frei verkürzte Liste im Builderbericht reicht nicht.

Die neuen PNG wurden aus dem exportierten FIG-Readback gerendert. Der normale Pair-Check ist ein struktureller FIG- und Dateiintegritätsnachweis; er rendert die PNG nicht bei jedem Aufruf erneut und behauptet keine allgemeine visuelle oder Accessibility-Korrektheit.

## Fehlerquellen und Reparaturen

| Befund | Ursache / Reparatur | Absicherung |
| --- | --- | --- |
| Unterschiedliche Light-/Dark-Mengen konnten Complete passieren. | Keine verbindliche Paaridentität. Neue Vorlage, `themePairing` und unabhängiger nativer Gegencheck. | Gleiche Anzahlen mit abweichenden IDs, fehlende/zusätzliche Gegenstücke und falsche native Labels werden abgewiesen. |
| Importierte Dateien können mit einer Abhängigkeitsseite beginnen. | Auswahl nach erster Seite erzeugte Kandidaten mit dem falschen Control. Auswahl erfolgt nun über gebundene Originalrahmen, Namen und Maße. | Eigener Gegenfall mit vorangestellter Abhängigkeitsseite; alle 69 Kandidaten erneut gegen ihre richtigen Quellen geprüft. Falsche Vorstufen blieben ausschließlich lokal. |
| Direktes Klonen importierter Instanzen scheiterte beim Export. | OpenPencil 0.16 meldete `Ambiguous instance geometry address`. Materialisierung in einem frischen Graph erhält editierbare Formen und Texte, ohne kollidierende Importadressen. | Neu exportierte FIG unabhängig zurückgelesen und ihre Inhalte mit dem ursprünglichen Graph verglichen. |
| Quellgleichheit meldete zwei falsche Abweichungen. | Unbedeutende Fontdefaults an Nicht-Textknoten, subpixelige Codec-Rundung sowie interne LINE-Netzwerkdarstellung. Vergleich führt nur typrelevante Attribute; native Linien über Ausdehnung/Rotation, echte VECTOR-Netze vollständig. | Maximal 0,005 Szeneneinheiten Zahlentoleranz; echte Geometrie-/Textänderungen und Reihenfolgen bleiben Fehler. |
| Älterer Preview-Refresh verstand paarige Belege nicht. | Refresh wählt nun die neue Presentation-Board und prüft zuvor die Paarung. | Native Gegencheck und Ausgabehashes bleiben obligatorisch; alte Exporthelfer überschreiben bestehende Paare nicht. |

**Materielle Grenze:** Die neuen statischen Darstellungen enthalten editierbare native Formen/Texte, aber nicht alle ursprünglichen Figma-Master-/Instanzverknüpfungen. Die ursprünglichen FIGs bleiben unverändert über den gebundenen Release-Commit abrufbar. Aus dieser Migration folgt kein Runtime-/Browser-/AT- oder Pixelzertifikat.

## Erhaltung und Nachvollziehbarkeit

Der Tag `v0.1.0`, sein Release-Manifest, die vier führenden Contractdomänen, originale Figma-Beobachtungen und eingefrorene Studien bleiben unverändert. Geändert wurden die 207 aktuellen Ausgabedateien (69 FIG, 69 PNG, 69 Preview-Receipts), Werkzeuge und heutige Anleitung. Keine neuen ZIPs oder zusätzlichen Presentation-Ausgabeordner.

Kandidaten, verworfene Vorstufen, vollständige Protokolle und isolierte Prüfkopie liegen lokal unter `.runtime/theme-parity-2026-12-02/`. Die ersten isolierten Abdeckungsversuche hatten ein fehlendes Profile-Setup; nach Bereitstellen der identischen Profildatei bestand die unveränderte Quellenprüfung. Das war kein Contractfehler. Die nachfolgende Veröffentlichung benötigt einen neuen Commit/Release; der alte Tag wird nicht verschoben.

## Aktuelle Vorschauen

| Komponente | Light-Blöcke | Dark-Blöcke | Native Paarung |
| --- | ---: | ---: | --- |
| [accordion](../../../../libraries/shadcn/components/accordion/preview.png) | 1 | 1 | PASS_LIMITED |
| [alert](../../../../libraries/shadcn/components/alert/preview.png) | 1 | 1 | PASS_LIMITED |
| [alert-dialog](../../../../libraries/shadcn/components/alert-dialog/preview.png) | 1 | 1 | PASS_LIMITED |
| [aspect-ratio](../../../../libraries/shadcn/components/aspect-ratio/preview.png) | 1 | 1 | PASS_LIMITED |
| [attachment](../../../../libraries/shadcn/components/attachment/preview.png) | 1 | 1 | PASS_LIMITED |
| [avatar](../../../../libraries/shadcn/components/avatar/preview.png) | 1 | 1 | PASS_LIMITED |
| [badge](../../../../libraries/shadcn/components/badge/preview.png) | 1 | 1 | PASS_LIMITED |
| [breadcrumb](../../../../libraries/shadcn/components/breadcrumb/preview.png) | 1 | 1 | PASS_LIMITED |
| [bubble](../../../../libraries/shadcn/components/bubble/preview.png) | 1 | 1 | PASS_LIMITED |
| [button](../../../../libraries/shadcn/components/button/preview.png) | 8 | 8 | PASS_LIMITED |
| [button-group](../../../../libraries/shadcn/components/button-group/preview.png) | 1 | 1 | PASS_LIMITED |
| [calendar](../../../../libraries/shadcn/components/calendar/preview.png) | 1 | 1 | PASS_LIMITED |
| [card](../../../../libraries/shadcn/components/card/preview.png) | 1 | 1 | PASS_LIMITED |
| [carousel](../../../../libraries/shadcn/components/carousel/preview.png) | 1 | 1 | PASS_LIMITED |
| [chart](../../../../libraries/shadcn/components/chart/preview.png) | 1 | 1 | PASS_LIMITED |
| [chart-area](../../../../libraries/shadcn/components/chart-area/preview.png) | 1 | 1 | PASS_LIMITED |
| [chart-bar](../../../../libraries/shadcn/components/chart-bar/preview.png) | 1 | 1 | PASS_LIMITED |
| [chart-line](../../../../libraries/shadcn/components/chart-line/preview.png) | 1 | 1 | PASS_LIMITED |
| [chart-pie](../../../../libraries/shadcn/components/chart-pie/preview.png) | 1 | 1 | PASS_LIMITED |
| [chart-radar](../../../../libraries/shadcn/components/chart-radar/preview.png) | 1 | 1 | PASS_LIMITED |
| [chart-radial](../../../../libraries/shadcn/components/chart-radial/preview.png) | 1 | 1 | PASS_LIMITED |
| [chart-tooltip](../../../../libraries/shadcn/components/chart-tooltip/preview.png) | 1 | 1 | PASS_LIMITED |
| [checkbox](../../../../libraries/shadcn/components/checkbox/preview.png) | 6 | 6 | PASS_LIMITED |
| [code-block](../../../../libraries/shadcn/components/code-block/preview.png) | 1 | 1 | PASS_LIMITED |
| [collapsible](../../../../libraries/shadcn/components/collapsible/preview.png) | 1 | 1 | PASS_LIMITED |
| [combobox](../../../../libraries/shadcn/components/combobox/preview.png) | 1 | 1 | PASS_LIMITED |
| [command](../../../../libraries/shadcn/components/command/preview.png) | 1 | 1 | PASS_LIMITED |
| [context-menu](../../../../libraries/shadcn/components/context-menu/preview.png) | 1 | 1 | PASS_LIMITED |
| [data-table](../../../../libraries/shadcn/components/data-table/preview.png) | 1 | 1 | PASS_LIMITED |
| [date-picker](../../../../libraries/shadcn/components/date-picker/preview.png) | 1 | 1 | PASS_LIMITED |
| [dialog](../../../../libraries/shadcn/components/dialog/preview.png) | 1 | 1 | PASS_LIMITED |
| [drawer](../../../../libraries/shadcn/components/drawer/preview.png) | 1 | 1 | PASS_LIMITED |
| [dropdown-menu](../../../../libraries/shadcn/components/dropdown-menu/preview.png) | 1 | 1 | PASS_LIMITED |
| [empty](../../../../libraries/shadcn/components/empty/preview.png) | 1 | 1 | PASS_LIMITED |
| [field](../../../../libraries/shadcn/components/field/preview.png) | 1 | 1 | PASS_LIMITED |
| [hover-card](../../../../libraries/shadcn/components/hover-card/preview.png) | 1 | 1 | PASS_LIMITED |
| [input](../../../../libraries/shadcn/components/input/preview.png) | 7 | 7 | PASS_LIMITED |
| [input-group](../../../../libraries/shadcn/components/input-group/preview.png) | 1 | 1 | PASS_LIMITED |
| [input-otp](../../../../libraries/shadcn/components/input-otp/preview.png) | 1 | 1 | PASS_LIMITED |
| [item](../../../../libraries/shadcn/components/item/preview.png) | 1 | 1 | PASS_LIMITED |
| [kbd](../../../../libraries/shadcn/components/kbd/preview.png) | 1 | 1 | PASS_LIMITED |
| [label](../../../../libraries/shadcn/components/label/preview.png) | 1 | 1 | PASS_LIMITED |
| [marker](../../../../libraries/shadcn/components/marker/preview.png) | 1 | 1 | PASS_LIMITED |
| [menubar](../../../../libraries/shadcn/components/menubar/preview.png) | 1 | 1 | PASS_LIMITED |
| [message](../../../../libraries/shadcn/components/message/preview.png) | 1 | 1 | PASS_LIMITED |
| [message-scroller](../../../../libraries/shadcn/components/message-scroller/preview.png) | 1 | 1 | PASS_LIMITED |
| [native-select](../../../../libraries/shadcn/components/native-select/preview.png) | 1 | 1 | PASS_LIMITED |
| [navigation-menu](../../../../libraries/shadcn/components/navigation-menu/preview.png) | 1 | 1 | PASS_LIMITED |
| [pagination](../../../../libraries/shadcn/components/pagination/preview.png) | 1 | 1 | PASS_LIMITED |
| [popover](../../../../libraries/shadcn/components/popover/preview.png) | 1 | 1 | PASS_LIMITED |
| [progress](../../../../libraries/shadcn/components/progress/preview.png) | 1 | 1 | PASS_LIMITED |
| [questionnaire](../../../../libraries/shadcn/components/questionnaire/preview.png) | 1 | 1 | PASS_LIMITED |
| [radio-group](../../../../libraries/shadcn/components/radio-group/preview.png) | 1 | 1 | PASS_LIMITED |
| [scroll-area](../../../../libraries/shadcn/components/scroll-area/preview.png) | 1 | 1 | PASS_LIMITED |
| [select](../../../../libraries/shadcn/components/select/preview.png) | 1 | 1 | PASS_LIMITED |
| [separator](../../../../libraries/shadcn/components/separator/preview.png) | 1 | 1 | PASS_LIMITED |
| [sheet](../../../../libraries/shadcn/components/sheet/preview.png) | 1 | 1 | PASS_LIMITED |
| [sidebar](../../../../libraries/shadcn/components/sidebar/preview.png) | 1 | 1 | PASS_LIMITED |
| [skeleton](../../../../libraries/shadcn/components/skeleton/preview.png) | 1 | 1 | PASS_LIMITED |
| [slider](../../../../libraries/shadcn/components/slider/preview.png) | 1 | 1 | PASS_LIMITED |
| [spinner](../../../../libraries/shadcn/components/spinner/preview.png) | 1 | 1 | PASS_LIMITED |
| [switch](../../../../libraries/shadcn/components/switch/preview.png) | 12 | 12 | PASS_LIMITED |
| [table](../../../../libraries/shadcn/components/table/preview.png) | 1 | 1 | PASS_LIMITED |
| [tabs](../../../../libraries/shadcn/components/tabs/preview.png) | 1 | 1 | PASS_LIMITED |
| [textarea](../../../../libraries/shadcn/components/textarea/preview.png) | 1 | 1 | PASS_LIMITED |
| [toast](../../../../libraries/shadcn/components/toast/preview.png) | 1 | 1 | PASS_LIMITED |
| [toggle-group](../../../../libraries/shadcn/components/toggle-group/preview.png) | 1 | 1 | PASS_LIMITED |
| [tooltip](../../../../libraries/shadcn/components/tooltip/preview.png) | 1 | 1 | PASS_LIMITED |
| [trace](../../../../libraries/shadcn/components/trace/preview.png) | 1 | 1 | PASS_LIMITED |
