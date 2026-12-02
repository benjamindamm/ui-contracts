# Unabhängige Komponentenbibliotheken

**Eine Bibliothek bündelt Komponenten, Patterns, Design-Tokens und Assets für dein Projekt.** Hier wählst du eine bestehende Bibliothek oder beginnst unabhängig von unseren Beispielen.

## 1. Bibliothek wählen

- **Eigene Vorgaben:** Eine eigene Bibliothek anlegen oder eine vorhandene ausdrücklich auswählen.
- **Beispiel ausprobieren:** [example](example/README.md) enthält Autocomplete, Overlay, ScrollArea, Select, Input und Select mit Suche. Nur als ausdrücklich gewählte Eingabe oder Orientierung verwenden.

Der Ordnername unter `libraries/` ist die Bibliotheks-ID. Jeder Ordner mit `library.json` ist eine eigene Bibliothek; es gibt weder eine implizite Auswahl noch automatische Importe. Generierte Ergebnisse und Studien bleiben ausserhalb der führenden Bibliotheksquellen.

## 2. Neue Bibliothek anlegen

Du kannst den [Agenten mit Skill](../docs/skills/README.md) damit beauftragen. Für die manuelle Einrichtung im Repository-Stamm:

```sh
python3 tools/libraries/manage.py init meine-app --name "Meine App"
python3 tools/libraries/manage.py list
python3 tools/libraries/manage.py show meine-app
```

`init` legt `libraries/meine-app/library.json` mit leerem Komponentenindex und eine leere `tokens.json` sowie die leeren Ordner `components/`, `patterns/` und `assets/` an. Es kopiert weder Beispiele noch Tokens. Bestehende Verzeichnisse werden niemals überschrieben. Ein Agentenauftrag benennt danach ausdrücklich `library: meine-app` und das gewünschte Ziel. Diese Angabe ist ein Arbeitsauftrag, keine neue Definition fachlicher Komponentenwerte.

**Danach mit dem Agenten weiterarbeiten:** „Nutze die Bibliothek `meine-app`. Beschreibe eine Input-Komponente für ein Telefonnummernformular; kläre fehlende Gestaltungs- und Verhaltensregeln zuerst.“ Die neue Bibliothek enthält noch keine Komponenten und erbt keine Beispieldesigns.

Die Bibliothek enthält später beispielsweise `components/button/component.json` plus ihre führenden CEM-, DTCG/CSS-, SCXML- und HTML/ARIA-Dateien. Quellverweise bleiben relativ zum jeweiligen Bibliotheks-/Komponentenverzeichnis. Die vorhandene Bindungssyntax bleibt ein Arbeitsentwurf; `init` erstellt kein geprüftes Designsystem und keine Plattformimplementierung.

## 3. Quellenstand festhalten und prüfen

```sh
python3 tools/libraries/manage.py manifest meine-app --output /tmp/meine-app-input-manifest.json
python3 skills/ui-contracts/scripts/contracts.py inspect --library meine-app
```

Das Manifest nennt den ausgewählten Root und die SHA-256-Map; seine `revision` ist wie bisher der Hash der kompakten, nach Pfad sortierten Map. Ein neuer Rollenauftrag bindet dieses Manifest und nur benötigte Quellen. Der Helper kann sie integritätsprüfen. `inspect` führt vorhandene Syntax-/Originalschemaprüfungen aus und bleibt ohne passendes semantisches Profil `BLOCKED`; daraus folgt keine allgemeine Freigabe. Für eine leere Bibliothek gibt es noch keine Komponentenabnahme. `validate` und der Autocomplete-Gegenprüfer bleiben ausdrücklich begrenzte Forschungsprüfungen.

IDs gelten im Kontext der Bibliothek: Bei mehreren Bibliotheken immer Bibliotheks-ID, Komponenten-ID und Revision zusammen nennen. Es gibt noch keinen automatischen Resolver für bibliotheksübergreifende Abhängigkeiten. Ein solcher Import muss separat vereinbart und quellengebunden werden; keine Dateien heimlich aus example übernehmen.

## Eigenständig kopierbaren Export erstellen

```sh
python3 tools/libraries/export.py --library shadcn --out dist/exports/shadcn-2026-11-19
python3 tools/libraries/export.py --verify dist/exports/shadcn-2026-11-19
```

Der neue Ausgabeordner enthält die komplette gewählte Bibliothek, binäre Assets, eigenständige lesende Contract-/UX-Skills sowie Integritäts- und Herkunftsmanifeste. Den ganzen Ordner kopieren; danach ist kein Zugriff auf dieses Repository zum Lesen nötig. Vorhandene Exportordner werden nicht überschrieben. Autoren- und Prüfwerkzeuge sind nicht enthalten. [Exportformat, Herkunftsregeln und Prüfgrenzen](../tools/libraries/EXPORT.md).

## Dateiaufbau

```text
libraries/<id>/
├── library.json
├── tokens.json
├── fonts.json        # optional
├── components/
│   └── <component>/
│       └── component.json
├── patterns/
│   └── <pattern>/
│       └── README.md
└── assets/
    ├── fonts/
    ├── icons/
    └── images/
```

Asset-Unterordner und `fonts.json` entstehen nach Bedarf. Der Komponentenindex verwendet beispielsweise `components/button/component.json`. Tokens werden aus einer Komponente über `../../tokens.json` referenziert; Verweise auf benachbarte Komponenten bleiben `../<name>/component.json`. Assets werden relativ zu der Datei referenziert, die sie bindet (etwa `assets/fonts/...` in fonts.json am Root).

## Komponentenordner

Für neue und ausdrücklich migrierte Komponenten gilt diese Ablage. Der Ordnername besteht aus Kleinbuchstaben, Ziffern und Bindestrichen, beginnt mit einem Buchstaben und wird in `library.json` als `components/<slug>/component.json` registriert.

| Pfad relativ zum Komponentenordner | Regel |
| --- | --- |
| `component.json` | Pflicht. Bindet jede vorhandene Contract-Datei unter dem kanonischen Dateinamen und setzt `status` auf `draft` oder `complete`. |
| `interface.json` | CEM unter `domains.interface`. |
| `layout.css` | CSS unter `domains.visual.css`. DTCG-Tokens liegen in `../../tokens.json` und werden unter `domains.visual.tokens` gebunden. |
| `behavior.scxml` | SCXML unter `domains.behavior`. |
| `accessibility.html` | HTML unter `domains.accessibility` oder `domains.accessibility.html`. |
| `accessibility.rules.json` | Optionale Projektionsregeln unter `domains.accessibility.rules`. |
| `stories.json`, `ux.json` | Optionale Dateien unter `stories` und `ux`, soweit für den Auftrag oder das gewählte Profil erforderlich. |
| `README.md` | Optionale Erläuterung, Quellverweise und Prüfumfang. |
| `<slug>.fig`, `preview.png` | Für `complete` Pflicht; bei `draft` optional. Sobald ein Teil vorliegt, gehören beide Dateien und `validation/preview-check.json` zusammen. Dessen `outputs` enthält die SHA-256-Werte beider Dateien. Für `complete` außerdem native Light-/Dark-Paare mit identischen dargestellten Fällen, Beschriftungen und Anordnung; `themePairing` wird aus der FIG unabhängig gegengeprüft. Vorschauen verwenden eine einheitliche LTR-Ansicht ohne separate Richtungsvarianten. |
| `validation/completeness.json` | Pflicht. Aktueller Coverage-Record mit explizitem Profil und Bindung an `component.json`. |
| `figma/figma-observations.json` | Optionale Beobachtungen aus einem Figma-Import. |
| `figma/source-specimens.json`, `figma/traceability.json` | Optionale vollständige native Quellmuster und Zuordnung zu semantischen Teilen/Tokens/Fixtures. Koordinaten- und Dokumentidentitäten bleiben Belege, keine Laufzeitschnittstelle. |
| `validation/history/completeness-v<N>.json` | Optionale frühere Coverage-Records, unverändert erhalten. `N` ist eine positive ganze Zahl. |
| `work/` | Optionaler lokaler Arbeitsordner für Skizzen, temporäre Exporte und Zwischenstände. Git und das Bibliotheksmanifest ignorieren seinen Inhalt. Contract-Dateien dürfen keine Quellen aus `work/` referenzieren. |

Werkzeugskripte gehören unter `tools/`. Weitere Dateien oder Unterordner im Komponentenordner brauchen eine Erweiterung dieser Konvention und des Checks. Die historischen Beispielordner behalten ihre bisherigen Pfade und verwenden den bestehenden Bindungscheck.

```sh
tools/validation/.venv/bin/python tools/libraries/check_layout.py --library shadcn --details
```

- **`PASS_LIMITED` (0)** bedeutet, dass alle registrierten Komponenten `complete` deklariert sind, alle vier Domänen gebunden sind und das gewählte Coverage-Profil belegt ist. Eine leere Bibliothek erfüllt die Struktur ebenfalls. Die Prüfung deckt Dateinamen, Bindungen, ausgewählte Quellenschemata und Nachweisintegrität ab.
- **`DRAFT` (1)** bedeutet, dass die Struktur gültig ist und mindestens eine Komponente im Draft steht. Fehlende Domänen dürfen im Draft ausgelassen werden. Offene oder widersprüchliche Kriterien bleiben im Coverage-Record sichtbar. Der Check ändert den Status nie selbst.
- **`FAIL` oder `BLOCKED` (2)** meldet Struktur- oder Eingabefehler. Ein `complete` mit fehlenden Domänen oder offenem Coverage-Profil wird abgelehnt.

Beim Wechsel auf `complete` den bisherigen Record archivieren und den aktuellen Record nach dem Abgleich an den neuen Stand von `component.json` binden. `complete` bezeichnet die Vollständigkeit innerhalb des gewählten Profils. Fachliche Prüfung, Laufzeitnachweise und Freigabe bleiben eigene Schritte. Die [Coverage-Anleitung](../tools/completeness/README.md) beschreibt Initialisierung, Belegbindungen und Profilgrenzen.

### Semantische Komponentenverträge

Neue und ausdrücklich auf diese Fassung migrierte Definitionen deklarieren `convention: "semantic-component/1"`. Unabhängig davon dürfen führende kanonische Regeln keine `data-figma-node`-/`data-figma-page`-Selektoren, `.figma-*`-Klassen, `--figma-*`-Custom-Properties oder koordinatenbasierte `source-<session>-<node>`-Anatomieidentitäten als Laufzeitschnittstelle verwenden. Figma-Zitate, unveränderte Originalquellen, tatsächliche upstream benannte Symbole und Beobachtungen in `figma/` oder historischen Nachweisen bleiben zulässig.

- `anatomy` benennt stabile fachliche Teile. `partBindings` bindet jeden davon genau einmal an eine vorhandene CEM-Deklaration. CEM-Teilenamen und Anatomie müssen übereinstimmen. `kind: "element"` hat einen stabilen `selector`, der in einer realen semantischen HTML-Fixture vorkommt; dieser verweist auf tatsächliche Source-`data-slot`-Attribute oder ausdrücklich vom Caller gelieferte `data-part`-Attribute. `kind: "content"` benennt Text/Inhalt mit einem vorhandenen Element als `ownerPart`; `kind: "controller"` beschreibt ausdrücklich einen tatsächlich DOM-losen Besitzer ohne erfundenen CSS-Selektor. Die Bindung behauptet keine automatisch vorhandenen Shadow-DOM-`::part`-Exports eines React-Wrappers.
- `visualContract.tokens` ordnet verwendete Bedeutungen vorhandenen DTCG-Pfaden zu. Die Tokens deklarieren mit `$extensions.org.ui-contracts.css.customProperty` ihre semantischen CSS-Namen. Das gemeinsame `tokens.css` am Bibliotheksroot exportiert die tatsächlichen Werte/Aliase; jede Komponenten-CSS importiert es über `@import "../../tokens.css"`. Importierte Dokumentkoordinaten, Sample-Rastermasse und Variable-IDs gehören in separate Beobachtungen/Traceability, nicht in diese führenden Tokens. Tatsächliche gemessene visuelle Werte dürfen mit semantischer Bedeutung übernommen werden; Fluidität, Konflikte und Abweichungen müssen begründet bleiben.
- `accessibility.html` und HTML-Fixtures in `stories.json` verwenden explizit geschlossene, ausgeglichene Elemente. Native Void-Tags wie `input`, `img` und `br` benötigen kein Endtag. Selbstschliessende Vektorelemente sind innerhalb von SVG/MathML zulässig. Der Check prüft diese Struktur vor der fehlertoleranten DOM-Auswertung, damit falsche Endtags keine scheinbar gültigen Partbindungen erzeugen.
- Der semantische Check verfolgt auch verschachtelte relative CSS-Imports innerhalb der Bibliothek. Importierte Regeln unterliegen denselben Quellenidentitäts- und Variablenprüfungen. Laufzeitvariablen werden vom besitzenden Komponentenvertrag dokumentiert. Selektoren fremder Komponenten werden an deren eigenen Fixtures geprüft. Fehlende Imports, Bibliotheksausbrüche, Symlinks, Zyklen und externe CSS-Imports werden abgelehnt. Fontdateien in `@font-face` bleiben zulässig; der Importcheck erfasst CSS-Abhängigkeiten.
- Alle `var(...)`-Referenzen müssen auf deklarierte DTCG-Properties, lokale CSS-Berechnungen oder ausdrücklich in `visualContract.runtimeProperties` dokumentierte echte Primitive-Laufzeitwerte auflösen. Ein Fallback kaschiert keinen fehlenden Token. Die gebundene Root-CSS muss den DTCG-Wert tatsächlich exportieren. Ungebundene Teile, tote Zustandsselektoren und fehlende echte Fixtures sind Fehler.
- `stories.json` mit Format `ui-contract-stories/1` enthält fachliche IDs, Inputs, Erwartungen und für jede Story eine brauchbare `fixture.html`. `steps` kann reale Aktionen wie Hover oder Tastaturfokus auf benannte Teile beschreiben. Das ursprüngliche vollständige Native-Inventar bleibt getrennt in `figma/source-specimens.json`; `figma/traceability.json` ordnet seine Muster zu. Native Node-IDs sind keine kanonischen Story-IDs oder Render-Inputs.

Der Prüfer verwendet den gepinnten CSS-Parser und `cssselect` aus der Projektlaufzeit, prüft konkrete HTML-/Teil-/Tokenbindungen und modelliert Fixture-Zustände ausdrücklich begrenzt. Reale Browseraktionen müssen zusätzlich zeigen, dass ein Zieladapter diese Zustände erreicht. Vollständige Cascade-/Layoutgleichheit, alle Frameworks oder Barrierefreiheitszertifizierung werden daraus nicht abgeleitet. Historische Ablagen ohne diese Migrationsdeklaration werden nicht stillschweigend in das neue vollständige Profil umgedeutet.

## Patterns

Ein Pattern beschreibt einen wiederverwendbaren Aufbau, etwa ein Formular mit Aktionsleiste. Lege es in der ausgewählten Bibliothek unter `patterns/<name>/` ab. Bei bestehenden Bibliotheken kann der Ordner beim ersten Pattern hinzukommen.

- Halte in der `README.md` fest, für welche Nutzeraufgabe das Pattern geeignet ist, wann es vermieden werden soll und welche Usability-Regeln für Anordnung, Reihenfolge und Bedienung gelten. Verlinke die verwendeten Komponenten relativ innerhalb derselben Bibliothek.
- Lege ein konkretes Layout bei Bedarf daneben ab, etwa als `layout.html` und `layout.css`. Verlinke es in der Pattern-README und beschreibe dort relevante Varianten, etwa den Aufbau bei schmalem Bildschirm.

Das Bibliotheksmanifest erfasst die Pattern-Dateien. Der Komponentenindex und die bestehenden Komponentenprüfungen decken weiterhin Komponenten ab. Die Usability-Regeln eines Patterns werden beim jeweiligen Einsatz geprüft.

## Schriftdateien

Optional bindet `fonts.json` konkrete lokale Fontdateien an die Family-Tokens der ausgewählten Bibliothek. [Struktur, Inter-Beispiel und ausgeführte Fontprüfung](../docs/fonts/README.md). Die bestehenden 22 Beispieldateien bleiben erhalten; zusätzliche Fontassets bilden eine neue Gesamtbibliotheksrevision.

## Struktur und UX aktuell prüfen

`tools/validation/.venv/bin/python tools/libraries/check.py --library ID` prüft zusätzlich die ausgewählte Bibliothek auf fehlende/falsche Quellen, Identitäten, Zustandsziele, Kompositionszyklen und Token-Aliase. Das ist ein eigener begrenzter Mindestvertrag, keine allgemeine Komponentenfreigabe. [Operative UX-Prüfung und native DMN-Auswahl](../tools/ux/README.md). Eine leere eigene Bibliothek erbt keine UX-Policy aus example.


## Frühere Quellen und Migration

Alte Studien bleiben an ihre eingefrorenen Dateien und Werkzeugversionen gebunden. Aktuelle Bibliotheken und historische Nachweise sind unterschiedliche Quellenstände. Nur für die Arbeit mit alten Läufen [Migration und Kompatibilität](HISTORY.md) nachladen.

## Unvollständige Imports als Draft bearbeiten

Aus Design/Code gewonnene Teildefinitionen können fehlende Domänen zunächst auslassen. Der [Draft-Vollständigkeitscheck](../tools/completeness/README.md) hält offene Entscheidungen mit stabilen IDs sichtbar und liefert gezielte Rückfragen. Das ist ein getrennter Autorenweg; der strengere Komponentencheck erwartet weiterhin vollständige Domänenbindungen. Auch vollständig zugeordnete Belege ergeben keine automatische Freigabe.

Eine ausdrücklich migrierte Bibliothek kann im Index `componentConvention: "semantic-component/1"` festlegen. Der normale Komponentencheck verlangt diese Deklaration für jede Komponente mit Status `complete`; Weglassen der Komponenten-Deklaration umgeht die semantischen Teil-/Fixture-/Tokenprüfungen dann nicht. Noch nicht migrierte Komponenten dürfen weiterhin Draft bleiben. Historische Bibliotheken ohne diese Festlegung behalten ihren bisherigen begrenzten Prüfumfang.

Bei wiederholten Teilen kann ein modellierter `steps`-Eintrag mit `index` einen konkreten, nullbasierten Treffer der stabilen Teilbindung wählen. Nicht vorhandene oder nicht ganzzahlige Indizes und Fokus auf `hidden`-Elementen bzw. ihren Nachfahren sind Fehler. Dies modelliert die Fixture-Struktur; tatsächliche Browserbedienung bleibt ein eigener Nachweis.

## Quellen und Herkunft gezielt laden

`manage.py list/show` liest nur Bibliotheksindizes und benötigt kein Archiv. Originalquellen und historische ZIP-Belege werden ausschließlich bei tatsächlichem Bedarf explizit bereitgestellt; [Archivkatalog](../archives/CATALOG.md). Für normale Autorenarbeit zuerst Komponentenvertrag, führende Domänen und nötige gemeinsame Tokens lesen. Große Figma-/Upstream-Inventare sind Herkunftsbelege, keine pauschale Startlektüre. Vor einer Quellenprüfung oder einem vollständigen Export den benötigten lokalen Quellenumfang ausdrücklich festlegen.

## Versionierte Frameworkstände

Die gemeinsame Frameworkversion steht in [`VERSION`](../VERSION); Git-Tags folgen `v<Version>` ohne Bibliotheksnamen. Bibliotheks- und Komponentenversionen bleiben unabhängig. [Releaseübersicht und enthaltene Versionen](../releases/README.md).
