# Workbench für Contracts und Prototypen

Konzeptentwurf vom 30. November 2026. Beschreibt den geplanten Ausbau; daraus entsteht noch kein Implementierungsauftrag oder neuer Prüfstandard.

Die Workbench soll Teams helfen, bestehende Komponenten einzusetzen und neue Komponenten samt Contracts zu entwickeln. Entwickler arbeiten dabei im eigenen Projekt. Fachbereich und Designer können ausführbare Entwürfe beurteilen und Änderungen einfordern, ohne Contract-Dateien selbst bearbeiten zu müssen.

Arve, UI Contracts und Workbench bleiben eigenständig. Der Zusammenhang zwischen ihren Quellen, Versionen und Änderungen wird durch die Integration hergestellt. Ein Entwickler soll dafür keine zusätzlichen Produktrepos auschecken oder Regeln manuell übertragen müssen.

## Beteiligte und Arbeitsweisen

| Beteiligte | Arbeitsumgebung | Beitrag |
| --- | --- | --- |
| Fachbereich | Figma oder eine zugängliche Vorschau in der Workbench | Abläufe und Anforderungen konkretisieren, Prototypen ausprobieren und Feedback geben |
| Designer | Figma oder OpenPencil als visuelles Scratchpad, Arve und die ausführbare Vorschau | Mit gewohnten Designmitteln Varianten erstellen, Gestaltung und Bedienung beurteilen und Änderungen einfordern |
| Entwickler | Eigenes Entwicklungsprojekt, IDE und Workbench | Implementierung und Contracts bearbeiten, Quellen über MCP nutzen und konkrete Prüfungen durchführen |

Der Workshop behandelt eine fachliche Aufgabe. Die Beteiligten müssen nicht entscheiden, welches Dateiformat oder Repo für jeden Teil der Änderung zuständig ist. Der Agent bereitet diese Zuordnung vor; Entscheidungen und Veröffentlichung bleiben bewusst nachvollziehbar.

Im begleiteten Workshop nimmt der Entwickler Anforderungen aus dem Gespräch mit Fach- und UX-Lead auf und übergibt sie per Text oder Sprache an den Agenten. Die technische Pflege der Contracts bleibt beim Entwickler beziehungsweise seinem ausdrücklich beauftragten Agenten. Fachliche Entscheidungsbefugnis folgt daraus nicht: Fachbereich und Design verantworten die mit ihnen vereinbarten fachlichen Entscheidungen. Vor dem Pilot wird geklärt, wer welche Entscheidungen bestätigt; bei Dissens bleiben Varianten unbestätigt.

## Verantwortung der Produkte

| Bestandteil | Aufgabe |
| --- | --- |
| Arve | Projektbezogene UX-Regeln, Seitentypen, Layouts, Patterns, redaktionelle Erläuterungen und veröffentlichte Handbuchstände bereitstellen |
| UI Contracts | Präzise Komponentendefinitionen sowie Autoren-Skills, Prüf- und Exportwerkzeuge bereitstellen |
| Workbench | Vorgaben, Contract-Entwicklung, echte Implementierung, Vorschau und Prüfungen im Entwicklungsprojekt zusammenführen |
| Führende Contractbibliothek | Die vereinbarten Originalartefakte eines ausdrücklich gewählten Design-Systems führen |

Arve-Regeln und komponentenbezogene UX-Aussagen in Contracts müssen miteinander verknüpft werden. Für jede Aussage ist ihre führende Quelle festzuhalten; parallele Erläuterungen dürfen keine unabhängig gepflegten widersprüchlichen Regeln erzeugen.

Die Workbench bezieht veröffentlichte Projektregeln aus Arve über MCP. UI Contracts benötigt selbst keine Arve-Verbindung. Arve kann optional veröffentlichte Contract-Pakete aufnehmen. Die Workbench kann ihre gewählte Bibliothek auch ohne Arve verwenden; fehlende Projektregeln bleiben dann ausdrücklich offen.

```mermaid
flowchart TB
    U[UI Contracts Werkzeuge] -->|erstellt und prüft| C[Versionierte Contractbibliothek]
    U -->|im Projekt installiert| W[Workbench im Entwicklungsprojekt]
    C -->|veröffentlichter Stand| A[Arve Handbuch]
    C -->|gewählter Stand| W
    A -->|Projektregeln über MCP| W
```

Die Pfeile zeigen Bezugswege. Rückmeldungen aus der Entwicklung werden als Änderungsvorschläge geprüft und gezielt übernommen; sie erzeugen keine automatische gegenseitige Synchronisierung der Produkte.

## Eigenständige Projekte

Jede Angular- und React-Workbench hat eine eigene `package.json`, Lockdatei sowie Start-, Build- und Prüfbefehle. Frameworkabhängigkeiten bleiben in der jeweiligen Workbench.

Gemeinsame Werkzeuge und Adapter werden als versionierte Abhängigkeiten eingebunden. Relative Imports in interne Verzeichnisse des übergeordneten UI-Contracts-Repos sind für eine portable Workbench zu beseitigen. Referenz-Workbenches dürfen im UI-Contracts-Repo bleiben und dieselben veröffentlichten Werkzeuge verwenden.

Ein kleiner Projektkontext benennt:

- Arve-Adresse und Design-System-Kennung, sofern Arve verwendet wird.
- Bibliothek, Bezugsquelle und exakten Contract-Stand.
- Framework und tatsächlich verwendete Implementierungsbibliotheken.
- Führenden Ort der bearbeitbaren Contracts beziehungsweise Ziel für Änderungsvorschläge.
- Vorschau, verfügbare Prüfverfahren und erforderliche Quellenbindungen.
- Bei Verwendung eines Design-Scratchpads: gewähltes Werkzeug, Ziel für die Ausgabe sowie tatsächlich verfügbare Lese- und Schreibzugänge.

Veränderbare Konfiguration und festgeschriebene Bezugsstände werden getrennt gehalten. Zugangsdaten gehören ausserhalb dieser Dateien. Handbuch-Kennungen, Contract-Kennungen und Implementierungen werden ausdrücklich zugeordnet; Namensähnlichkeit ersetzt keine Zuordnung.

Der Umzugstest gehört zur Abnahme: Workbench in einen unabhängigen Ordner übernehmen, Abhängigkeiten installieren, starten, bauen und im ausgewiesenen Umfang prüfen. Das UI-Contracts-Produktrepo ist dabei nicht vorhanden.

## Arbeitsbereiter Workshop

Erstinstallation und Workshopbereitschaft werden getrennt abgenommen. Vor der Sitzung sind benötigte Pakete, Bibliotheksbindungen, Tokens, Beispieldaten und Zugänge eingerichtet. Die Vorschau und die für den Pilot erforderlichen Adapter werden vorab geprüft. Für geladene Arve-Vorgaben wird der verwendete Quellenstand festgehalten; eine Sitzung wechselt ihn nicht unbemerkt.

Die Sitzung beginnt mit einem bereits laufenden, veränderbaren Ablauf. Der Entwickler kann einen vorhandenen Baustein finden, in diesem Ablauf verwenden und eine erste Änderung vorführen. Fehlende Vorbereitung wird vor dem Workshop benannt und nicht erst vor den wartenden Teilnehmern entdeckt. Ein fehlender externer Zugang kann nur dann über einen bekannten lokalen Stand überbrückt werden, wenn dessen Herkunft und Grenzen sichtbar bleiben.

Der gemeinsame Ablauf lautet:

**Vorbereiten → Hypothesen formulieren → Varianten ausprobieren → Entscheidung festhalten → Entwurf konsolidieren → Übernahme vorbereiten.**

Im Workshop werden die Zeit bis zur ersten veränderbaren Vorschau und die Dauer weiterer Änderungsschleifen gemessen. Einrichtungsschritte und manuelle Eingriffe werden getrennt erfasst. Der erste Pilot liefert die Grundlage für spätere Zielzeiten; das Konzept behauptet noch keine garantierte Geschwindigkeit.

### Gemeinsame Ansicht und laufende Bearbeitung

Der Fach- und UX-Lead müssen den Prototyp, die aktuelle Frage, die vorgeführte Variante und wesentliche offene Entscheidungen verstehen können, während der Entwickler mit dem Agenten arbeitet. Dafür dient eine gut lesbare Workshopansicht oder die entsprechende geteilte Vorschau. Technische Details bleiben in der Entwicklungsumgebung erreichbar. Der Designer kann zusätzlich seine eigene Designumgebung am eigenen Gerät verwenden; die Angular- oder React-Workbench ist nicht sein verpflichtender Arbeitsplatz.

Besprechungsstand und laufender Arbeitsstand sind getrennt auswählbar. Während einer Änderung oder eines fehlgeschlagenen Builds bleibt der letzte vorführbare Versuch zur Diskussion verfügbar. Ein neuer Arbeitsstand ersetzt ihn erst durch bewusstes Vorführen. Fach- und UX-Lead sollen konkrete Aufgaben selbst am Prototyp ausprobieren können; gemeinsames Zuschauen allein belegt diese Nutzbarkeit nicht.

Ein Agentenauftrag hat ein sichtbares Ziel und einen erkennbaren Bearbeitungsstand. Der Entwickler kann ihn unterbrechen oder durch einen neuen Auftrag ersetzen, wenn sich die Anforderungen ändern. Bereits vorgenommene Teiländerungen bleiben sichtbar und werden vor weiterer Übernahme geprüft. Ein später eintreffendes Ergebnis eines überholten Auftrags wird nicht ungefragt angewendet. Grössere fachliche Interpretationen werden kurz rückgespiegelt; kleine reversible Bearbeitungsschritte benötigen keinen fortwährenden Freigabedialog.

Bei längeren Wartezeiten oder Fehlschlägen kann der Entwickler einen Versuch zurückstellen, auf den bisherigen Stand zurückgehen oder eine andere Frage bearbeiten. Die Gruppe muss erkennen können, was bereits vorführbar ist und was noch fehlt. Feedback wie „dieses Feld hier“ wird einem sichtbaren Element oder konkreten Fall zugeordnet.

## Designer-Scratchpad und gezielter Design-Rückweg

Figma oder OpenPencil dient als frei bearbeitbares visuelles Scratchpad. Der Designer kann mit seinen gewohnten Mitteln eine Variation erstellen und der Gruppe zeigen, was er meint. Die Skizze muss nicht während jeder Bearbeitung mit den Contracts übereinstimmen. Ein automatisch im Hintergrund laufender Abgleich oder eine selbstständige Rückübernahme ist kein Ziel dieses Workshop-Ablaufs.

Der gewünschte Ablauf ist:

1. Der Entwickler gibt Anforderungen aus dem gemeinsamen Gespräch per Text oder Sprache an den Agenten.
2. Der Agent bereitet erste Contract-Strukturen vor; ungeklärte Regeln bleiben offen beziehungsweise als vereinbarte Hypothesen gekennzeichnet.
3. Auf Auftrag erzeugt ein geeigneter Adapter daraus eine editierbare visuelle Darstellung in der gewählten Designumgebung. Umfang und Grenzen der Ausgabe bleiben erkennbar.
4. Der Designer greift über den eingerichteten Zugangs- und Teilungsweg am eigenen Gerät auf die Ausgabe zu, verändert sie frei oder erstellt eine Variante. Die Gruppe bespricht das Ergebnis am Beamer, geteilten Bildschirm oder auf anderem geeignetem Weg.
5. Der Entwickler benennt ausdrücklich die betreffende Seite, den Frame oder die Variante und beauftragt den Agenten, den Designstand über den verfügbaren Figma- oder OpenPencil-MCP-Zugang zu lesen und die besprochenen Änderungen im lokalen Contract-Entwurf einzuarbeiten.
6. Der Entwickler prüft die vorgeschlagene Übernahme. Aus dem aktualisierten Contract und den gewählten vorhandenen Komponenten entsteht die ausführbare UI in der Angular- beziehungsweise React-Workbench. Dort werden die relevanten Fälle tatsächlich ausprobiert.

Der Rückweg ist ausdrücklich vorgesehen, aber wird vom Entwickler ausgelöst. Manuelle Beschreibung des Feedbacks und gezieltes Lesen der Designvariante können sich ergänzen. Dafür wird kein vollständiger automatischer Vergleich aller Designeränderungen verlangt. Unklare Bedeutung wird geklärt, etwa ob ein Abstand nur eine Instanz, eine Komponentenvariante oder einen gemeinsamen Token betrifft. Aus einer visuellen Darstellung wird kein unbelegtes Bedienverhalten abgeleitet.

Ein verständlicher Hinweis auf den Ausgangsstand und ein Verweis auf die ausgewählte Designvariante stellen den Gesprächsbezug her. Beim tatsächlichen Einlesen hält der Agent den verfügbaren Designstand und die relevante Fundstelle fest. Freies Skizzieren verlangt nicht für jeden Bearbeitungsschritt einen neuen gesicherten Contract-Versuch. Eine neue Ausgabe darf Designerarbeit nicht ungefragt überschreiben; eine separate Seite oder Variante ist ein möglicher Übergabeweg.

Gemeinsame beziehungsweise geräteübergreifende Dokumentbearbeitung nutzt die tatsächlich verfügbare Funktion der gewählten Designumgebung. Sie synchronisiert das Designdokument, nicht automatisch die Contracts. Ein editierbares Designdokument ist ausserdem kein Nachweis ausführbaren Verhaltens oder von Laufzeit-Accessibility. Die unterstützten Ausgabe-, Lese-, Bearbeitungs- und Teilungswege werden je Adapter vor dem entsprechenden Pilot geprüft. Fehlt ein benötigter MCP-Zugang, wird das als offene Fähigkeit ausgewiesen; ein anderer Exportweg ist keine bereits nachgewiesene MCP-Anbindung.

## Bestehende Bibliothek und neue Komponenten

Eine vorhandene Bibliothek wie fpui-components ist Ausgangspunkt. Ihre Komponenten werden in einem festgelegten Stand als echte Bausteine verwendet. Gemeinsame Tokens, Styles, Schriften und Assets werden tatsächlich eingebunden.

Neue Komponenten entstehen als eigene Implementierung mit eigenem Contract-Entwurf. Dabei bleibt sichtbar:

- Was aus der bestehenden Bibliothek stammt.
- Welche Tokens und Unterkomponenten referenziert werden.
- Welche Fähigkeiten und Regeln die neue Komponente ergänzt.
- Welche Abweichungen vorgeschlagen und welche Entscheidungen noch offen sind.

Die neue Komponente beschreibt ihr Zusammenspiel selbst: öffentliche Werte und Ereignisse, Fokusverantwortung, Zustände, Validierung und Lebenszyklus. Die Contracts der Einzelteile allein definieren dieses Zusammenspiel nicht vollständig. Bestehende Bausteine behalten ihre Identität und ihren gebundenen Stand.

Bibliotheksübergreifende Abhängigkeiten benötigen eine ausdrückliche Auflösung und Versionsbindung. Die bisherige Ordnerkonvention allein stellt keinen allgemeinen Resolver dafür bereit. Für die Verwendung von fpui-components sind konkrete Paketstände, Quellen und verfügbare Contract-Bindungen vor dem Pilot festzulegen.

## Aufbau der Workbench

| Bereich | Aufgabe |
| --- | --- |
| Prototypen | Zusammenhängende Abläufe mit echten Komponenten und steuerbaren Beispieldaten ausprobieren |
| Contract und Komponente | Schnittstelle, Gestaltung, Verhalten und Accessibility einsehen und bearbeiten |
| Beobachtung | Tatsächliche Ereignisse, Fokuswechsel und gerenderte Eigenschaften nachvollziehen |
| Änderungen und Prüfungen | Unterschiede zum Ausgangsstand, betroffene Verbindungen und offene Prüfungen beurteilen |

Die Workbench muss sichtbare Teile, Contract-Identitäten und Implementierung miteinander verbinden. Von einer beobachteten Interaktion soll der Entwickler zur erwarteten Regel und zur zuständigen Implementierung gelangen können.

Passende Darstellungen für die vier Domänen:

- Schnittstelle: Eingaben, Typen, Vorgabewerte, Ereignisse und deren Daten.
- Gestaltung: Tokens, ihre Verwendung und betroffene Komponentenbereiche.
- Verhalten: Zustände, Übergänge, Bedingungen und Aktionen als navigierbare Darstellung.
- Accessibility: erwartete Semantik und Fokusregeln neben den jeweils beobachtbaren Eigenschaften.

Die Originalartefakte bleiben führend und direkt erreichbar. Strukturierte Editoren bereiten Änderungen daran vor und erzeugen keine zweite Definition. Noch nicht unterstützte Inhalte müssen erhalten bleiben und als solche kenntlich sein.

Contract-Entwicklung muss vor einer fertigen Implementierung möglich sein. Struktur- und Modellansicht können bereits verfügbar sein, während eine ausführbare Vorschau erst mit einem passenden Adapter entsteht. Modellannahmen und tatsächlich gemessenes Laufzeitverhalten sind getrennt darzustellen.

Für den Workshop-Pilot ist eine neue ausführbare Komponente verbindlich: Sie muss im eigenen Projekt aus vorhandenen Bausteinen erstellt, in der Vorschau registriert, im aufrufenden Screen verwendet, verändert und beobachtet werden können. Das gilt auch für eine gerade neu geschriebene lokale Komponente. Handgeschriebener beziehungsweise agentengestützt erstellter Code ist ein zulässiger Weg; eine automatische Generierung aus jedem Contract wird nicht vorausgesetzt. Eine ausschliessliche Contractansicht oder Galerie erfüllt diese Pilotabnahme nicht. Der konkret unterstützte Umfang wird vor dem Workshop benannt und je Framework separat nachgewiesen.

Der minimale Integrationsweg bleibt im Anwendungsprojekt: Implementierung anlegen, ihrer lokalen Contract-Identität zuordnen, Vorschau und Prototypfall registrieren sowie Eingaben, Ausgaben und benötigte Beobachtungspunkte verbinden. Der Prototypfall benennt die ausgewählte Variante und deren Bindungen; eine neue Variante ersetzt keine weiteren Aufrufe ungefragt. Die öffentliche Erweiterungsschnittstelle des Adapters muss diesen Weg ermöglichen. Im Pilot wird die neue Komponente erst während der Sitzung konkretisiert. Zusätzliche Änderungen am Workbench-Produkt dürfen dafür keine versteckte Voraussetzung sein. Eine unpassende Fähigkeit ausserhalb des vorher benannten Adapterumfangs wird offen als Grenze gemeldet.

Die Referenzprototypen sollen mindestens einen zusammenhängenden Ablauf zeigen, etwa Übersicht durchsuchen, Detail öffnen, Angaben bearbeiten und Speichern oder Abbrechen. Weitere geeignete Szenarien sind Suche mit Filtern sowie mehrstufige Vorgänge mit Zusammenfassung. Normalzustand, Laden, leeres Ergebnis, Validierungsfehler und fehlgeschlagenes Speichern werden nach dem vereinbarten Umfang aufrufbar gemacht. Angular und React sollen vergleichbare Szenarien mit ihren tatsächlichen Bibliotheken umsetzen.

Die erste Version kann gezielte Einstellungen und Aufträge an den vorhandenen Agenten anbieten. Ein vollständiger visueller Seiteneditor oder eine eigene Agentenplattform ist dafür noch nicht festgelegt.

## Zusammengehörige Versuchsstände

Ein lokaler Versuch verbindet Contract-Entwurf, Implementierung, aufrufenden Screen, Beispieldaten, Szenario und Quellenbindungen. Benannte Varianten können nebeneinander bestehen. Ein gespeicherter Versuchsstand benennt die dazugehörigen Fassungen sowie die noch offenen Hypothesen und Entscheidungen.

Laufende Bearbeitung, ausführbare Vorschau und gesicherter Versuch sind unterschiedliche Arbeitsstände. Der Entwickler darf spontan und unvollständig weiterarbeiten. Ein neuer Build oder die normale Speicherung einer Quelldatei erzeugt noch keine fachlich bestätigte Variante.

Der bewusste Schritt **Versuch sichern** erfasst die zusammengehörigen Fassungen und bekannten Lücken aus dem vorhandenen Projektkontext. Die Angaben werden nicht bei jeder kleinen Änderung manuell neu zusammengestellt. Die laufende Vorschau zeigt, ob sie einen gesicherten Versuch oder weitere ungesicherte Änderungen enthält. Festgehaltenes Feedback wird einem gesicherten Stand zugeordnet; beim Erfassen kann derselbe Sicherungsschritt angeboten werden. Die technische Umsetzung der Sicherung wird beim Pilot festgelegt.

Eine Änderung wird gegen diesen Ausgangsstand vorbereitet. Die Workbench macht sichtbar, welche Teile angepasst wurden und welche Aufrufe oder Fälle noch betroffen sind. Während einer unvollständigen Änderung darf eine Vorschau mit altem Code nicht als Umsetzung des neuen Contracts erscheinen. Nicht neu aufgebaute oder nicht geprüfte Teile bleiben entsprechend gekennzeichnet.

Die gemeinsame Zuordnung der Fassungen ist noch kein Nachweis ihrer inhaltlichen Übereinstimmung. Ergebnisse benennen weiterhin die konkret ausgeführten Vergleiche und Prüfungen. Nicht unterstützte Prüfungen bleiben offen.

Für die untersuchten Pilotvarianten ist ein positiver Verhaltensnachweis verpflichtend. Je Variante und nach dem Entscheidungswechsel werden Bedienfolge, erwartete Werte und Ereignisse, tatsächlich empfangenes Ergebnis im aufrufenden Screen und gegebenenfalls der Fokus verglichen. Bei Bestätigung statt sofortiger Übernahme gehört dazu ausdrücklich die Beobachtung, dass vor der Bestätigung kein Übernahmeereignis eintrifft. Manuelle Beobachtung mit nachvollziehbarem Ergebnis genügt zunächst. Eine unerklärte Abweichung oder ein offener Nachweis dieses Kernverhaltens verhindert eine erfolgreiche Pilotabnahme; ein Build oder eine Versionsbindung ersetzt ihn nicht. Ergebnisse bleiben dem geprüften Stand zugeordnet. Nach weiteren relevanten Änderungen ist für den neuen Stand erneut zu prüfen.

Der Entwickler kann einen früheren Versuch wiederherstellen und eine verworfene Variante erneut vorführen. Wiederherstellung umfasst die zusammengehörigen Teile und zeigt Konflikte mit zwischenzeitlicher Arbeit an; andere Änderungen werden nicht stillschweigend überschrieben.

Veröffentlichte Bibliotheksstände bleiben unveränderte Grundlagen. Neue lokale Komponenten bekommen eine eindeutige Identität und einen führenden Ort im Projekt. Änderungen an vorhandenen Contracts werden ausdrücklich ihrer gebundenen Ausgangsrevision zugeordnet. Eine lokale Ersetzung gilt nur für die ausgewählten Versuche und bleibt von einer zentral übernommenen Bibliotheksänderung unterscheidbar.

Auch eine bekannte veröffentlichte Vorgabe darf im Workshop bewusst infrage gestellt werden. Ein ausdrücklich vereinbarter lokaler **Abweichungsversuch** nennt die ursprüngliche Arve- oder Contract-Regel, die alternative Hypothese und die ausgewählten Fälle beziehungsweise Instanzen. Für deren Vorschau gilt die ausdrücklich gewählte experimentelle Bindung; die Originalregel bleibt sichtbar. Widersprechende oder unvollständige Bindungen werden nicht durch eine stillschweigende Wahl des neuesten Stands aufgelöst. Der Entwickler setzt den Versuch im Rahmen seiner Projektberechtigungen um. Daraus entstehen weder eine allgemeine fachliche Freigabe noch zusätzliche Schreibrechte in Arve oder einer zentralen Bibliothek. Für eine verbindliche Übernahme wird der zuständige Änderungsweg verwendet.

## Reproduzierbares Feedback und Übergabe

Feedback bezieht sich auf einen benannten Prototypfall und einen konkreten Versuchsstand. Zum Fall gehören die betroffene Instanz, Beispieldaten, der Ausgangszustand, die Bedienfolge sowie erwartetes und beobachtetes Verhalten. Benötigte lokale Dienstsimulationen oder Einstellungen werden mitgebunden.

Der Entwickler kann den Fall speichern, zurücksetzen und erneut aufrufen. Der Designer kann denselben Fall beurteilen. Nach einer Änderung bleibt kenntlich, dass ein früheres Feedback einen anderen Stand betraf; es wird nicht automatisch als erledigt markiert.

Für die Übergabe werden Projektstand, lokale Contract-Entwürfe und alle benötigten Abhängigkeiten eindeutig referenziert oder zulässig mitgeliefert. Es wird keine beliebige laufende Browsersitzung eingefroren: Der Fall muss aus seinen Eingaben und Schritten erneut hergestellt werden können. Ein zweiter Entwickler muss ihn in einer unabhängigen Umgebung starten und reproduzieren können. Persönliche lokale Pfade oder nur im ersten Rechner vorhandene Änderungen sind keine ausreichenden Bindungen.

Eine so übergebene lokale Komponente darf zunächst im Anwendungsprojekt weiterentwickelt werden. Ihre Aufnahme in eine gemeinsame Bibliothek ist eine separate Entscheidung. Beim Vorbereiten dieser Übernahme werden Zielbibliothek und zuständiger Empfänger benannt; die neue zentrale Identität und Version werden anschliessend ausdrücklich zugeordnet. Die lokale Arbeit und ihre Übergabe setzen keine vorgezogene zentrale Bibliotheksveröffentlichung voraus.

## Workshop-Skill für neue Contracts

Der neue Autoren-Skill soll im Entwicklungsprojekt verfügbar sein. Er führt von einer fachlichen Idee zu einem Contract-Entwurf, der für einen vereinbarten Rapid-Prototyp ausreichend präzise ist. Bestehende Autorenanleitungen und Fachwerkzeuge werden gezielt nachgeladen.

### Vorbereitung

Der Skill liest Projektkontext, gewählte Bibliothek, relevante Bausteine und Tokens sowie verfügbare Arve-Regeln. Er hält die Quellenstände fest und prüft, ob eine vorhandene Komponente genügt, eine Erweiterung nötig ist, eine Komposition entsteht oder die Aufgabe eher ein Pattern beziehungsweise Seitenablauf ist.

Wenn ein Design-Scratchpad verwendet wird, führt der Skill auf ausdrücklichen Auftrag auch die gezielte Designübernahme: ausgewählte Variante lesen, besprochene Absicht mit den bestehenden Regeln abgleichen, Unklarheiten klären und die betroffenen Originalartefakte als Entwurf anpassen. Die vorhandenen Rückweg-Anleitungen werden dafür gezielt verwendet. Eine Dokumentänderung im Designwerkzeug allein löst keine Contract-Bearbeitung aus.

### Gespräch

Die ersten Fragen klären Zweck, konkreten Einsatz und die Lücke im vorhandenen Angebot. Danach folgen kleine aufeinander aufbauende Fragebündel, gewöhnlich ein bis drei Fragen. Vorhandene Antworten werden genutzt. Der Skill fragt nach fachlich entscheidenden Punkten und bietet bei Bedarf begründete Optionen an.

| Thema | Zu klärende Entscheidung |
| --- | --- |
| Zweck | Was soll die Komponente ermöglichen und wann wird sie eingesetzt? |
| Grundlage | Welche bestehenden Bausteine und Tokens passen, welche Fähigkeit fehlt? |
| Werte | Was wird angezeigt oder bearbeitet, und wann gilt ein Wert als übernommen? |
| Bedienung | Was passiert beim Bestätigen, Abbrechen, erneuten Betätigen oder bei einem ungültigen Wert? |
| Zustände | Welche Situationen müssen im vereinbarten Prototyp erlebbar sein? |
| Zusammenspiel | Welcher Teil verantwortet Fokus, Ereignisse, Validierung und Zustandswechsel? |
| Zugänglichkeit | Wie wird die Komponente bedient und welche Informationen müssen zugänglich sein? |

Die Beteiligten beantworten fachliche Fragen. Der Agent übersetzt bestätigte Entscheidungen in Schnittstelle, Zustandsmodell, Gestaltung und Semantik. Vorschläge, Annahmen, Beobachtungen und bestätigte Regeln bleiben unterscheidbar. Schweigen oder ein nicht beantworteter Vorschlag ist keine Zustimmung.

### Prototypumfang und Iteration

Der Workshop vereinbart den benötigten Prototypumfang, die Zielplattform und die Beispieldaten. Offene fachliche Fragen und bewusst infrage gestellte bestehende Vorgaben dürfen durch ausdrücklich vereinbarte Experimente untersucht werden. Dazu werden konkrete Alternativen als unbestätigte Hypothesen benannt und im jeweiligen Versuch eindeutig umgesetzt. Bei einer bestehenden Vorgabe gilt die oben beschriebene lokale Abweichungsbindung. Der Agent erfindet keine stillschweigende Vorgabe. Vor der verbindlichen Übernahme einer Variante müssen die dafür wesentlichen offenen Werte, Ereignisse und Bedienentscheidungen geklärt sein.

Der Ablauf wechselt zwischen Hypothese, Contract-Entwurf, ausführbarer Vorschau und Feedback. Beispielsweise können bei einer neuen Betragseingabe mit Währungswahl zwei Varianten verglichen werden: Der Währungswechsel erhält den Zahlenwert oder setzt ihn zurück. Eine weitere Frage ist, ob Änderungen sofort oder erst bei Bestätigung weitergegeben werden. Diese Beispiele sind Entscheidungen beziehungsweise Experimente des jeweiligen Projekts, keine allgemeinen Regeln oder bereits bestätigten fpui-Eigenschaften.

Jede Variante bleibt an ihren Versuchsstand und Annahmenstatus gebunden. Das Team kann eine Variante auswählen, verwerfen oder nach Feedback überarbeiten. Eine geänderte Entscheidung wird als zusammengehörige Änderung an Contract, Implementierung und betroffenen Aufrufen vorbereitet. Unfertige Teile werden sichtbar gehalten; veröffentlichte Vorgaben bleiben während des Experiments unverändert.

Der Skill kann aus bestehendem Code oder Design Regeln vorschlagen. Eine Beobachtung wird dadurch noch nicht zur bestätigten fachlichen Vorgabe.

### Ergebnisse und Abschlusskriterien

Der Workshop liefert zusammen:

- Contract-Entwurf mit ausdrücklichen Abhängigkeiten und Quellenbindungen.
- Vereinbarte Beispieldaten und Prototypfälle.
- Bei Verwendung eines Design-Scratchpads: zugängliche Designausgabe beziehungsweise ausgewählte Variante sowie die ausdrücklich daraus übernommenen Entscheidungen und verbleibenden Unklarheiten.
- Wiederherstellbare Versuchsstände mit lokalen Contract-Entwürfen und festgeschriebenen Abhängigkeiten.
- Ausführbare Umsetzung im verbindlich vereinbarten Pilotumfang; ausserhalb davon ausdrücklich benannte Adaptergrenzen.
- Wiederaufrufbare Prototypfälle mit dem daran gebundenen Feedback.
- Tatsächlich ausgeführte Prüfungen mit ihrem konkreten Umfang.
- Offene Entscheidungen, Annahmen und bewusst ausgeschlossene Fälle.
- Erforderliche Änderungsvorschläge für übergreifende Arve-Regeln.

Ein Entscheidungsprotokoll verweist auf die führenden Regeln. Es wird kein unabhängig gepflegter weiterer Regelbestand.

Für eine übergebene Prototypvariante muss ein anderer Entwickler oder Agent die Komponente verwenden können, ohne wesentliche UX-Regeln zu erfinden. Dazu müssen Eingaben, Ergebnisse, Ereignisse, Zustände, Bedienwege und benötigte Bausteine für genau diesen Versuch ausreichend bestimmt sein. Eine fachliche Auswahl zwischen mehreren klar definierten Hypothesen darf weiterhin offen sein und wird als solche ausgewiesen. Verfügbarkeit und Prüfstand der Abhängigkeiten werden konkret benannt.

Ein solcher Contract kann weiterhin `draft` sein. Eignung für einen benannten Prototyp, tatsächliche Laufzeitprüfung und Produktionsfreigabe sind unterschiedliche Aussagen. Fehlende Kriterien werden durch den Workshop nicht zu einem allgemeinen Pass umgedeutet.

## Änderung und Veröffentlichung

| Änderung | Zuständiger Weg |
| --- | --- |
| Nur Anwendung oder Instanz betroffen | Im Entwicklungsprojekt bearbeiten |
| Komponentenregel betroffen | Contract-Änderung in der führenden Bibliothek vorbereiten |
| Übergreifende Projekt-UX-Regel betroffen | Änderungsvorschlag für Arve vorbereiten |
| Mehrere Bereiche betroffen | Zusammenhängenden Vorschlag mit getrennten Ergebnissen und Quellenbindungen vorbereiten |

Ein Entwickler kann eine lokale Änderung ausarbeiten, ohne die Quellrepos anderer Produkte zu öffnen. Bei zentral gepflegten Bibliotheken wird ein Vorschlag gegen die bekannte Ausgangsrevision übergeben; eine eingerichtete Integration kann daraus eine Änderung im Bibliotheksprojekt vorbereiten. Zwischenzeitliche Änderungen müssen als Konflikt erkennbar sein.

Nach fachlicher Abstimmung und passenden Prüfungen entsteht ein neuer Bibliotheksstand. Arve erhält ein Exportpaket mit Hinweisen auf betroffene Komponenten und Seiten. Die Übernahme bereitet ausgewählte Entwürfe vor und überschreibt keine redaktionellen Texte oder bestehenden Veröffentlichungen ungeprüft.

Aktive Entwicklungsentwürfe, importierte Revisionen und veröffentlichte Handbuchstände sind sichtbar zu unterscheiden. In Arve ist der dokumentierte Komponentenrelease eine fachliche Zuordnung; Paketversionen und exakte Contract-Revisionen benennen die jeweiligen technischen Stände. Die Arve-Softwareversion ist davon getrennt.

Bei erreichbarem Payload können berechtigte Schnittstellen Änderungsvorschläge und Entwürfe aufnehmen. Bei ausschliesslich statischem Arve wird das Übergabepaket im Entwicklungsprojekt über einen eingerichteten Review-Kanal an die Redaktion gegeben. Der öffentliche MCP-Zugang bleibt lesend. Bereits erfasste Exporte behalten ihren Stand; ein neuer Abrufstand entsteht durch die bewusste Veröffentlichung.

## Umsetzungsschritte und Pilot

1. Führende Quellen, Projektkontext, Identitäten und Versionsbindungen festlegen.
2. Autoren-Skill und benötigte Contract-Werkzeuge ausserhalb des Produktrepos verwendbar machen.
3. Einen ersten Framework-Adapter in einem eigenständigen Projekt mit geprüfter Workshop-Ausgangslage bereitstellen. Das erste Framework wird ausdrücklich festgelegt; der Nachweis für das zweite folgt separat.
4. Eine vorhandene Komponente verwenden und eine erst im Workshop konkretisierte, tatsächlich fehlende lokale Komponente über die Erweiterungsschnittstelle aus vorhandenen Bausteinen entwickeln und ausführen.
5. Zwei ausdrücklich unbestätigte Verhaltenshypothesen im zusammenhängenden Prototyp vergleichen und einen Sinneswandel nach Feedback verarbeiten. Je Variante und nach dem Wechsel das tatsächliche Verhalten einschliesslich der Ergebnisse im Aufrufer mit der Erwartung vergleichen. Auch einen ausdrücklich vereinbarten lokalen Abweichungsversuch zu einer veröffentlichten Vorgabe durchführen.
6. Für den ausdrücklich gewählten Designadapter einen Contract-Entwurf visuell ausgeben, den Designer am eigenen Gerät eine Variante bearbeiten lassen und diese erst auf Entwicklerauftrag über den verfügbaren MCP-Zugang gezielt in den Contract-Entwurf zurückführen. Danach die aktualisierte ausführbare UI prüfen. Der zweite Designadapter benötigt einen eigenen Nachweis.
7. Versuche ohne vollständige manuelle Neuerfassung sichern. Eine verworfene Variante wiederherstellen, ohne eine zwischenzeitliche unabhängige Anwendungsänderung zu verlieren. Konkretes Designerfeedback reproduzieren und den ausführbaren lokalen Stand an einen zweiten Entwickler übergeben.
8. Danach eine fachlich abgestimmte Änderung bis zum neuen Contract-Export, zur Handbuchübernahme und zum erneuten Abruf durchführen. Automatisierte Paketübernahmen nach Arve und breite visuelle Contract-Editorabdeckung werden nach dem lokalen Arbeitsnachweis ausgebaut. Daraus entsteht keine Anforderung an einen selbstständigen Abgleich des Designer-Scratchpads.

Abnahme des Piloten:

- Nur das Entwicklungsprojekt ist lokal erforderlich.
- Der Entwickler bleibt in seiner Entwicklungsumgebung.
- Erstinstallation und Workshopbereitschaft sind getrennt geprüft; die Sitzung beginnt mit einer veränderbaren Vorschau.
- Der Fachbereich kann konkrete Abläufe ausprobieren; der Designer kann Verhalten ohne Bearbeitung von Contract-Dateien beurteilen.
- Alle Beteiligten können aktuelle Frage, vorgeführte Variante und offene Entscheidungen benennen. Laufende Bearbeitung und Fehler verändern den Besprechungsstand nicht ungefragt.
- Ein überholter Agentenauftrag lässt sich stoppen oder ersetzen; seine Ergebnisse werden nicht ungefragt in den aktuellen Stand übernommen.
- Der Designer kann die erzeugte Darstellung mit seinen eigenen Werkzeugen am eigenen Gerät frei verändern und als Diskussionsgrundlage zeigen.
- Der Agent liest die ausdrücklich ausgewählte Designvariante erst auf Entwicklerauftrag über den für den Pilot geprüften MCP-Zugang und arbeitet die vereinbarten Änderungen in den Contract-Entwurf ein. Es gibt keine automatische Rückübernahme; die Designerarbeit bleibt erhalten.
- Eine neue lokale Komponente ist im Prototyp tatsächlich ausführbar, veränderbar und beobachtbar.
- Diese Komponente wird erst im Workshop konkretisiert und über lokale Bindungen integriert; das Workbench-Produkt muss dafür nicht angepasst werden.
- Zwei vereinbarte Hypothesen können ohne fachliche Vorentscheidung ausprobiert und verworfen werden.
- Eine bewusste lokale Abweichung bleibt ihrer ursprünglichen Regel, ihrem experimentellen Status und ihren ausgewählten Fällen zugeordnet.
- Ein Sinneswandel wird als zusammengehörige Änderung an Contract, Code und aufrufendem Screen verarbeitet; verbleibende Abweichungen bleiben sichtbar.
- Das entscheidende Verhalten beider Varianten und nach dem Sinneswandel ist im laufenden Prototyp einschliesslich der im Aufrufer empfangenen Werte und Ereignisse tatsächlich nachgewiesen. Ein offener Kernnachweis zählt nicht als bestandener Pilot.
- Laufendes Bearbeiten erfordert keinen vollständigen Versuchsspeichervorgang. Ein bewusster Sicherungsschritt übernimmt die vorhandenen Angaben und hält bekannte Lücken fest.
- Ein vorheriger Versuchsstand lässt sich wiederherstellen; Feedback bleibt seinem konkreten Fall und Stand zugeordnet.
- Ein zweiter Entwickler kann den übergebenen Stand mit seinen Beispieldaten und Bedienfolgen unabhängig reproduzieren.
- Originalartefakte, Implementierung und Beobachtungen sind nachvollziehbar verbunden.
- Die neue Komponente verwendet die ausdrücklich gewählten Tokens und Bausteine.
- Fachlich wesentliche Regeln werden nicht stillschweigend erfunden.
- Tatsächliche Prüfungen, offene Punkte und unvollständige Übernahmen bleiben erkennbar.
- Eine unabhängige Installation benötigt keine relativen Zugriffe auf das UI-Contracts-Produktrepo.
- Der veröffentlichte Stand lässt sich erneut mit den gebundenen Quellen abrufen.

Die Pilotbewertung erfasst Zeiten bis zum ersten veränderbaren Ablauf und für die weiteren Änderungsschleifen, manuelle Eingriffe, Sicherungsschritte, Unterbrechungen der Exploration, Blocker und fehlgeschlagene Wiederherstellungen beziehungsweise Reproduktionen. Eine vollständige Installation allein ist kein bestandener Workshop-Pilot.

## Vorhandene Grundlage und noch nötiger Ausbau

Vorhanden sind getrennte App-Ordner, ein Angular-Starter, React-Referenzumgebungen, native Testhosts, Contract-Autorenanleitungen sowie portable Bibliotheksexporte mit lesenden Skills. Die jeweiligen Nachweise gelten nur für ihren dokumentierten Umfang.

Noch auszuarbeiten sind insbesondere der portable Autoren-Werkzeugsatz, der Workshop-Skill, die externe Bibliotheksauflösung, die Verbindung zwischen Contract-Bearbeitung und echter Vorschau, die Workshopbedienung, die gewählte Design-Scratchpad-Anbindung mit ausdrücklich ausgelöstem Rückweg sowie die koordinierten Änderungsvorschläge und Übernahmen. Vorhandene editierbare OpenPencil-Ausgaben und Design-Rückweg-Anleitungen bilden Teilgrundlagen; sie belegen noch keine vollständige geräteübergreifende Workshop-Anbindung. Referenzlabore allein belegen diese Arbeitsumgebung ebenfalls noch nicht.

## Weiterführende Grundlagen

- [Anwendungswerkstatt](../apps/README.md)
- [Bibliotheken und Originalartefakte](../libraries/README.md)
- [Bisheriger portabler Export und seine Grenzen](../tools/libraries/EXPORT.md)
- [Bestehende Autorenarbeit](../skills/ui-contracts/references/authoring.md)
- [Vorhandene Design-Rückwege](../skills/ui-contracts/references/reverse-design.md)
- [Bestehende Rollen und Übergaben](../skills/ui-contracts/references/workflow.md)
