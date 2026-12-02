# Shadcn · jede Komponente gegen die Quellen

**2. Dezember 2026 · 69/69 PASS_LIMITED.** Jede der 69 Contractfamilien wurde separat mit ihrem Original-Figma-Bezug und der aktuellen Shadcn-Website abgeglichen. Im benannten Quellenumfang wurde keine neue Contractabweichung gefunden. Die veralteten Draft-Zähler in der Bibliotheksübersicht wurden korrigiert.

- **Figma:** Originalexport erneut gelesen; 1.392 Masterinventareinträge, 1.122 ausgewählte Musterreferenzen, 70.585 gespeicherte Beobachtungsfelder und 74 strukturierte Trace-Messungen abgeglichen. Keine Differenz.
- **Website:** 62 Base-UI-Dokumentationsseiten und sieben Chart-Galerien einzeln gelesen; sieben konkrete Chartbeispiele zusätzlich geöffnet. Dokumentierte Familienimports sind über CEM, gebundene Quellenhelper/-typen oder ausdrücklich benannte Rezepte zugeordnet. Alle 731 ausgewählten Dokumentationsabsätze wurden nach Formatnormalisierung wiedergefunden; ebenso die Abschnittsüberschriften.
- **Prüfer abgesichert:** neun fokussierte Tests und zwei Gegenläufe. Ein erfundener Import und eine veränderte Figma-Beobachtung führen jeweils gezielt zu genau einer fehlgeschlagenen Familie.

[Maschinenlesbare Einzelbefunde](results.json) · [Prüfprovenienz und Gegenfälle](verification.json) · [Vorheriger Struktur-/Abschlussaudit](../SHADCN-COMPLETE-2026-12-02/README.md).

## Was dabei tatsächlich geprüft wurde

Die Figma-Quelle ist der **lokale Originalexport vom 12. November**, SHA-256 `ccbe95f20f501389a322d0f6de2c90ca79126a33355f1b31e2b1dcc7c8e2b3d5`, keine behauptete aktuelle Cloudrevision. Der Reader dekodiert die Datei neu. Inventar, ausgewählte Stories und konkrete visuelle Beobachtungen werden mit den Originalknoten verglichen. Die vier früh begonnenen Familien Button, Checkbox, Input und Switch bewahren zusätzliche Varianten im Supplement; diese sind in den Feldvergleich einbezogen. Die Auswahl der Runtime-Fixtures ist davon verschieden.

Die Website wurde über BrowserOS geöffnet. Die **Base-UI-Linie** wird mit der gebundenen Base-UI-Quelle verglichen; React-Aria-, Radix- und frühere Vaul-APIs werden nicht vermischt. Textidentität ist kein Beweis derselben ausgelieferten Codeversion. Vier dokumentierte Helper/Typen sind keine fehlenden Controls; DataTable ist ein ausdrücklich lokales Rezept. Chart-Galerien werden ihren jeweiligen Subtypen zugeordnet, nicht als sieben identische Wrapper bewertet.

Je Familie sind Schwerpunkt, Figma-Seite, Zähler, Website und die eingeordnete Contractgrenze im folgenden Prüfblatt festgehalten. Textabgleiche prüfen nur extrahierte Prosa, Überschriften und sichtbare Imports; Codeblöcke, Tabellen und die komplette Semantik aller Beispiele sind damit nicht allgemein freigegeben.

## Befunde und Anpassungen

1. **Behoben:** Die Bibliotheksübersicht behauptete in einem alten Abschnitt noch 61 complete / 8 draft / 16 offene Kriterien und führte einzelne Familien als Draft. Sie nennt nun den belegten Stand 69/69 mit 0 offenen Kriterien. Definitionen, native Belege und eingefrorene Prüfberichte wurden dafür nicht geändert.
2. **Aufgelöst:** Der Calendar-Installationshinweis zur Button-Abhängigkeit fehlt im standardmäßig aktiven Command-Tab. Im separat geöffneten Manual-Tab ist er vorhanden. Kein fachlicher Quellenwiderspruch.
3. **Bewusste Abweichungen:** Beispielsweise interne Carousel-Control-Lanes, Calendar-Fokusadapter, benannte Combobox-Caller-Helfer sowie zugängliche Chart-Datentabellen sind bereits als Referenzentscheidungen beschrieben. Sie sind keine Behauptung einer unveränderten 1:1-Kopie von Figma oder Website.
4. **Nicht als Fehler gewertet:** Ein SOLID-Fill hat im Reader zusätzliche Typ-/Variablenmetadaten. Der Prüfer vergleicht die ausdrücklich beobachteten Eigenschaften, erkennt aber weiterhin falsche Farbe, Opazität, Reihenfolge oder Abmessungen. Ein zusammengesetzter Aspect-Ratio-Messbeleg wird ausdrücklich auf Breite, Höhe, Rundung und Farbe abgebildet. Die anfänglichen Rohvergleiche und die Gegenfälle bleiben lokal erhalten.

## Grenzen und Wiederholung

Dieser Zusatzcheck ist **kein neuer vollständiger Interaktionslauf**, keine neue Pixelprüfung aller FIG/PNG-Ausgaben und kein Screenreader-Test. Er macht aus 69 Quellenabgleichen keine allgemeine Produktfreigabe; `release:false` bleibt bestehen. 82 beschreibende beziehungsweise unstrukturierte Messzuordnungen sind keine zusätzlichen numerischen Pässe. Vollständiges Varianteninventar bedeutet nicht, dass jede Variantenkombination ausführbar getestet wurde.

`tools/shadcn/audit-figma-source.mjs --output NEUER_BELEG.json` liest die Originaldatei. Danach vergleicht `tools/shadcn/audit-website-source.py --captures CAPTURE_ORDNER --figma-receipt NEUER_BELEG.json --output NEUER_VERGLEICH.json` die vorher über BrowserOS erfassten Seiten. Die Tools laden keine Website im Hintergrund und überschreiben keine bestehenden Receipts. Originalquellen müssen lokal bereitgestellt sein; ein frischer Clone ohne die vereinbarten lokalen Archive hat sie nicht automatisch.

Vollständige lokale Captures, Rohvergleiche und Gegenfälle liegen unter `.runtime/shadcn-source-audit-2026-12-02/`. Im Repository bleiben Einzelbefunde, Quell-/Werkzeughashes und die kompakten Ergebnisse; zusätzliche Binärarchive wurden nicht angelegt.

## Einzelprüfung

| Contractfamilie | Figma-Master | Beobachtungsfelder | Quellenbefund |
| --- | ---: | ---: | --- |
| [accordion](components/accordion.md) | 14 | 881 | PASS_LIMITED |
| [alert](components/alert.md) | 4 | 566 | PASS_LIMITED |
| [alert-dialog](components/alert-dialog.md) | 7 | 650 | PASS_LIMITED |
| [aspect-ratio](components/aspect-ratio.md) | 0 | 183 | PASS_LIMITED |
| [attachment](components/attachment.md) | 10 | 818 | PASS_LIMITED |
| [avatar](components/avatar.md) | 20 | 927 | PASS_LIMITED |
| [badge](components/badge.md) | 5 | 574 | PASS_LIMITED |
| [breadcrumb](components/breadcrumb.md) | 6 | 653 | PASS_LIMITED |
| [bubble](components/bubble.md) | 7 | 812 | PASS_LIMITED |
| [button](components/button.md) | 352 | 11376 | PASS_LIMITED |
| [button-group](components/button-group.md) | 312 | 8015 | PASS_LIMITED |
| [calendar](components/calendar.md) | 78 | 2275 | PASS_LIMITED |
| [card](components/card.md) | 13 | 796 | PASS_LIMITED |
| [carousel](components/carousel.md) | 2 | 384 | PASS_LIMITED |
| [chart](components/chart.md) | 0 | 90 | PASS_LIMITED |
| [chart-area](components/chart-area.md) | 0 | 262 | PASS_LIMITED |
| [chart-bar](components/chart-bar.md) | 0 | 262 | PASS_LIMITED |
| [chart-line](components/chart-line.md) | 0 | 262 | PASS_LIMITED |
| [chart-pie](components/chart-pie.md) | 0 | 283 | PASS_LIMITED |
| [chart-radar](components/chart-radar.md) | 0 | 304 | PASS_LIMITED |
| [chart-radial](components/chart-radial.md) | 0 | 178 | PASS_LIMITED |
| [chart-tooltip](components/chart-tooltip.md) | 0 | 241 | PASS_LIMITED |
| [checkbox](components/checkbox.md) | 15 | 781 | PASS_LIMITED |
| [code-block](components/code-block.md) | 8 | 1538 | PASS_LIMITED |
| [collapsible](components/collapsible.md) | 6 | 516 | PASS_LIMITED |
| [combobox](components/combobox.md) | 18 | 1714 | PASS_LIMITED |
| [command](components/command.md) | 6 | 581 | PASS_LIMITED |
| [context-menu](components/context-menu.md) | 14 | 1189 | PASS_LIMITED |
| [data-table](components/data-table.md) | 0 | 76 | PASS_LIMITED |
| [date-picker](components/date-picker.md) | 0 | 421 | PASS_LIMITED |
| [dialog](components/dialog.md) | 4 | 526 | PASS_LIMITED |
| [drawer](components/drawer.md) | 3 | 489 | PASS_LIMITED |
| [dropdown-menu](components/dropdown-menu.md) | 9 | 1158 | PASS_LIMITED |
| [empty](components/empty.md) | 0 | 377 | PASS_LIMITED |
| [field](components/field.md) | 0 | 594 | PASS_LIMITED |
| [hover-card](components/hover-card.md) | 2 | 357 | PASS_LIMITED |
| [input](components/input.md) | 40 | 2936 | PASS_LIMITED |
| [input-group](components/input-group.md) | 20 | 1675 | PASS_LIMITED |
| [input-otp](components/input-otp.md) | 12 | 831 | PASS_LIMITED |
| [item](components/item.md) | 25 | 2882 | PASS_LIMITED |
| [kbd](components/kbd.md) | 1 | 323 | PASS_LIMITED |
| [label](components/label.md) | 0 | 166 | PASS_LIMITED |
| [marker](components/marker.md) | 1 | 507 | PASS_LIMITED |
| [menubar](components/menubar.md) | 7 | 666 | PASS_LIMITED |
| [message](components/message.md) | 3 | 384 | PASS_LIMITED |
| [message-scroller](components/message-scroller.md) | 0 | 659 | PASS_LIMITED |
| [native-select](components/native-select.md) | 12 | 700 | PASS_LIMITED |
| [navigation-menu](components/navigation-menu.md) | 4 | 293 | PASS_LIMITED |
| [pagination](components/pagination.md) | 0 | 256 | PASS_LIMITED |
| [popover](components/popover.md) | 2 | 364 | PASS_LIMITED |
| [progress](components/progress.md) | 0 | 189 | PASS_LIMITED |
| [questionnaire](components/questionnaire.md) | 6 | 1098 | PASS_LIMITED |
| [radio-group](components/radio-group.md) | 16 | 981 | PASS_LIMITED |
| [scroll-area](components/scroll-area.md) | 3 | 235 | PASS_LIMITED |
| [select](components/select.md) | 0 | 356 | PASS_LIMITED |
| [separator](components/separator.md) | 2 | 372 | PASS_LIMITED |
| [sheet](components/sheet.md) | 3 | 399 | PASS_LIMITED |
| [sidebar](components/sidebar.md) | 19 | 751 | PASS_LIMITED |
| [skeleton](components/skeleton.md) | 3 | 380 | PASS_LIMITED |
| [slider](components/slider.md) | 6 | 535 | PASS_LIMITED |
| [spinner](components/spinner.md) | 4 | 516 | PASS_LIMITED |
| [switch](components/switch.md) | 16 | 652 | PASS_LIMITED |
| [table](components/table.md) | 8 | 708 | PASS_LIMITED |
| [tabs](components/tabs.md) | 32 | 1562 | PASS_LIMITED |
| [textarea](components/textarea.md) | 8 | 665 | PASS_LIMITED |
| [toast](components/toast.md) | 1 | 328 | PASS_LIMITED |
| [toggle-group](components/toggle-group.md) | 216 | 5727 | PASS_LIMITED |
| [tooltip](components/tooltip.md) | 4 | 519 | PASS_LIMITED |
| [trace](components/trace.md) | 3 | 861 | PASS_LIMITED |
