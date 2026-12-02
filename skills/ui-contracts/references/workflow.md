# Arbeit in fokussierten Schritten

Nur für Ablaufplanung. Kleine Änderungen brauchen keine künstliche Rollenaufteilung. Dieser Skill erlaubt keine zusätzliche Delegation. Bei autorisierter unabhängiger Arbeit neue Worker ohne Elternhistorie starten (`fork_turns="none"`, sofern das Werkzeug dies anbietet).

Gemeinsame Identität, Quellrevision und Ownership zuerst klären. Dann nur unabhängige Teile parallel bearbeiten; abhängige Schritte nach geprüften Lieferungen integrieren. Nicht gleichzeitig dieselbe Datei schreiben. Eine geänderte gemeinsame Quelle invalidiert abhängige Übergaben.

| Rolle | Einstieg |
| --- | --- |
| Koordination | [Koordinator](roles/coordinator.md) |
| Quellenzuordnung | [Mapper](roles/mapper.md) |
| Erstellung / Integration | [Builder](roles/builder.md) |
| Unabhängige Prüfung | [Reviewer](roles/reviewer.md) |
| Gezielte Reparatur | [Repair](roles/repair.md) |

Worker starten nur mit Auftragspfad/Hash und eigener Rollenkarte. Quellen und Vorgängerdateien danach bedarfsabhängig laden; keine Gesprächshistorie oder Forschungsberichte vorsorglich mitgeben. Alle vier Domänen bleiben erreichbar.

Pro Teilaufgabe ein `task.json`, pro Lieferung eine neue `handoff-vN.json`. Keine gemeinsam wachsende Sammeldatei. Nur wer solche Dateien erstellt/prüft, lädt den [Übergabevertrag](handoff-contract.md). Für Bootstrapbefehle, konkrete Grössenbudgets und Koordinationsdetails [Ablaufdetails](workflow-details.md) nachladen.

Nach Integration den [Gesamtabgleich](integration-review.md) durchführen. `HANDOFF_READY` bestätigt Übergabestruktur, keine fachliche Wahrheit. Modell-/Tokenmetadaten und Vergleichsläufe nur bei expliziter Forschung; keine Voraussetzung normaler Arbeit.
