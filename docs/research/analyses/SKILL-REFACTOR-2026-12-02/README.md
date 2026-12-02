# Skills: kurze Einstiege, gezielte Arbeitskarten

**2. Dezember 2026 · umgesetzt, begrenzt geprüft.** Der bisherige [Längenreview](../SKILL-CONTEXT-REVIEW-2026-12-02/README.md) führt zu einer Aufteilung nach konkreter Aufgabe. Das Repository bietet weiterhin **einen installierbaren Skill** mit getrennten Arbeitskarten, keine zusätzlichen automatisch aktivierten Skills und keine neuen Delegationspflichten. So bleibt die Auswahl zwischen Agentenhosts portabel und der Skillkatalog klein.

## Was sich ändert

| Einstieg | Vorher: Zeichen | Jetzt: Zeichen |
| --- | ---: | ---: |
| Skillkern | 3.174 | 1.895 |
| Autoren-Einstieg | 5.807 | 1.978 |
| Prüfauswahl | 7.987 | 1.504 |
| Builderrolle | 3.409 | 1.262 |
| Workflow-Einstieg | 7.062 | 1.710 |
| Designprojektion | 4.370 | 2.304 |

- Autorenarbeit lädt gezielt Interface, Visual, Behavior oder Accessibility. Komposition wird nur bei betroffenen Bindungen nachgeladen.
- Prüfung wählt Bibliothek, natives Design, aktuellen Browser oder Originalformat-/historischen Helper. Historische IP01-Webrezepte stehen separat; aktuelle Bibliotheken werden nicht damit gleichgesetzt.
- Die Builderrolle bleibt zielneutral. Native Ausgabe, Icons, Fokus, Alpha, Fonts und Chartgeometrie folgen nur beim passenden Designauftrag.
- Workflow trennt kurzen Ablauf von Bootstrap, Taskkontext, persistenter Übergabe und Konfliktbewertung. Der ausführliche Dateivertrag bleibt nur für seine Verfasser/Prüfer erforderlich.
- Repo-Werkzeugpfade werden vom ausdrücklich gewählten Repository aufgelöst. Drei bisher repository-relative Markdownverweise sind damit auch bei separater Skillinstallation verständlich.

## Regeln erhalten

| Pflicht | Zuständige Stelle |
| --- | --- |
| Explizite Bibliothek, Originalquellen, keine implizite Vererbung | Skillkern und Autoren-Einstieg |
| CEM, DTCG/CSS, SCXML, HTML/ARIA getrennt | Vier Domänenkarten |
| Identität, Payload, Instanz, Ownership, Einheiten, Versionen | Autoren-Bindungskarte und Gesamtabgleich |
| Fontbytes, Lizenzlücken, Pseudoelemente und Tokens | Visualkarte |
| Editierbare native Ausgabe, Light/Dark-Paare, gemeinsame LTR-Präsentation | Native Ausgabekarte und verbindliche Repo-Vorlage |
| CSS-Zentrierung, Icons, Disabled/Alpha, Fokus | Native Abbildungsdetails |
| Unvollständige Imports bleiben Draft | Rückweg und Vollständigkeitskarte, unverändert |
| Unabhängige Erstbewertung und späterer Reportabgleich | Reviewerrolle, unverändert |
| Betroffene Domänen und Beziehungen am Ende prüfen | Gesamtabgleich, unverändert und aus den Einstiegen erreichbar |
| Forschungsstände bewahren; nur tatsächliche Prüfungen berichten | Skillkern, Rollen und Zielprüfkarten |

Die bestehenden Einstiegspfade bleiben gültig; sie zeigen jetzt kürzere Auswahlkarten. Ausführliche Inhalte wurden gezielt verteilt, nicht als zusätzliche Standardlektüre vorausgesetzt. Rückweg-, UX- und Forschungsregeln bleiben bedarfsabhängig erreichbar.

## Deterministische Prüfung

[Verifikation](verification.json) · [Vorher-/Nachher-Metrik](metrics.json).

- 19 Kontext-/Routingtests bestanden, darunter Gegenfälle für fehlende tiefe Karten, defekte Verweise, vorzeitige Dateiimporte, zu grosse Karten, überfüllte deklarierte Ladewege und nicht portable Repoverweise.
- 37 bestehende Übergabetests bestanden. Skillformatprüfung bestanden.
- Der Kontextguard prüft jetzt auch interne Detailverweise und zwölf deklarierte typische Ladewege aus `skills/ui-contracts/assets/context-routes.json`. Kernbudget 2.000 Zeichen, Rollen 2.200, ausgewählte Arbeitskarten 3.000. Die typische Summe wird separat begrenzt; das ist kein einziges Startpaket.
- Die Phasen Start, Arbeit und Abschluss werden getrennt gezählt; sie dürfen nacheinander bearbeitet werden. Optionale Konflikt-/Werkzeugdetails bleiben bei Bedarf zusätzlich ladbar. Keine notwendige Regel wegen eines Zeichenbudgets unterschlagen.

Diese Messung umfasst **Skilldateien**, nicht Aufgaben, fachliche Quelldaten, AGENTS-/Host-/System-/Toolprompts oder tatsächlich verbrauchte Tokens. Sie beweist weder Agentendisziplin noch Ergebnisqualität. Kein neuer Modellvergleich, kein Browser-/Runtimeversuch und keine neue Komponentenfreigabe. Die lokale globale Installation wurde nicht überschrieben; diese Änderung betrifft die versionierte Repositoryquelle.

## Weiter prüfen

Bei einer echten Aufgabe den benötigten Arbeitsweg beobachten: unnötige Nachladevorgänge, fehlende Querverbindungen und Kontextwechsel mit Quelle/Beleg dokumentieren. Erst daraus weitere kleine Skills ableiten, falls deren getrennte Auswahl im verwendeten Host einen messbaren Nutzen bringt. Vollständige Quellen müssen erreichbar bleiben; ein kurzer Einstieg ersetzt keine abschliessende Gesamtprüfung.
