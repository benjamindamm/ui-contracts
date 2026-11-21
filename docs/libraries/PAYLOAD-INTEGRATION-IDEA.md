# Idee · Design-System-Portal mit Payload und UI Contracts

Stand 13. November 2026 · Entwurf für einen späteren Prototyp

Ein wiederverwendbares Payload-Template kann mehrere Design-Systeme abbilden. Das erste Referenzsystem nutzt öffentliche Spartan-Komponenten nach dem Vorbild von shadcn/ui und fiktive Beispiele. Ein späteres internes System kann dieselbe Struktur in einer privaten Instanz nutzen. Öffentliche Referenz und interne Datenquellen werden getrennt betrieben.

## Einbindung

- **Payload** verwaltet Design-Systeme und deren Seiten, Navigation, Branding und redaktionelle Inhalte in PostgreSQL. Designer:innen pflegen Nutzungsregeln, Bilder und Do’s und Don’ts im Browser. Jede Seite gehört einem System, zum Beispiel unter `/systems/spartan/components/button`.
- **UI Contracts** bleiben in Git. Ein technischer Block speichert Bibliotheks-ID, Komponenten-ID und Git-Commit. Das Portal folgt den Bindungen in `component.json` und kann Originaldateien wie `behavior.scxml` mit Syntaxhervorhebung und Link auf denselben Commit anzeigen. Bei einem Build-Import müssen referenzierte ältere Stände verfügbar bleiben, damit frühere Seitenversionen auflösbar sind. Die Bibliotheksrevision kann zusätzlich ausgewiesen werden.
- **Angular-Demos** werden pro System registriert. Ein Payload-Block speichert Demo-ID und freigegebene Eingabewerte. Der Adapter importiert die echte Angular-Komponente und bindet deren Paketversion, Styles und benötigte Provider ein. Spartan-spezifischer Code gehört in diesen Adapter. Eine SCXML-Quellansicht setzt keine SCXML-Laufzeit voraus.

Als Probe dienen ein Spartan-Button mit technischer Referenz und ein zweites fiktives System mit eigener Navigation. Das zweite System soll auch ohne registrierte Spartan-Demos funktionieren. Die zu bindende Contract-Bibliothek ist beim Prototyp ausdrücklich zu wählen. Ein fachlicher Bezug zwischen Spartan und einer vorhandenen shadcn-Contract-Revision muss pro Komponente belegt werden.

## Optionaler MCP-Zugang für Agenten

Ein unabhängiger MCP-Server über Streamable HTTP kann denselben versionierten Contract-Katalog für Agenten bereitstellen. Für einen kleinen Einstieg genügen lesende Tools wie `list_libraries`, `list_components` und `get_component_contract`. Letzteres liefert gebundene Quellen mit Revisionsangabe, Pfad und Hash. Das Portal kann den Katalog direkt verwenden und funktioniert ohne MCP.

Ein seitenbezogener Abruf wie `get_component_page(system: "spartan", component: "button")` liefert einem Agenten die Informationen zur selben Komponente, die Menschen im Portal sehen. Der Dienst liest die veröffentlichte Payload-Seite über die API und löst die darin gespeicherte Contract-Referenz aus dem Katalog auf. Die Antwort enthält:

- URL der Doku-Seite, Veröffentlichungsstand und redaktionelle Inhalte aus Payload, etwa Einsatzregeln, Do’s und Don’ts sowie Links zu freigegebenen Bildern.
- Bibliothek, Komponente, Git-Commit und gebundene technische Quellen aus UI Contracts, etwa `behavior.scxml` mit Pfad, Hash und Link zum Original. Grössere Dateien können einzeln abrufbar bleiben.
- Falls vorhanden die Demo-ID, freigegebene Varianten und den Link zum interaktiven Beispiel.

Ein Agent kann so beispielsweise das Ladeverhalten aus SCXML lesen und passende Button-Beschriftungen aus der Doku übernehmen. Die Herkunft bleibt pro Inhalt erkennbar. Ein fehlender Contract oder eine fehlende veröffentlichte Seite wird ausdrücklich ausgewiesen. Der öffentliche Zugriff umfasst nur veröffentlichte Inhalte aus dem öffentlichen Referenzsystem. Der Payload-Zugriff kann über einen kleinen austauschbaren Adapter erfolgen, damit der Katalog unabhängig vom CMS bleibt.

Als spätere Erweiterung kann ein gezieltes Werkzeug vorhandene Prüfungen für eine ausdrücklich gewählte Bibliothek aufrufen und deren tatsächlichen Status und Prüfumfang zurückgeben. Redaktionelle Änderungen bleiben über die Payload-API möglich. Ein öffentlicher MCP-Server erhält ausschliesslich Zugriff auf öffentliche Bibliotheken. Ein privater Dienst kann später separat angebunden werden.

[Quellstruktur](../../libraries/README.md) · [Prüfhost](../../tools/web/README.md) · [Spartan-Installation](https://spartan.ng/documentation/installation) · [MCP-Transport](https://ts.sdk.modelcontextprotocol.io/server)
