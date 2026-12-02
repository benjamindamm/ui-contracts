# Identität und Komposition

`component.json`, `accessibility.rules.json` und die vorhandene Bindungssyntax sind eigene Entwürfe. Sie sind weder zusätzliche Originalstandards noch schon allgemein validierte Produktformate.

Für unvollständige Design-/Codeimporte den [Rückweg](../reverse.md) und [Draftcheck](../completeness.md) nutzen. Fehlende Domänen dürfen dort offen bleiben; die bestehende vollständige Komponentenprüfung wird dadurch nicht gelockert.

Beim neuen Bibliothekseintrag den Pfad-/Indexstil des Projekts übernehmen. Schnittstelle, führende Domänenpfade, Komposition, Anatomie und benötigte Fälle benennen. Nur für den Auftrag nötige Dateien und Zustände anlegen. Einen bestehenden Referenzeintrag nicht blind unter neuem Namen kopieren und dessen Semantik oder Prüffreigabe erben lassen.

Für zusammengesetzte Komponenten besonders festhalten:

- Definition gegenüber konkreter Instanz; Teil gegenüber wiederholtem Teil mit stabilem fachlichem Key.
- Aktive Option gegenüber gemeldeter Auswahl und bestätigtem Wert; ein Eventname definiert noch keine Payloadgleichheit.
- Führende Quelle jeder Regel, deren abgeleitete Projektion und verbleibende Konflikte.
- Gleiche Instanz in Referenzen, Verhalten, Host und Accessibility; eigene Overlay-/ScrollArea-Kontexte nicht versehentlich verschmelzen.
- Einheiten, Versionen und Zustands-/Lifecyclebezüge an Dateigrenzen erhalten.

Bei unklaren Regeln Entscheidung oder Annahme sichtbar dokumentieren. Wenn sie das gewünschte Verhalten wesentlich bestimmt, klären statt still erfinden. Bestehende Defaults nicht durch unbelegte Universalregeln ersetzen.

Nur bei einer konkreten Forschungsfrage im gewählten Repository `docs/research/INTEGRATION-PROFILE.md`, `INTEGRATION-BINDING-DRAFT.md` oder `IMPLEMENTATION-HANDOFF.md` laden. Herkunft/Konflikte über `CLAIMS.md`, `SOURCES.md` und verlinkte Originalgegenbefunde verfolgen. Einmalige Forschungsbefunde sind keine universellen Produktversprechen.
