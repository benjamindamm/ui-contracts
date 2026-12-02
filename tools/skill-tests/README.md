# Agentenregeln und Übergaben prüfen

**Technische Unterstützung für kleine Kontexte und nachvollziehbare Lieferungen.** Diese Tests prüfen kein Modell und garantieren nicht, dass ein Agent Regeln befolgt.

| Teil | Umfang |
| --- | --- |
| `ui-contracts/check_entrypoints.py` | Gemeinsame Einstiegspfade, Markdown-Anker und vereinbarte Zeichenbudgets |
| `ui-contracts/context_guard.py` | Skillkern, Rollen, interne Detailverweise und deklarierte kumulative Ladewege; kein tatsächlicher System-/Toolprompt |
| `ui-contracts/test_context.py` | Positive und negative Kontext-/Routingfälle |
| `ui-contracts/test_handoffs.py` | Quellen-/Hash-/Auftragsbeziehungen mit temporären Fixtures |
| `ui-contracts/test_skill.py` | Vor Aufruf Existenz und jeweiligen historischen/aktuellen Umfang prüfen |

Aktueller kleiner Kontextcheck:

```sh
python3 tools/skill-tests/ui-contracts/context_guard.py \
  --repo . --skill skills/ui-contracts --output .runtime/NEUER_KONTEXTCHECK.json
python3 -m unittest discover -s tools/skill-tests/ui-contracts -p test_context.py
```

Mitgelieferte alte JSON-Receipts sind datierte Belege. Für einen neuen Auftrag neue Ausgaben erzeugen; keinen alten Pass übernehmen. Historische Prüfer können an frühere Quellenrevisionen gebunden sein und blockieren dann zu Recht. [Skill-Arbeitswege](../../docs/skills/README.md) · [Gesamtabgleich](../../skills/ui-contracts/references/integration-review.md).

Die aktuellen Arbeitskarten und typischen skillinternen Ladephasen sind in `skills/ui-contracts/assets/context-routes.json` gebunden. Der Guard prüft Pfade und Zeichenbudgets auch hinter dem Einstieg. Aufträge, Fachartefakte, Host-/Toolprompts und optional nachgeladene Details sind damit nicht als gemessen ausgewiesen.
