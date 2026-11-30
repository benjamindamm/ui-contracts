# Workshop-Pilot

Eine Betragseingabe mit Währungswahl, gebaut mit Angular und echten Spartan-Inputs/-Buttons. Basis ist ausdrücklich die Contractbibliothek **shadcn**. Die aktuellen lokalen Regeln verlangen eine Bestätigung vor dem Währungswechsel; es findet keine Umrechnung statt.

## Lokal starten

Voraussetzungen: Node 24 und npm; für die Schema-Prüfungen zusätzlich `xmllint`. Im Appordner:

```sh
npm ci
npm start
```

Vorschau: <http://127.0.0.1:4210/>. Prüfungen: `npm run build`, `npm run typecheck`, `npm test`. Eigene Paket-/Lockdateien; keine Runtime-Imports aus anderen Repos.

## Aktive Quellen

- `src/`: Angular-UI, lokale CSS-/Tokenadapter und begrenzter SCXML-Interpreter.
- `public/behavior-d2.scxml`: tatsächlich geladener Verhaltenscontract.
- `pilot/developer/contracts/`: lokale Kompositionscontracts und Quellenhashes. Tests prüfen die Gleichheit mit dem ausgelieferten SCXML.
- `pilot/developer/*.test.mjs` und `vendor/scxml/`: aktive Verhaltenstests und lokale Originalschemas.
- `pilot/design/`: native editierbare H1-/D2-Referenzentwürfe und Vorschauen.

Angular 21.2.26 und `@spartan-ng/brain` 1.9.0. `BrnInput` und `BrnButton` sind reale Bibliotheksimporte; der Dialog ist ein nativer Webadapter. Der Interpreter unterstützt nur den dokumentierten flachen Pilotumfang. Fehlende allgemeine SCXML-Konformität wird nicht durch die begrenzten Tests ersetzt.

## OpenPencil gezielt lesen

Eine laufende OpenPencil-App mit Bridge ist Voraussetzung. Der projektlokale, gepinnte Entwicklungsadapter liest ausschliesslich den ausdrücklich benannten Frame:

```sh
node pilot/developer/read-selected.mjs <document-id> <page-id> <frame-id>
```

Die IDs im geöffneten Dokument neu ermitteln. Keine automatische Synchronisierung oder Contractübernahme. Der Adapter ist für die Appvorschau nicht erforderlich.

## Forschungsprotokoll

[Laufprotokoll und Ergebnisse](../../docs/research/runs/2026-11-30-workshop-pilot-01/README.md). Aufträge, Zwischenstände, Screenshots und Rohlogs liegen dort in einem getrennten Archiv. Für normale Apparbeit werden sie nicht benötigt. Historische Quellenorte sind über [Provenienz](pilot/provenance.json) auflösbar.

Im dokumentierten Lauf bestanden Build, Typprüfung, 16 Tests und die isolierte Wiederaufnahme; Fach- und UX-Agenten prüften den Browserstand. Der vollständige Tastaturfall für die native Währungswahl blieb teilweise offen. Keine allgemeine Accessibility-/Produktionsfreigabe; gemeldete Abhängigkeitsfunde sind im Forschungsprotokoll dokumentiert.

Die frühere H1-Vorschau liegt zusätzlich unter `/h1/`. Eine während der Sitzung separat gestartete stabile Vorschau unter <http://127.0.0.1:4211/> ist ein lokaler Prozess, kein dauerhafter Dienst.
