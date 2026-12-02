# Versionierte Frameworkstände

Ein Tag wie **`v0.1.0`** bezeichnet den gesamten versionierten Repositorystand. Er ist nicht nach einer Bibliothek, einem Designsystem oder einer Plattform benannt. Die Frameworkversion steht in [`VERSION`](../VERSION).

Bibliotheken haben unabhängig davon ihre eigene `library.json.version`; Komponenten ihre eigene `component.json.version`. Diese Nummern müssen nicht identisch sein. Das Manifest eines Frameworkreleases bindet die enthaltenen Bibliotheksstände mit Versionen, Komponentenstatus und Dateihashes.

| Frameworkversion / Git-Tag | Umfang und Grenzen | Manifest |
| --- | --- | --- |
| `v0.1.0` | [Erster versionierter Stand mit geprüfter Shadcn-Referenz](v0.1.0.md) | [Versionen und SHA-256-Dateiindex](v0.1.0.json) |

## Konvention für weitere Releases

1. Änderungen und betroffene Bibliotheks-/Komponentenversionen festlegen. Historische Nachweise bleiben an ihre geprüften Quellen gebunden.
2. Relevante Prüfungen ausführen, Release-Notiz und neues Manifest erstellen. `VERSION` und Notiz verwenden dieselbe Frameworkversion.
3. Ausschließlich die vorgesehenen Änderungen committen. Einen annotierten, noch nicht vorhandenen Tag `v<Version>` auf diesen Commit setzen und Commit sowie Tag veröffentlichen. Bestehende Release-Tags nicht verschieben.

Ein veröffentlichter Versionsstand ist keine allgemeine Produktionsfreigabe. `release:false` in fachlichen Prüfberichten bezeichnet deren begrenzte Aussage, nicht die Existenz des Git-Releases. Ignorierte lokale Archive, Caches und uncommittete Arbeit sind nicht Teil eines Tags.
