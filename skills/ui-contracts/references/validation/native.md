# Native FIG-/PNG-Prüfung

Vor Ausführung `tools/design-review/README.md` im gewählten Repository lesen. Der exakt gebundene Gegenprüfer bestätigt nur seinen dokumentierten `covered`-Umfang. Tatsächlich gespeicherte Datei zurücklesen, Generatorwerte und Selbstauskunft getrennt halten. Vorhandene Kriterien nicht nach Sichtung der Ergebnisse passend abschwächen.

Eine Stichprobe ist keine Prüfung aller Elemente. Neue Prüflogik an gültigen und fehlerhaften Gegenfällen prüfen. Historische Reviewer nicht im Originalpfad erneut ausführen, wenn sie Belege überschreiben; temporäre Kopie verwenden. Automatische Assertions, manuelle Einordnung und `notChecked` trennen.

Native Editierbarkeit, sichtbare PNG-Darstellung, Quelltreue und Runtime sind verschiedene Aussagen. Für vollständige Komponenten gelten zusätzlich Ablage-/Vorschaupflichten des ausgewählten Bibliotheksprofils. Bei Erstellung die [native Ausgabe](../native-output.md) laden. Beim Abschluss [Gesamtabgleich](../integration-review.md).
