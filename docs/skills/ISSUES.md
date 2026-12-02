# Fehlerregister · Ursachen, Reparaturen und Wiedererkennung

Ein Eintrag bleibt nach der Reparatur erhalten. „Setup repariert“ bedeutet eine aktuelle technische oder instruktionale Gegenmassnahme mit Prüfung, **keine** Änderung des historischen Belegs und keine Garantie gegen alle zukünftigen Varianten. Noch fehlende technische Fähigkeiten bleiben sichtbar offen.

## R02 · 29. Oktober 2026

Führender Befund: [externe Analyse](../research/analyses/AC-R02/README.md), [reproduzierte Belege und Gegenfälle](../research/analyses/AC-R02/audit-results.json). Modelle des Laufs laut Nutzer: DeepSeek V4.1 Flash; getrennte Rollenmetadaten fehlen.

| ID | Fehler / Wiedererkennungsmerkmal | Ursache / ursprünglicher Beleg | Reparatur im aktuellen Setup | Regression / verbleibende Grenze |
| --- | --- | --- | --- | --- |
| R02-001 | Falscher disabled-Platzhalter wird als korrekt akzeptiert | AS15, ST10/COL08 in run-02; Quelle setzt `::placeholder` ausdrücklich auf muted | Quellvorrang im Skill; Zusatzchecker prüft sichtbaren Platzhalter unabhängig von Input-disabled-Farbe | `test_delivered_placeholder_detected`, `test_positive_source_correct_placeholder_passes_limited`. Historische Designs unverändert. |
| R02-002 | 9-px-Kontur besteht „1 px“-Check | GEO08 prüft nur Konturanzahl | Echter Vergleich `stroke.weight` im Zusatzchecker | `test_stroke_weight_counterexample`. Keine allgemeine Stroke-/Vektorprüfung behauptet. |
| R02-003 | Zweite Optionsschrift mit 28 px bleibt unbemerkt | TY02 prüft eine Beispieloption | Alle nativen Textgrössen/Familien/Zeilenhöhen innerhalb jedes Falls vergleichen | `test_second_option_font_counterexample`; Glyphmetriken bleiben ungeprüft. |
| R02-004 | Fehlerrot im normalen Inputwert besteht Farbprüfung | COL02 prüft nur Labels; COL11 nur Tokenzugehörigkeit | Farben nach fachlichem Einsatz prüfen, nicht nur Palettenmitgliedschaft | `test_input_color_usage_not_only_token_membership`. |
| R02-005 | `1,000` trotz unverglichener Pflichtmerkmale / fehlende Werte verschwinden | Selektiver Merkmalsvektor, `None` wird übersprungen; Protokollformel ungleich Implementierung | Zusatzvergleich zählt alle aufgezeichneten Schlüssel und meldet fehlende; kein allgemeiner Ähnlichkeitsscore | `test_pair_does_not_skip_missing_values`; Traversierungsreihenfolge und explizite Abdeckungsgrenze bleiben dokumentiert. |
| R02-006 | Manuelles Urteil erscheint als neu gemessener pass | Konstante Wahrheitswerte in `verify.py`, unter anderem A08/TY05/A11Y | Automatik-/Manual-/notChecked-Trennung vorgeschrieben; reale Inputhashprüfung und erneuter Readback vor aktuellem Ergebnis | Profil-Tests für geänderte Quellen/Toolchain; `audit.py` prüft tatsächliche Hashes. Historischer Checker wird nicht verändert. |
| R02-007 | Canvas wird an nicht vereinbartem ARIA-Annotationsformat gemessen | Abgeleitete A11Y-Kriterien ohne verbindlichen nativen Metadatenkanal; Dump erfasst kein pluginData | Aktueller Zusatzchecker führt statische Semantik und Runtime-AX als **notChecked**; Skill verbietet daraus pauschales pass/fail | Falscher Freigabeanspruch verhindert. **Offen:** eigener Semantikvertrag samt tatsächlichem Roundtrip-Validator. Nicht als umgesetzt ausgeben. |
| R02-008 | Erfolgreicher dritter Abschnitt zählt als dritter „Stopp“ | Review/results nennen drei; Laufprotokoll enthält zwei Abbrüche pro Builder | Start/stop/resume/complete-Ereignisse mit Stopverweis und Checkpointdatei; neuer Metadatenprüfer | `test_completion_not_extra_stop`, `test_neutral_continuation`. Historische exakte Schrittzahlen bleiben unbekannt. |
| R02-009 | Modellrangfolge trotz fehlender Rollenmetadaten und unterschiedlicher Prüfmassstäbe | Modell/Reasoning/Prompts nicht im Lauf; andere Kriterien als run-01 | Gemeinsamer eingefrorener Prüfkern für beide Läufe; Metadatenvertrag je Rolle, Unknown blockiert Vergleichsanspruch | `test_unknown_model_not_inferred`, `test_missing_historical_metadata_blocks`; vollständige damalige Konfiguration nicht rekonstruierbar. |
| R02-010 | Nachcoaching oder geänderter Fortsetzungsauftrag ist nicht prüfbar | Fortsetzungstexte und entfernte Zwischenartefakte fehlen | Exakte Prompt-/Skill-/Fortsetzungsdateien mit Hash; neutrales Resume; semantische Änderungen explizit markieren | `test_prompt_hash_detects_drift`, `test_coaching_changes_condition`. Kein Hash beweist Zugriffstrennung oder historischen Zeitpunkt. |
| R02-011 | Prüfer kann Definitionsrevision nicht nachrechnen | Hashalgorithmus nicht in erlaubten Eingaben | Technischer Laufvertrag dokumentiert Algorithmus; `audit.py` rechnet den tatsächlichen Hash nach | `audit-results.json` bestätigt Revisionshash. Künftigen Agenten muss dieses technische Laufblatt tatsächlich erlaubt werden. |
| R02-012 | Token-/Font-/ZIP-Unterschiede verfälschen Bewertung | B kopiert Token falsch, meldet Fallback; ZIP-Zeiten unterscheiden Bytes | Tokenabweichung bleibt als Warnung sichtbar; Fontnachweis und Byte-/Semantik-/Bildvergleich getrennt vorgeschrieben | `test_one_channel_token_drift_visible`. **Offen:** portabler Font-/Glyphmetriken-Nachweis; archivierte Generatoren bleiben unverändert. |
| R02-013 | Textdefinition widerspricht Zeilenarithmetik | README nennt drei unsichtbare Zeilen; 7×32−160 ergibt zwei | Externe Errata dokumentiert; Skill verlangt Konfliktbericht statt stiller Wahlfreiheit | **Offen für neue Definitionsrevision:** Text korrigieren und `{count}` explizit festlegen. Eingefrorene `components/` bleiben erhalten. |
| R02-014 | Skills sollen verbessert werden, ihre tatsächliche Nutzung ist aber unbelegt | Erlaubte Laufeingaben nennen Skill nicht; kein Read-/Versionsreceipt | Skill-Dateihashes oder explizite Nichtnutzung im Rollenprotokoll | `test_missing_historical_metadata_blocks`; keine rückwirkende Schuldzuweisung an einen unbewiesen geladenen Skill. |

## Verifikation der aktuellen Gegenmassnahmen

- [12 Regressionen](../../tools/design-review/test_review.py) für den begrenzten nativen Zusatzchecker; positive und negative Gegenfälle, keine Originaländerung.
- [7 Regressionen](../../tools/design-review/test_process.py) für Rollen-/Prompt-/Unterbrechungsmetadaten.
- Aktuelle Gegenprüfungen derselben 22 Definitionen und gepinnten Toolchain: [run-01](../research/analyses/AC-R02/static-countercheck-run01.json), [run-02](../research/analyses/AC-R02/static-countercheck-run02.json). Jeder der vier Builder hat die gleiche explizite Platzhalterabweichung; B von run-02 zusätzlich drei Kanalabweichungswarnungen beim Inputrahmen.
- Keine neuen Prozentwerte oder vollständige Design-/Accessibilityfreigabe. Die Zusatzprüfung ist enger als eine vollständige Abnahme; ihr Bericht nennt `covered` und `notChecked`.

## Neue oder wiederkehrende Fehler

Bei neuem Befund mindestens festhalten: ID, Datum, betroffene Revision, exakter Beleg, führende Sollquelle, beobachtetes Ist, Ursache (belegt / Hypothese), Reproduktionsschritte, isolierter Gegenfall, Reparaturdateien, ausgeführter Nachweis und verbleibende Grenze. Bei Wiederauftreten den neuen Beleg ergänzen und die bisherige Gegenmassnahme hinterfragen; frühere Ergebnisse nicht überschreiben. Fehlende Daten niemals als nachträglich verifiziert markieren.

## W01 · Wissensübergaben und Kontext · 29. Oktober 2026

Diese Einträge beschreiben präventive Gegenmassnahmen zur beschlossenen Skillweiterentwicklung [RD-001](../research/decisions/RD-001-STAGED-GENERATION.md). Sie behaupten nicht, dass die genaue Ursache der HTTP-413-Abbrüche von run-03 bereits diagnostiziert oder behoben ist. Requestgrössen und vollständige Fehlerantworten fehlen weiterhin.

| ID | Mögliche Fehlerquelle | Umgesetzte Gegenmassnahme | Funktionaler Nachweis / Grenze |
| --- | --- | --- | --- |
| W01-001 | Zu breite Aufträge und komplette fremde Gesprächsverläufe überlasten den Kontext | Fünf selektiv geladene Rollen-Karten; Kontextpaket aus Auftrag, relevanten Quellen und ausgewählten Claims | `test_context_does_not_inline_source_or_artifact`, `test_only_selected_claims_transferred`; bessere Modellleistung noch nicht empirisch belegt. |
| W01-002 | Verdichtete Vorgängerannahme wird zur scheinbaren Originalregel | `explicit/derived/assumption/observation`, Quellenlocator und Belegverweise; Originale führen | `test_rule_needs_original_source`, `test_assumption_stays_labeled`, `test_observation_needs_evidence`; keine automatische semantische Wahrheitsprüfung. |
| W01-003 | Nachfolger konsumiert veraltete oder unvollständige Lieferung | Hashgebundener Produzentenauftrag, Quellrevision, Handoffrevision und Input-Receipts; partial blockiert benötigte Verbraucher | Tests für stale artifact/dependency, partial dependency und receipts; keine technische Zugriffssandbox. |
| W01-004 | Erklärungen des Builders prägen das unabhängige Urteil vor | Blindphase ohne Handoffs/Reports; Reportabgleich als eigener Task nach hashgebundener Erstbewertung | `test_blind_reviewer_rejects_handoff`, `test_blind_reviewer_rejects_builder_report`, `test_report_check_requires_frozen_first_review`; falsch klassifizierte oder eingebettete Texte bleiben menschlich zu prüfen. |
| W01-005 | Fertigmeldung ohne erforderlichen Nachweis | `ready` nur mit Artefakt, Pflichtchecks mit Beleg und ohne blockierende Frage; stets `release:false` | Positive/negative Status-, Beleg- und Frage-Tests; Beleginhalt und wirkliche Ausführung weiterhin separat prüfen. |
| W01-006 | Grosse Übergabe wird unbemerkt abgeschnitten | Explizite Zeichenbudgets, Blockierung statt Trunkierung; Details bleiben nachladbar | `test_context_overflow_blocks_instead_of_truncation`, `test_handoff_overflow_blocks`; kein Nachweis einer sicheren HTTP-/Tokenobergrenze. |
| W01-007 | Parallele Arbeit überschreibt Quellen, Fremdartefakte oder alte Receipts | Getrennte Schreibbereiche, Hashkontrolle, keine vorhandene Helperausgabe überschreiben | Output-/Pfad-/CLI-Tests; Koordinator muss Schreibbereiche verschiedener Tasks zusätzlich planen, der Helper sperrt Dateizugriffe nicht. |

[32 Funktionstests](../../tools/skill-tests/ui-contracts/results-handoffs.json) · [Workflow-Verifikation](../../tools/skill-tests/ui-contracts/workflow-verification.json) · [Übergabevertrag](../../skills/ui-contracts/references/handoff-contract.md). Keine ursprünglichen Forschungsbedingungen hinzugezählt und keine alten Belege verändert.

## W02 · Initialer Kontext · 29. Oktober 2026

| ID | Befund / Risiko | Reparatur und Nachweis | Restgrenze |
| --- | --- | --- | --- |
| W02-001 | Rollenrouting konnte Workflow, Schema und eigene Karte vor Fachquellen auslösen; mögliche Kette 17.492 Zeichen | Direkter Rolleneinstieg, Bootstrap nur mit Pfaden/Hashes; [Audit](../research/analyses/INITIAL-CONTEXT/README.md) und fünf neue Funktionstests | Keine Messung des vollständigen tatsächlichen Modellrequests. |
| W02-002 | Der verfügbare Delegationsaufruf übernimmt standardmässig Elternhistorie | Workflow verlangt für unabhängige Worker explizit `fork_turns="none"` und Protokollierung | Kein technisches Dispatch-/Zugriffsgate; frühere Läufe dadurch nicht nachträglich als falsch bewertet. |
| W02-003 | Ein Paketlimit kann irrtümlich als gesamtes Kontext-/Tokenlimit gelesen werden | Bootstraplimit auf komplette JSON-Datei getestet; Skill, spätere Dateilesungen und Plattformkontext ausdrücklich getrennt | Erweiterte Kontextpakete haben weiterhin ein Inhaltslimit; tatsächliche Tokens/Requestbytes im Pilot zusätzlich erheben. |

Keine nachgewiesene Reparatur der HTTP-413-Ausfälle. Die ursprünglichen Studien und der bisherige 32-Test-Beleg bleiben erhalten.


Zusätzlicher Hostbefund:

| ID | Risiko | Gegenmassnahme | Grenze |
| --- | --- | --- | --- |
| W02-004 | Unterschiedliche Hosts laden andere Projekt-/Globaldateien und Erinnerungen | Gemeinsame kurze AGENTS.md, dünne CLAUDE.md/GEMINI.md-Wegweiser ohne automatische Imports; [Host-Prüfverfahren](../research/analyses/INITIAL-CONTEXT/ENTRYPOINTS.md) | Statische Prüfung bestanden; reale Startladung und globale Regeln pro konkretem Host noch zu messen. |

## L01 · Unabhängige Bibliotheken · 29. Oktober 2026

| ID | Fehlerquelle | Reparatur | Nachweis / Grenze |
| --- | --- | --- | --- |
| L01-001 | components war zugleich Beispiel und implizite einzige Autorenbibliothek | Bytegleiche Migration nach libraries/example; Auswahl über libraries/ID, Leerstart per manage.py init | Leere Tokens/Komponenten, getrennte Libraries, unveränderte 22 Dateihashes getestet. |
| L01-002 | Pfadmigration könnte alte Studien umschreiben oder ihre Hashbindung abschwächen | Alte Manifeste unverändert; explizite Legacy-Pfadauflösung mit weiterhin striktem Dateihash; Gegenprüfer bindet example | Legacy-/Stale-Hash-Tests und run-04-Gegenprüfung; alte Werkzeughashes bleiben an alte Revisionen gebunden. |
| L01-003 | Ausgabe eines Rollenauftrags könnte Quellen einer anderen Library überschreiben | Quellen-/Receipt-Schutz auf alle libraries ausgedehnt; Handoff-Ausgabeordner darin abweisen | Negativer Cross-Library-Ausgabetest plus positiver eigener work-Ordner. Keine technische Zugriffssandbox. |

[Migration, Dokumentationsumfang und Testbelege](../libraries/MIGRATION.md). Keine neue Modellgeneration oder allgemeine Komponentenfreigabe.

## F01 · Lokale Fontdateien · 29. Oktober 2026

| ID | Fehlerquelle | Gegenmassnahme / Reparatur | Nachweis / Grenze |
| --- | --- | --- | --- |
| F01-001 | Ein Family-Token belegt keine vorhandene oder tatsächlich verwendete Fontdatei | Optionales fonts.json bindet Token an lokale TTF-/WOFF2-Bytes samt Lizenz-/Dateihash; Inter 4.1 unverändert aufgenommen | Native Registrierung, Glyphprobe, FIG-Readback, PNG und Browser-WOFF2-Hashprüfung. Kein Live-Editor-/Native-Nachweis. |
| F01-002 | Falscher Dateiinhalts-, Familien-, Gewichts- oder Runtime-Stilbezug könnte Fallback/Synthese verbergen | Hash-, sfnt-Namens-/Gewichtsprüfung und Abgleich openpencilStyle gegen weight; tatsächlicher Runtime-Stil zusätzlich vor Registrierung geprüft | 15 positive/negative Regressionen einschliesslich beschädigter Dateien und integrierter Libraryprüfung. Nur statische normale TTF plus WOFF2 unterstützt. |
| F01-003 | /var- und /private/var-Aliase liessen zunächst valide Testpfade beim relativen Mapping scheitern | Reporoot vor Pfadverarbeitung kanonisieren; Ausgabepfad der Vorschau ebenfalls vor Quellschutz kanonisieren | Positiver Test mit temporärem Reporoot besteht. Fontsymlinks/Pfadausbrüche werden weiterhin abgewiesen. |
| F01-004 | Zusätzliche Assets verändern die ganze Libraryrevision, auch ohne Änderung der alten 22 Dateien | Gesamtmanifest mit allen 28 Dateien neu berechnet; ursprüngliche 22 weiterhin exakt gegen historisches Profil geprüft | Aktuelle Fontprüfung getrennt von alten Studien. Deren Ergebnisse erhalten rückwirkend keinen Fontnachweis. |

[Fontstruktur, Quellen, ausgeführte Prüfungen und Grenzen](../fonts/README.md). Kein allgemeines Komponentenrelease.

## F01-005 · Separate Lizenzdatei fälschlich als technische Pflicht

29. Oktober 2026, Rückmeldung eines Pilotkonsumenten: Für dessen Schriften liegt keine separate Lizenzdatei vor. Ursache: `fonts/check.py` übertrug die Inter-spezifische Lizenzbeilage ungeprüft auf jede Library (`manifest['license']` als Pflichtreferenz). Reparatur: Lizenzdatei optional; fehlender Nachweis als `licenseEvidence.status: notChecked` mit Hinweis, auch bei vorhandenem Dokument `rightsReview: notChecked`. Technische Fontfehler und ausdrücklich deklarierte, aber kaputte Dateiverweise bleiben Fehler. Rendering und Library-Inspect dürfen ohne Lizenzdatei technisch bestehen, niemals dadurch eine Freigabe ableiten.

Nachweis: 20 Font-/Integrationsregressionen einschliesslich Lizenzmetadaten fehlen, externe/ungeklärte Metadaten ohne Datei, vorhandene Datei ohne Rechteprüfung, korruptes Font trotz fehlender Lizenz und ganzer Library-Inspect ohne Lizenzdatei. Example-Lizenz und historische Fontreceipts unverändert. [Korrekturbeleg](../fonts/license-policy-update.json).

## P01 · Gemeinsame native Präsentation · 29. Oktober 2026

| ID | Fehlerquelle | Gegenmassnahme und Test | Grenze |
| --- | --- | --- | --- |
| P01-001 | Freie Seitengestaltung erzeugt Vergleichsrauschen trotz gleicher Werte | Gemeinsames versioniertes Layout-Werkzeug; Reihenfolge aus Stories; gleiche Rastergeometrie für A/B gemessen | Komponentendifferenzen bleiben ausdrücklich erhalten, keine allgemeine Pixelgleichheit. |
| P01-002 | Raster könnte Overlays abschneiden oder Komponenten skalieren/umfärben | Native sichtbare Bounds, variable Kartenhöhe/-breite, keine neuen Clips; rekursive Eigenschaftshashes vor/nach Komposition, Export und Rendern | Nur dokumentierter Adapterumfang; gedrehte/gespiegelte Nodes und nicht unterstützte Referenzen blockieren. |
| P01-003 | Nachträgliche Präsentation überschreibt Forschungseingaben | Eingabehash vor/nach Vorgang; exklusive Zieldateien und Schutz historischer Pfade; alle run-04-Dateien gegen HEAD geprüft | Die neuen Präsentationen sind eigene nachträgliche Beispiele, keine Ersatzresultate. |
| P01-004 | Ein Test verglich frisch erzeugte In-Memory-Defaults mit durch Export normalisierten nativen Eigenschaften | Synthetische Fixture zunächst wie echte Eingabe als FIG exportieren/einlesen, dann Präsentation vergleichen; kein Entfernen weiterer Invarianten | Rohimport-/Wiremetadaten und Renderer-Caches bleiben explizit ausserhalb der Komponentenwertprüfung. |

[Anleitung und vollständige Testverifikation](OPENPENCIL-PREVIEW.md). Keine Änderung der alten Gestaltungsfreiheit in run-01 bis run-04.

## P01-005 · Vorlage nicht mit Ergebnisablage verwechseln

Nutzerkorrektur vom 29. Oktober 2026: Kein zusätzlicher presentation-Ausgabebereich. Reparatur: normale Komponentenablage mit `<komponente>.fig`, `preview.png` und `preview-check.json`; Werkzeuge nach tools/openpencil integriert. Die wiederverwendbare Vorlage bleibt zentral als tools/openpencil/templates/presentation.json und wird im neuen Receipt gehasht. Vorhandene Arbeitsordner sind erlaubt, vorhandene Zieldateien und Forschungseingaben bleiben geschützt. Nachträgliche A/B-Proben lediglich verschoben/umbenannt, ihre FIG-/PNG-Bytes unverändert. 17 Layout-/Ablage-/Vorlagenregressionen bestanden; siehe [aktuellen Nachweis](openpencil-preview-verification.json).

## G01 · Chart-Sektoren als Vollkreise konstruiert

Beobachtung: Die Nutzerreferenz eines misslungenen Pie-Versuchs zeigte überlappende Vollkreise statt proportionaler Sektoren. Die Ursache ist nicht als allgemeine Modellschwäche bewiesen; die Ausgabe belegt eine ungeeignete Geometriekonstruktion. Gegenmassnahme: datenabhängige Sektoren durch D3-Shape berechnen lassen, einfache native Formen weiter direkt nutzen. Skill und Builderkarte verweisen bedarfsabhängig auf die [Geometriehilfe](../../skills/ui-contracts/references/geometry.md).

[Reparatur und Nachweis](../../examples/charts/pie-chart/README.md): drei getrennte native Sektorvektoren, unabhängiger Flächen-/Grenzabgleich und 15 Regressionen einschliesslich Vollkreis-Gegenfall. Der Proof bleibt unverändert. Restgrenze: kein vollständiger Donut-/beliebiger Chart- oder Live-Editor-Nachweis; kein empirischer Beleg, dass jedes Modell die neue Anleitung zuverlässig auswählt. Bei Wiederholung Eingabedaten, Generator, native Geometrie und Rendering getrennt vergleichen.

## P02 · Darkmode-Varianten auf heller Präsentationskarte

Beobachtung: Die gemeinsame Vorlage setzte jede Karte auf Weiss; transparente Bereiche und Schatten einer Darkmode-Komponente wurden dadurch im falschen Kontext beurteilt. Reparatur: explizite Fall-/Themezuordnung zu einem Hintergrundtoken der gewählten Bibliothek, helle Beschriftung und dunkler Rahmen aus der zentralen Präsentationsvorlage. Der neutrale äussere Hintergrund und die Komponenten selbst bleiben unverändert. Kein Raten anhand von Namen oder Füllfarben; eine deklarierte Themezuordnung ohne gültigen deckenden Hintergrundtoken blockiert.

Gegenfälle: fehlende/zyklische/falsche Tokens, unbekannte Fall-IDs und eine nach Export veränderte Kartenfüllung. Gemischter Light-/Dark-FIG-Roundtrip und CLI-Rendering prüfen Quell-/Themebindungen und unveränderte Komponentenbäume. [Anleitung](OPENPENCIL-PREVIEW.md#themeabhängige-karten) · [aktueller Nachweis](openpencil-theme-verification.json). Restgrenzen: keine automatische Themesemantik, keine Umschaltung der Komponenten durch den Präsentationsrenderer, keine allgemeine Kontrastprüfung. Nicht zugeordnete Fälle bleiben ausdrücklich unspecified. Historische Forschungsartefakte nicht nachträglich ändern.

## SEL · Komponentenwahl und abgeleitete Formulare · 30. Oktober 2026

Führende Belege: [SELECTION-01-Prüfbericht](../research/studies/UX-RULES-01/studies/SELECTION-01/review/REVIEW.md), [unveränderte Erstlieferungen](../research/studies/UX-RULES-01/studies/SELECTION-01/review/first-deliveries.json), [separate Reparatur](../research/studies/UX-RULES-01/studies/SELECTION-01/outputs/b-repair-01/REPORT.md).

| ID | Problem / Wiedererkennung | Ursache und Soll/Ist | Gegenmassnahme / Nachweis / Restgrenze |
| --- | --- | --- | --- |
| SEL-B01 | Formular sieht richtig aus, Input-Ereignisse fehlen | B-Erstlieferung: Input-CEM verlangt value-change; tatsächliche generische Felder emittieren es nicht | Separate b-repair-01 emittiert tatsächliche Stringänderungen, ignoriert disabled/readOnly und Wiederholungen. Browserregression in browser-repair.json; ursprünglicher Fehler bleibt in results.json. Kein vollständiger API-/Lifecyclebeweis. |
| SEL-B02 | Erfolgsmeldung beschreibt einen früheren Formularstand | B-Erstlieferung setzt Status bei Erfolg, entfernt ihn nach Änderungen nicht | Separate Reparatur löscht Status bei Text-/Query-/Auswahländerung; tatsächlich im Browser geprüft. Neue Aufgaben benennen dies explizit; keine rückwirkende Änderung der Erstkriterien. |
| SEL-UX01 | Policykonforme Wahl wird mit optimaler UX verwechselt | Erstes Angebot enthält kein Select mit Suche; suchfähiges Autocomplete gewinnt dadurch bei 30 festen Werten. Die vorhandene AC-Variante ist zudem keine freie Adress-Schreibhilfe | [UX-Leitlinie](../ux/AUTOCOMPLETE.md) trennt Wertevertrag, Zweck und Suchoberfläche. [SELECTION-02](../research/studies/UX-RULES-01/studies/SELECTION-02/README.md) ergänzt eine eigene Kandidatenrevision und prospektive Kriterien. Die frühere Bewertung bleibt gültig nur innerhalb ihrer Policy. Ein neuer Lauf ersetzt keinen Nutzertest. |
| SEL-P01 | CEM/SCXML syntaktisch plausibel, Original-XSD meldet doppelte xs:ID | Select/Input-Vorentwurf verwendete enabled sowohl für Daten als auch Zustand | Vor Studienfreeze Zustand interactive genannt; ursprüngliches Scheitern und erneute Originalprüfung unter SELECTION-01/preflight erhalten. |
| SEL-P02 | Asynchrones Ereignis scheint zu fehlen | Eigener SCION-Test prüfte vor Auslieferung des nativen Send-Ereignisses | Harness wartet auf tatsächliches Ereignis mit Timeout; 16 begrenzte SCION-Prüfungen erfüllt. Keine Produktionsruntime-Freigabe. |
| SEL-R01 | Reparatur kompiliert angeblich nicht | Koordinator liess bei erstem Recompile DOM.Iterable weg, obwohl Reparatur dieses TypeScript-Libset verwendete | Erster Prüfbeleg bleibt erhalten. Mit ausgewiesenem ES2020/DOM/DOM.Iterable kompilieren alle drei Ausgaben, JS-Bytes identisch. Nicht als falsche Builderbehauptung zählen. |

Für neue Varianten: Fremdtext, Filterquery, aktiver Vorschlag und bestätigter Wert nicht vermischen. Zugehörigkeit zur Liste muss beim Commit gesichert sein; fehlende Vorschläge sind bei einem explizit freien Texteingabemodus kein automatischer Ungültigkeitsbeweis.

### SELECTION-02 · Folgebefunde

- **SEL2-B01:** Schliessen-Button verliert Klick/Fokus durch zu frühen focusout-Microtask während eines internen Fokuswechsels. Führender [Event-/Prüfbeleg](../research/studies/UX-RULES-01/studies/SELECTION-02/review/REVIEW.md); Soll: Schliessen und Triggerfokus, Ist: BODY. Separate b-repair-01 prüft relatedTarget auf Popupzugehörigkeit. Zehn tatsächlich ausgeführte Browserregressionen erfüllt, Erstlieferung bleibt unverändert. Wiedererkennung: Fokusübertragung innerhalb eines Popups darf nicht allein anhand eines vorübergehenden document.activeElement entschieden werden. Keine allgemeine AT-Freigabe.
- **SEL2-D01:** Kopierte Komponentennotiz sagt „Suchvariante fehlt“, obwohl die neue Revision sie führt. Neue Definitionen brauchen einen Abgleich der Existenz-/Abhängigkeitsaussagen aller relevanten UX-Profile. [Externe Errata](../research/studies/UX-RULES-01/studies/SELECTION-02/ERRATA.md) korrigiert die Einordnung; die eingefrorenen Bytes bleiben erhalten. **Noch offen für die nächste aktive Definitionsrevision:** veraltete Fehlstellenhinweise entfernen, Quellenbindungen neu berechnen. Kein stilles Reparieren historischer Eingaben.

## Framework-Audit · 31. Oktober 2026 · offene Gegenbefunde

[Gesamtbericht und priorisierte Abnahmekriterien](../research/analyses/FRAMEWORK-AUDIT-2026-10-31/README.md). Historische Studien und Produktcode bleiben im Audit unverändert.

- **FW-001 · offen:** Falsche Suchfähigkeitsangabe für Select wird nach ehrlicher neuer Hashbindung als zulässig ausgewertet und verändert die tatsächliche DMN-Empfehlung. Hashintegrität beweist keine Fähigkeit. Isolierter temporärer Gegenfall unter evidence/capability-counterexample.json; notwendige Gegenmassnahme: quellen-/laufzeitgebundene Fähigkeiten und klarer Nachweisstatus. Kein Freigabebypass, beide Antworten release:false.
- **FW-013 · offen:** Ungültiges CEM erzeugt Artefakt-FAIL; danach setzt die Fontroot-Grenze das Gesamtergebnis auf BLOCKED. Erhaltener temporärer Gegenfall unter evidence/error-precedence.json; notwendige Gegenmassnahme: FAIL vor ergänzender Blockierung erhalten. Noch keine Reparatur ausgeführt.
- Weitere belegte Integrations-/Abdeckungsgrenzen FW-002 bis FW-012 sind im maschinenlesbaren findings.json geführt; dokumentierte Einschränkungen werden nicht pauschal als Implementierungsfehler ausgegeben.

## Fortschreibung · Paket 1/2 · 31. Oktober 2026

[Umsetzung und konkrete Regressionen](../research/analyses/ACTIVE-UX-2026-10-31/README.md) · [Befundstatus](../research/analyses/ACTIVE-UX-2026-10-31/resolution-status.json).

- **FW-001:** im unterstützten Quellen-/SCXML-Profil begrenzt mitigiert. Tatsächliche Gegenfälle erkennen falsche Suchbehauptung, bloss umbenanntes Profil, falsche Ereignissignatur, entfernten Membership-Guard und stilles Sortieren bei ehrlich erneuerten Quellenhashes. Kein universeller Beweis beliebigen Codes.
- **FW-002 / SEL2-D01:** aktive example-Revision enthält SelectWithSearch und korrigierte Existenz-/UX-Aussagen; eingefrorene Studienkopie und ursprüngliche Errata bleiben erhalten.
- **FW-003:** begrenzter allgemeiner Mindestprüfer umgesetzt; freie Typ-/Ownership-/CSS-Tokensemantik und Targetabnahme bleiben offen.
- **FW-013:** repariert. Der erhaltene Fall hat Gesamt-FAIL und seine ursprüngliche Schemahauptdiagnose; Fontroot-Blockierung steht zusätzlich im Bericht.
- **UX-I01:** Namenskollision eines neuen select.py mit dem Python-Standardmodul im ersten Implementierungsversuch; vor Veröffentlichung in choose.py korrigiert und durch tatsächliche CLI-Regressionsausführung abgesichert.
- **UX-I02:** neue Quellenprüfung deckt einen unvollständigen kopierten Komponentenindex in einer Font-only-Testfixture auf. Die aktuelle Fixture benennt nur tatsächlich vorhandene Inhalte; zusätzlicher Negativfall erhält den fehlerhaften Index. Keine Kriterienabschwächung.

Prüfprofilangaben sind Pläne, keine selbst attestierten Pass-Werte. Alte Receipts sind keine Eingabe für eine neue Entscheidung; der neue Checker führt die aktuellen Contractfälle erneut aus.

## Paket 3 · Laufzeit und Browser

[WR-001 bis WR-006 mit Fehlerursachen, Reparaturen und Originalbelegen](../research/analyses/WEB-RUNTIME-2026-10-31/README.md#neue-fehler-und-reparaturen): deaktivierter programmatischer Autocomplete-Wert, reentrante Reveal-Antwort, versehentlich zweiter Scrollcontainer, Fokuswechsel während Suchlistenrendering falscher Suite-Einstieg im Sammelrunner und mögliche stille Ersatzdateien bei umgeleiteten Domainpfaden. Für erneute ähnliche Fehler zuerst Quellenstand, native Ereignisphase und tatsächlichen DOM-Scrollowner prüfen; historische Artefakte bewahren. Die aktiven begrenzten Gegenfälle stehen unter tools/ux/test_ux.py und tools/web/test_web.py.

## Paket 4 · Kontext und gemeinsamer Abschluss

[IA-001 bis IA-004, WF-001/002](../research/analyses/AGENT-WORKFLOW-2026-10-31/README.md): zu umfangreicher Skillkern, pauschale historische Validierungslektüre, vermischte aktuelle/historische Navigation, überschreibender Altgenerator und unvereinheitlichte Auswahl-/Reviewübergaben. Essenz und Details sind getrennt; Quellenbindungen und Abdeckungsgruppen werden technisch geprüft. Tests erkennen aufgeblähten Einstieg, kaputte Routen, Eager-Import, unzulässige Fortschritte und fehlenden Gesamtbezug. Der Ablauf garantiert keine Modellleistung.

**IA-005 · behoben mit dokumentierter Beleggrenze:** Beim Erstellen der neuen Archivübersicht kollidierte deren README mit der zuvor kopierten Root-README. Die Übersicht heisst nun INDEX.md; die alte Root-Fassung wurde aus der erhaltenen Arbeitskopie und dem dokumentierten letzten Zusatz wiederhergestellt. [Herkunft](../research/analyses/AGENT-WORKFLOW-2026-10-31/before/README-provenance.json) benennt ausdrücklich, dass kein unabhängiger Originalhash vorliegt. Historische Studien wurden nicht verändert. Künftige Archivübersichten erhalten einen eigenen Namen.


## Unabhängige Gegenprüfung · Reparatur IA-01 / IA-02 · 31. Oktober 2026

- **IA-01 · behoben im Aliasprofil:** Verschachtelte Token-Verweise wurden vom Abschlusscheck übergangen. Rekursiver Durchlauf über Objekte/Listen prüft nun fehlende Ziele und Zyklen; direkte Typkonflikte bleiben Fehler. Composite-Feldtypen und vollständige DTCG-Konformität bleiben ungeprüft. Wiedererkennung: ein erfolgreich geprüfter äusserer Wert beweist nicht den Abschluss seiner inneren Verweise. Sieben gezielte Gegenfälle plus vollständiger Kopiencheck sichern die Reparatur.
- **IA-02 · behoben:** Bibliotheksindex beschrieb den vorhandenen begrenzten Webadapter als Zukunftsvorhaben. Aktive example-Version 0.4.1 benennt Profile und Prüfeinstieg; neue Quellenrevision statt rückwirkend geänderter Receipts.

[Änderungen, Vorzustand und tatsächliche Prüfergebnisse](../research/analyses/INDEPENDENT-AUDIT-FIXES-2026-10-31/README.md). Originalaudit und historische Studien bleiben unverändert.


## Rückwege und Draftcheck · 6. November 2026

- **RC-001 · behoben:** Erstentwurf gab Status und Fragen als getrennte JSON-Dokumente aus. Gemeinsamer Formatter liefert eine einzelne parsebare Ausgabe einschliesslich vollständiger Fragenliste. CLI-Regressionsfall parst sie als Ganzes.
- **RC-002 · begrenzt mitigiert:** Nichtleere Locators können den falschen Inhalt belegen. Profilgebundene Formprüfungen erkennen falsche CEM-Typ-/SCXML-/Label-/Dekorativbezüge. Inhaltliche Passung bleibt ungeprüft und verlangt Gesamtabgleich; kein semantischer Vollständigkeitsanspruch.
- **RC-003 · behoben:** Ein SCXML-Metadatum als Übergangsbeleg erzeugte zunächst eine generische Parserdiagnose. Formprüfung meldet jetzt gezielt EVIDENCE_SHAPE_MISMATCH; Frage bleibt offen.

[Ursachen, neue Gegenfälle, synthetische Beispiele und Prüfgrenzen](../research/analyses/REVERSE-COVERAGE-2026-11-06/README.md). Bei wiederkehrenden Importlücken zuerst Profil, Quelle, Locator, Aktualität und Bedeutungszuordnung getrennt prüfen. Keine Dummydateien erzeugen oder alte Freigaben übernehmen.

## FROZEN-001 · 20. November 2026 · Historische Rechtschreibänderung

`test_migration_preserves_all_22_historical_hashes` erkannte eine Abweichung in `docs/libraries/frozen/example-v1/autocomplete/README.md`. Commit `26353f9` hatte dort nach dem Einfrieren ausschliesslich Schreibweisen mit ß auf ss umgestellt. Das veränderte die Byteidentität des archivierten Belegs.

Reparatur: Originalbytes aus `26353f9^` wiederhergestellt, vor dem Schreiben gegen den unveränderten erwarteten Hash aus `tools/design-review/profile.json` geprüft. Keine Sollhashes angepasst und keine aktuelle Komponentenregel geändert. Der bestehende Hash-/Revisionsregressionstest bleibt die Gegenmassnahme. Alle 58 Bibliothekstests inklusive Export und Layout bestehen mit den gepinnten Abhängigkeiten aus `tools/validation/requirements.lock.txt`.

## S01 · shadcn-Quellimport · 20. November 2026

| ID | Beleg / Ursache | Reparatur / Regression | Grenze |
| --- | --- | --- | --- |
| S01-001 | Die bisherigen Coverageprofile deckten informative Inhalte nur als interaktives Control oder rein dekoratives Element ab. Alert, Tabellen, Charts und Ladeanzeigen wären so falsch klassifiziert worden. | Explizites `content-display/1` mit Datenvertrag, Inhaltssemantik, gleichwertiger Alternative und Aktualisierungsregeln. Gegenfälle in `ContentDisplayProfileTests`: versteckte Charts, Präsentationstabellen und Buttonrollen schliessen informative Semantik nicht. Bestehende shadcn-Records vor Profilhashwechsel archiviert. | Endliche Autorencheckliste; keine allgemeine Inhalts-/Chartkonformität. Offene Inhalte bleiben Draft. |
| S01-002 | Erste Accordion-PNG zeigte in den RTL-Beispielen leere Textzeilen: Inter-Latin enthält keine arabischen Glyphen, der Headlessrenderer hatte keinen registrierten Fallback. Lokaler Vorher-Receipt unter Komponenten-`work/`. | Gemeinsame lokale Fontinitialisierung mit mitgeliefertem Noto Naskh Arabic und Rendering des tatsächlich zurückgelesenen FIG. Accordion nach Reparatur visuell geprüft: arabische Zeilen sichtbar. | Keine Behauptung identischer Figma-Glyphmetrik oder allgemeiner Schriftabdeckung; andere Quellfamilien können Fallback nutzen. |
| S01-003 | OpenPencil remappt native Figma-IDs beim Import. Direkte Suche der ursprünglichen Accordion-Frame-ID schlug fehl. | Exporter löst Original-IDs über `node.source.id` auf. Previewbeleg nennt Original-, Import- und Rücklese-IDs getrennt; Rückleserahmen und editierbare Kinder werden geprüft. | Kein Beweis identischer Interaktions-/Variablensemantik; native Importlayoutabweichungen werden als solche ausgewiesen. |

## S02 · shadcn-Domänenmigration · 21. November 2026

| ID | Beleg / Ursache | Reparatur / Regression | Grenze |
| --- | --- | --- | --- |
| S02-001 | Die frühere Vollständigkeitsprüfung akzeptierte native Knotenidentitäten, koordinatenbezogene Tokens und Instanz-CSS als führenden visuellen Vertrag. Initialbefund und Originalbytes liegen unter `libraries/shadcn/validation/history/domain-decoupling-v1/`. | Konvention `semantic-component/1` bindet stabile Anatomie an tatsächlich passende Source-/Caller-Teile, wiederverwendbare Zustands-Fixtures und auflösbare semantische Tokens. Der normale Layoutcheck prüft die Verbindungen. Gegenfälle erkennen die ursprünglichen Accordion-Selektoren und `.figma-*`-Regeln der ersten vier Komponenten sowie fehlende Teile und unaufgelöste Tokens. Alle 69 Familien wurden einzeln migriert und mit einem frischen Browser-Gesamtlauf sowie dem transitiven Teil-/Token-Abgleich geprüft; vollständige aktuelle Artefakte stehen in `semantic-final-acceptance.json`. | Statisches Selektormodell ersetzt weder Browserzustände noch eine inhaltliche Gesamtprüfung. |
| S02-002 | Die alte Laborgestaltung war per Scope nur unter dem semantischen Hauptinhalt ausgeschlossen. Portale liegen ausserhalb dieses Teilbaums; alte Dialogregeln gewannen dort trotz neuer führender CSS-Regeln. Ein echter Dialog zeigte dadurch 24px statt 16px Innenabstand und 12px statt 14px Ecken. | Semantische Routen kennzeichnen die Laborwurzel; der alte Präsentations-Scope gilt dort insgesamt nicht. Browserfälle prüfen die tatsächlichen Portalmasse, Fokusführung und schmale Ansichten. Führende Komponentenregeln bleiben unabhängig von dieser Laborisolation. | Keine Aussage über beliebige fremde Stylesheets. |
| S02-003 | Ein erster Drawer-Laborfall wechselte `snapPoint` von unkontrolliert auf kontrolliert. Der gepinnte Primitive behält seinen ursprünglichen Kontrollmodus; die sichtbare Hostausgabe allein bewies deshalb keine tatsächliche Grössenstufe. | Der Host führt `snapPoint` vom ersten Render an kontrolliert. Browserprüfungen lesen den tatsächlichen Primitive-Offset und die Popup-Geometrie. Echte Zeigerzüge lösen anschliessend den Snap-Callback und die Swipe-Schliessanforderung aus. | Endlicher Desktop-Zeigerfall; keine allgemeine Touchgeräte-Zertifizierung. |

| S02-004 | Recharts 3.8 Pie erzeugt auch mit `accessibilityLayer=false` einen Root-Tabstopp. Im ausdrücklich redundanten `aria-hidden`-Diagramm wäre damit ein unsichtbares Fokusziel entstanden; gepinnte Quelle: `sources/recharts-3.8.0/lib/polar/Pie.js.source`. | Der Referenzaufruf setzt die tatsächliche Pie-Eigenschaft `rootTabIndex={-1}`. Die Browserprüfung verlangt für jede der acht Diagrammfamilien null Tabstopps im ausgeblendeten Plot und erhält die vollständige Datentabelle. Die upstream Quelle bleibt unverändert. | Gilt für diese redundante Diagrammverwendung; kein generelles Abschalten der Recharts-Bedienebene empfohlen. |

| S02-005 | Im geöffneten Base-UI-Combobox-Popup verschwand im AX-Snapshot der über HTML-`for` vergebene Eingabename, während der Source-Fokusmanager Aussenknoten ausblendete. Zusätzlich konnte `ComboboxInput` mit seinem `disabled=false`-Renderdefault die native Sperre trotz deaktiviertem Root ungesetzt lassen. | Die Referenz bindet `aria-labelledby` ausdrücklich an das vorhandene native Label und übergibt disabled an Root und Input. Der echte Browsernachweis prüft den Namen **Search fruit** bei geöffnetem Popup und das native disabled-Attribut; Query, virtuelle Auswahl, Fokus und Rückrufabbruch bleiben echte Source-Transaktionen. Rohquelle unverändert. | Reparatur der konkreten Referenzkomposition; keine pauschale Aussage über andere Primitive-Versionen oder alle Label-/Renderkombinationen. |

## S03 · Portabler semantischer Export · 21. November 2026

| ID | Beleg / Ursache | Reparatur / Regression | Grenze |
| --- | --- | --- | --- |
| S03-001 | Der Export stoppte bei der archivierten `domain-decoupling-v1/README.md`: ein Linkziel `figma/source-inventory.json` blieb relativ zum Archiv stehen. Die Kontextzuordnung war vorhanden; bei identischem Linktext und Linkziel ersetzte die Umschreibung das erste Textvorkommen im ganzen Markdown-Link. | `portable_text` ersetzt nur den erfassten Zielbereich. Regression erhält identische Linkbeschriftungen und Fragmente, prüft die portablen Ziele und unveränderten Archivbytes. Alle zehn Exporttests einschliesslich realem shadcn-Export erfolgreich. | Quellenidentität und portable Links; keine zusätzliche fachliche oder Laufzeitfreigabe. |

## FWD · Native Hinweg-Projektion · 30. November 2026

Belege sind getrennte Forschungsruns; nur zur konkreten Fehlerfrage öffnen. Die Erstlieferung bleibt unverändert unter [Hinweg 01](../research/runs/2026-11-30-contract-to-design-01/README.md). Die neue Anleitung und zusätzliche Quellen werden mit einem frischen Agenten in [Hinweg 02](../research/runs/2026-11-30-contract-to-design-02/README.md) geprüft; mehrere Versuchsbedingungen ändern sich.

| ID | Beleg / Ursache | Reparatur / Regression | Grenze |
| --- | --- | --- | --- |
| FWD-001 | Run 01: linker Buttontexteinsatz trotz ausdrücklichem `justify-content:center`. Native Abbildung verlor die CSS-Inhaltsausrichtung. | Bedingte [Hinweg-Anleitung](../../skills/ui-contracts/references/forward-design.md): Text-Linebox und Ausrichtung an gespeichertem Control prüfen. Run 02 verlangt Zentrierungsnachweise für sämtliche Baseline-Buttons. | Kein Nachweis optischer Glyphzentrierung oder beliebiger Icon-Button-Kompositionen. Run 02: zehn Buttonlabels an der gespeicherten FIG zentriert nachgewiesen. |
| FWD-002 | Run 01: Unicode-Selectsymbol und vereinfachte Geometrie; tatsächlicher SVG-Quellteil fehlte im eingeschränkten Eingabepaket. | Tatsächlichen NativeSelect-SVG-Teil aus der gewählten Bibliothek mitliefern; ViewBox, native Vektoren, 16px Iconrahmen, Endinset und Controlhöhe prüfen. | Die zusätzliche Quelle ist eine explizite geänderte Bedingung; kein isolierter Skillnachweis. Run 02 bestätigt die festgelegten Geometrie-/Zustandsprüfungen. |
| FWD-003 | Run 01: beliebige Disabled-Füllung statt eigenständigem Füll-Alpha plus Gruppen-Opazität. | Native Gruppenopazität und RGBA getrennt nachweisen, Kinder nicht doppelt reduzieren. Run 02 ergänzt Input/Select/Button-Stilproben. | Keine neue SCXML-Geschäftsregel durch reine Stilproben; Run 02 bestätigt die festgelegten Geometrie-/Zustandsprüfungen. |
| FWD-004 | Run 01 zeigte keine eigene Fokusansicht. Ein `autofocus`-Attribut bestimmt allein nicht zuverlässig `:focus-visible`. | Explizite Tastatur-Fokusannahme und separate Input-/Select-/Cancelbutton-Fixtures; Border, Outline, Offset, Spread und Alpha gegen CSS prüfen. | Neue Testabdeckung, kein nachgewiesener Laufzeitdefekt aus dem alten statischen Bild. Run 02 bestätigt die festgelegten Geometrie-/Zustandsprüfungen. |
| FWD-005 | Run 02 v1: SOLID `color.a` wurde gespeichert, aber vom Live-Renderer ignoriert. Fokus-Schattenpixel161 statt208 und Disabled-Input241 statt249; reine Rücklesung hätte das übersehen. | Paint-Alpha über `Paint.opacity` bei Color-alpha1, getrennt von Gruppenopazität. Neue v2 behält die Erstdatei; native Prüfungen und echte Pixelproben bestehen, die unveränderte v1 wird als Gegenfall abgewiesen. | Beobachteter OpenPencil-0.16-Pfad, kein allgemeines Rendererurteil. Die Alpha-Präzisierung im Skill wurde nach dem selbstständig reparierten Lauf ergänzt und war nicht dessen veränderter Input. |

## Ordnungsreview · Reparaturen vom 2. Dezember 2026

- **ORG-01 · repariert:** `library_root` stellte historische Archive implizit wieder her und blockierte selbst Indexlesezugriffe ohne ZIP. Der Pfad-/Indexzugriff ist nun lesend; explizites `evidence.restore` behält seine Hash-/Driftprüfungen. Neue Gegenfälle prüfen `show/list` ohne ZIP, keine stillen Schreibvorgänge bei vorhandenem ZIP und ehrliche Blockierung beim ausdrücklich angeforderten Restore.
- **ORG-02 · repariert:** Gültige Markdownfragmente wurden als Dateinamen behandelt; der angewachsene Einstieg überschritt das unveränderte Budget. Dateipfad und Anker werden getrennt geprüft, Codeblöcke erzeugen keine Anker. Regeln bleiben in einem fokussierten AGENTS-Einstieg erhalten. Positive und negative Fragment-/Budgetfälle sichern die Änderung.
- **ORG-03/04/05/07/08 · geordnet bzw. begrenzt mitigiert:** Aktuelle Übersichten, Werkzeug-Lebenszyklen und ein kleiner Archivkatalog trennen Betrieb, Herkunft und datierte Belege. Bekannte alte Locators können ohne Änderung eingefrorener Bytes gefunden werden. Ein Navigationskandidat beweist keine Versionsgleichheit; unbekannte Kontexte bleiben offen.
- **ORG-06 · nutzungsorientiert bereinigt:** 36 redundante/ersetzte Rohdateien entfernt. Bytegleiche Ersatzkopien und bewusst nur erhaltene Zusammenfassungen sind getrennt im Retentionregister dokumentiert; keine vollständige Wiederherstellbarkeit jeder Vorstufe behauptet. **ORG-09 · bewusst erhalten:** Ignorierte Caches und laufende App-Arbeit bleiben unberührt.
- **ORG-R01 · während der Reparatur behoben:** Der erste Katalogentwurf nannte eine nicht vorhandene `docs/libraries/HISTORY.md`. `catalog verify` wies ihn zurück; der Eintrag führt nun zur tatsächlichen `docs/libraries/MIGRATION.md`. Kein stiller Fallback und keine nachträgliche Veränderung historischer Daten.

[Reparaturstatus, Beispiele und tatsächliche Prüfungen](../research/analyses/REPO-ORDER-FIXES-2026-12-02/README.md). Bibliotheks-/Werkzeugentdeckung, Quellenprüfung, Archivbereitstellung und Zielabnahme weiterhin getrennt behandeln.

## 2026-12-02 · Shadcn-Werkzeuge und sauberer SSR-Start

Der alte Fortschrittsgenerator konnte aktuelle Dokumentation auf einen veralteten Stand zurücksetzen; er und 16 nicht mehr verwendbare Autoren-/Migrationsdateien sind entfernt. Ein fehlender Runtime-Ordner blockierte außerdem einen sauberen SSR-Start. Automatische Ordneranlage und ein Regressionstest beheben dies. Referenzsuite und Abschlussaudit für alle 69 Familien bestehen. [Befund, Reparatur und Prüfgrenzen](../research/analyses/SHADCN-COMPLETE-2026-12-02/README.md).

## 2026-12-02 · Shadcn-Quellenabgleich und veraltete Übersicht

Der Einzelabgleich aller 69 Familien gegen Original-Figma und Website fand einen veralteten README-Abschnitt mit 61 complete / 8 draft. Die Übersicht wurde an die tatsächlichen 69 vollständigen Definitionen angepasst. Originaldefinitionen und eingefrorene Belege blieben erhalten. Neue Gegenfälle sichern gegen erfundene Website-Imports, abweichende Figma-Werte und fälschlich als Unterschied bewertete Reader-Metadaten ab. [Einzelbefunde und Prüfgrenzen](../research/analyses/SHADCN-SOURCE-CHECK-2026-12-02/README.md).

## 2026-12-02 · Preview als Pflicht für Complete

Der Ordnercheck behandelte das gesamte Preview-/FIG-/Receiptpaket bisher als optional und akzeptierte vollständige Coverage auch ohne Vorschau. `complete` ohne `preview.png` wird nun mit `COMPLETE_PREVIEW_REQUIRED` abgelehnt. Vorhandene Ausgaben benötigen weiterhin FIG, PNG-Signatur und übereinstimmende Hashes im Preview-Receipt. Drafts dürfen ohne Ausgaben bleiben. Regressionen prüfen vollständig zugeordnete Contracts ohne Preview, den positiven vollständigen Fall und eine leere PNG trotz aktualisiertem Hash. Die Prüfung belegt Ablage/Format/Integrität; sie bewertet nicht die Bildgestaltung. [Verbindliche Ordnerstruktur](../../libraries/README.md#komponentenordner).

## 2026-12-02 · Light-/Dark-Parität für Complete

Gleiche Zustandsidentitäten in Light/Dark waren bislang nicht verpflichtend. Der Complete-Check verlangt nun native Gegenstücke mit passender Beschriftung, Geometrie und Hintergrundtoken. Alle 69 aktuellen Shadcn-Ausgaben sind neu erzeugt und gegengeprüft. Aufgetretene Auswahl-/Importprobleme (Abhängigkeitsseite statt Primärrahmen; kollidierende Instanzadressen) sowie Codec-Vergleichsgrenzen sind mit Ursache, Reparatur und Gegenfällen dokumentiert. [Einzelzahlen, Nachweise und Grenzen](../research/analyses/LIGHT-DARK-PARITY-2026-12-02/README.md).

## 2026-12-02 · Vorschauen ohne getrennte Richtungsvarianten

Die gewünschte LTR-only-Präsentation benötigt mehr als das Entfernen der Richtungsüberschrift: Im Figma-Quellmodell stehen Überschrift/Beschreibung und das eigentliche RTL-Beispiel teilweise als Geschwisterrahmen nebeneinander. Die Projektion entfernt den zusammengehörigen Abschnitt, ausdrücklich markierte RTL-Varianten und Richtungslabel samt Trennern. Native Paarprüfung und Quellenvergleich verwenden dieselbe ausdrücklich deklarierte Auswahlregel; normale fremdsprachige Nutzdaten bleiben erhalten. Eigene Gegenfälle sichern getrennte Überschrift/Beispielrahmen und dekorierte Richtungsspalten. [Aktueller Projektionsnachweis](../research/analyses/LTR-PRESENTATION-2026-12-02/README.md).

## 2026-12-02 · Zu breite Nachladekarten und nicht portable Skillverweise

**Beleg:** Kern 3.174, Autorenreferenz 5.807, Prüfkarte 7.987 und Builderrolle 3.409 Zeichen; bisheriger Guard begrenzte keine deklarierte Nachladekette. Drei relative Repo-Markdownlinks lagen bei separater Skillinstallation ausserhalb des Skillpakets. Das sind strukturelle Fehlerquellen, kein Nachweis eines konkreten Modellfehlers.

**Ursache:** Mehrere Arbeitswege und Adapterdetails wurden zusammen geladen; die Repositoryposition des Skills wurde bei Verweisen vorausgesetzt.

**Reparatur:** Kurzer Router, vier gezielte Domänenkarten, getrennte Zielprüfungen und native Ausgabe; Bootstrap-/Übergabedetails nur für Koordination. Repo-Werkzeuge ausdrücklich vom gewählten Repository auflösen. Bestehende Einstiegspfade und Gesamtabgleich bleiben erhalten.

**Regression:** Kontextguard prüft tiefe interne Verweise, portable Links und deklarierte kumulative Ladebudgets. 19 Kontext- sowie 37 Übergabetests bestanden. [Revision und Grenzen](../research/analyses/SKILL-REFACTOR-2026-12-02/README.md). Keine globale Installation überschrieben, keine Modellqualität behauptet.

## 2026-12-02 · Praxistest: breite Werkzeugdokumentation und geschützter Berichtspfad

**Beleg:** Ein frischer Agent erreichte die richtige begrenzte UX-Auswahl über drei Skillkarten (7.058 Zeichen), las aber zusätzlich die gesamte operative UX-Anleitung (7.317 Zeichen). Ein erster Vollread wurde vom Studienleser abgewiesen. Der Testauftrag selbst wies einen aktiven Ergebnisordner unter `docs/research/` zu, den der bestehende `--output`-Schutz korrekt ablehnte.

**Einordnung:** Die Berichtspfad-Reibung stammt aus dem Testaufbau, nicht aus einer fehlerhaften UX-Entscheidung. Der Worker hielt den Fehler fest und sicherte einen frischen vollständigen stdout-Bericht ohne Quell-/Prüferänderung. Künftige Studienaufträge müssen aktive Berichte in `.runtime/` schreiben und erst danach archivieren; den Schutz nicht lockern. Für die noch breite Werkzeuganleitung und Belegnavigation sind gezielte Kurzansichten als nächste Verbesserung dokumentiert, hier noch nicht umgesetzt.

**Nachweis:** [Praxistest, Dateien, Abschnitte und Grenzen](../research/analyses/SKILL-FORWARD-TEST-2026-12-02/README.md). Kein Nachweis minimaler Kontextlast oder genereller Modellqualität. Workerlieferung unverändert erhalten.

## 2026-12-02 · Breite Werkzeuganleitung und Belegreadbacks repariert

**Beleg:** Der erste Skill-Praxistest lud 49.120 Dateiinhaltszeichen; davon 7.317 für die operative Werkzeuganleitung und 8.998 aus dem eigenen Vollbericht. Eine siebenzeilige minifizierte DMN-Datei kostete weitere 6.003 Zeichen.

**Reparatur:** UX-Einstieg auf 2.155 Zeichen verdichtet; Profile, Policy, Setup und Regressionen bedarfsabhängig verlinkt. Die CLI projiziert tatsächliche Fakten, Originalurteil, Nachweisstatus und Quellbindungen in die Kurzansicht, ohne neue Rankinglogik. Ein hashgebundener JSON-Pointer-Leser hält Einzelbelege erreichbar; Fehlerstatus und unbekannte Fakten bleiben sichtbar. UX-Skill samt installierter Kopie aktualisiert. Neue Studien schreiben aktive Berichte nach `.runtime/` und archivieren erst danach; Berichtsschutz bleibt bestehen.

**Regression:** 202 Projektprüfungen bestanden, einschliesslich Hash-/Pointer-/Überlauf-/Status-Gegenfällen und echter DMN-Auswertung. Ein frischer Wiederholungstest benötigte 13 Dateien und 28.662 Inhaltszeichen (−41,65 %), bei identischer Policyentscheidung und ohne Lade-/Pfadfehler. Die Statistik zählt Dateiinhalte, keine gesamten Modellkontexte; die neue Konsolenansicht ist mitgezählt. [Umsetzung, vollständige Quellen und Grenzen](../research/analyses/SKILL-FORWARD-RETEST-2026-12-02/README.md). Historischer Erstlauf und Workerlieferungen unverändert erhalten.
