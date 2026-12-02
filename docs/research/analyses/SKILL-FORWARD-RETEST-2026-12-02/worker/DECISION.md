# Entscheidung · Bibliothek example

Für den Namen: **Input** mit `inputType="text"`. Für die lokale Telefonnummer: **Input** mit `inputType="tel"`. Beide sind freie Stringeingaben; die Telefonnummer ist kein Zahlenfeld und kein Listenschlüssel. Die Schnittstelle erlaubt beide Typen und liefert `value-change` mit einem String. Fachliche Namensregeln und Telefonnummernvalidierung sind damit nicht bewiesen.

Für die Ländervorwahl: **SelectWithSearch**. Gespeichert wird der gelistete Länderschlüssel (z. B. `CH`), das Label bleibt nicht editierbar; eine separate temporäre Filterquery ist erlaubt und kein gespeicherter Wert. Das passt zur bereitgestellten Filterprovider-Fähigkeit. `+1` allein ist kein eindeutiger Länderwert: CA und US sind getrennte Schlüssel.

Der frische Prüflauf meldet `PASS_LIMITED`, `choice=SelectWithSearch`, `release=false`, `targetValidationRequired=true`. Für die 30 tatsächlichen Optionen wertet die example-Policy `searchRequiredAbove=15` aus: Select ist `incompatible-search`, SelectWithSearch `eligible`, die vorhandene Autocomplete-Variante `incompatible-editing`. Dies ist eine Projektpolicy, keine universelle UX-Grenze. `searchExplicitlyRequired=null` bleibt als unbekannte Produktvorgabe erhalten; der Suchbedarf stammt hier aus der Policy.

## Quellen und ausgeführte Prüfung

- Auftrag/Kontext: `docs/research/analyses/SKILL-FORWARD-RETEST-2026-12-02/context.json`, SHA-256 `ab4f9ce4953320c7668b8fdbf7394b18d5452556fe49279ed86fc6cb0c8207b2`.
- Bibliotheksbindung: `libraries/example/library.json`, SHA-256 `845a50cf052bfa2f7c9e2110c80c28de91b75e6276282e8ac0f8560c49012f32`.
- Policy: `libraries/example/selection-policy.json`, SHA-256 `1d1914862babcbc14f398571e9a2892d4fbe10f1eab8e6d6295f9d9109af61c6`; DMN SHA-256 `cb0522c5192c7b4ab43e21b848da4738cd2bdbdd74f2edf0955f90402b78255d`. Diese Bindungen und Ergebnisse wurden aus der aktuellen Konsolenprojektion gelesen, nicht durch manuelles Einlesen der DMN geprüft.
- Input-CEM: `libraries/example/components/input/interface.json`, SHA-256 `397e7a94050416f0753400b878eb3d720a90c68eb44b40529c1f0712016666d6`.
- SelectWithSearch-Fähigkeiten: `libraries/example/components/select-with-search/ux.json`, SHA-256 `033f301825c777219643b157b313dca04e57fd95b92d8b1112e25e46678e384c`; `listed-keys`, nicht editierbares Wertelabel, separate Filterquery, `reject-commit`, Erhalt der gelieferten Reihenfolge. Die Komponentenanatomie bestätigt diese Trennung.
- Ausgeführt: `tools/ux/choose.py` über die vorhandene Projektlaufzeit; Exitcode 0. Originalkonsole: `selection-summary.json` (SHA-256 `da493d2531b2951abc76921daeb7b11d1943a7b9155ee5c6228facc241bf5d8c`). Vollbericht: `selection.json` (SHA-256 `5bd8a4e0ce9a8cf67aa8b9b59d0347ab3f24cf01ff8379820f2ebef2b306c1a7`). Der Prüfer meldet aktuelle Quell-/native Contractnachweise für Input, Select, SelectWithSearch und Autocomplete jeweils `verified-limited`.

## Abdeckung und Grenzen

| Bereich | Ergebnis im vereinbarten Umfang |
| --- | --- |
| Fachanforderungen/UX | pass: begrenzte Policyauswahl für feste Länderschlüssel; freie Name/Telefon-Eingaben anhand Input-CEM |
| Interface | pass: begrenzter Prüfernachweis; Input-Typen zusätzlich direkt gelesen |
| Behavior | pass: begrenzter registrierter Contractnachweis laut frischem Prüfer; keine Browserbeobachtung |
| Accessibility | not-checked im Ziel: kein realer AX-/Assistenznachweis; Quellnachweis des Prüfers ersetzt diesen nicht |
| Visual | not-checked: keine UI erzeugt, keine visuellen Zustände geprüft |
| Integration | not-checked im Ziel: Provider, Commitpayload, Fokus, Scrollen, Tastatur, Abbruch und Fehlerpfade müssen an der Umsetzung geprüft werden |

Die Reihenfolge ist eine gelieferte Produktpräferenz: CH, DE, FR, danach numerische Vorwahl aufsteigend und bei Gleichstand Länderschlüssel. Keine Geolokation ableiten und keine Standardauswahl erfinden. Der Controlvertrag erhält die angelieferte Reihenfolge; ihre konkrete Aufbereitung wurde nicht implementiert oder separat getestet. Die 30 Einträge sind keine vollständige Weltliste. Upstream-Metadaten, Aktualität, Länderabdeckung, nationale Nummernregeln und Normalisierung wurden nicht extern verifiziert. Es gibt keine UI-/Produktionsfreigabe.
