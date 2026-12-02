# Aktuelle Webprofile

Für die vier aktuell unterstützten Profile gibt es zusätzlich den gezielt ladbaren Repository-Einstieg `tools/web/README.md`: `tools/web/prepare.py --library ID --out NEUER_ORDNER`, `serve.py`, fünf BrowserOS-Skripte und `tools/test.py --browser-run LAUF --out NEUER_ORDNER`. Er erzeugt eigene aktuelle Quellenbindungen und prüft reale Events, Fokus und Scrollgeometrie. Er erweitert **nicht** das historische IP01-Referenzprofil oder `validate --library`; beliebige neue Komponenten bleiben ausserhalb seiner Abdeckung. Neue native Profile und Browseradapter benötigen eigene konkrete Gegenfälle.



Vor Ausführung `tools/web/README.md` im gewählten Repository lesen. BrowserOS neo ist der unterstützte reale Browserweg; fehlt er oder ein passender Adapter, bleibt dieser Nachweis blockiert. Keine alten Captures umbenennen oder Quell-/Zeitbindungen lockern. Nach relevanter Reparatur frische Messung erzeugen. Tatsächliche Events, Fokus, Scrollen und Accessibility-Zustände getrennt dokumentieren; keine pauschale Assistenzfreigabe.

Das historische IP01-Referenzpaket hat einen [eigenen Prüfweg](historical-web.md); nicht automatisch laden.
