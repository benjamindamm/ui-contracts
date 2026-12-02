---
name: ui-contracts
description: UI-Komponenten als CEM-, DTCG/CSS-, SCXML- und HTML/ARIA-Contracts erstellen, bearbeiten, aus Design/Code ableiten und begrenzt prüfen; auch für UX-Eignung und Komponentenwahl anhand einer ausdrücklich gewählten Contractbibliothek. Nicht für beliebige App-Implementierung oder allgemeine Konformitätszertifizierung.
---

# UI Contracts

Bibliothek, Komponente und Ziel ausdrücklich wählen; kein implizites `example`. Bei Rollenauftrag zuerst nur Auftrag und eigene Karte unter `references/roles/` lesen. Sonst genau einen Arbeitsweg wählen; verlinkte Details erst bei Bedarf laden.

| Auftrag | Einstieg |
| --- | --- |
| Contracts erstellen/ändern | [Autorenarbeit](references/authoring.md) |
| Native Designs erzeugen | [Designausgabe](references/forward-design.md) |
| Prüfen oder Reparatur belegen | [Prüfauswahl](references/validation.md) |
| UX-Eignung / Komponentenwahl | [UX](references/ux.md) |
| Design/Code zurückführen | [Rückweg](references/reverse.md) |
| Mehrstufige Arbeit planen | [Workflow](references/workflow.md) |
| Explizite Reproduktionsstudie | [Reproduktion](references/reproducibility.md) |

CEM, DTCG/CSS, SCXML und HTML/ARIA bleiben führend und getrennt. Originalregeln, Ableitungen, Annahmen und Beobachtungen unterscheiden. Identitäten, Ownership, Typen und Einheiten erhalten. Nötige Quellen/Übergaben mit Pfad und Hash nachladen; grosse Daten bleiben in Dateien. Dieser Skill autorisiert keine zusätzlichen Agenten.

Beim Abschluss den [Gesamtabgleich](references/integration-review.md) laden. Nur ausgeführte Prüfungen berichten; Teil-Pässe, `HANDOFF_READY` und statische Designs sind keine Gesamt-/Runtimefreigabe. Lücken bleiben sichtbar. Historische Quellen/Läufe bewahren; Fehler mit Beleg, Ursache, Reparatur und Regression in `docs/skills/ISSUES.md` festhalten. Commit, Push und Veröffentlichung brauchen Nutzerauftrag.
