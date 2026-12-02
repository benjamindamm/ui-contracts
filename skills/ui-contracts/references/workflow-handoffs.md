# Persistente Austauschdokumente

Nur für den zugehörigen Koordinationsschritt laden.

Pro Teilaufgabe: `task.json` als Auftrag und versionierte `handoff-v1.json`, `handoff-v2.json` als Lieferungen. Keine gemeinsam wachsende Sammeldatei. Eine kleine Koordinationsübersicht zeigt nur aktive Versionen, Abhängigkeiten und Status. Alte Versionen bleiben erhalten; eine neue Revision benötigt eine neue Datei. Noch nicht geliefert ist nicht gleich fehlgeschlagen.

Der [Übergabevertrag](handoff-contract.md) legt die Felder fest. [Vorlagen](../assets/handoffs/task.json) und [Lieferungsvorlage](../assets/handoffs/handoff.json) sind auszufüllen, keine einsatzfertigen Forschungsdaten. `scripts/handoffs.py` prüft Referenzen und erzeugt bei Bedarf ein kleines Kontextpaket mit Pfaden und ausgewählten Aussagen. Es verteilt keine Tasks, startet keine Agenten und liest keinen Chatverlauf.

```sh
python3 SKILL/scripts/handoffs.py bootstrap --repo REPO --task PFAD/task.json --output /tmp/task-bootstrap.json
# Nur bei Bedarf: erweitertes Kontextpaket mit ausgewaehlten Aussagen
python3 SKILL/scripts/handoffs.py context --repo REPO --task PFAD/task.json --output /tmp/task-context.json
python3 SKILL/scripts/handoffs.py check --repo REPO --task PFAD/task.json --handoff PFAD/handoff-v1.json --output /tmp/handoff-check.json
```

`SKILL`, `REPO`, `PFAD` durch tatsächliche Pfade ersetzen. Die Vorlagen nicht im Skillordner ausfüllen; die Arbeitsdateien gehören in den neuen vorgesehenen Arbeitsbereich. Ausgabeordner ausserhalb eingefrorener Läufe wählen. Bootstrap: höchstens 2.000 Zeichen für die vollständige JSON-Ausgabedatei inklusive Wrapper/Einrückung, mit `context.maxBootstrapChars` ausdrücklich änderbar. Das ist nur der von uns erzeugte Starteintrag, kein Budget für den gesamten Modellrequest. Die lokale Hashprüfung darf Dateien lesen, ohne deren Inhalte dem Modell zu übergeben.

Erweitertes Paket klein halten: Standard höchstens 16.000 Zeichen je Übergabe und 8.000 Zeichen je Kontextpaket; nötige Details über explizite Dateiverweise nachladen. Bei Überschreitung wird blockiert statt unbemerkt abgeschnitten. Diese Werte sind lokale Arbeitskonventionen, keine Modell- oder Providergrenzen.
