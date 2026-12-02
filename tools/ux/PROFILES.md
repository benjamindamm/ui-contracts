# Prüfprofile und Aussagegrenzen

Nur bei Profil-/Statusfragen lesen. Operativer Start: [README](README.md).

| Status je Komponente | Bedeutung für die Auswahl |
| --- | --- |
| `declared` | Fachliche Behauptung vorhanden; kein passendes ausgeführtes Profil. Nicht als nachgewiesen eligible verwenden. |
| `unverified` | Profil unbekannt oder notwendiges Werkzeug fehlt. Keine harte Erfüllung ableiten. |
| `invalid` | Quellen/Schema/Profil widersprechen sich oder tatsächliche Contractfälle schlagen fehl. Auswahl stoppt mit FAIL. |
| `verified-limited` | Aktuelle CEM-/HTML-Struktur und die im Profil unterstützten TypeScript-Signaturen passen; die tatsächlich ausgeführten SCXML-Gegenfälle bestehen. Gilt ausschliesslich für diesen Quellenstand und Prüfumfang. |

### Unterstützte Profile

- `single-select/1`: ein fester Schlüssel, native Select-Struktur, Mitgliedschaft, Disabled, kontrollierte Updates und Ereignisse.
- `separate-search-select/1`: zusätzlich getrennte Query, Filterbezug, aktive Option ohne Commit und Escape. Die native SCXML-Logik wird ausgeführt; ein erzeugter Browserfilter ist damit noch nicht geprüft.
- `text-input/1`: Stringerhalt, ReadOnly/Disabled, kontrollierte Updates und tatsächliches Input-Ereignis.
- `composed-autocomplete/1`: frische verschachtelte Overlay-/ScrollArea-Instanzen, echte Provider-/Commitereignisse, Isolierung, Requestidentität, deaktivierte Hostschlüssel und Providerdaten-Gate. Die native MEASURED-Antwort ist synthetisch; reale Scrollgeometrie wird separat im [Weblauf](../web/README.md) geprüft.
- `declared-only`: bewusste, nicht automatisch bestätigte Fähigkeitsbeschreibung ohne native Freigabe.

`interactionIntent` bleibt eine fachlich gesetzte Zweckzuordnung. Sie wird nicht als durch Runtimefälle bewiesen aufgelistet. Keine automatische Ableitung aus Componentnamen. Ein gefälschter Status in `verification` wird vom Schema abgewiesen; gespeicherte Pass-Receipts werden für neue Entscheidungen nicht als Eingabe übernommen. Der Checker prüft jeweils neu.

**Grenze:** endlich viele Contractfälle und statische Strukturprüfung sind kein formaler Beweis beliebiger ECMAScriptprogramme. Browseradapter, Fokus/Scrollen, reale IME, Accessibility und Produktion benötigen ihre eigenen Nachweise. `release:false` und `targetValidationRequired:true` bleiben sichtbar.
