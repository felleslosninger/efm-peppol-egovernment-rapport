---
title: "Ansvar per hjørne — kven gjer kva i firehjørnemodellen"
created: 2026-10-20
updated: 2026-10-20
type: omgrep
tags: [malarkitektur, integritet, kryptering]
sources:
  - "eigen syntese"
provenance: advisory
confidence: medium
---

# Ansvar per hjørne — kven gjer kva i firehjørnemodellen

Formulert av Rune (Slack-diskusjon 20.10.2026 (Randi Eggum, Joachim Hagheim, Rune)). Rådgjevarvurdering.

| Hjørne | Ansvar | Treng å sjå |
|---|---|---|
| C1 Avsendar | Lagar og signerer innhaldet; vel mottakar og prosess | Alt |
| H2 Avsendar-AP | Oppslag og transport på vegner av C1; kan transformere og signere på nytt dersom innhaldet berre er signert | Ytre konvolutt (SBDH) |
| H3 Mottakar-AP | Publiserer kapabilitetane (prosessar, dokumenttypar) til kunden sin (C4); transformerer nyttelast til det C4 har avtalt å ta imot; leverer | Ytre konvolutt; nyttelast berre dersom han skal transformere |
| C4/H4 Mottakar | Opnar det krypterte; intern ruting (indre konvolutt) og prosessering | Alt |

**Reglar:**
- H3 skal aldri utføre oppgåver på vegner av C1 eller H2. Gjer han det, fungerer han i praksis som hjørne 4.
- Hjørne 4 kan per definisjon opne det krypterte vedlegget og dermed den indre konvolutten og nyttelasta.
- **Kryptering stoppar transformasjon; signering gjer det ikkje.** Signert innhald kan transformerast og signerast på nytt med originalen teken vare på som bevis. Kryptert innhald kan berre hj.4 transformere.
- Same struktur i Peppol Payment: ytre konvolutt (ruting mellom AP), indre konvolutt (ruting i hj.4), nyttelast (mottakarsystemet) — [[kunnskapsbase/einingar/peppol-payment]].

Relatert: [[kunnskapsbase/samanlikningar/adr-0005-0007-mot-peppol-payment]] · [[kunnskapsbase/omgrep/prisen-for-ende-til-ende]] · [[kunnskapsbase/omgrep/malarkitektur]]
