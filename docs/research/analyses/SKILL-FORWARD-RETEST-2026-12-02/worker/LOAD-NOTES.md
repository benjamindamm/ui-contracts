# Ladeweg und Grenzen

Zuerst AGENTS.md und task.json; danach der ausdrücklich benannte installierte Skill `/Users/kcnpxcp/.codex/skills/ui-contracts/SKILL.md`. Kein Rollenauftrag gegeben; daher genau den UX-Weg gewählt. `references/ux.md` führte zur Bibliotheksbindung und bei Bedarf zu `tools/ux/README.md`. `library.json` klärte vorhandene Controls und die selection-Bindung. `context.json` lieferte die 30 Optionen sowie feste Werte, verbotene Labelbearbeitung und erlaubte Suche.

Die README war nötig für den richtigen Projektlaufzeit-Aufruf und die quellengebundene Konsolenprojektion. `selection-summary.json` genügte für Policyinputs, Kandidatenbefunde, Quellhashes und Grenzen; den umfangreichen Vollbericht sowie DMN/Policydatei nicht zusätzlich eingelesen. Das Prüftool las technische Quellen intern. Diese Toollesevorgänge sind keine ins Modell geladenen Dateiinhalte.

`Input/component.json` und `Input/interface.json` waren nötig, um Namen und Telefonnummer konkret als vorhandene freie Stringeingaben mit text/tel zu empfehlen. `SelectWithSearch/component.json` und `ux.json` klärten die getrennte Query, nicht editierbares Label, gelistete Schlüssel und Reihenfolge direkt. Keine anderen Komponenten vorsorglich geladen; deren aktuelle Nachweise stammen aus dem Prüflauf. `references/integration-review.md` war der vom Skill verlangte Abschlussabgleich und führte zur ausdrücklichen Abdeckung aller sechs Bereiche.

Keine Ladeprobleme, keine erkannten unnötigen Reads. Keine fremden Forschungsergebnisse, Runs oder Reviews gelesen. Jeder ausgegebene Dateiinhalt wurde ausschliesslich instrumentiert gelesen; das separate reads.jsonl des Helfers dokumentiert diese Reads. Keine Setup-/Quell-/Skilländerungen nötig.

Offen bleiben konkrete Runtime-/Browser-/AX-/Fokus-/Scrolltests, freie Fachvalidierung, Nummernnormalisierung, geografische Vollständigkeit und Aktualität der Fixture. Kein Bedarf, für den begrenzten Auswahlauftrag sämtliche Contractdomänen manuell zu laden. Kein Layoutcheck: keine neue oder migrierte Komponente erstellt. Fehlerprotokoll im Quellbaum nicht angelegt, da kein Fehler festgestellt und Schreiben dort untersagt war.
