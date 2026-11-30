---
title: Opne spørsmål — samla register
created: 2026-10-05
updated: 2026-11-30
type: vurdering
tags: [apne-sporsmal, adr, governance]
sources:
  - "[[kunnskapsbase/raw/efm-peppol-egovernment-draft/07-opne-sporsmaal]]"
  - "raw/efm-peppol-egovernment-draft/adr/"
  - "[[kunnskapsbase/raw/efm-peppol-egovernment-draft/06b-migrering-dpv]]"
  - "[[kunnskapsbase/raw/efm-peppol-egovernment-draft/03e-dph-maalarkitektur]]"
provenance: digdir-draft
confidence: high
---

# Opne spørsmål — samla register

Tre kjelder til opne spørsmål: (1) kap. 7, (2) uavgjorde ADR-ar, (3) vegval som står opne i brødteksten utan å vere førte i kap. 7. Del 3 er vårt eige uttrekk.

## 1. Kap. 7 i utkastet (per 2026-09-24)
| # | Spørsmål | Rører | Vår merknad |
|---|---|---|---|
| 2 | **Prioritet** i meldingshovudet — trengst ho, og kven sin kø styrer ho (AP inn/ut, eller hj.4 si handsamingskø)? | 4b, 5 | AP-ar vil ikkje forplikte seg til prioritet utan avtalekrav; truleg berre meiningsfullt i hj.4 |
| 3 | **Felles klientbibliotek** for ASiC-E og CMS? | 3, 4 | Sterk tilråding ja — sjå [[kunnskapsbase/vurderingar/radgjevar-observasjonar]] |
| 4 | **Krypteringsalgoritme** — AES-256-CBC i dag; PQC? | 4, 5 | Minst AEAD (GCM); PQC-veg via KEM i CMS |
| 5 | **«På vegne av»** — databehandlar vs avsendarverksemd i SBDH og Maskinporten (consumer/supplier) | 5 | DPI har løyst dette med Altinn-delegering ([[kunnskapsbase/omgrep/dpi-som-presedens]]) |
| 7 | **AS4 og meldingsstorleik** — held grensene, og kva avbøtande tiltak? | 3 | Sjå [[kunnskapsbase/omgrep/transport-og-store-meldingar]] |
| 8 | **Fingeravtrykk-feil og replay** i hj.4 | 4b, 5 | Skjemaet manglar felta replay-vernet treng ([[kunnskapsbase/omgrep/signert-meldingshovud]]) |
| 10 | **DPO direkte mot Altinn Formidling utan IP** — korleis migrere? | 6a | Overgangsgateway-hypotesen ([[kunnskapsbase/omgrep/migrering]]) |
^[kunnskapsbase/raw/efm-peppol-egovernment-draft/07-opne-sporsmaal.md]

**Forsvunne nummer:** #1 (nøkkeldistribusjon → avgjort i ADR 0003), #6 (realisering av statusar → framleis vist til frå 3e og ADR 0007), #9 (meldingskø/status → vist til frå kap. 3). Sjå [[kunnskapsbase/vurderingar/inkonsistensar-i-utkastet]].

## 2. Uavgjorde ADR-ar
| ADR | Spørsmål |
|---|---|
| 0007 *Foreslått* | Innhaldskategoriar i JWT — retning er sett, ikkje formelt avgjort |
| 0011 *Foreslått* | Taushetsbelagt som eigen prosess og/eller dokumenttype i SMP (repoet har allereie `administration-confidential`) |
| ~~0012~~ | *Avgjort 20.10 (D, Maskinporten-token, alle hjørne kan avvise).* Ope for rapporten: kravet må knytast til endepunktet, og scope-vurderinga i 0018 er for snever — sjå [[kunnskapsbase/sporsmal/adr-0017-dpop-og-autorisasjon]] |

## 3. Vegval som står opne i teksten (ikkje i kap. 7)
| Kvar | Spørsmål |
|---|---|
| 6b DPV | Fordeling av DPV Proxy sine oppgåver: Maskinporten ved sending, Altinns AP (hj.3), eller kombinasjon — **må avklarast før DPV kan migrerast** |
| ADR 0002 | **Governance for Altinn som universelt DPV-mottak i SMP** |
| 3e DPH | Sending frå Helsenettet: **push (A) eller poll (B)** |
| 3e DPH | Kvar NHN-oppgåvene ligg: i NHN sitt AP eller i ein komponent etter |
| 6 | Rekkjefølgja DPV / DPF / DPH |
| 6e DPI | Kva som avvik mellom DPI og resten, og om det skal harmoniserast |
| 3 | Om Enhanced Peppol-krav skal gjelde eGovernment-AP-ar |
| ADR 0004 | Overgangsperiode og cache-levetid ved rotasjon av plattformsertifikat |
| ADR 0004 | Er hentemelding (varsel → registrering → E2E) eller mellombels mottakarnøkkel i Altinn eit alternativ for DPV? Ikkje vurdert i ADR-en; sjå [[kunnskapsbase/vurderingar/radgjevar-observasjonar]] O14 |
| ADR 0006 | Skal adressering bak verksemdsnivå skje via kapabilitet, eit styrt rollesett, underenheit eller tredje ledd i ID-en, i staden for mottakaren sine interne verdiar? Sjå [[kunnskapsbase/vurderingar/radgjevar-observasjonar]] O15 |
| ADR 0006 | Bør forhandling (WMP-mønsteret) vurderast, og kvar skal endepunktet publiserast: Peppol-SMP (nettverksendring), AS4-meldingar i domenet eller utanfor Peppol? Sjå [[kunnskapsbase/samanlikningar/forhandling-wmp-og-smp]] |
| ADR 0007 | Skal hovudet delast i ein signert klartekstdel for hj.2/3 og ein kryptert del for hj.4, slik Payment gjer? Hj.4 dekrypterer uansett (ADR 0004). Sjå [[kunnskapsbase/samanlikningar/adr-0005-0007-mot-peppol-payment]] |
| ADR 0013 | Bør eFormidling 2-API-et flyttast til hj.2 i staden for eit nytt API, og kvar skal krypteringa skje? Er behovet for eit felles hj.1↔2-API dokumentert? Sjå [[kunnskapsbase/samanlikningar/adr-0013-eksisterande-api-mot-nytt]] |
| ADR 0005 | Kva dokumenttypar som krev pakke, og når ho kan vere ukryptert |
| ADR 0006 | Feltnamn/verdiformat; kva verdiar Altinn, KS og NHN godtek |
| ADR 0010 | Korleis avsendar kan vite at hj.4 faktisk varslar (berre avtaleheimla). Framlegg: varsling som plikt i kapabiliteten «taushetsbelagt», med sjølvdeklarering ([[kunnskapsbase/omgrep/taushetsbelagt-som-kapabilitet]]) |
| 06c DPF | Føresetnaden «FIKS forblir sentral fellesplattform» er ikkje problematisert |
| (ikkje nemnt) | «Avtalt»-brukarar; sjølvdeklarering. (DPE er avklart: direkte eInnsyn-API, utanfor Peppol.) |

## Relatert
[[kunnskapsbase/adr/adr-register]] · [[kunnskapsbase/vurderingar/radgjevar-observasjonar]] · [[kunnskapsbase/omgrep/migrering]]
