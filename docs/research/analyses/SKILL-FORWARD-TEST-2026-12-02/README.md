# Praxistest: frischer Agent und gemessene Dateiladungen

**2. Dezember 2026 · PASS_LIMITED.** Ein Agent ohne übernommene Gesprächshistorie bearbeitete mit der lokal installierten Skill-Version eine konkrete UX-Auswahlaufgabe. Ergebnis: **SelectWithSearch für 30 feste Ländervorwahlen, Input für Name und Telefonnummer.** Die aktuelle native Policy bestätigt die Wahl; ein eigener Koordinatorlauf liefert denselben vollständigen Bericht. Dies ist ein einzelner Anwendungstest, kein Nachweis aller Skills oder der Zuverlässigkeit bestimmter Modelle.

## Auftrag und Ablauf

[Auftrag](task.json) · [Fakten](context.json) · [Startkonfiguration](launch.json) · [Vorab-Kriterien](evaluation-plan.json) · [Versiegelte Inputs](frozen-inputs.json).

- Eigenständiger Agent `/root/skill_forward_test`, `fork_turns="none"`, kein Modelloverride; tatsächliche Modellidentität nicht recherchiert. Automatischen Host-/System-/Toolkontext nicht als leer ausgeben.
- Bibliothek ausdrücklich `example`. Ein vorhandenes 30-Länder-Faktenfixture wurde als Eingabe geliefert, keine erwartete Komponentenentscheidung oder früherer Studienbericht. Das bestehende Werkzeug-README nennt selbst ein ähnliches Beispiel; dieser Versuch prüft Skillnutzung/Quellenarbeit, keine blinde Neuentdeckung der UX-Regel.
- Der Worker las AGENTS, Auftrag und installierten Skill und bestimmte danach seinen Ladeweg selbst. Erstellung einer UI war ausdrücklich nicht Teil des Auftrags. Historische Runs und andere Reviews waren ausgeschlossen.
- Dateiinhalte wurden über den studienspezifischen [Lesehelfer](read_file.py) mit Pfad, Hash, Zeilen, Zweck und ausgegebenen Zeichen protokolliert. Das ist ein befolgtes Leseprotokoll, keine technisch erzwungene OS-Zugriffssperre.
- Der Worker prüfte die Quellen/Policy aktuell; der Koordinator wiederholte dieselbe Prüfkette. Deren Gleichheit ist eine Reproduktionskontrolle desselben Prüfers, kein unabhängiger Validator.

## Ergebnis und beobachtete Last

[Entscheidung](worker/DECISION.md) · [vollständiger frischer Prüfbericht](worker/selection.json) · [Kommandos und Zwischenfälle](worker/commands.json) · [Ladenotizen des Workers](worker/LOAD-NOTES.md) · [Koordinatorbewertung](evaluation.json).

**18 erfolgreiche Leseaufrufe, 16 unterschiedliche Dateien, 49.120 Zeichen Dateiinhalte.** Nur drei davon sind Skilldateien: Kern 1.895, UX-Karte 2.670, Gesamtabgleich 2.493 — zusammen **7.058 Zeichen**. Keine weiteren Rollen-/Domänen-/Forschungskarten wurden vorsorglich geladen.

| Gruppe | Ausgegebene Inhaltszeichen |
| --- | ---: |
| Agenteneinstieg | 1.785 |
| Auftrag und mitgelieferte Fakten | 7.132 |
| Skillregeln | 7.058 |
| Bibliotheksquellen | 16.830 |
| Werkzeuganleitung | 7.317 |
| Eigener Ergebnisbericht | 8.998 |

Die JSON-Ausgaben des Lesehelfers umfassen einschliesslich Metadaten/Escaping 60.157 Zeichen; hinzu kommen Startnachricht, Denkarbeit, Toolbeschreibungen, Kommandoausgaben und weitere Hostvorgaben. Diese wurden **nicht als Gesamt-Kontext oder Tokens gemessen**. 0 überlappende Inhaltszeichen in den erfolgreichen Leseaufrufen. Interne Dateilesungen des Prüfers sind nicht automatisch Modellkontext. Alle protokollierten Abschnitte wurden nachträglich gegen ihre Dateihashes geprüft.

## Welche Dateien tatsächlich gelesen wurden

Dies ist der **beobachtete Weg**, kein Beweis, dass jede Datei oder jede Zeile minimal notwendig war. Skill-Verweise in der Tabelle zeigen auf die bytegleiche Repositoryquelle; der Worker las die lokale Installation.

| Datei | Zeilen (inklusive) | Inhaltszeichen |
| --- | --- | ---: |
| [AGENTS.md](../../../../AGENTS.md) | 1–14 | 1.785 |
| [docs/research/analyses/SKILL-FORWARD-TEST-2026-12-02/task.json](../../../../docs/research/analyses/SKILL-FORWARD-TEST-2026-12-02/task.json) | 1–14 | 2.393 |
| [SKILL.md](../../../../skills/ui-contracts/SKILL.md) | 1–22 | 1.895 |
| [references/ux.md](../../../../skills/ui-contracts/references/ux.md) | 1–15 | 2.670 |
| [docs/research/analyses/SKILL-FORWARD-TEST-2026-12-02/context.json](../../../../docs/research/analyses/SKILL-FORWARD-TEST-2026-12-02/context.json) | 1–211 | 4.739 |
| [libraries/example/library.json](../../../../libraries/example/library.json) | 1–22 | 1.017 |
| [tools/ux/README.md](../../../../tools/ux/README.md) | 1–65; 66–92 | 7.317 |
| [libraries/example/selection-policy.json](../../../../libraries/example/selection-policy.json) | 1–49 | 2.341 |
| [libraries/example/components/input/component.json](../../../../libraries/example/components/input/component.json) | 1–30 | 914 |
| [libraries/example/components/select-with-search/component.json](../../../../libraries/example/components/select-with-search/component.json) | 1–34 | 1.123 |
| [libraries/example/components/input/interface.json](../../../../libraries/example/components/input/interface.json) | 1–103 | 2.367 |
| [references/integration-review.md](../../../../skills/ui-contracts/references/integration-review.md) | 1–12 | 2.493 |
| [libraries/example/components/select-with-search/ux.json](../../../../libraries/example/components/select-with-search/ux.json) | 1–46 | 1.573 |
| [libraries/example/components/input/ux.json](../../../../libraries/example/components/input/ux.json) | 1–46 | 1.492 |
| [libraries/example/selection-policy.dmn](../../../../libraries/example/selection-policy.dmn) | 1–7 | 6.003 |
| [docs/research/analyses/SKILL-FORWARD-TEST-2026-12-02/worker/selection.json](../../../../docs/research/analyses/SKILL-FORWARD-TEST-2026-12-02/worker/selection.json) | 1–100; 1210–1328 | 8.998 |

Maschinenlesbar: [Rohprotokoll](reads.jsonl), [Zusammenfassung](read-summary.json), [Auswerteskript](summarize_reads.py). Die vollständige Auswahlbelegdatei hat 47.657 Bytes; nur 8.998 Inhaltszeichen daraus wurden in den Worker-Kontext geladen.

## Gefundene Reibung und Ableitungen

1. **Zu breite Werkzeuganleitung.** Ein vollständiger README-Leseversuch überschritt die lokale 7.000-Zeichen-Grenze; es wurde kein Dateitext ausgegeben. Anschliessend las der Worker die Anleitung in zwei Abschnitten vollständig (7.317 Zeichen). Die Grenze ist eine Studienkonvention, keine Modellgrenze. Verbesserungsansatz: kurze operative Anleitung und getrennte Setup-/Regressionsdetails; eine kleine Auswahlaufgabe braucht nicht alle Einrichtungsrezepte.
2. **Falscher Arbeitsort im Testauftrag.** Mein erlaubter Workerordner lag unter `docs/research/`, wo der bestehende Berichtsschutz `--output` absichtlich zurückweist. Der Worker dokumentierte Exit 2, führte danach frische Läufe aus und speicherte die vollständige `--details`-Standardausgabe in seiner neuen Ergebnisdatei. Keine Schutzregel oder Quelle wurde verändert und keine historische Datei überschrieben. Für weitere Tests: aktiver Ausgabeordner unter `.runtime/`, fertige Belege anschliessend versiegelt archivieren. Kein Anlass, den Berichtsschutz zu lockern.
3. **Belegreadback noch verdichtbar.** Der Worker las 8.998 Zeichen seines Berichts und 6.003 Zeichen der nur sieben Zeilen langen DMN-Datei. Die Last liegt stärker in Daten-/Belegnavigation als im Router. Verbesserungsansatz: quellengebundene Kurzinspektion von tatsächlichen Policyinputs, Status, Kandidatenausschlüssen und Belegpfaden. Rohquelle und Vollbericht bleiben erreichbar; eine Kurzansicht darf keine neue, abweichende Entscheidungslogik bilden.

Die eingefrorene Testkonfiguration und Workerlieferung werden für diese Bewertung nicht nachträglich repariert. Diese Vorschläge sind **nicht** als bereits umgesetzte Produktänderungen ausgewiesen. Der produktive Skillstand blieb unverändert.

## Grenzen und Nachvollziehbarkeit

Der frische Bericht führt `release:false`, `targetValidationRequired:true` und vier begrenzt geprüfte Contractprofile. Keine reale Browser-, Fokus-, Scroll-, IME-, Screenreader- oder Produktionsfreigabe. Die Regel „über 15 Optionen Suche“ ist die ausdrückliche Beispielpolicy, kein universelles UX-Gesetz; geografische Prioritäten wurden nicht erfunden. Die gelieferte Länderliste ist kein vollständiger Weltdatenbestand.

140 geschützte Quelldateien und alle versiegelten Studieninputs blieben hashgleich. Quellenstand: `9d2971d4268ada9e5419a04191c6f65534d80297`. [Quellhashes vor dem Lauf](source-before.json). Auswahlwissen kann auch aus einer bereits dokumentierten Regel kommen; dieser Versuch beweist keine kausale Verbesserung gegenüber dem alten Skill und keinen minimalen notwendigen Kontext. Für Autorenarbeit, native Designausgabe und Rückwege wären eigene Aufgaben nötig.
