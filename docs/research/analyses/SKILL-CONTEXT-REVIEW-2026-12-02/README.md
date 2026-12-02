# Skill-Längen und Kontextlast

**2. Dezember 2026.** Der Einstieg ist kurz, aber nahezu ausgeschöpft. Die größere Last entsteht beim Nachladen umfangreicher Referenzen und ganzer Quelldateien. Empfehlung: Routingkern verkürzen, eigenständige Arbeitswege trennen und ausführliche Fehler-/Werkzeugdetails nur gezielt laden. Dies ist ein statischer Review; Skills wurden dafür nicht verändert.

[Gemessener Dateiindex](metrics.json). Zeichen sind reproduzierbar gemessen; Tokenzahlen hängen vom jeweiligen Tokenizer ab. Weder gesamte System-/Toolprompts noch Modellleistung wurden hier gemessen.

## Gemessener Stand

Es gibt derzeit **einen eigenständig installierbaren Repo-Skill**, `ui-contracts`, mit Rollen- und Arbeitsreferenzen. Die vier Domänen sind fachlich getrennt, aber noch keine vier separaten `SKILL.md`-Pakete.

| Einstieg / Arbeitsreferenz | Zeichen | Einordnung |
| --- | ---: | --- |
| AGENTS.md | 1.785 | Kurz, aber nur 15 Zeichen unter dem vorhandenen Budget. |
| SKILL.md | 3.174 | Nur 26 Zeichen unter dem 3.200-Zeichen-Budget. Keine weiteren Details hineinpacken. |
| Rollenkarte Builder | 3.409 | Am längsten; 91 Zeichen unter dem Rollenbudget. Allgemeine Rolle und OpenPencil-Spezifika sind vermischt. |
| Andere Rollenkarten | 1.165–2.025 | Überschaubar; Koordinator 1.797, Mapper 1.405, Reviewer 2.025. |
| Autorenarbeit | 5.807 | Vier Domänen, Fonts, Pfade, Quellenkonflikte und spezielle CSS-Fälle zusammen. |
| Prüfung | 7.987 | Größter Referenztext; Bibliotheks-, historische Paket-, Browser-, native und UX-Prüfung nebeneinander. |
| Workflow | 7.062 | Rollen, Delegation, Übergaben, Budgets und optionale Forschung zusammen. |
| Übergabevertrag | 5.200 | Sollte nur der Verfasser/Prüfer solcher Übergaben benötigen. |
| Native Designprojektion | 4.370 | Eigener Arbeitsweg, bereits bedarfsabhängig referenziert. |
| Geometrie | 4.139 | Spezialwerkzeug; nicht für normale Controls nötig. |
| UX | 2.670 | Bereits gut fokussiert. |
| Design-/Code-Rückweg | 3.115 + 1.700 bzw. 1.591 | Gemeinsame Regeln und getrennte Rückwege sind sinnvoll angelegt. |

Die gesamte Markdown-Skillablage hat 64.605 Zeichen. Sie soll **nicht komplett geladen** werden. Beispiel: AGENTS + Skillkern + Autorenanleitung ergeben bereits 10.766 Zeichen vor den eigentlichen Definitionen. Rollenworker können dagegen nur AGENTS + eine Rollenkarte starten: 2.950–5.194 Zeichen zuzüglich tatsächlichem Auftrag.

## Wo Aufteilung sinnvoll ist

1. **Router behalten, auf ungefähr 1.500–2.000 Zeichen verdichten.** Nur Auswahl der Bibliothek/Aufgabe, Originalquellen, bedarfsabhängiges Laden, ehrliche Prüfgrenzen und Übergaben. Wiederkehrende Erläuterungen an eine zuständige Stelle auslagern.
2. **Taskbezogene Skills ableiten:** Contract-Autorenarbeit, native Designausgabe, Prüfung, UX-Auswahl und Rückführung. Forschungs-/Reproduktionsplanung als separat aktivierbaren Weg führen. Ein reiner Quellenmapper sollte keine OpenPencil-, Fonts- oder Browserrezepte laden müssen.
3. **Vier Domänen zunächst als kurze Arbeitskarten innerhalb der Autorenarbeit.** Interface, Visual, Behavior und Accessibility nur für den aktuellen Teilschritt laden. Vier zusätzliche installierte Skills nur dann, wenn ihre gezielte Auswahl im konkreten Agentenhost zuverlässig funktioniert. Mehr Skill-Katalogbeschreibungen sind nicht kostenlos.
4. **Prüfung weiter nach Ziel auflösen:** kurze Prüfauswahl, danach genau eine Karte für aktuelle Bibliothek, native FIG/PNG, Browser/Runtime oder historischen Forschungsnachweis. Die 8.000-Zeichen-Referenz ist kein sinnvoller Standardeinstieg für jede kleine Prüfung.
5. **Builderkarte auf reine Rollenpflichten kürzen.** OpenPencil-Vorlage, Darkmode, Fonts und Geometrie gehören hinter den Design-Arbeitsweg. Der Koordinator trägt den Handoff-Vertrag, nicht automatisch jeder Builder.

Die Zielgrößen sind Arbeitskonventionen, keine Grenze eines bestimmten Modells: Kern bis etwa 2.000 Zeichen, Rollenkarte etwa 1.000–1.500, einzelne Arbeitskarte etwa 2.000–3.000. Ein typischer Start sollte nur Router beziehungsweise zugewiesene Rolle plus Auftrag enthalten. Verbindliche Querverbindungen werden beim Abschluss gezielt geprüft, nicht durch einen winzigen Kontext dauerhaft abgeschnitten.

## Größere Kontextquellen außerhalb der Skills

`libraries/README.md` hat im gemessenen Stand 17.191 Zeichen, die inzwischen erweiterte Vorschauanleitung 14.558. Agenten sollten benötigte Abschnitte gezielt erhalten. Noch stärker wiegen ganze Datenartefakte: Shadcn-Tokens 178.717 Zeichen, Button-Figma-Beobachtungen 77.597. Der Skill allein kann kurz sein und trotzdem durch vollständiges Einlesen solcher Dateien den Kontext überfüllen.

Daher: Domänen-/Komponentenabschnitte über kleine Inspektionsausgaben abrufen; exakte große Quellen bleiben auf Datenträger erreichbar. Metadaten-/Hashprüfung darf Dateien technisch lesen, ohne ihren kompletten Inhalt an das Modell zu übergeben. Nach Abschluss mit deterministischen Prüfwerkzeugen gegen das vollständige Wissen validieren. Zusammenfassungen ersetzen keine Originalquelle.

## Weitere Befunde

- Der bestehende Kontextguard besteht und prüft Kern, Rollen und Einstieg; er begrenzt **keine kompletten Nachladeketten**. Zusätzlich sollten zulässige Startdateien und typische Arbeitsweg-Budgets geprüft werden.
- Die lokale installierte Kopie unter `~/.codex/skills/ui-contracts/` stimmt nicht bytegleich mit dem Repo überein: 3.037 statt 3.174 Zeichen im Kern, insbesondere fehlt dort der neue direkte Verweis auf die native Designprojektion. Nicht alle Hosts greifen zwingend auf dieselbe Kopie zu. Zusätzlich löst der relative Geometrie-Link `../../../tools/charts/README.md` in dieser Installationskopie auf keine vorhandene Datei auf; er muss gegen das ausdrücklich gewählte Repository aufgelöst werden. Das ist kein Nachweis, dass das CLI selbst unbrauchbar wäre. Installation künftig mit gebundener Revision/Hash nachvollziehbar synchronisieren; hier wurde nichts global verändert.
- Aus Zeichenlängen folgt kein Nachweis guter Arbeit eines kleinen Modells. Der sinnvolle Maßstab sind fokussierte Aufgaben, eindeutige Inputs, kleine versionierte Übergaben und eine belastbare Gesamtprüfung; nicht Optimierung auf einen bestimmten Modellnamen.

Nächster sinnvoller Schritt ist eine gezielte Umstrukturierung dieser Einstiege samt Nachladeketten-Tests. Der Review allein führt diese noch nicht aus.
