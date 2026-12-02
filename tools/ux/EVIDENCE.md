# Kleine Belegansichten

Die kurze Ausgabe von `choose.py --output NEUE_DATEI` enthält Status, echte Fakten, native Policyentscheidung, Kandidatenstatus und gebundene Quell-/Berichtspfade. Sie ist die erste Lesestufe. Vollständige API-Ergebnisse und die gespeicherte JSON-Datei bleiben erhalten; `--details` gibt ausdrücklich alles aus.

Für eine konkrete Belegfrage einen JSON Pointer aus der Kurzansicht verfolgen:

```sh
python3 tools/libraries/report_view.py \
  --report .runtime/LAUF/selection.json --sha256 HASH_AUS_DER_KURZANSICHT \
  --pointer /verification/components/Input/capabilities
```

`--pointer` ist wiederholbar, etwa `/assessment`, `/inputs`, `/verification/notChecked` oder ein ausgegebener `fullReportPointer`. Komponenten-/Propertynamen mit `/` werden im Pointer als `~1`, `~` als `~0` geschrieben. Maximal 5.000 Ausgabezeichen; bei Überschreitung enger auswählen, keine automatische Abschneidung. Explizit `--max-chars` bis 16.000 möglich.

Der Leser prüft den vollständigen Dateihash und liefert exakte Originalwerte samt Ursprungsstatus. Er wiederholt keine fachliche Prüfung und macht aus FAIL/BLOCKED keinen Pass. Fehlende Pointer, doppelte JSON-Schlüssel oder ein anderer Dateihash blockieren. Rohdateihash (`contextSource`) und kanonischer JSON-Kontextdigest (`contextSha256`) sind verschiedene Bindungen.

Bei Widerspruch oder unklarer Regel die gebundene führende Quelle gezielt lesen. `policyLogic` führt die Original-DMN-Datei; Entscheidung bleibt ausschliesslich deren native Auswertung. Statische Belegwerte sind keine eigene Rankinglogik und keine Laufzeitfreigabe. Für [Profilgrenzen](PROFILES.md) und [Policybearbeitung](POLICY.md) nur den benötigten Weg nachladen.
