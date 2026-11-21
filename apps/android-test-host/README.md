# Nativer Testhost für Android

Dieses Setup baut und startet native Prüffälle für Komponenten aus `libraries/`. Derzeit baut `build.sh` den Prüffall unter [`cases/example/autocomplete`](cases/example/autocomplete/).

## Prüffall `example/autocomplete`

Der Prüffall verwendet die Bibliothek `example` und die [Autocomplete-Definition 0.3.0](../../libraries/example/components/autocomplete/component.json) mit Overlay und ScrollArea. Das Pilotprotokoll bindet die eingefrorene Quellrevision und dokumentiert die Abnahmekriterien. Die eigenständige [iOS-App](../ios-test-host/README.md) verwendet dieselben Beispieldaten. [Quellenstand und Abnahme](../../docs/research/protocols/AUTOCOMPLETE-NATIVE-PILOT.md)

| Domäne | Umsetzung im Proof |
| --- | --- |
| Schnittstelle | Suchtext und bestätigter Schlüssel sind getrennt. Eine Auswahl gibt den stabilen Schlüssel als `value-change` aus. |
| Visuelles Design | Ausgewählte Werte aus den Autocomplete-Tokens sind übertragen, darunter Textfarbe, Rand, Rundung, Innenabstand, Inter und Zeilenhöhe. Die Treffer behalten native Button-Semantik und erhalten eine eigene Darstellung. Web-Pixel werden als dp interpretiert. Der Schatten wird mit nativen Plattformmitteln gezeichnet. |
| Verhalten | Eine laufende Suche kann durch neuere Eingabe oder Schliessen ungültig werden. Nur aktivierte Treffer können bestätigt werden. Die App verwendet dafür native Logik. Providerdaten und Antwortzeiten sind lokale Testdaten. |
| Barrierefreiheit | Das Suchfeld hat eine zugängliche Beschriftung. Treffer sind native Buttons, deaktivierte Treffer sind gesperrt. Statusänderungen verwenden Android Live Regions. Die tatsächliche Sprachausgabe ist separat zu prüfen. |

Der Ausschnitt konzentriert sich auf Texteingabe und Touch-Auswahl. Die vollständige Übertragung von Overlay, Hardwaretastatur, Fokusführung, Eingabekomposition und mehreren gleichzeitigen Instanzen ist offen.

## Build und Start

Vorausgesetzt sind Android Studio mit Java, Android SDK Platform 37, Build Tools 36.0.0 und ein gestarteter ARM64-Emulator. Der Proof nutzt native Views und lässt sich mit den installierten SDK-Werkzeugen direkt bauen.

```sh
sh apps/android-test-host/build.sh
adb -s emulator-5554 install -r apps/android-test-host/.build/test-host.apk
adb -s emulator-5554 shell am start -n org.uicontracts.testhost/.MainActivity
python3 apps/android-test-host/cases/example/autocomplete/check.py emulator-5554
```

Wenn `adb` nicht auf dem Pfad liegt, liegt es bei der Standardinstallation unter `~/Library/Android/sdk/platform-tools/adb`. Der Test gibt Suchtext ein, berührt ausgewählte Elemente, wertet den View-Baum aus und zählt Bestätigungsereignisse im App-Log.

## Testdaten

`b` antwortet langsamer als `be`. `be` liefert Bern, `zug` liefert einen deaktivierten Treffer, `qqq` bleibt leer und `!` liefert einen Fehler. Nach Bestätigen von Bern bleibt der Schlüssel `bern` auch bei einer weiteren abgebrochenen Suche erhalten.
