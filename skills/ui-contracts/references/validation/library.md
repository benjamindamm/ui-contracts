# Aktuelle Bibliotheksprüfung

Nur die ausdrücklich gewählte Bibliothek prüfen. `tools/libraries/check.py` und `tools/libraries/check_layout.py --library ID` im Repository verwenden; deren README für Optionen/Umfang lesen. UX-/Policyprüfung bei Bedarf über `tools/ux/README.md`. Unvollständige Importe zusätzlich mit [Draftcheck](../completeness.md) prüfen.

Für Syntax-/Originalschema-Inspektion den [Helper](helper.md) nachladen: `inspect --library ID` ohne `--candidate`. `validate --library` ist absichtlich nicht unterstützt. `validate` bindet ein historisches Referenzpaket und ist keine allgemeine Bibliotheksabnahme. Gültige Teilprüfungen einer neuen Komponente können daher neben `SEMANTIC_PROFILE_UNSUPPORTED` stehen. Fehler bleiben Fehler, auch wenn eine Zusatzprüfung nicht unterstützt ist.

Quellen, Zielarten, Identitäten, Aliase und Zyklen prüfen; daraus keine vollständige Typ-, Guard-, Ownership- oder CSS-Abbildung ableiten. Für Bedienung [Webprüfung](web.md), für native Dateien [Designprüfung](native.md) separat wählen. Beim Abschluss [Gesamtabgleich](../integration-review.md).
