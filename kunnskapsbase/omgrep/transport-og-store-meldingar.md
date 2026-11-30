---
title: Transport (AS4) og store meldingar
created: 2026-10-05
updated: 2026-11-30
type: omgrep
tags: [transport, peppol, presedens, apne-sporsmal]
sources:
  - "[[kunnskapsbase/raw/efm-peppol-egovernment-draft/03-maalarkitektur]]"
  - "[[kunnskapsbase/raw/efm-peppol-egovernment-draft/07-opne-sporsmaal]]"
provenance: digdir-draft
confidence: high
---

# Transport (AS4) og store meldingar

AS4 (OASIS ebMS3/AS4 over SOAP) er ein **push-modell**: hj.2 sender heile meldinga med dokumentpakka som vedlegg, synkront til hj.3. Modellen er laga for små forretningsdokument (faktura). AS4 har **ingen innebygd strøyming eller oppstykking**; storleiken vert i praksis avgrensa av kva AP-ane toler (~10 MB er ei vanleg praktisk grense). ^[kunnskapsbase/raw/efm-peppol-egovernment-draft/03-maalarkitektur.md]

## Grenser i dag
DPO 1 GB (begge på eFormidling 2, elles 75 MB) · DPV 250 MB · DPF 1 GB · DPI 50 MB · DPH 18 MB. Vesentleg høgare enn vanleg i Peppol.

## Faktisk storleik — DPO, 12 mnd. til juli 2026 (Altinn-tal)
| Storleik | Tal | Del | Totalt |
|---|---|---|---|
| 0–100 kB | 1 293 660 | 94,41 % | 4,2 GB |
| 100 kB–1 MB | 54 861 | 4,00 % | 16 GB |
| 1–10 MB | 15 112 | 1,10 % | 50 GB |
| 10–100 MB | 6 277 | 0,46 % | 186 GB |
| 100 MB+ | 403 | 0,03 % | 61 GB |

- **99,5 % under 10 MB.** Halen (~6 700/år over 10 MB) står for **brorparten av volumet** (~247 av ~317 GB).
- DPV: typisk ≤ 100 kB; ~99,7 % under 10 MB; «stort» frå 100 MB.

> [!tip] 08.10: test av store filer
> Ein modifisert Oxalis-NG 1.5.0 med full strøyming handterte 8 samtidige overføringar på 500 MB og nyttelast opptil 1 GB. Minnebruken er ei implementasjonsgrense, ikkje ei AS4-grense. Att står diskplass, tidsavbrot, om andre AP-ar tåler det, og krav i avtaleverket (opent #7). ^[kunnskapsbase/raw/efm-peppol-egovernment-draft/07-opne-sporsmaal.md]
>
> **Rådgjevarsyn (Rune, 12.10):** Fokuser på reelle og ønskte bruksmønster. Meldingsutveksling eignar seg dårleg for store filer; store vedlegg høyrer heime i lenkje eller ekstern lagring. Talgrunnlaget støttar det: 94 % av DPO-meldingane er under 100 kB, og 89–94 % av DPV-meldingane under 1 MB (Altinn 3, feb.–sep. 2026).

## Enhanced Peppol som norsk presedens
DFØ og Bits AS har ein utvida profil for ISO 20022-betalingsmeldingar (Payment-domenet): AP skal handtere **opptil 2 GB**, 99,5 % oppetid 24/7, timeout ≥ 60 s, ≥ 3 leveringsforsøk innan 2 t, teknisk kvittering innan 2 s, undersøking etter 30 min utan kvittering, maks 6 t datatap, hendingar svart innan 4 t. Om tilsvarande krav skal gjelde eGovernment er **ope (spm. #7)**.

## Avgjort i utkastet 26.–30.11.2026
- **ADR 0019 (avgjort 23.10):** aksesspunkta må støtte meldingar opptil **1 GB**, med krav i avtaleverket. Meldingar bør vere små og strukturerte. Grunngiving: éin transport, testen viser at det er mogleg, dekkjer dagens grenser i DPO og DPF, og Enhanced Peppol (2 GB) er presedens. ^[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/0019-handtering-av-store-meldingar.md]
- **ADR 0037 (avgjort 30.11):** **ingen eksterne vedlegg** i overgangen; alle vedlegg ligg i dokumentpakka. Alternativa B–E står att som grunnlag om det blir aktuelt seinare. ^[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/0037-eksterne-vedlegg-til-forretningsmeldinga.md]
- **Rapporten (advisory):** forsvarleg val for overgangen. Tilrådd grense rundt 50 MB og oppfølging av avsendarar står ved lag. Kravet om 1 GB går ut over standard Peppol og er eit nasjonalt domenekrav. Referansemønsteret er retninga på sikt (rapporten 1.3, vedlegg B).

## Avbøtande tiltak nemnde i kjelda
Enhanced-krav i avtaleverket · chunking · ekstern dokumentlagring.

> [!note] Rådgjevar
> - **Avveging:** strenge storleikskrav for alle eGovernment-AP-ar (Enhanced) vil snevre inn ein allereie tynn AP-marknad for å tene 0,5 % av meldingane. Alternativ: ein **tilleggskapabilitet** (eigen prosess/dokumenttype eller SMP-attributt for «stor melding») som berre nokre AP-ar tilbyr, eller **referanse til ekstern lagring** (ASiC-E med peikar + digest i signert hovud), slik at grunnprofilen held seg «vanleg Peppol».
> - Ekstern lagring flyttar problemet til tilgangsstyring og levetid for lagringa — men gjer at E2E-krypteringa og fingeravtrykket i JWT kan bestå.
> - Spør Digdir kva meldingar som utgjer halen (kven sender, kva prosess) — truleg få avsendarar, som kan få ei målretta løysing.

## Relatert
[[kunnskapsbase/omgrep/malarkitektur]] · [[kunnskapsbase/vurderingar/opne-sporsmal]] · [[kunnskapsbase/omgrep/peppol-egovernment-domenet]]
