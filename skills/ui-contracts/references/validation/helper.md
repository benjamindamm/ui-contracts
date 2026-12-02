# Originalformat-Helper und historisches Paket

`SKILL` bezeichnet den tatsächlichen Ordner dieses Skills; `REPO` den Repositorypfad, `CANDIDATE` die Datei/den Ordner der Originalartefakte. Ersetze diese Bezeichnungen durch konkrete Pfade, sie sind keine automatisch gesetzten Variablen.

```sh
python3 "$SKILL/scripts/contracts.py" inspect --repo "$REPO" --candidate "$CANDIDATE" --output /tmp/contract-inspection.json
python3 "$SKILL/scripts/contracts.py" validate --repo "$REPO" --scope static --output /tmp/contract-static.json
python3 "$SKILL/scripts/contracts.py" validate --repo "$REPO" --browser-run /tmp/current-ui-run --output /tmp/contract-web.json
```

`inspect` nutzt die Projektlaufzeit und Originalschemas aus dem vorhandenen Werkzeugbestand. Es prüft striktes JSON, CEM 2.1.0 beziehungsweise SCXML 1.0, CSS-Syntax und HTML-Parsebarkeit soweit passend. Für component.json/library.json ergänzen eigene Mindestschemas die begrenzte Referenz-/Identitäts-/Aliasprüfung. Andere JSON-Dokumente bleiben Syntaxprüfungen. HTML-Parsebarkeit bedeutet keine HTML-/ARIA-Konformität. Fehlende Quellziele, falsche Zielarten, doppelte Identitäten und Kompositionszyklen werden zusätzlich konkret geprüft. Guards, beliebige Typsemantik, CSS-Tokenabbildung und vollständige Ownership bleiben ausserhalb dieser Teilprüfung. Daher endet eine sonst gültige neue Komponente weiterhin mit `BLOCKED`/`SEMANTIC_PROFILE_UNSUPPORTED` und separat bestandenen Teilprüfungen.

`validate` ruft unverändert `tools/validation/check.py` mit dem gewählten Paket/Umfang auf und übernimmt dessen Ergebnis. Die unterstützte Referenz liegt unter `docs/research/experiments/2026-10-25/ip01-static/reference/`; `--candidate` bedeutet hier eine Kopie dieses vollständigen Pakets. Eine Bibliothek unter `libraries/<id>/` ist ein anderes Autorenartefakt und darf nicht allein durch passende Ordnernamen zu diesem Profil erklärt werden.

Fehlende Projektlaufzeit oder fehlende notwendige Prüfer blockieren. Abhängigkeiten nur nach der Projektanleitung bereitstellen; kein unbekanntes Werkzeug als Ersatzvalidator ausgeben.
