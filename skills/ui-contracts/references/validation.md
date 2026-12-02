# Prüfauswahl

Repository, Bibliothek/Ziel, Quellrevision und geforderten Umfang festlegen. Nur die passende Karte laden:

| Prüfgegenstand | Karte |
| --- | --- |
| Aktuelle Bibliothekscontracts / Ablage | [Bibliothek](validation/library.md) |
| Gespeicherte FIG und Vorschau | [Natives Design](validation/native.md) |
| Reale Events, Fokus, Scrollen, AX | [Aktueller Browser](validation/web.md) |
| Einzelne Originalformate oder historisches Referenzpaket | [Helper](validation/helper.md) |
| UX-Eignung / Auswahlregeln | [UX](ux.md) |
| Lücken eines Draftimports | [Vollständigkeit](completeness.md) |

Erst Standards/Schemas und Referenzen, dann betroffene Bindungen/Ownership, zuletzt tatsächlich benötigte Zielmessungen. Keine vollständige Erfolgskette vorsorglich laden oder für eine ausdrücklich begrenzte Teilprüfung behaupten.

Fehlende erforderliche Laufzeit/Prüfer blockieren den betroffenen Nachweis. Kandidaten reparieren, danach betroffene Prüfungen wiederholen. Originalschemas, Kriterien und Quell-/Zeitbindungen nicht passend lockern; Prüferfehler brauchen eigenen Gegenfall und neue Revision.

Ergebnis mit Quellen-/Artefaktpfaden und Hashes, ausgeführten Prüfungen, Belegen, Fehlern, Blockern und ungeprüften Teilen liefern. Exitcode allein genügt nicht. Bei `contracts.py`: 0 begrenzt bestanden, 1 Fehler, 2 blockiert. Ein Draft darf als Draft übergeben werden. Zum Abschluss [Gesamtabgleich](integration-review.md); weder Teil-Pässe noch Designbilder sind eine allgemeine Freigabe.
