# Unabhängige zweite Sicht · shadcn-Werkzeuge

Stand: 2026-12-02. Ausdrücklich gewählte Bibliothek: `shadcn`. Nur lesende Quellenprüfung und isolierter README-Generatorlauf; keine Bibliotheks-, App- oder bestehenden Berichtdateien verändert. Keine Commits. Keine zusätzlichen Agenten. Rolle: unabhängige Prüfung; kein Contract-Builderbericht als Ausgangspunkt. Retentionpolicy und Status bereits vorbereiteter Reparaturen gelesen; deshalb keine vollständige Blindheit gegenüber bestehender Ordnungsarbeit behauptet. Bereits katalogisierte Navigation, ZIP-Policy und entfernte Web-Vorstufen sind keine neuen Befunde hier.

## P1 · Noch empfohlener Generator stellt überholtes Migrationsnarrativ wieder her

**Beobachtung:** `tools/figma-reader/README.md:47` empfiehlt `shadcn-progress.py` am Ende der Importfolge. `tools/figma-reader/shadcn-progress.py:10` bewahrt nur die Einführung bis zur Quellenumfang-Überschrift; Zeilen 28–29 erzeugen den Rest neu. Der feste Absatz stellt wieder „Erste fünf Kontrollfamilien“ und offene semantische Migrationen heraus, obwohl die aktuelle Einführung alle 69 semantisch abgeschlossenen Familien und den finalen Abgleich führt.

**Nachweis:** Originalgenerator ausschließlich auf kopierten Daten in `.runtime/second-pass-review/fresh-review/progress-replay/` ausgeführt. Eingaben: README, Source-Inventar, Completion-Backlog und alle Komponentenmetadaten; leere FIG-Platzhalter nur für den vom Generator geprüften Existenztest. Receipt: `.runtime/second-pass-review/fresh-review/progress-replay.json`. Original-README SHA-256 `d1c44f791797f84e572ed359d6eee4ba609b4c1c2bd80271fcbb06ace44a0580`, erzeugtes README `3e2400972fbdd5e61975b348fa82772367688b91401c1937663610c84e2bccb3`. Die zwei genannten alten Absätze werden neu eingefügt. Kein tatsächlicher FIG-Export-/PNG-Test wird daraus behauptet.

**Empfehlung:** Generator entfernen oder ausdrücklich stilllegen; falls weiter benötigt, ausschließlich eine klar begrenzte Tabelle aus aktuellen Daten aktualisieren. README-Aufruf entsprechend entfernen/ändern. Aktuelles README und finale Audits ersetzen seinen früheren Statusnutzen. Kein neuer Archivzwang.

**Risiko/Abnahme:** Mittleres Dokumentationsrisiko bei manueller Wiederholung der heute empfohlenen Folge. Isolierte Wiederholung darf keine abgelösten Migrationen als aktuell darstellen und keine handgeschriebenen Abschlussgrenzen ersetzen. Bei Entfernung sind README-Aufruf und gezielt gefundene Aufrufer zu entfernen; die historische Erwähnung kann als solche verbleiben.

## P2 · Alte Autoren-Generation ist für die gesamte aktuelle Bibliothek absichtlich funktionslos

**Beobachtung:** `tools/shadcn/coverage.py:8–14` weist jede Komponente mit `convention: semantic-component/1` zurück; dies geschieht vor der `--revise`-Option. 13 alte Autoren verwenden diese Sperre direkt oder über `specific.py:4–5`:

`author-charts.py`, `author-content.py`, `author-core-controls.py`, `author-dates.py`, `author-feedback-content.py`, `author-final-compositions.py`, `author-layers.py`, `author-menus.py`, `author-native-navigation.py`, `author-overlays.py`, `author-pickers.py`, `author-selection.py`, `author-utilities.py` (jeweils unter `tools/shadcn/`).

**Heutiger Nutzen:** Quelle früherer Transformationen; kein Änderungsweg für semantische aktuelle Contracts. Die neue `author-semantic-*.py`-Generation verwendet `semantic_author.py` und ist ausdrücklich etwas anderes. Alte Autorenausgaben sind bereits als aktuelle Contracts, Review-/Historienrecords und Quellenbindungen materialisiert. Keinen inhaltlichen Gleichheitsnachweis aller Generationen behaupten.

**Geprüfte Abhängigkeiten:** Python-Imports der alten Autoren und `specific.py`; echte dynamische Testentdeckung in `check-reference.mjs:9–10` betrifft ausschließlich `test-*`, nicht `author-*`. Aktive Audits und Python-Semantiktests importieren dagegen weiterhin `coverage.py`. Querverweissuche in tools/apps/skills sowie direkte Pfad-/Hashsuche in shadcn-JSON ergaben keinen aktuellen Ausführungs-/Receiptaufrufer dieser 13 Dateipfade. Das ist zusätzliche Evidenz; entscheidend ist die aktive Sperre samt Ersatzgeneration.

**Empfehlung:** Diese 13 Dateien und danach ausschließlich ihren alten Helper `specific.py` als zusammenhängenden Entfernungs-/Archivierungskandidaten behandeln. Entfernung ist sinnvoller, wenn kein konkreter zukünftiger Bedarf an genau der alten Transformation besteht. Historische Autorenlogik ist nicht allein wegen Replaybarkeit aufzubewahren. `coverage.py` ausdrücklich **behalten**. Semantische Autoren nicht mitlöschen.

**Risiko/Abnahme:** Niedrig bis mittel: historische Implementierungsdetails gehen aus dem Checkout, aktuelle fachliche Quellen bleiben. Vor Umsetzung einen isolierten Checkout ohne Kandidaten verwenden; aktuelle `check-reference.mjs`-Regression und finale Audits müssen unverändert bestehen. Aktuelle 69 Konventionen aus dem Index prüfen. Historische Beleg-/Toolhashbindungen gezielt auf die Kandidaten kontrollieren; bei einem tatsächlich benötigten Originalhash diesen Einzelbeleg behalten oder den historischen Anspruch ausdrücklich begrenzen.

## P2 · Zwei abgeschlossene Einmalmigrationen lassen sich enger behandeln

- `tools/shadcn/migrate-semantic-tokens.py:6–11` beendet sich bei heutiger semantischer Tokenkonvention bewusst. Die Entscheidung zu Quellmetadaten und Musterbreite steht in `figma/token-traceability.json`; die Rohwerte stehen in `figma/token-observations.json`. Für laufende Tokenarbeit ist dieser alte Konverter kein Werkzeug. **Entfernungskandidat**, sofern kein konkreter Bedarf an erneutem Altformatimport besteht.
- `tools/shadcn/relocate-semantic-provenance.py:14–21` verarbeitet nur den alten `ux.basis`-Präfix. Die gleiche Behandlung ist inzwischen in `semantic_author.py:195–200` integriert. Die Dateipfadsuche fand lediglich die neue Lifecycle-Dokumentation als aktuellen Verweis. **Entfernungskandidat** nach Prüfung, dass kein heutiger UX-Record den Altpräfix benötigt.

**Abnahme:** Indexweit Voraussetzungen prüfen; aktuelle Audits/Regression in isoliertem Checkout ohne diese Skripte bestehen lassen. Nicht auf aktuelle Originalbibliothek probeweise ausführen. `promote-semantic.py`, `extend-semantic-*`, Pinning- und Browserhelfer sind damit ausdrücklich noch nicht zur Entfernung freigegeben: Promotion verwendet heutige Komponentenprüfungen und konkrete Browserrecords; ihre Nützlichkeit muss separat beurteilt werden. Der pauschale Satz in `tools/shadcn/README.md:19`, alle Migrationshelfer blieben für Reproduktion am Ort, ist für die zwei Kandidaten kein eigenständiger Erhaltungsgrund.

## Behalten · Figma-Rohquellen haben nachgewiesene aktuelle Verbraucher

Keine Empfehlung zur pauschalen Löschung von `libraries/shadcn/figma/` oder `components/*/figma/`:

- `audit-semantic-completion.py:46–67` bindet Beobachtungen, Traceability, Source-Specimens, Source-Inventar und Tokenbeobachtungen in den finalen Runtime-Receipt ein.
- Zeilen 130–141 prüfen inverse Teilezuordnung, native Stories und Quellen-/Fixturezuordnung; Zeilen 191 ff. verwenden Originaltokenmessungen.
- `semantic_author.py:25–49` liest beim aktuellen semantischen Schreiben Quellenbeobachtungen bzw. die vier `existing-family-supplements` tatsächlich. `tools/figma-reader/check-shadcn-coverage.py:23` benötigt diese Supplements ebenso.
- OpenPencil-Exporter lesen Source-Inventar bzw. Tokenbeobachtungen. Ein Export-/Consumerpfad ist damit nachgewiesen; daraus folgt keine allgemeine Aufbewahrung aller historischen erfolgreichen Läufe.

Diese Dateien sind Evidenzabhängigkeiten. Das ist allein kein Gegenbeweis zur semantischen Trennung führender CEM/DTCG/SCXML/HTML-Domänen. Ein Umbau ihrer Receiptbindung würde einen neuen gezielten Auditentwurf verlangen, keine stille Hashanpassung.

## Complete-Aussagen: Grenze dieser Sicht

Button-Metadaten und die aktuelle Auditlogik gezielt gelesen. Kein unabhängiger neuer Browserlauf, kein vollständiges manuelles Quellen-/Contractreview aller 69 Familien. Die untersuchten Imports/Skripte liefern **keinen belegten aktuellen Contractfehler**, der Complete allein widerlegt. Umgekehrt beweisen Hashbindungen und bekannte Regexmuster allein nicht die fachliche Vollständigkeit: `audit-domain-coupling.py:28–35` sucht bewusst nur benannte Muster; `audit-semantic-completion.py:130–141` prüft Existenz/Schlüsselzuordnung, nicht jede fachliche Abbildung. Die von der koordinierenden Prüfung ausgeführten konkreten Contracttests bleiben separat zu berichten.

Nicht geprüft: gesamte Forschungsarchive, alle Tokenhistorien, rechtliche Vollständigkeit aller Vendorbelege, vollständige tatsächliche historische Aufrufketten, aktive Appänderungen, semantische Detailrichtigkeit jeder Familie. Kein Vollvalidierungsurteil.
