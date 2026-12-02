# Werkzeugkontext optimiert und erneut erprobt

**2. Dezember 2026 · PASS_LIMITED.** Ein neuer Agent ohne Gesprächshistorie löste dieselbe UX-Auswahlaufgabe mit **13 statt 16 gelesenen Dateien und 28.662 statt 49.120 ausgegebenen Inhaltszeichen (−41,65 %)**. Die Empfehlung blieb Input für Name/Telefon und SelectWithSearch für 30 feste Ländervorwahlen. Tatsächliche Policyinputs, Policyurteil und Bibliotheksrevision sind gegenüber dem [ersten Test](../SKILL-FORWARD-TEST-2026-12-02/README.md) identisch.

Das ist eine beobachtete Verringerung instrumentierter Dateiladungen in einem begrenzten Fall, kein Beweis über den gesamten Kontext, Tokens, alle Skills oder andere Modelle.

## Umsetzung

- [UX-Einstieg](../../../../tools/ux/README.md): 7.317 → 2.155 Zeichen. Normaler Aufruf zuerst; [Profile](../../../../tools/ux/PROFILES.md), [Policy](../../../../tools/ux/POLICY.md), [Runtime](../../../../tools/ux/RUNTIME.md) und [Regressionen](../../../../tools/ux/REGRESSIONS.md) nur bei Bedarf. Vollständige Quellenregeln bleiben verlinkt.
- `choose.py` zeigt zusätzlich eine **reine Projektion** des tatsächlichen Berichts: Fakten einschliesslich unbekannter Werte, native Policyentscheidung/Kandidatenausschlüsse, Nachweisstatus, Quellpfade/-hashes und Grenzen. Kein neuer Rankingalgorithmus. Der Vollbericht enthält weiterhin sämtliche bisherigen Felder; zusätzliche Metadaten führen Original-DMN und Rohkontext mit Pfad/Hash.
- [Belegansichten](../../../../tools/ux/EVIDENCE.md): `tools/libraries/report_view.py` liest exakte JSON-Pointer-Werte aus dem vollständigen, hashgebundenen Bericht. Fehlerstatus bleibt sichtbar; falscher Hash, fehlender Pointer, doppelte Schlüssel und zu grosse Ausgabe blockieren, statt Belege abzuschneiden. Kein neuer Prüflauf durch diesen Leser.
- Die [UX-Skillkarte](../../../../skills/ui-contracts/references/ux.md) führt zuerst zur kompakten Ausgabe und legt aktive Berichte unter `.runtime/` nahe. Die installierte Skill-Kopie wurde synchronisiert und [hashgeprüft](installed-skill.json).

Das Berichtswerkzeug schützt Quellen/Historie weiterhin. Die Studienarbeitsdateien entstanden unter `.runtime/skill-forward-retest-2026-12-02/worker/` und wurden erst nach Abschluss [bytegleich archiviert](archive.json). Die ursprünglichen aktiven Pfade in Workerberichten bleiben als Provenienz erhalten; im frischen Clone die gleichnamigen Dateien unter `worker/` verwenden. Historische Studien und Ersturteile wurden nicht umgeschrieben.

## Erneuter Praxistest

[Auftrag](task.json) · [identische Kontextdaten](context.json) · [Startkonfiguration](launch.json) · [Vorab-Kriterien](evaluation-plan.json) · [Inputhashes](frozen-inputs.json).

Eigenständiger Worker `/root/skill_forward_retest`, `fork_turns="none"`, kein Modelloverride. Kein Zugriff auf frühere Ergebnisse vorgesehen; der Worker bestimmte seinen Ladeweg selbst. Der automatische Host-/Toolkontext wurde nicht gemessen. Geänderte Anleitung, kompakte Ansicht und korrigierter Arbeitsordner wirken zusammen; der Test isoliert ihre kausalen Einzelbeiträge nicht.

[Entscheidung](worker/DECISION.md) · [Original-Kurzansicht](worker/selection-summary.json) · [Vollbericht](worker/selection.json) · [Prüfkommandos](worker/commands.json) · [Ladenotizen](worker/LOAD-NOTES.md) · [Koordinatorbewertung](evaluation.json).

| Messgrösse | Erster Test | Erneuter Test |
| --- | ---: | ---: |
| Erfolgreiche Datei-Leseaufrufe | 18 | 13 |
| Unterschiedliche gelesene Dateien | 16 | 13 |
| Ausgegebene Inhaltszeichen | 49.120 | 28.662 |
| Lesehelfer-JSON inklusive Metadaten/Escaping | 60.157 | 36.395 |
| Geladene Skillregeln | 7.058 | 7.237 |
| Geladene operative Werkzeuganleitung | 7.317 | 2.155 |

Der grössere Skillwert kommt aus dem expliziten Hinweis auf kleine Belegansichten und sichere Arbeitsordner. Der Agent las weiterhin nur Kern, UX und Gesamtabgleich. Er musste weder die minifizierte DMN-Datei noch den Vollbericht lesen. Die neue Kurzansicht mit 2.897 Zeichen wurde ebenfalls über den Lesehelfer gezählt; direkte Konsolenausgaben des ersten Tests waren in dessen Dateilesestatistik nicht enthalten. Der neue Wert ist damit ausdrücklich **keine Messung identischer vollständiger Requestkontexte**.

Der neue Belegleser musste für diese Aufgabe nicht zusätzlich nachgeladen werden: die Standardprojektion reichte aus. Seine Pointer-/Hashfunktion wurde separat an gültigen/fehlerhaften Fällen und einem tatsächlichen vollständigen Auswahlbericht geprüft.

## Tatsächlich geladene Dateien

Beobachteter Weg, kein Beweis minimaler Notwendigkeit. Skill-Links führen zur bytegleichen Repositoryquelle; der Agent las die Installation.

| Datei | Zeilen (inklusive) | Inhaltszeichen |
| --- | --- | ---: |
| [AGENTS.md](../../../../AGENTS.md) | 1–14 | 1.785 |
| [docs/research/analyses/SKILL-FORWARD-RETEST-2026-12-02/task.json](../../../../docs/research/analyses/SKILL-FORWARD-RETEST-2026-12-02/task.json) | 1–16 | 2.855 |
| [SKILL.md](../../../../skills/ui-contracts/SKILL.md) | 1–22 | 1.895 |
| [references/ux.md](../../../../skills/ui-contracts/references/ux.md) | 1–15 | 2.849 |
| [docs/research/analyses/SKILL-FORWARD-RETEST-2026-12-02/context.json](../../../../docs/research/analyses/SKILL-FORWARD-RETEST-2026-12-02/context.json) | 1–211 | 4.739 |
| [libraries/example/library.json](../../../../libraries/example/library.json) | 1–22 | 1.017 |
| [tools/ux/README.md](../../../../tools/ux/README.md) | 1–28 | 2.155 |
| [libraries/example/components/input/component.json](../../../../libraries/example/components/input/component.json) | 1–30 | 914 |
| [.runtime/skill-forward-retest-2026-12-02/worker/selection-summary.json](worker/selection-summary.json) | 1–80 | 2.897 |
| [libraries/example/components/input/interface.json](../../../../libraries/example/components/input/interface.json) | 1–103 | 2.367 |
| [references/integration-review.md](../../../../skills/ui-contracts/references/integration-review.md) | 1–12 | 2.493 |
| [libraries/example/components/select-with-search/component.json](../../../../libraries/example/components/select-with-search/component.json) | 1–34 | 1.123 |
| [libraries/example/components/select-with-search/ux.json](../../../../libraries/example/components/select-with-search/ux.json) | 1–46 | 1.573 |

[Rohprotokoll](reads.jsonl) · [Read-Zusammenfassung](read-summary.json) · [Vergleichsdaten](comparison.json). Alle protokollierten Abschnitte wurden gegen ihre Hashes geprüft. Interne technische Quellenlesungen des Prüfers sind keine zusätzlichen Modellreads. Der Lesehelfer protokolliert ausgegebenen Text, ist aber keine OS-Zugriffssperre; ein vollständiges tatsächliches Kontext-/Zugriffsaudit wird nicht behauptet.

## Prüfungen und Grenzen

**202 Prüfungen mit der Projektlaufzeit bestanden:** 131 Bibliotheks-/Beleglesertests, 24 UX-Regressionen, vier Projektionsgegenfälle, sechs native DMN-Integrationstests, 19 Kontext-/Routingtests und 18 Auswahlworkflowtests. Details in [evaluation.json](evaluation.json). Eine reale Pointeransicht aus dem vollständigen Bericht wurde zusätzlich mit Originalwerten abgeglichen. Ein erster Versuch mit unvorbereitetem System-Python scheiterte am fehlenden `lxml`; die dokumentierte Projektlaufzeit bestand die Prüfungen.

145 Quell-/Werkzeugdateien und die versiegelten Studieninputs blieben während des Worker-Laufs unverändert ([Quellhashes](source-before.json)). Der aktuelle Koordinatorlauf stimmt mit dem Worker-Vollbericht überein; dies ist ein erneuter Lauf desselben Prüfers, keine unabhängige Validatorimplementierung. Die Workerberichte bleiben unverändert.

`release:false`, `targetValidationRequired:true`, begrenzte Quell-/Contractprofile. Keine UI, Browser-, Fokus-, Scroll-, IME-, Assistenz- oder Produktionsabnahme. Die Grenze von 15 Optionen bleibt eine Beispielpolicy; keine Geografie oder optimale UX abgeleitet. Ein einzelner Lauf, keine Statistik oder Verbesserungsgarantie für beliebige Modelle.

Nächste Optimierung nur bei neuen beobachteten Reibungen: Kurzansichten dürfen Entscheidungen erschliessen, aber keine Pflichtquellen oder ungeprüften Bereiche verschwinden lassen.
