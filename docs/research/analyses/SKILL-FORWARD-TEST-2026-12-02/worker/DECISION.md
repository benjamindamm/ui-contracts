# Komponentenwahl: Personendatenformular

Explizite Bibliothek: `example`. Keine UI erstellt.

| Feld | Empfehlung | Wertevertrag |
|---|---|---|
| Name | Input, `inputType="text"` | Freier String; keine feste Auswahl. |
| Ländervorwahl | SelectWithSearch | Genau ein bereitgestellter Länderschlüssel; sichtbares ausgewähltes Label nicht direkt editierbar; getrennte temporäre Filterquery. |
| Lokale Telefonnummer | Input, `inputType="tel"` | Freier String; `tel` ist keine regionale Telefonnummernvalidierung. |

Für die Vorwahl liefert die frisch ausgeführte native DMN-Policy `SelectWithSearch`, `PASS_LIMITED`, `release:false`, `targetValidationRequired:true`. Tatsächliche Fakten: 30 Optionen, feste Werte erforderlich, separate Query erlaubt, Filterprovider vorhanden, Labelbearbeitung verboten, explizite Suchanforderung unbekannt/null. Die example-Projektregel verlangt über 15 Optionen Suche; sie ist keine universelle UX-Grenze. Select ist `incompatible-search`, die vorhandene Autocomplete-Variante `incompatible-editing`. Ein generischer Komponentenname ersetzt diese konkreten Verträge nicht.

Als gespeicherten Wert den Länderschlüssel (z. B. CA oder US) verwenden, nicht allein +1; Vorwahlen sind nicht eindeutig. Labels und Vorwahl aus der gewählten Option ableiten. Die vorgegebene Reihenfolge CH, DE, FR, danach numerische Vorwahl mit Schlüssel-Tiebreak ist eine Produktvorgabe, keine geografische Ableitung. Der Contract bewahrt die gelieferte Reihenfolge; die fachlich richtige Sortierung wurde nicht eigens ausgeführt/geprüft.

## Quellen und Nachweis

- `../context.json`, Rohdatei SHA-256 `ab4f9ce4953320c7668b8fdbf7394b18d5452556fe49279ed86fc6cb0c8207b2`: Werte und Fakten; ausgewähltes Fixture, keine vollständige Weltdatenbank. Upstream-Metadaten nicht erneut verifiziert.
- `libraries/example/library.json`: explizite Komponenten-/Policybindung.
- `libraries/example/selection-policy.json`, SHA-256 `1d1914862babcbc14f398571e9a2892d4fbe10f1eab8e6d6295f9d9109af61c6`; führende `selection-policy.dmn`, SHA-256 `cb0522c5192c7b4ab43e21b848da4738cd2bdbdd74f2edf0955f90402b78255d`.
- `libraries/example/components/input/{component.json,interface.json,ux.json}`: freie Stringeingabe, text/tel und begrenztes text-input-Profil.
- `libraries/example/components/select-with-search/{component.json,ux.json}`: getrennte Suche, nicht editierbares Wertelabel, supplied-key Commit; führende Domänen durch aktuellen Prüfer verfolgt.
- `selection.json`, SHA-256 `a6af6efcbabca4a359b26a8c32682b33a4e70aef5c37c68a87362ef02764e45c`: frischer vollständiger Prüferbericht, Bibliotheksrevision `9085f376cbec03d78bf12f72ac41238e7d16f4eb50fe93486d6630e97de6c413`, native DMN-Engine 1.12.6. Der Bericht verwendet einen eigenen Kontextdigest; dieser ist nicht der oben genannte Rohdateihash.

## Abgleich und Grenzen

| Bereich | Ergebnis | Umfang / nächster Nachweis |
|---|---|---|
| Fachanforderungen/UX | pass, begrenzt | Aktuelle Policy mit tatsächlichen Fakten nativ ausgewertet; keine optimale UX behauptet. |
| Interface | pass, begrenzt | Aktuelle Quellen-/Typstruktur im registrierten Profil; Input-CEM zusätzlich gelesen. |
| Visual | not-checked | Kein Designauftrag; keine visuelle Zustands-/Layoutabnahme. Referenz-/Tokenaliasprüfungen sind dafür kein Ersatz. |
| Behavior | pass, begrenzt | Vier registrierte Profile verified-limited, native SCXML-Gegenfälle und Quellprüfung; keine allgemeine SCXML-Konformität. |
| Accessibility | not-checked für Ziel | HTML-/Regelstruktur im begrenzten Quellprofil; kein Browser, Screenreader, reale Fokus-/Tastatur-/Scrollabnahme. |
| Integration | not-checked für Ziel | Keine UI erzeugt. Query, aktive Option und Commit müssen im Ziel getrennt bleiben; reales Providerfilterverhalten, IME und Form-Submit prüfen. |

Offen bleiben regionale Nummernvalidierung/Normalisierung, Pflichtfelder, Fehlermeldungsstrategie und fachliche Anforderungen an Namen. Geografische Vorauswahl wird nicht erfunden. Kein Produktionsfreigabenachweis, kein Commit/Push.
