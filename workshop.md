# Gemeinsam Oberflächen entwickeln

**Fachbereich, Design und Entwicklung erkunden eine Idee und machen sie gemeinsam sichtbar und ausprobierbar.** Der Entwickler führt den Agenten und pflegt die Contracts. Der Designer zeigt Varianten mit seinen gewohnten Werkzeugen. Der Fachbereich bringt Ziele und konkrete Anwendungsfälle ein.

Zielbild für den geplanten Workbench-Ausbau. Die benötigten Adapter und Arbeitsabläufe werden im Pilot erprobt.

## Wer arbeitet wie

| Beteiligte | Arbeitsplatz | Beitrag zum Workshop |
| --- | --- | --- |
| **Fach-Lead und Business-Analyse** | Gespräch und gemeinsame Vorschau | Ziele und Fälle beschreiben, Anforderungen klären und den Ablauf ausprobieren |
| **Design- und UX-Lead** | Figma oder OpenPencil am eigenen Gerät | Gestaltung und Bedienung beurteilen, frei skizzieren und der Gruppe Varianten zeigen |
| **Entwickler** | Eigenes Projekt mit Agent und Workbench | Anforderungen per Text oder Sprache aufnehmen, Contracts ausarbeiten und echte Komponenten zu einer ausführbaren UI verbinden |

Die technische Pflege der Contracts bleibt beim Entwickler und seinem beauftragten Agenten. Fachliche Entscheidungen werden mit den zuständigen Beteiligten abgestimmt. Der Designer braucht dafür weder Code noch Contract-Dateien zu bearbeiten.

## Vom Gespräch zur ausprobierbaren UI

```mermaid
flowchart TB
    G["Gemeinsam besprechen<br/>Fachbereich, Design und Entwicklung"]
    C["Entwickler und Agent<br/>Contracts ausarbeiten"]
    D["Designer-Scratchpad<br/>Figma oder OpenPencil"]
    W["Workbench<br/>Ausführbare UI mit Angular oder React"]
    H["UX- und Design-Handbuch<br/>Projektbezogene Regeln"]

    G -->|"Anforderungen per Text oder Sprache"| C
    H -->|"Vorgaben über MCP lesen"| C
    C -->|"Editierbaren Entwurf ausgeben"| D
    D -->|"Variante zeigen und besprechen"| G
    D -.->|"Design über MCP lesen<br/>nur auf Entwicklerauftrag"| C
    C -->|"Mit echten Komponenten umsetzen"| W
    W -->|"Gemeinsam ausprobieren und Feedback geben"| G
```

1. **Idee besprechen.** Der Fachbereich beschreibt die Aufgabe. Design und Entwicklung bringen ihre Perspektiven ein. Der Entwickler gibt die Anforderungen an den Agenten weiter.
2. **Contract-Entwurf aufbauen.** Der Agent nutzt vorhandene Komponentenregeln und Tokens. Fehlende Regeln werden gemeinsam geklärt oder als ausdrücklich vereinbarte Hypothesen ausprobiert.
3. **Visuell erkunden.** Auf Auftrag entsteht ein editierbarer Entwurf im Designwerkzeug. Der Designer verändert ihn frei, erstellt Varianten und zeigt, was er meint. Das Scratchpad darf vom bisherigen Contract abweichen.
4. **Entscheidungen zurückführen.** Nach der Besprechung benennt der Entwickler die relevante Designvariante und beauftragt den Agenten, sie über den verfügbaren MCP-Zugang zu lesen und die vereinbarten Änderungen in den Contract einzuarbeiten. Unklare Absichten werden nachgefragt.
5. **Echte UI ausprobieren.** Mit dem aktualisierten Contract entstehen in der Workbench funktionierende Screens. Das Team prüft den Ablauf, einschliesslich relevanter Fehler- und Abbruchfälle, und beginnt bei Bedarf die nächste Runde.

**Der gestrichelte Rückweg ist ein bewusster Auftrag.** Designeränderungen lösen keinen automatischen Abgleich aus. Eine neue Ausgabe überschreibt die Skizzen des Designers nicht ungefragt. Ein editierbares Design zeigt Gestaltung; das tatsächliche Laufzeitverhalten wird in der ausführbaren UI geprüft.

## Gemeinsame Grundlage

- **UX- und Designregeln** beschreiben beispielsweise Seitentypen, Layouts und Patterns. Der Agent nutzt die verfügbaren Projektvorgaben, bei entsprechender Anbindung über MCP.
- **UI Contracts** hält Schnittstelle, Gestaltung, Verhalten und Accessibility der Komponenten präzise fest und stellt Autoren- und Prüfwerkzeuge bereit.
- **Die Workbench** führt Contracts und tatsächliche Komponenten im Entwicklungsprojekt zusammen. Neue Komponenten können vorhandene Bausteine und dieselben Tokens verwenden.

Der Entwickler soll für diesen Ablauf ausschliesslich in seinem Projekt arbeiten können. Zusätzliche Vorgaben und Werkzeuge werden dort eingebunden.

## Was die gemeinsame Arbeit erleichtert

Die Sitzung beginnt mit vorbereiteten Werkzeugen und einer funktionierenden Vorschau. Alle erkennen, welche Frage untersucht wird, welche Variante vorgeführt wird und welche Entscheidungen noch offen sind.

Während der nächsten Änderung bleibt der bisherige Besprechungsstand verfügbar. Versuche lassen sich bewusst sichern und erneut aufrufen. Feedback gehört zu einem konkreten Fall; fachlich bestätigte Regeln bleiben von unbestätigten Varianten unterscheidbar. Die Veröffentlichung folgt als eigener Schritt nach der Abstimmung und den passenden Prüfungen.

[Ausführliches Workbench-Konzept und Pilotkriterien](docs/WORKBENCH-CONCEPT.md) · [Vorhandene Anwendungswerkstatt](apps/README.md)
