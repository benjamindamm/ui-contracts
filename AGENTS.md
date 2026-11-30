# UI Contracts · Agenteneinstieg

Nur den konkreten Auftrag bearbeiten. Führende Domänen: CEM, DTCG/CSS, SCXML und HTML/ARIA. Bibliothek unter `libraries/<id>/` ausdrücklich aus dem Auftrag wählen. `example` nur bei Bedarf als Orientierung lesen, nicht automatisch übernehmen. [Bibliotheksauswahl](libraries/README.md).

- Bei zugewiesener Rolle: zuerst Auftragsdatei und nur die passende Karte unter [Rollen](skills/ui-contracts/references/roles/) lesen. Quellen und benötigte Vorgängerartefakte danach schrittweise über deren Verweise laden. Abnahmekriterien und Schreibgrenzen vor Erstellung lesen.
- Ohne Rollenauftrag: Bei unklarem Arbeitsweg nur die [Orientierung](docs/README.md) nachladen. bei Contractarbeit den [Skill](skills/ui-contracts/SKILL.md) verwenden. Für Ablaufplanung den [Workflow](skills/ui-contracts/references/workflow.md), für Forschungsorientierung den [Index](docs/research/DOCUMENT-INDEX.md) gezielt nutzen. Links sind keine Aufforderung, alles zu lesen.
- Für neue oder ausdrücklich migrierte Komponenten die [verbindliche Ordnerstruktur](libraries/README.md#komponentenordner) und ihre Dateinamen einhalten. Den Ordner mit `tools/libraries/check_layout.py --library <id>` prüfen. Fehlende Domänen oder offene Kriterien bleiben im Status `draft`.
- Historische Agentenruns liegen getrennt unter `docs/research/runs/`. Nur bei einer konkreten Forschungs-/Belegfrage die passende Kurzfassung und anschliessend benötigte Archivdateien laden, niemals vorsorglich alle Runs.
- Originalquellen führen. Annahmen, Beobachtungen und belegte Regeln trennen. Historische Läufe und eingefrorene Definitionen bewahren; Änderungen in vorgesehenen neuen Revisionen ablegen.
- Grosse Ergebnisse in Dateien halten; nur benötigte Aussagen mit Pfad/Hash übergeben. Neue unabhängige Worker ohne Elternhistorie starten, sofern Delegation autorisiert ist. Keine zusätzlichen Agenten allein aufgrund dieser Datei starten.
- Nur tatsächlich ausgeführte Prüfungen berichten; begrenzte Nachweise nicht als allgemeine Freigabe ausgeben. Commit, Push oder Veröffentlichung benötigen einen entsprechenden Nutzerauftrag.
- Für ausführbare Anwendungen die [Anwendungswerkstatt](apps/AGENTS.md) verwenden.

Host-/modellübergreifende Einstiegsprüfung: [Kontextaudit](docs/research/analyses/INITIAL-CONTEXT/ENTRYPOINTS.md), nur bei Setup-/Studienvorbereitung lesen.
