# Aktueller Frameworkstand

Versionierter Stand: **[v0.1.0](../releases/v0.1.0.md)**. Der Git-Tag gilt für das gesamte Framework; Bibliotheksversionen und fachliche Prüfgrenzen bleiben separat.

**2. Dezember 2026.** Nutzbar sind getrennte Contractbibliotheken, fokussierte Agentenwege und begrenzte Prüf-/Exportwerkzeuge. Eine allgemeine UI-Generierung oder Produktionsfreigabe folgt daraus nicht.

| Bereich | Verfügbar / dokumentiert | Grenze und Einstieg |
| --- | --- | --- |
| Bibliotheken | `example` als Forschungsreferenz; `shadcn` mit 69 nachgeprüften complete-Familien nach `semantic-component/1` | [Bibliotheken](../libraries/README.md), [Shadcn-Abschluss](../libraries/shadcn/COMPLETION.md), [aktueller Abgleich](research/analyses/SHADCN-COMPLETE-2026-12-02/README.md). Complete gilt im benannten Profil; kein neuer Replay durch diesen Statusbericht |
| Agentenarbeit | Vier Domänen, gezielte Quellen, Rollen und Handoffs | [Skill](../skills/ui-contracts/SKILL.md); keine Garantie guter Modellarbeit |
| Rückwege und Drafts | Design-/Code-Abgleich, deterministische Coverage und gezielte Fragen | [Draftcheck](../tools/completeness/README.md); Bedeutung und Zielverhalten separat prüfen |
| UX-Auswahl | Gebundene Fähigkeiten und native DMN-Policy für feste Werte | [UX-Werkzeuge](../tools/ux/README.md); keine universelle UX-Grenze |
| Design und portable Quellen | Editierbare OpenPencil-Proofs, FIG-Reader, Vorschau und Lesepaket | [Werkzeuge](../tools/README.md), [Export](../tools/libraries/EXPORT.md); keine automatische verlustfreie Synchronisation |
| Webnachweise | Quellengebundene Events/Fokus/Scroll-/AX-Fälle für unterstützte Profile; dokumentierte Shadcn-Referenz | [Webweg](../tools/web/README.md), [Shadcn](../libraries/shadcn/COMPLETION.md). Historische Erfolge brauchen aktuelle Quellen-/Zeitbindung |
| Native Ziele | Dokumentierter Autocomplete-Pilot für iOS/Android | [Pilot](research/analyses/AUTOCOMPLETE-NATIVE-2026-11-11/README.md); allgemeine Adapter, iOS-Bedienprüfung und Screenreader-Nachweise offen |
| Workbench | Ausführbarer Workshop-Pilot, weiterer Ausbau in Arbeit | [App](../apps/workshop-pilot/README.md), [Konzept](WORKBENCH-CONCEPT.md). Laufende Änderungen nicht als abgeschlossene Studie ausgeben |
| Ordnung und Archive | Lesende Bibliotheksentdeckung ohne ZIP; gezielter Bestandskatalog und reparierter Kontextguard | [Katalog](../archives/CATALOG.md), [Reparaturen](research/analyses/REPO-ORDER-FIXES-2026-12-02/README.md) |

## Test- und Archivvoraussetzungen

Evidence-ZIPs liegen vorerst nur lokal außerhalb des Repos und sind aus main entfernt. Archivabhängige Quellen-/Exporttests bleiben ohne diese Nutzdaten blockiert; das gilt auch für einen frischen Cloud-Checkout. Die Indexentdeckung und die unabhängige ZIP-Policyprüfung benötigen sie nicht. [Archivbereitstellung](../archives/README.md). Ein erfolgreicher aktueller Cloud-/Browser-/Native-Lauf wird hier nicht behauptet.

Offen bleiben insbesondere Änderungsfolgen über Abhängigkeiten (FW-006), breitere fachliche UX-Regeln (FW-008), Werkzeugumfang (FW-011) und weitergehende Accessibility-/IME-Nachweise (FW-012). [Aktuelle Aufgaben](../TASKS.md). Datierte Audits und ihre späteren Reparaturen behalten ihre ursprünglichen Aussagen.

[Dokumentationswege](README.md) · [Werkzeugkatalog](../tools/README.md) · [Entwicklung](EVOLUTION.md). Modellvergleiche sind [optionale Forschung](research/decisions/RD-002-AGENT-WORKFLOW-SCOPE.md).
