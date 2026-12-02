# Ordnung und Reparaturen · 2. Dezember 2026

Die bestätigten Funktionsprobleme aus dem [Strukturreview](../REPO-ORDER-2026-12-02/README.md) sind repariert: Bibliotheksindizes sind ohne Archiv lesbar, der Kontextguard prüft echte Dateiziele/Anker und der Einstieg erfüllt wieder sein unverändertes Budget.

## Was geordnet wurde

- **Aktuelle Einstiege:** [STATUS](../../../STATUS.md), [TASKS](../../../../TASKS.md) und Forschungsindex trennen heutige Funktionen, laufende App-Arbeit, Konzepte und historische Nachweise. Der frühere Aufgabenstand liegt separat im [Planungsarchiv](../../archive/TASKS-PRE-ORDER-2026-12-02.md); Links wurden angepasst, damalige Zahlen erhalten.
- **Werkzeuge:** [Katalog](../../../../tools/README.md) und neue Teilindizes unterscheiden lesende Entdeckung, aktive Prüfer, Autorenhelfer, Migrationen und historische Runner. Skripte mit bestehenden Aufrufern wurden nicht umbenannt.
- **Archive und Herkunft:** [Katalog](../../../../archives/CATALOG.md) mit [kleinen maschinenlesbaren Einträgen](../../../../archives/catalog.json) erschliesst elf Bestände. Er verlangt weder ZIPs noch Rohdatenlektüre. Figma-Provenienz und Originalinventare bleiben nach Bedarf erreichbar.
- **Historische Links:** Der read-only Resolver findet bekannte Snapshotkontexte und frühere Komponentenpfade. 106 von 184 früher nicht auflösbaren Linkvorkommen erhalten einen Navigationskandidaten; 78 werden ohne gesicherten Kontext nicht neu verknüpft und sind keine neue Pflichtliste für die normale Arbeit. Alle Ergebnisse verlangen weiterhin Quellenhash-/Revisionsprüfung. Kein alter Bericht wurde passend umgeschrieben.
- **Kontexthygiene:** `.ignore` nimmt ausgewählte Rohbelege aus breiten rg-Suchen. Direkter Dateizugriff und gezielte Suche mit `rg --no-ignore` bleiben möglich. Aktive Quellen, Skills, Apps und Kurzberichte bleiben sichtbar.

## Grenzen der Bereinigung

Auf ausdrücklichen Nutzerwunsch wird nicht jeder alte Zwischenstand vollständig aufgehoben. [Die erste nutzungsorientierte Auswahl](../../../../archives/RETENTION.md) entfernt 36 redundante/überholte Dateien mit 9.203.506 Bytes. Für 22 Kopien bleibt bytegleicher Ersatz; bei 14 Zwischenlauf-Details genügt bewusst die originale Ergebniszusammenfassung. Erstfehler, maßgebliche Captures, abschliessende Ergebnisse und aktuelle Contractquellen bleiben erhalten. Die damaligen Urteile und Originalinventare wurden nicht verändert; die betroffenen Vorstufen sind nicht länger als vollständig materialisierte Replays ausgewiesen.

Ignorierte Abhängigkeiten, Exporte und laufende Workshop-App-Dateien wurden nicht entfernt. Ihre Größe ist kein Fehler des Git-Bestands. Archiv-ZIPs liegen weiterhin nur lokal; archivabhängige Cloudtests bleiben ohne diese Nutzdaten blockiert. Kein neuer öffentlicher Speicher, Upload oder History-Rewrite gehört zu dieser Reparatur.

## Nachweise

[Reparaturstatus](resolution-status.json) und [Prüfbelege](verification.json) halten Umsetzung und Grenzen fest. Der Quellstand des Ausgangsreviews bleibt als datierter Ausgangsbefund erhalten.

- **118 Bibliotheksregressionen bestanden**, einschließlich neuer Archiv-/Entdeckungsgegenfälle.
- **14 gemeinsame browserlose Suiten bestanden**; [kompakte Zusammenfassung](common-test-summary.json). Die spätere Retentionserweiterung und Profilbegrenzung des Navigationsresolvers wurden danach gezielt geprüft.
- **23 finale Forschungs-/Policy-/Katalogtests und 12 Kontexttests bestanden.** Sie prüfen auch geänderte Ersatzinhalte, bewusst nur zusammengefasste Detailausgaben und das Verbot einer impliziten example-Zuordnung für aktuelle Dokumente.
- Kontextguard, aktive Navigation, Archivpolicy und Katalog mit elf Einträgen bestehen. `AGENTS.md` hat 1.785 Zeichen bei unverändertem 1.800-Zeichen-Budget; der Skillkern bleibt bei 3.174/3.200. Das sind Dateimessungen, kein tatsächlicher Host-/Tokenkontext.
- Die frühere blockierte Index-Gegenprobe liefert nun `READY`, ohne Dateien anzulegen. Breite rg-Suchen lassen ausgewählte Rohbestände aus; direkter Zugriff und explizites `--no-ignore` funktionieren.
- Keine neuen nicht auflösbaren lokalen Markdown-Dateiziele durch diese Änderungen. Historische Locators sind als solche eingeordnet; externe URLs und alle Anker wurden nicht global validiert.
- Alle vorgefundenen App-/README-Arbeitsdateien und aktiven Bibliotheksdefinitionen bleiben bytegleich. Außer den gelisteten 36 bewusst entfernten Dateien und den dokumentierten Reparaturdateien wurde kein vorgefundener Inhalt verändert. Das ältere TASKS-Dokument ist bis auf Vorwort und angepasste Linkpräfixe erhalten.

Es gab keine neue Browser-, Screenreader-, Simulator-/OS- oder unabhängige Modellabnahme. Alte Zwischenpakete sind nach der bewussten Auswahl nicht vollständig von null rekonstruierbar; ihre früheren Urteile werden dadurch nicht neu als bestanden oder widerlegt ausgegeben.

Kein Commit oder Push in diesem Reparaturauftrag. Grössere Testlogs bleiben lokal statt erneut Rohbelege im Repository zu duplizieren.
