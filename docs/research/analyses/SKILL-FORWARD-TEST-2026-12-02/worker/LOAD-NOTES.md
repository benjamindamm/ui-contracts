# Ladeprotokoll und Grenzen

Alle ins Modell ausgegebenen Dateiinhalte kamen über den instrumentierten Leser; dessen `reads.jsonl` enthält Abschnitte, Zwecke und Hashes. Keine fremden Berichte, Runs oder Lieferungen gelesen.

- AGENTS.md und task.json: Auftrag, Schreibgrenzen und Abnahme.
- Installierter Skill `/Users/kcnpxcp/.codex/skills/ui-contracts/SKILL.md`, UX-Einstieg, Abschlussabgleich: genau ein Auswahlworkflow und begrenzte Aussagepflichten. Keine Rollenkarte, da kein Rollenauftrag.
- context.json: 30 feste Werte, Query-/Labelanforderung, Provider, Produktreihenfolge und Datenbegrenzung.
- library.json und selection-policy.json/DMN: explizite Bibliothek, aktive Kandidaten, gesetzte Suchschwelle und Originalentscheidung.
- Input component/interface/ux: Name und lokale Nummer als freie Strings, text/tel, keine Nummernvalidierung.
- SelectWithSearch component/ux: separate Query, nicht editierbarer gewählter Wert, Schlüsselbindung.
- tools/ux/README.md in zwei Abschnitten und choose.py --help: tatsächlicher Aufruf, Profilumfang und Berichtoptionen.
- Frischer eigener selection.json nur Zeilen 1–100 und 1210–1328: Gesamtstatus, Quellbindung, tatsächliche Policyinputs, Kandidatenbefunde und Engine. Die ganze Belegdatei wurde nicht vorsorglich eingelesen.

Ein Voll-Leseversuch von tools/ux/README.md wurde wegen >7000 Zeichen vom Leser abgewiesen (Exit 2, kein Dateiinhalt ausgegeben); anschliessend abschnittsweise erfolgreich. Der erste Berichtsaufruf mit --output wurde nach technischer Prüfung des Pfades abgewiesen: worker liegt unter einem geschützten historischen Verzeichnis. Die dokumentierte --details-Standardausgabe wurde im nächsten vollständigen Prüflauf direkt in worker/selection.json gespeichert. Kein Prüfer geändert, keine Datei ausserhalb worker durch mich erstellt; temporäre interne Prüferlaufzeit ist technische Toolarbeit.

Unnötig im Nachhinein: die ersten 100 Zeilen des eigenen Berichts enthalten mehr Referenzdetails als für die Wahl nötig; der operative README-Einstieg enthält Einrichtungs-/Regressionshinweise, obwohl die Laufzeit bereits vorhanden war. Kein historischer Leitlinienlink verfolgt.

Technische Toolreads sind nicht Modellreads: choose.py verfolgt intern Schemas, CEM, HTML/ARIA, SCXML, Tokens und Komponenten (auch Overlay/ScrollArea) und führt native Fälle aus. Diese Inhalte wurden nicht einzeln in den Modellkontext geladen; deren Pfade/Hashes und Prüferbefunde stehen im Bericht. Keine manuelle Quellprüfung aller Fälle behauptet.

Nicht geprüft: Browser/DOM, reale Fokus-/Scroll-/IME-/AX-Bedienung, vollständige Welt-/Telefonmetadaten, geografische Ableitung, regionale Nummernregeln, visueller Zielzustand, Produktionsintegration. Keine neuen/migrierten Komponenten; Layoutprüfung dafür nicht einschlägig.

Host-/Toolkontexte wurden nicht gemessen: System-/Entwickleranweisungen, Toolbeschreibungen, Laufzeit-Caches, Eltern-/Kindübergabe und mögliche bereits bereitgestellte Kontextteile erscheinen nicht als Dateireads im instrumentierten Protokoll. Das Protokoll misst nur die über diesen Leser ausgegebenen Dateiausschnitte, keine gesamten tatsächlichen Eingabe-/Cachetokens und keine kausale Minimalität des Kontextes.
