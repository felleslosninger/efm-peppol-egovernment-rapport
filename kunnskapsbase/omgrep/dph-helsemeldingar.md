---
title: DPH — helsemeldingar via Norsk helsenett
created: 2026-10-05
updated: 2026-10-05
type: omgrep
tags: [dph, adressering, personvern, migrering]
sources:
  - "[[kunnskapsbase/raw/efm-peppol-egovernment-draft/03e-dph-maalarkitektur]]"
  - "[[kunnskapsbase/raw/efm-peppol-egovernment-draft/06d-migrering-dph]]"
  - "[[kunnskapsbase/raw/efm-peppol-egovernment-draft/03a-meldingsflyt]]"
  - "[[kunnskapsbase/raw/efm-peppol-meldingsformat/eGoverment/processes/helse/README]]"
provenance: digdir-draft
confidence: medium
---

# DPH — helsemeldingar

DPH sender **dialogmeldingar** til fastlegar og anna helsepersonell via NHN, levert direkte i **EPJ**. I dag i **beta, berre testmiljø**. Adressering: `fastlege-for:<fnr>` (oppslag i Fastlegeregisteret) eller `HER-id:<id>` (Adresseregisteret). Dagens løp: IP → Service Registry → **NHN-adapter (DPoP)** → MSH-API/HelseID → EPJ. Repo: `felleslosninger/efm-nhn-adapter`. ^[kunnskapsbase/raw/efm-peppol-egovernment-draft/06d-migrering-dph.md]

## Målarkitektur (kap. 3e)
1. Fagsystem gjer **eitt oppslag mot SR-light** med prosess, dokumenttype og HER-id/fnr → får **NHN sin deltakar-ID + NHN sitt krypteringssertifikat**.
2. Fagsystem signerer og krypterer sjølv, leverer til eige AP.
3. AP slår opp NHN i SML/SMP, sender AS4 til **NHN sitt AP (hj.3)**.
4. På NHN-sida (AP eller komponent etter): dekryptere/verifisere → Fastlegeregisteret (fnr → fastlege sin HER-id) → Folkeregisteret (namn) → Adresseregisteret (organisasjon sin HER-id) → MSH-API.
Med HER-id fell steg 2–3 i lista bort. HER-id/fnr ligg som **finkorna adressering** i JWT-en. ^[kunnskapsbase/raw/efm-peppol-egovernment-draft/03e-dph-maalarkitektur.md]

![[DPH.png]]

**Andre vurderte adresseringsalternativ:** Digdir-komponent som omset HER-id/fnr til orgnr før sending · NHN-oppslags-API for avsendar · **HER-id som Peppol-deltakar-ID** via eige identifikatorskjema (krev registrert skjema + kvar HER-id i SMP).

## Sending frå Helsenettet (NHN som avsendar)
Adapter må finne mottakar sitt orgnr frå HER-id. **Ikkje avgjort:** A — NHN pushar meldinga til adapteren; B — adapteren pollar på HER-id-ar frå Adresseregisteret.

## Identifikatorar (utkast, «sterkt work in progress»)
Prosess `urn:fdc:digdir.no:2026:egovernment:health-exchange:1.0`; dokumenttypar `health-message`, `health-dialogue`, `message-status`.

> [!note] Rådgjevar
> - **Fnr i klartekst** i JWT-en er synleg for avsendaren sitt kommersielle AP (hj.2). Sjå framlegget om kryptert `internalAddress` i [[kunnskapsbase/omgrep/finkorna-adressering]].
> - Uavklart **personvern-/heimelsgrunnlag**: kven er behandlingsansvarleg for oppslaga NHN gjer i FREG/FLR på vegner av avsendar, og kva tilgang NHN sitt AP treng til Helsenettet.
> - Alternativet «HER-id som Peppol-ID» ligg nær det generelle spørsmålet om identifikatorstyring (Peppol styrer syntaks og skjema, ikkje kva verdien representerer). Sjå [[kunnskapsbase/vurderingar/radgjevar-observasjonar]].

## Relatert
[[kunnskapsbase/omgrep/migrering]] · [[kunnskapsbase/omgrep/sr-light-og-dpv-fallback]] · [[kunnskapsbase/omgrep/kryptering-og-nokkeldistribusjon]]
