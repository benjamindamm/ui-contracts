# Kontext nach Bedarf

Nur für den zugehörigen Koordinationsschritt laden.

Ein Arbeitsauftrag ist eine Datei pro Rolle/Teilaufgabe. Bibliotheks-ID ausdrücklich benennen; das gebundene Definitionsmanifest setzt `root: libraries/<id>`. Gleichnamige Komponenten verschiedener Bibliotheken sind keine identische Quelle. Keine impliziten Imports aus example. Übergeben werden Ziel, Definition/Version, ausgewählte Originalquellen mit Zweck, benötigte Vorgängerdateien, Schreibbereich, offene Fragen und Abnahmekriterien. Gesprächsverläufe und fremde Zwischenversuche sind keine Standardübergabe. Alle vier führenden Domänen bleiben über die Quellenkarte auffindbar; eine Rolle darf eine notwendige Querverbindung nachladen, statt aus einem zu engen Ausschnitt zu raten.

Der Koordinator schneidet Aufgaben nach Abhängigkeiten, nicht starr nach Dateityp: gemeinsame Identität und Ownership zuerst; danach unabhängige Teile parallel; Zusammenführung nach deren Lieferung; unabhängige Prüfung; gezielte Reparatur. Nicht gleichzeitig denselben Teil oder dieselbe Übergabedatei schreiben. Änderungen am Interface oder an einer geteilten Annahme invalidieren davon abhängige Übergaben.

Lade nur die zutreffende Rollenkarte:

| Rolle | Karte | Benötigter Kontext |
| --- | --- | --- |
| Koordination | [roles/coordinator.md](roles/coordinator.md) | Nutzerziel, Quellmanifest, Abhängigkeiten und Lieferstatus. Keine fachlichen Details aller Teilaufgaben vorsorglich sammeln. |
| Quellenzuordnung | [roles/mapper.md](roles/mapper.md) | Relevante Originalquellen und Querverweise; genau eine zugewiesene Domäne oder Verbindung. |
| Builder / Integration | [roles/builder.md](roles/builder.md) | Geprüfte Zuordnungen, relevante Originalquellen, technische Werkzeuge und benötigte Teil-Artefakte. |
| Unabhängige Prüfung | [roles/reviewer.md](roles/reviewer.md) | Gemeinsame Policy, Originalquellen und Zielartefakt; Buildererklärungen erst nach eingefrorener Erstbewertung. |
| Reparatur | [roles/repair.md](roles/repair.md) | Vorheriges Artefakt, konkrete Soll-/Ist-Diagnosen, Quellen und betroffene Regressionen. |
