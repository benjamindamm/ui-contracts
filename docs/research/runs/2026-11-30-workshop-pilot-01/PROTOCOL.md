# Protokoll der Workshop-Simulation

## Ziel und Einordnung

Der Lauf untersuchte, ob ein Entwickler Anforderungen aus einer gemeinsamen Diskussion in Contracts und eine ausführbare UI überführen kann, während Design mit einem editierbaren Scratchpad arbeitet. Fachliche und gestalterische Entscheidungen sollten erkennbar von technischen Änderungen getrennt bleiben.

Die Simulation fand am 30. November 2026 mit Agenten statt. Dieses Protokoll wurde anschliessend aus den während des Laufs abgelegten Dateien und dem verfügbaren Gesprächskontext zusammengestellt. Die Reihenfolge ist nachvollziehbar; exakte Ereigniszeiten und Laufdauern wurden nicht vollständig erfasst. Es handelt sich um einen explorativen Pilot mit Reparaturen und geänderten Bedingungen, nicht um eine vorab registrierte Studie oder einen Leistungsvergleich zwischen Modellen.

## Versuchsaufbau

| Rolle | Aufgabe | Vorgesehener Schreibbereich |
| --- | --- | --- |
| Business-Analyse | Fiktiven Fall, Daten und Erwartungen formulieren; Designvorschlag entscheiden; UI unabhängig prüfen | Fachliche Anforderungen, Entscheidungen und eigene Prüfnachweise |
| UX-Design | Native OpenPencil-Ansichten erstellen und verändern; Bedienabsichten erläutern; Desktop/Mobil unabhängig prüfen | Design-Scratchpad und eigene Nachweise |
| Entwicklung | Eigenständige Angular-App, lokale Contracts, tatsächliche UI und Tests erstellen; ausgewählte Designvariante über MCP lesen | Anwendung, lokale Contracts und eigene Nachweise |
| Frischer Entwickler | Gesicherten Stand ohne vorherige Gesprächshistorie in einem separaten Verzeichnis reproduzieren | Temporäres Projekt und eigener Bericht |
| Koordination | Aufträge und Quellen binden, Übergaben prüfen, Stände sichern, Entscheidung weitergeben, Unterbrechung auslösen | Aufträge, Checkpoints und Ablaufbelege |

Die Rollen begannen ohne Elternhistorie; Fortsetzungen nutzten den eigenen Kontext. Fach- und UX-Prüfer sollten keine Entwicklerberichte oder Implementierungsquellen lesen. Dies waren Arbeitsaufträge, keine technische Zugriffssandbox und kein Beweis statistischer Unabhängigkeit. Eine spätere Fachentscheidung wurde ausdrücklich als geänderte Bedingung weitergegeben.

Basis: ausgewählte Bibliothek `shadcn`, Angular 21.2.26, echte Spartan-Bausteine `BrnInput` und `BrnButton` aus `@spartan-ng/brain` 1.9.0. Der Bestätigungsdialog verwendet einen lokalen nativen Webadapter. OpenPencil war als Anwendung geöffnet; die gepinnte MCP-Brücke 0.16.0 wurde durch einen echten externen stdio-Client angesprochen. Es gab keine simulierten MCP-Antworten und keine globale Änderung der Host-MCP-Konfiguration.

## Aufgabe und vorab formulierte Erwartungen

Eine fiktive Auslage beginnt mit **1250.50 CHF**. CHF und EUR sind wählbar, es findet keine Umrechnung statt. «Betrag übernehmen» zeigt das lokale Ergebnis; es ist kein Zahlungsprozess. Die kleine Eingabegrammatik erlaubt nichtnegative Werte mit höchstens zwei Nachkommastellen, Punkt oder Komma als Dezimaltrenner und Nullbeträge. Fehler müssen sichtbar und korrigierbar sein.

- **H1, erste Hypothese:** Die Währung ändert sich unmittelbar; der Zahlenwert bleibt erhalten.
- **D2, spätere Entscheidung:** Der Wechsel erfordert Bestätigung. Bis dahin bleibt die bisherige Währung verbindlich. Abbrechen oder Escape erhalten Betrag und Währung; danach kehrt der Fokus zur Auswahl zurück. Ungültige Eingabe verhindert den Wechsel.

Vierzehn vorgeschlagene Fälle wurden in `pilot/business/cases-v1.json` festgehalten. Vorgeschlagene Fälle sind keine ausgeführten Prüfungen; tatsächliche Beobachtungen stehen in getrennten Berichten. D2 war zunächst vorbereitet, aber erst nach dem gesonderten simulierten Fachentscheid zur Umsetzung freigegeben.

## Ablauf

| Reihenfolge | Tatsächlicher Schritt | Beleg im Archiv |
| --- | --- | --- |
| 1 | BA-Agent formuliert Anforderungen, fiktive Daten und Fälle. Erste Übergabe wird formal beanstandet und als neue Revision korrigiert. | `pilot/business/requirements-v1.md`, `handoff-v1.json`, `handoff-v2.json` |
| 2 | Entwickler richtet eigene Paket-/Lockdateien ein. Echte Spartan-Komponenten laufen; erste Browserbedienung geprüft. | `pilot/developer/infrastructure-v1/` |
| 3 | OpenPencil-Probe initialisiert echtes MCP, entdeckt Werkzeuge, erstellt ein eigenes natives Dokument und ändert eine Framebreite. Speichern und FIG-Rücklesen bestätigen die Änderung. Bestehendes Nutzerdokument bleibt unberührt. | `pilot/design/capabilities-v1.md`, `mcp-discovery-evidence-v1.json` |
| 4 | UX-Agent erstellt eine H1-Ansicht und verändert eine Kopie zur D2-Bestätigungsvariante. Nativer Vergleich bestätigt den Erhalt der Basis. | `pilot/design/design-decisions-v1.md`, `design-native-readback-v1.json` |
| 5 | H1-UI wird mit tatsächlich interpretiertem lokalem SCXML verbunden. Zusatzprüfung findet ungültige Transitionen direkt unter der SCXML-Wurzel; Entwicklung korrigiert sie und ergänzt Schema-Regression. H1 wird eingefroren. | `pilot/developer/diagnostics/`, `h1-v1/` |
| 6 | BA bestätigt D2 ausdrücklich als simulierten Fachentscheid. Entwickler liest selbst den ausgewählten Live-Frame über MCP und setzt Contract und UI um. | `pilot/business/decision-d2-v1.md`, `pilot/developer/d2-v1/mcp-selected-raw.json` |
| 7 | BA prüft H1 unabhängig im Browser. Funktionale Fälle bestehen; Tastaturprobe wird unklar. Stabile Besprechungsvorschau wird auf einen eigenen statischen Server getrennt. | `pilot/business/h1-browser-review-v1.md`, `h1-browser-review-v2.md` |
| 8 | D2 besteht Build, Typprüfung und 16 Tests einschliesslich beider SCXML-Schema-Prüfungen. BA und UX prüfen echte UI unabhängig; Desktop und 390px Mobilansicht werden betrachtet. | `pilot/developer/d2-v1/`, `pilot/business/d2-browser-review-v1.md`, `pilot/design/d2-ux-browser-review-v1.md` |
| 9 | Ein tatsächlich laufender Entwicklerauftrag bereitet eine unbestätigte Alternative nur im separaten Arbeitsordner vor und wird unterbrochen. Hashvergleich findet keine Änderung an 40 gebundenen aktiven Dateien. | `pilot/evidence/interruption-result-v1.json`, `pilot/developer/cancellation-probe-v1/intent.md` |
| 10 | Frischer Entwickler prüft 255 Dateien des D2-Snapshots und extrahiert sie ausserhalb des Repos. Installation, Build, Typprüfung und 16 Tests bestehen; lokaler MCP-Adapter liest den Live-Frame, Browser-Smoke prüft Abbruch und Bestätigung. | `pilot/reproduction/report-v1.md`, `commands-v1.json`, `verification-summary-v1.json` |

Die Entwurfserstellung nutzte die BA-Anforderungen und Komponentenquellen. Eine allgemeine automatische Ausgabe beliebiger zusammengesetzter Contracts in OpenPencil wurde nicht entwickelt. Der bewusste Rückweg vom konkret ausgewählten nativen Design in den lokalen Contract wurde dagegen praktisch ausgeführt. Verhaltensabsicht wurde ausdrücklich beschrieben; sie wurde nicht allein aus der Geometrie geraten.

## Befunde und Änderungen während des Laufs

**Tragfähig im geprüften Umfang:** Fachentscheid, freie native Designeränderung und technische Umsetzung konnten getrennt bleiben. Abbrechen/Escape erhielten die Werte; Bestätigen übernahm die Währung. Dynamische Gegenrichtung, ungültige Eingaben, Korrektur und lokale Ergebnisanzeige wurden beobachtet. Die gespeicherte H1-Basis blieb erhalten. UX fand bei Desktop und 390px keinen konkreten blockierenden Defekt oder horizontalen Überlauf.

**Reparaturen:** Die Schema-Prüfung deckte einen Contractfehler auf, obwohl der lokale Interpreter und die UI bereits funktionierten. Tests fanden ausserdem eine Parserkollision zwischen Attribut- und Kindnamen. Für die portable Prüfung wurden Originalschemas lokal mit Herkunftshashes abgelegt. Der anfänglich produktrepogebundene MCP-Leser wurde um einen projektlokalen Adapter ergänzt. Diese Änderungen sind Bedingungen des erfolgreichen Folgestands, keine rückwirkenden Erfolge des Erststands.

**Unklarer Befund:** Eine H1-Tastaturprobe zeigte eine weisse Seite; später erschienen Elemente der Browsersteuerung. Der Lauf trennt Browser- und Anwendungsursache nicht sicher. Die separate statische Wiederholung blieb sichtbar, erbrachte aber ebenfalls keinen vollständigen Tastaturnachweis für die native Währungswahl. A01 bleibt teilweise geprüft, kein behaupteter App-Defekt und kein vollständiger Pass.

**Unterbrechung:** Nachgewiesen ist der konkrete Agentenstopp vor Übernahme aus dem getrennten Arbeitsordner. Kein automatischer Schutz vor beliebigen konkurrierenden Schreibvorgängen oder verspäteten Ergebnissen ist damit implementiert.

**Portabilität:** Der isolierte Lauf fand keine aktiven Imports aus dem Produktrepo. Voraussetzungen bleiben Node/npm, `xmllint` und für Designabrufe eine laufende OpenPencil-Brücke. Historische Erzeugungs-/Belegskripte sind vom portablen App- und Adapterumfang ausgenommen. `npm ci` meldete 26 Sicherheitsfunde (17 moderat, 9 hoch); sie wurden im Pilot nicht behoben.

## Aussagekraft und nächste Untersuchungen

Der Lauf belegt eine begrenzte, funktionsfähige Zusammenarbeit über echte Artefakte und Werkzeuge sowie die Wiederaufnahme des Appstands durch einen frischen Agenten. Er belegt weder einen universellen Contractexporter noch vollständige Accessibility, Produktionsreife, tatsächliche Cloud-/Mehrgerätearbeit von Menschen oder die Qualität eines echten moderierten Workshops.

Für einen kontrollierteren Folgelauf: Modell-/Budgetmetadaten und sämtliche Auftragsänderungen vorab erfassen, feste Prüfkriterien und Zeitmessung vereinbaren, den Contract-zu-Design-Hinweg ausdrücklich binden, den vollständigen Tastaturfall klären und verspätete Ergebnisse an einer technischen Übernahmegrenze testen. Dies sind Forschungsfragen, keine pauschale Zusatzpflicht für normale Autorenarbeit.

## Nachweise lesen und reproduzieren

Originalbelege liegen unverändert mit Dateihashes im Archiv; `run.json` und `SHA256SUMS` binden Archiv und Manifest. Das aktive Beispiel liegt separat unter `apps/workshop-pilot/`. Die spätere Trennung ersetzt keine historische Provenienz.

Beispiel für gezieltes Nachlesen aus dem Repository-Stamm:

```sh
python3 tools/research/run_archive.py docs/research/runs/2026-11-30-workshop-pilot-01
python3 tools/research/run_archive.py docs/research/runs/2026-11-30-workshop-pilot-01 --member pilot/business/d2-browser-review-v1.md --out /tmp/ui-contracts-workshop-beleg
```

Nur bei einem ausdrücklichen Replay die benötigte Snapshotdatei aus `pilot/snapshots/d2/` extrahieren. Die exakten damaligen Reproduktionsschritte stehen in `pilot/reproduction/report-v1.md`.

Die Taskdateien und ihre Revisionen sind erhalten. Ein vollständiges wörtliches Gesprächs-/Hostlog, alle Koordinatornachrichten, exakte Zeiten und verifizierte Modell-/Reasoning-/Budgetangaben pro Rolle fehlen. Diese Werte sind in `run.json` bewusst unbekannt. Das Protokoll beansprucht keine nachträglich vervollständigte kontrollierte Studie.
