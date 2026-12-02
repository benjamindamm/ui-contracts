# Werkzeuge nach Aufgabe

**Zuerst Aufgabe und Bibliothek wählen.** Der [Skill](../skills/ui-contracts/SKILL.md) lädt den passenden Weg. Diese Übersicht ist ein Katalog, keine Aufforderung, alle Werkzeuge auszuführen.

| Aufgabe | Einstieg | Lebenszyklus / Wirkung |
| --- | --- | --- |
| Bibliothek entdecken, anlegen, exportieren | [libraries](libraries/README.md) | Aktiv; `list/show` lesen nur den Index, `init/export` schreiben neue Ziele |
| Domänen, Teile und Ordner prüfen | [libraries](libraries/README.md) | Aktiv; ausdrücklich ausgewählte Bibliothek, begrenzte Semantik |
| Draftfragen und Rückwege | [completeness](completeness/README.md) | Aktiv; kein automatischer Release |
| UX-Eignung und feste Auswahl | [ux](ux/README.md) | Aktiv; gebundene Profile/Policy, keine allgemeine UX-Bewertung |
| Aktuelle Webfälle | [web](web/README.md) | Aktiv; eigener vorbereiteter Browserlauf erforderlich |
| Native Designausgabe und Vorschau | [openpencil](openpencil/README.md) | Aktiv; editierbare statische Zustände, kein Laufzeitbeweis |
| Native FIG-Datei lesen | [figma-reader](figma-reader/README.md) | Optional; tatsächlicher Datei-/Readerumfang |
| Kurven und Chartgeometrie | [charts](charts/README.md) | Aktiv; berechnete Formen, Grundformen bleiben nativ |
| Fontbindung | [fonts](fonts/README.md) | Aktiv; konkrete Dateien/Hashes, getrennte Darstellung |
| Shadcn-Referenz | [shadcn](shadcn/README.md) | Aktive Prüfer; Autoren-/Migrationshelfer nur mit konkretem Änderungsauftrag |
| Gepinnte erste Autocomplete-Designs | [design-review](design-review/README.md) | Historisches begrenztes Profil; keine aktuelle beliebige Bibliotheksprüfung |
| IP01-Referenz | [validation](validation/README.md) | Historisches Referenzprofil; gespeicherte Belege sind keine frische Browserfreigabe |
| Navigation, Archivpolicy, alte Locators | [research](research/README.md) | Aktiv; Metadaten zuerst, keine automatische Rohdatenlektüre |
| Agenteneinstieg und Handoffs prüfen | [skill-tests](skill-tests/README.md) | Aktiv; lokale Struktur-/Kontextgrenzen, keine Modellgarantie |

`python3 tools/setup.py` richtet die gepinnte lokale Prüflaufzeit ein. `python3 tools/test.py --unit-only --out .runtime/NEUER_ORDNER` führt den ausdrücklich browserlosen Regressionsumfang aus. Vollständige Zielprüfung benötigt ihre eigenen Belege. Quellen-/Exporttests können zusätzlich lokal bereitgestellte Originalarchive verlangen; [Archivpolicy](../archives/README.md).

Vor dem Ausführen eines Skripts mit `author`, `migrate`, `promote`, `pack` oder `capture` seine Schreibwirkung und Eingaben prüfen. Ein Dateiname allein erklärt keine sichere Wiederholung. Historische Skripte nicht am Originalort erneut ausführen, wenn sie Belege überschreiben würden.
