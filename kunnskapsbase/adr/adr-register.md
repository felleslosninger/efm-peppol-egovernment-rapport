---
title: ADR-register — eFormidling til Peppol
created: 2026-10-05
updated: 2026-11-30
type: adr
tags: [adr, governance]
sources:
  - "[[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/index]]"
provenance: digdir-draft
confidence: high
---

# ADR-register

Regel i kjelda: ein ADR med status *Avgjort* som ikkje er erstatta, er **bindande for kapitla**. I utkastfasen kan også avgjorde ADR-ar endrast direkte; når utkastet er ferdig, blir dei erstatta, ikkje endra. Status per 2026-11-26 (henta 2026-11-30). Endringane er oppsummerte i [[kunnskapsbase/samanlikningar/endringar-utkast-2026-10-08-mot-2026-11-26]]. ^[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/index.md]

| Nr | Tittel | Status | Dato | Valt | Wiki |
|---|---|---|---|---|---|
| 0001 | [[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/0001-bruk-av-kanal-hos-avsendar\|Bruk av kanal hos avsendar]] | Avgjort | 14.09 | C: ikkje del av formatet — bruk finkorna adressering / AP-funksjon | [[kunnskapsbase/omgrep/finkorna-adressering]] |
| 0002 | [[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/0002-sr-light-som-det-eine-oppslaget-til-avsendaren\|SR-light som det eine oppslaget til avsendaren]] | *Foreslått* | 02.11 | F: SR-light gir deltakar-ID + nøkkel for alle tenester; **ikkje krav** å bruke det (opna att 02.11) | [[kunnskapsbase/omgrep/sr-light-og-dpv-fallback]] |
| 0003 | [[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/0003-nokkeldistribusjon-utanfor-peppol\|Nøkkeldistribusjon utanfor Peppol]] | Avgjort | 20.10 | **D: CertPub**, Virksert som reserve (endra 20.10; i tråd med funn 17). Eigar av nøkkelregisteret er uavklart | [[kunnskapsbase/einingar/certpub]] |
| 0004 | [[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/0004-kryptering-til-sertifikatet-til-plattforma\|Kryptering til sertifikatet til plattforma når mottakaren tek imot gjennom ei plattform]] | Avgjort | 21.10 | D: sertifikatet til plattforma (Altinn, KS, NHN) når mottakaren tek imot gjennom ei plattform. ❓ Hentemelding / mellombels nøkkel ikkje vurdert (O14) | [[kunnskapsbase/omgrep/kryptering-og-nokkeldistribusjon]] |
| 0005 | [[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/0005-administrativemessage-som-payload-i-peppol\|AdministrativeMessage som payload i Peppol-transporten]] | Avgjort | 18.09 | E: rein konvolutt (JWT + ASiC-E). ⚠ Payment-presedensen upresist skildra | [[kunnskapsbase/samanlikningar/adr-0005-0007-mot-peppol-payment]] |
| 0006 | [[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/0006-plassering-av-finkorna-adressering\|Plassering av finkorna adressering]] | Avgjort | 21.10 | **D+E**: i JWT (synleg, signert) og kryptert i ASiC-E; fnr/HER-id kryptert til hj.4 (endra 21.10; i tråd med O15) | [[kunnskapsbase/omgrep/finkorna-adressering]] |
| 0007 | [[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/0007-innhaldet-i-det-signerte-meldingshovudet\|Innhaldet i det signerte meldingshovudet (JWT)]] | *Foreslått* | 18.09 | D: tenestenøytral, ikkje-sensitiv metadata. 💡 Payment-mønsteret (minimal klartekst) | [[kunnskapsbase/omgrep/signert-meldingshovud]] |
| 0008 | [[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/0008-ingen-altinn-fallback-ved-leveringsfeil\|Ingen Altinn-fallback når leveringa feilar]] | Avgjort | 22.09 | B: ingen fallback når registrert veg feilar | [[kunnskapsbase/omgrep/sr-light-og-dpv-fallback]] |
| 0009 | [[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/0009-forretningsmeldinga-ligg-i-asic-containeren\|Forretningsmeldinga ligg alltid i ASiC-E-containeren]] | Avgjort | 22.09 | B: alltid i ASiC-E, kryptert eller ikkje | [[kunnskapsbase/omgrep/administrativemessage-og-meldingsstruktur]] |
| 0010 | [[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/0010-varslingskrav-for-taushetsbelagt\|Krav om varslingsevne for å ta imot taushetsbelagt]] | Avgjort | 20.10 | B: hj.4 må kunne varsle, delegerbart til andre | [[kunnskapsbase/omgrep/taushetsbelagt-som-kapabilitet]] |
| 0011 | [[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/0011-taushetsbelagt-eigen-prosess-i-smp\|Taushetsbelagt skal vere ein eigen, identifiserbar prosess i SMP]] | Avgjort | 20.10 | **B: eigen prosess** med same dokumenttypar og plikter (tilgangsstyring, varsling, inga nedgradering) — i tråd med O17 | [[kunnskapsbase/omgrep/taushetsbelagt-som-kapabilitet]] |
| 0012 | [[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/0012-autentisering-og-tilgangsstyring\|Autentisering og tilgangsstyring hos mottakaren]] | Avgjort | 28.10 | **D: Maskinporten-token; alle hjørne kan avvise** (+ tilgangslista i Altinn). «Fail fast» støtta, men kravet må knytast til endepunktet | [[kunnskapsbase/sporsmal/adr-0017-dpop-og-autorisasjon]] |
| 0013 | [[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/0013-referanse-api-hjorne-1-2-og-3-4\|Referanse-API for hjørne 1↔2 og 3↔4]] | Avgjort | 05.11 | B: referanse-API etter DPI-mønsteret, minst eitt AP tilbyr det, dekkjer DPI. 💡 Flytte eksisterande API ikkje vurdert (O18) | [[kunnskapsbase/samanlikningar/adr-0013-eksisterande-api-mot-nytt]] |
| 0014 | [[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/0014-meldingar-til-innbyggjarar-altinn-fallback\|Meldingar til innbyggjarar: Altinn-fallback]] | Avgjort | 05.10 | A: fallback-logikken (KRR) i SR-light, for vedtak og informasjon til innbyggjar | [[kunnskapsbase/samanlikningar/endringar-utkast-2026-10-08-mot-2026-11-26]] |
| 0015 | [[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/0015-informasjon-til-innbygger-overstyring-av-reservasjon\|Informasjon til innbygger: Overstyring av reservasjon]] | Avgjort | 05.10 | A: Altinn handhevar kven som kan overstyre reservasjon | [[kunnskapsbase/samanlikningar/endringar-utkast-2026-10-08-mot-2026-11-26]] |
| 0016 | [[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/0016-post-kvantesikker-ende-til-ende-kryptering\|Post-kvantesikker ende-til-ende-kryptering med CMS]] | Avgjort | 23.10 | B: CMS med ML-KEM via `KEMRecipientInfo` | [[kunnskapsbase/samanlikningar/endringar-utkast-2026-10-08-mot-2026-11-26]] |
| 0017 | [[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/0017-avgrense-misbruk-av-maskinporten-token-i-meldingshovudet\|Avgrense misbruk av Maskinporten-tokenet i meldingshovudet]] | Avgjort | 28.10 | **B**; DPoP berre på HTTP-ledda til referanse-API-et (endra 28.10; i tråd med vurderinga vår) | [[kunnskapsbase/sporsmal/adr-0017-dpop-og-autorisasjon]] |
| 0018 | [[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/0018-scope-per-meldingsteneste\|Scope per meldingsteneste i Maskinporten]] | Avgjort | 28.10 | C: felles eGovernment-scope + eigne for DPI og DPH. ⚠ For snever vurdering (berre per leveringsveg) | [[kunnskapsbase/sporsmal/adr-0017-dpop-og-autorisasjon]] |
| 0019 | [[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/0019-handtering-av-store-meldingar\|Handtering av store meldingar]] | Avgjort | 23.10 | **A: aksesspunkta støttar opptil 1 GB**, krav i avtaleverket. ⚠ Skil seg frå rapporten 1.3 | [[kunnskapsbase/omgrep/transport-og-store-meldingar]] |
| 0020 | [[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/0020-sending-og-mottak-paa-vegner-av\|Sending og mottak på vegner av]] | Avgjort | 22.10 | C: registrert sjølv, nøkkel peikar til leverandøren; delegering i Maskinporten | [[kunnskapsbase/samanlikningar/endringar-utkast-2026-10-08-mot-2026-11-26]] |
| 0021 | [[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/0021-sikkerheitsniva-4-til-altinn\|Sikkerheitsnivå 4 kan rutast til Altinn]] | Avgjort | 23.10 | E: sikkerheitsnivå 4 kan gå til Altinn | [[kunnskapsbase/samanlikningar/endringar-utkast-2026-10-08-mot-2026-11-26]] |
| 0022 | [[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/0022-kvitteringar-og-statusar-fra-mottakaren\|Kvitteringar og statusar frå mottakaren som eigne Peppol-meldingar]] | Avgjort | 23.10 | A: kvitteringar frå mottakaren som eigne Peppol-meldingar (BLR) | [[kunnskapsbase/omgrep/kvitteringar-og-status]] |
| 0023 | [[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/0023-transportstatusar\|Transportstatusar]] | Avgjort | 23.10 | C: transportstatus er ansvaret til AP; ERDS-bevis via API etter avtale | [[kunnskapsbase/omgrep/kvitteringar-og-status]] |
| 0024 | [[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/0024-post-kvantesikre-signaturar\|Post-kvantesikre signaturar]] | Avgjort | 26.10 | C: PQ-signaturar seinare | [[kunnskapsbase/samanlikningar/endringar-utkast-2026-10-08-mot-2026-11-26]] |
| 0025 | [[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/0025-felles-bibliotek-for-asic-e-og-cms\|Felles bibliotek for ASiC-E og CMS]] | Avgjort | 28.10 | A: ingen felles bibliotek; leverandørane implementerer etter spesifikasjon (KI) | [[kunnskapsbase/samanlikningar/endringar-utkast-2026-10-08-mot-2026-11-26]] |
| 0026 | [[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/0026-kva-som-avgjer-om-ei-melding-blir-kryptert\|Kva som avgjer om ei melding blir kryptert]] | Avgjort | 02.11 | D: prosess eller dokumenttype avgjer; eigen E2E-kapabilitet i SMP ikkje valt | [[kunnskapsbase/omgrep/kryptering-og-nokkeldistribusjon]] |
| 0027 | [[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/0027-asic-e-som-dokumentpakke\|ASiC-E som format for dokumentpakka]] | Avgjort | 26.10 | A: ASiC-E | [[kunnskapsbase/samanlikningar/endringar-utkast-2026-10-08-mot-2026-11-26]] |
| 0028 | [[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/0028-cms-for-ende-til-ende-kryptering\|CMS som format for ende-til-ende-kryptering]] | Avgjort | 26.10 | A: CMS | [[kunnskapsbase/samanlikningar/endringar-utkast-2026-10-08-mot-2026-11-26]] |
| 0029 | [[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/0029-adressering-til-norsk-helsenett\|Adressering av meldingar til Norsk helsenett]] | *Foreslått* | 26.10 | D: til deltakar-ID-en til NHN, HER-id/fnr kryptert som finkorna adressering | [[kunnskapsbase/einingar/norsk-helsenett]] |
| 0030 | [[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/0030-bru-i-integrasjonspunktet-under-migreringa\|Bru i integrasjonspunktet under migreringa]] | Avgjort | 27.10 | C: bru i integrasjonspunktet via referanse-API-et | [[kunnskapsbase/samanlikningar/endringar-utkast-2026-10-08-mot-2026-11-26]] |
| 0031 | [[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/0031-parallelle-lop-hos-altinn-melding-og-ks\|Parallelle løp hos Altinn Melding og KS under migreringa]] | Avgjort | 27.10 | C: parallelle løp hos Altinn Melding og KS | [[kunnskapsbase/samanlikningar/endringar-utkast-2026-10-08-mot-2026-11-26]] |
| 0032 | [[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/0032-utviding-av-metadata-i-meldingshovudet\|Utviding av metadata i meldingshovudet]] | *Foreslått* | 27.10 | D: obligatoriske + valfrie standardfelt | [[kunnskapsbase/samanlikningar/endringar-utkast-2026-10-08-mot-2026-11-26]] |
| 0033 | [[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/0033-val-av-transport-i-migreringsperioden\|Val av transport i migreringsperioden]] | Avgjort | 03.11 | A: nye prosessar og dokumenttypar for Peppol | [[kunnskapsbase/samanlikningar/endringar-utkast-2026-10-08-mot-2026-11-26]] |
| 0034 | [[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/0034-meldingar-til-mottakarar-utan-integrasjonspunkt\|Meldingar til mottakarar utan integrasjonspunkt]] | Avgjort | 06.11 | A: Altinn Melding som fallback fram til sluttdato | [[kunnskapsbase/samanlikningar/endringar-utkast-2026-10-08-mot-2026-11-26]] |
| 0035 | [[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/0035-prosess-og-dokumenttype-for-digital-dpv\|Prosess og dokumenttype for Digital DPV]] | *Foreslått* | 05.11 | Ikkje valt | [[kunnskapsbase/samanlikningar/endringar-utkast-2026-10-08-mot-2026-11-26]] |
| 0036 | [[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/0036-dagens-meldingsformat-over-peppol\|Dagens meldingsformat over Peppol]] | Avgjort | 13.11 | B: dagens format først, nye meldingar parallelt | [[kunnskapsbase/samanlikningar/endringar-utkast-2026-10-08-mot-2026-11-26]] |
| 0037 | [[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/0037-eksterne-vedlegg-til-forretningsmeldinga\|Eksterne vedlegg til forretningsmeldinga]] | Avgjort | 30.11 | **A: ingen eksterne vedlegg** i overgangen; alle vedlegg i dokumentpakka. B–E står att som grunnlag for seinare | [[kunnskapsbase/omgrep/transport-og-store-meldingar]] |

## Avhengnadskart
```mermaid
graph TD
    A3[0003 CertPub] --> A2[0002 SR-light]
    A3 --> A4[0004 Plattformsertifikat]
    A2 --> A4
    A2 --> A8[0008 Ingen fallback ved feil]
    A4 --> A5[0005 AdministrativeMessage]
    A5 --> A6[0006 Finkorna adressering]
    A6 --> A1[0001 Ingen kanal]
    A5 --> A7[0007 Innhald i JWT]
    A6 --> A7
    A5 --> A9[0009 Alltid ASiC-E]
    A10[0010 Varslingskrav] -.-> A11[0011 Taushetsbelagt i SMP]
    A12[0012 Autorisasjon hos mottakar] -.-> DPV[DPV-migrering]
    A2 --> A14[0014 Vedtak: fallback i SR-light]
    A12 -.-> A15[0015 Altinn handhevar overstyring]
    A9 --> A16[0016 PQC i CMS]
    A7 --> A17[0017 Avgrense token-misbruk]
    A17 --> A18[0018 Scope per teneste]
    A2 --> A18
```

## ADR 0010 — kort (har ikkje eiga side)
Taushetsbelagt krev varsling. Kravet gjeld berre når hj.4 er ein **plattform** som tek imot på vegner av andre. Hj.4 kan delegere varslinga til hj.3. Inga varslingsfelt med ferdig tekst i meldingshovudet — den som varslar lagar teksten. Handheving via **avtaleverk**, ikkje teknisk sjekk per sending — avsendar kan ikkje verifisere etterleving ved sendetid. ^[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/0010-varslingskrav-for-taushetsbelagt.md]

> [!note] Rådgjevar
> - Rekkjefølgja på datoane er ikkje monoton (0008–0010 er datert 14.09, før 0002–0007) — truleg nummerert ved publisering. Ikkje eit problem, men dato ≠ rekkjefølgje.
> - Tre ADR-ar seier at noko er «ope» som andre ADR-ar har avgjort, eller som ikkje står i kap. 7. Sjå [[kunnskapsbase/vurderingar/inkonsistensar-i-utkastet]].
