---
title: "Endringar i Digdir-utkastet 08.10 → 26.11.2026 (ADR 0019–0037)"
created: 2026-11-30
updated: 2026-11-30
type: samanlikning
tags: [analyse, adr, kjelde, kryptering, autorisasjon, transport, migrering, status]
sources:
  - "[[kunnskapsbase/raw/efm-peppol-egovernment-draft/index]]"
  - "[[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/index]]"
  - "[[kunnskapsbase/raw/efm-peppol-egovernment-draft/artefact-register]]"
  - "[[kunnskapsbase/raw/efm-peppol-egovernment-draft/07-opne-sporsmaal]]"
  - "[[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/0019-handtering-av-store-meldingar]]"
  - "[[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/0023-transportstatusar]]"
  - "[[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/0025-felles-bibliotek-for-asic-e-og-cms]]"
  - "[[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/0026-kva-som-avgjer-om-ei-melding-blir-kryptert]]"
provenance: advisory
confidence: high
---

# Endringar i utkastet 08.10 → 26.11.2026

> [!info] Kjelde
> Utkastet blei henta på nytt 2026-11-30 (sist oppdatert 2026-11-26 12:19 UTC, 62 sider, ADR 0001–0037). Heile utkastet er no på **nynorsk**, og mange filnamn er endra. **Oppdatering 2026-11-30 10:00 UTC:** ADR 0037 avgjort (A); tilvisingar til 0037 i ADR 0019 og kap. 3. Raw-filene er oppdaterte på staden (førre versjon i git-historikken). Førre versjon ligg i `raw/_arkiv/efm-peppol-egovernment-draft-2026-10-08/`. Lenkjene i wiki-sidene er flytte til dei nye filene; sitat på bokmål på eldre sider er frå 08.10-versjonen. Fakta om utkastet er *digdir-draft*; vurderingane er *advisory*.
>
> Statusnamna er endra: *Besluttet* → **Avgjort**, *Foreslått* står att. Regelen om at avgjorde ADR-ar blir erstatta, ikkje endra, gjeld no først **når utkastet er ferdig** — i utkastfasen blir også avgjorde ADR-ar endra direkte.

## Endra avgjerder i ADR 0001–0018

| ADR | 08.10 | 26.11 | Kopling til våre innspel |
|---|---|---|---|
| **0002** SR-light | Besluttet, D | **Opna att** (*foreslått* 02.11), F: same oppslag, men **ikkje krav** om å bruke SR-light; enkle avsendarar kan slå opp sjølve | I retning P2/P3 og orkestratorrolla (rapporten 5.4) |
| **0003** Nøkkeldistribusjon | C: Virksert | **D: CertPub**, Virksert som reserve. Grunngjeve med presedensen frå Payment | Følgjer funn 17 / [[kunnskapsbase/einingar/certpub]]. Artefaktregisteret: eigar av nøkkelregisteret er *uavklart* |
| **0004** Plattformsertifikat | D | D, presisert | – |
| **0006** Finkorna adressering | E: berre i JWT | **D+E**: i JWT (synleg, signert) *og* kryptert i ASiC-E. Fødselsnummer og HER-id blir krypterte til hj.4 | Følgjer O15 og Payment-lærdomen i [[kunnskapsbase/samanlikningar/adr-0005-0007-mot-peppol-payment]] |
| **0010** Varsling | B, delegerbart til hj.3 | B, delegerbart **til andre** | – |
| **0011** Taushetsbelagt | Ikkje avgjort | **Avgjort, B**: eigen prosess med same dokumenttypar, med plikter (tilgangsstyring, varsling, inga nedgradering) | Følgjer O17 / [[kunnskapsbase/omgrep/taushetsbelagt-som-kapabilitet]] |
| **0012** Tilgangsstyring | Berre spørsmål | **Avgjort, D**: Maskinporten-token; **alle hjørne kan bruke det** (hj.2 avvise, hj.3 nekte å ta imot, hj.4 nekte å behandle). Tilgangslista i Altinn blir vidareført | «Fail fast» støtta (Rune 30.11), men kravet må knytast til endepunktet, ikkje gjelde alle meldingar — sjå [[kunnskapsbase/sporsmal/adr-0017-dpop-og-autorisasjon]] |
| **0013** Referanse-API | B | B, presisert: Digdir spesifiserer, **minst eitt** aksesspunkt tilbyr det, dekkjer DPI; DPI-API-et blir fasa ut | O18 (flytte eksisterande API) er ikkje vurdert |
| **0014** Altinn-fallback | Vedtak til innbyggjar | Utvida til **meldingar til innbyggjarar** (vedtak og informasjon) | – |
| **0016** PQC | Foreslått | **Avgjort**, B | Signaturar er skilde ut i 0024 |
| **0017** Token | B+C (DPoP der støtta) | **B**, DPoP **berre på HTTP-ledda** til referanse-API-et; hj.3 og hj.4 får ei melding, ikkje eit HTTP-kall | Følgjer vurderinga vår i [[kunnskapsbase/sporsmal/adr-0017-dpop-og-autorisasjon]] |
| **0018** Scope | Foreslått | **Avgjort**, C: eitt felles eGovernment-scope + eigne for DPI og helse | ⚠ For snever: berre scope per leveringsveg er vurdert. Manglar scope per teneste/dokumenttype, krav kunngjort per endepunkt og attestasjonar i lommebøker på sikt — sjå [[kunnskapsbase/sporsmal/adr-0017-dpop-og-autorisasjon]] |

## Nye ADR-ar 0019–0037

| Nr | Tittel | Status | Avgjerd | Merknad (advisory) |
|---|---|---|---|---|
| **0019** | Handtering av store meldingar | Avgjort 23.10 | **A: aksesspunkta må støtte meldingar opptil 1 GB**, kravet i avtaleverket. Tilrår små, strukturerte meldingar. Ekstern lagring er ikkje valt no | ⚠ Skil seg frå rapporten 1.3 (tilrådd grense ~50 MB, referansemønster). Kravet er ein nasjonal tilleggsregel (PASR/akkreditering). Sjå [[kunnskapsbase/omgrep/transport-og-store-meldingar]] |
| 0020 | Sending og mottak på vegner av | Avgjort 22.10 | C: verksemda er registrert sjølv, nøkkelen peikar til leverandøren. Løyvet blir delegert i Maskinporten | Fullmakt kan på sikt bli attestasjon i lommebok (rapporten 2.2) |
| 0021 | Sikkerheitsnivå 4 kan rutast til Altinn | Avgjort 23.10 | E | – |
| **0022** | Kvitteringar og statusar frå mottakaren | Avgjort 23.10 | Eigne Peppol-meldingar (BLR) med eigne dokumenttypar | Same ansvarsdeling som stafettpinnen og [[kunnskapsbase/omgrep/hjorne-ansvar]] |
| **0023** | Transportstatusar | Avgjort 23.10 | C: ansvaret til aksesspunktet; eGovernment standardiserer ikkje. **ERDS-bevis gjennom API** kan avtalast mellom aksesspunkt og kunde | Lag 2 er overlate til avtale; rapporten tilrår krav gjennom avtaleverket på sikt ([[kunnskapsbase/omgrep/trelagsmodellen]]) |
| 0024 | Post-kvantesikre signaturar | Avgjort 26.10 | C: seinare | Konsistent med O10 |
| **0025** | Felles bibliotek for ASiC-E og CMS | Avgjort 28.10 | **A: kvar leverandør implementerer sjølv etter spesifikasjonen**; grunngjeve med at KI kan lage gode implementasjonar | Konkret døme på effekt 1 (KI) og orkestratorrolla i rapporten |
| **0026** | Kva avgjer om ei melding blir kryptert | Avgjort 02.11 | D: prosess eller dokumenttype etter brukstilfelle. **Eigen E2E-kapabilitet i SMP er ikkje valt** («må vurderast på nytt» om behovet kjem) | Held døra open for kapabilitet på lag 3, jf. webuild-smp i rapporten 4.4 |
| 0027 | ASiC-E som dokumentpakke | Avgjort 26.10 | A | – |
| 0028 | CMS for ende-til-ende | Avgjort 26.10 | A (ikkje JWE eller OpenPGP) | – |
| 0029 | Adressering til Norsk helsenett | *Foreslått* | D: deltakar-ID-en til NHN, HER-id eller fødselsnummer som finkorna adressering, kryptert til hj.4 | Følgjer O15. Adapteren er no NHN sitt ansvar (artefaktregisteret) |
| 0030 | Bru i integrasjonspunktet under migreringa | Avgjort | C: brua ligg i integrasjonspunktet, via referanse-API-et | Integrasjonspunktet blir forenkla, ikkje fjerna med ein gong |
| 0031 | Parallelle løp hos Altinn Melding og KS | Avgjort | C | – |
| 0032 | Utviding av metadata i meldingshovudet | *Foreslått* | D: obligatoriske og valfrie standardfelt | – |
| 0033 | Val av transport i migreringsperioden | Avgjort | A: nye prosessar og dokumenttypar for Peppol | – |
| 0034 | Meldingar til mottakarar utan integrasjonspunkt | Avgjort | A: Altinn Melding som fallback fram til sluttdatoen | – |
| 0035 | Prosess og dokumenttype for Digital DPV | *Foreslått* | Ikkje valt | – |
| 0036 | Dagens meldingsformat over Peppol | Avgjort | B: dagens format først, nye meldingar parallelt | Gradvis overgang (rapporten 5.5) |
| **0037** | Eksterne vedlegg til forretningsmeldinga | Avgjort 30.11 (var *foreslått* B 25.11) | **A: ingen eksterne vedlegg**; alle vedlegg i dokumentpakka (ADR 0009). Grunngiving: eFormidling støttar det ikkje i dag, og overgangen skal ikkje vente (ADR 0036). B–E står att i ADR-en | Referansemønsteret i rapporten 1.3 er utsett, ikkje avvist. Rapporten: forsvarleg for overgangen, retninga på sikt |

## Endringar i kapitla
- **Nytt:** `artefact-register` (komponent, eigar, avhengnader, endring frå integrasjonspunktet) og `ordliste`.
- **Kap. 5a** er halvert (120 → 60 linjer): kvitteringar og statusar er flytte til ADR 0022/0023.
- **Kap. 6a** (migrering DPO) er dobla (177 → 331 linjer): bru, parallelle løp og fallback (ADR 0030–0034).
- **Kap. 7** har fire opne spørsmål (#8 fingeravtrykk og replay, #10 DPO utan integrasjonspunkt, #13 DPoP mot referanse-API-et, #15 sending frå helsenettet).

## Kva det betyr for rapporten (framlegg)
1. **Må rettast:** store meldingar (1.3, vedlegg B) mot ADR 0019 og 0037 *(gjort 30.11)*; ADR-tal og versjon i 5.1 og vedlegg A; radene for 0003, 0006, 0011, 0013 og 0017 i vedlegg B (fleire tilrådingar er følgde).
2. **Autorisasjon (avklart 30.11):** støtt «fail fast» i ADR 0012, men knyt kravet til endepunktet; kommenter at scope-vurderinga i ADR 0018 er for snever.
3. **Styrkjer rapporten:** 0025 (spesifikasjon framfor programvare, KI), 0022/0023 (ansvarsdeling), 0030–0036 (gradvis migrering), 0002 (SR-light ikkje obligatorisk), 0026 (døra open for kapabilitet på lag 3).

## Relatert
[[kunnskapsbase/adr/adr-register]] · [[kunnskapsbase/samanlikningar/endringar-utkast-2026-09-24-mot-2026-10-08]] · [[kunnskapsbase/kjelder/efm-peppol-egovernment-draft]] · [[kunnskapsbase/vurderingar/radgjevar-observasjonar]]
