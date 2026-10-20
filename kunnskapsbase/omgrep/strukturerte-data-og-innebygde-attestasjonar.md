---
title: "Strukturerte data og innebygde attestasjonar"
created: 2026-10-20
updated: 2026-10-20
type: omgrep
tags: [meldingsformat, tillitstenester, rapport]
sources:
  - "eigen syntese"
provenance: advisory
confidence: medium
---

# Strukturerte data og innebygde attestasjonar

To generelle innspel frå Rune (Slack-diskusjon 20.10.2026 (Randi Eggum, Joachim Hagheim, Rune)):

1. **Bli kvitt PDF-ar.** Det bør vere eit uttalt mål. Digital transformasjon skjer med strukturerte data, ikkje digitaliserte A4-ark. Jf. «asicEntryPoint = bilde.pdf» i arbeidsutkastet: ein ASiC med berre ein PDF er dagens normaltilfelle, men bør ikkje vere målbiletet.
2. **Verifiserbare fakta inne i nyttelasta.** Små, verifiserbare attestasjonar (Verifiable Credentials) kan byggjast inn i strukturerte data. Døme: kontonummeret i ein faktura kan verifiserast mot attestasjonen frå banken som har utferda han. Mottakaren kan då stole på faktumet utan å stole på avsendaren eller transportkjeda.

**Kopling:** attestasjonar er same verktøy som i EUBW ([[kunnskapsbase/einingar/ebw]]) og som «approved supplier» for autorisasjon ([[kunnskapsbase/sporsmal/adr-0017-dpop-og-autorisasjon]]). Det styrkjer stafettpinnen: det som blir overlevert, er ansvar *og* verifiserbare fakta ([[kunnskapsbase/omgrep/meldingsutveksling-som-overlevering]]).
