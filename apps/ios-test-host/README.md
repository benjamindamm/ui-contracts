# Nativer Testhost für iOS

Dieses Setup baut und startet native Prüffälle für Komponenten aus `libraries/`. Derzeit baut `build.sh` den Prüffall unter [`cases/example/autocomplete`](cases/example/autocomplete/).

## Prüffall `example/autocomplete`

Der Prüffall verwendet die Bibliothek `example` und die [Autocomplete-Definition 0.3.0](../../libraries/example/components/autocomplete/component.json) mit Overlay und ScrollArea. Das Pilotprotokoll bindet die eingefrorene Quellrevision und dokumentiert die Abnahmekriterien. Die eigenständige [Android-App](../android-test-host/README.md) verwendet dieselben Beispieldaten. [Quellenstand und Abnahme](../../docs/research/protocols/AUTOCOMPLETE-NATIVE-PILOT.md)

| Domäne | Umsetzung im Proof |
| --- | --- |
| Schnittstelle | Suchtext und bestätigter Schlüssel sind getrennt. Eine Auswahl gibt den stabilen Schlüssel als `value-change` aus. |
| Visuelles Design | Ausgewählte Werte aus den Autocomplete-Tokens sind übertragen, darunter Textfarbe, Rand, Rundung, Innenabstand, Inter und Zeilenhöhe. Die Treffer behalten native Button-Semantik und erhalten eine eigene Darstellung. Web-Pixel werden als Punkte interpretiert. Der Schatten wird mit nativen Plattformmitteln gezeichnet. |
| Verhalten | Eine laufende Suche kann durch neuere Eingabe oder Schliessen ungültig werden. Nur aktivierte Treffer können bestätigt werden. Die App verwendet dafür native Logik. Providerdaten und Antwortzeiten sind lokale Testdaten. |
| Barrierefreiheit | Das Suchfeld hat eine zugängliche Beschriftung. Treffer sind native Buttons, deaktivierte Treffer sind gesperrt. Statusänderungen verwenden iOS Accessibility Announcements. Die tatsächliche Sprachausgabe ist separat zu prüfen. |

Der Ausschnitt konzentriert sich auf Texteingabe und Touch-Auswahl. Die vollständige Übertragung von Overlay, Hardwaretastatur, Fokusführung, Eingabekomposition und mehreren gleichzeitigen Instanzen ist offen.

## Build und Start

Vorausgesetzt sind Xcode und ein gestarteter ARM64-iPhone-Simulator. Die SwiftUI-App wird für den Simulator gebaut.

```sh
export DEVELOPER_DIR=/Applications/Xcode.app/Contents/Developer
sh apps/ios-test-host/build.sh
xcrun simctl install booted apps/ios-test-host/.build/ContractTestHost.app
xcrun simctl launch booted org.uicontracts.testhost
```

## Testdaten

`b` antwortet langsamer als `be`. `be` liefert Bern, `zug` liefert einen deaktivierten Treffer, `qqq` bleibt leer und `!` liefert einen Fehler. Nach Bestätigen von Bern bleibt der Schlüssel `bern` auch bei einer weiteren abgebrochenen Suche erhalten.
