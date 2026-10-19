---
title: Målarkitektur — Peppol firehjørnemodell for eFormidling
created: 2026-10-05
updated: 2026-10-06
type: omgrep
tags: [malarkitektur, oppslag, transport, adr]
sources:
  - "[[kunnskapsbase/raw/efm-peppol-egovernment-draft/01-bakgrunn]]"
  - "[[kunnskapsbase/raw/efm-peppol-egovernment-draft/03-maalarkitektur]]"
  - "[[kunnskapsbase/raw/efm-peppol-egovernment-draft/03a-meldingsflyt]]"
  - "[[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/0013-referanse-api-hjorne-1-2-og-3-4]]"
provenance: digdir-draft
confidence: high
---

# Målarkitektur

## Drivarar og mål (kap. 1)
**Drivarar:** meir standardisert utveksling på tvers av sektorar og forvaltningsnivå; levering til fagsystemet der meldinga skal handsamast; samanhengande tenester; **private verksemder kan ta imot direkte i fagsystem** (ikkje mogleg i eFormidling); EU-/nasjonale føringar og grensekryssande utveksling; harmonisering med DPI.
**Mål:** erstatte lokalt drifta integrasjonspunkt med Peppol-aksesspunkt; SML/SMP for ruting; dekkje det Peppol ikkje løyser (nøkkel, fallback, utvida adressering) gjennom **SR-light**; bevare E2E-konfidensialitet og -integritet; gjenbruke DPI-mønster. ^[kunnskapsbase/raw/efm-peppol-egovernment-draft/01-bakgrunn.md]

## Komponentbiletet
```mermaid
graph LR
    AV["Avsendar (hj.1)"] -->|bruker| LIB["Klientbibliotek: ASiC-E + CMS"]
    AV <-.->|"leveringsveg + nøkkel"| SRL["SR-light (Digdir)"]
    SRL <-.-> NK["Nøkkelregister = Virksert"]
    SRL <-.->|"registrert?"| SMLSMP["SML / SMP"]
    AV -->|"referanse-API (REST + Maskinporten)"| APA["Avsendar sitt AP (hj.2)"]
    APA <-.->|ruting| SMLSMP
    APA <-->|AS4| APM["Mottakar sitt AP (hj.3)"] --> MV["Verksemd (DPO, hj.4)"]
    APA <-->|AS4| KSAP["KS-AP"] --> FIKS["FIKS → kommune (DPF)"]
    APA <-->|AS4| ALTAP["Altinn-AP"] --> ALT["Altinn Melding (DPV)"]
    APA <-->|AS4| NHNAP["NHN-AP"] --> EPJ["MSH/EPJ (DPH)"]
```

| Komponent | Ansvar | Drift | Før |
|---|---|---|---|
| Avsendar | Byggjer, krypterer, signerer; slår opp adresse + nøkkel | Kvar verksemd | Integrasjonspunktet gjorde det |
| ASiC-E- og CMS-bibliotek | Felles klientbibliotek | Digdir (opent spm. #3) | Innebygd i IP |
| Aksesspunkt | AS4 hj.2↔3, SML/SMP-oppslag, kø, gjensending | Kommersielle AP-leverandørar (ev. statleg/kommunal fellesavtale) | — |
| SML / SMP | Ruting og kapabilitet | SML: OpenPeppol; SMP/ELMA: Digdir | Service Registry |
| **SR-light** | Eitt oppslag: leveringsveg + nøkkel, inkl. DPV-fallback | Digdir | Service Registry |
| **Nøkkelregister** | Mottakar-/plattformnøklar per orgnr + prosess | **Virksert** (ADR 0003) | Service Registry/Virksert |
| KS-, Altinn-, NHN-AP | Hjørne 3/4 for respektive plattform | KS / Digdir-Altinn / NHN | Nådd via IP |
^[kunnskapsbase/raw/efm-peppol-egovernment-draft/03-maalarkitektur.md]

## Sentrale endringar
1. **Integrasjonspunktet går ut**; verksemda koplar seg til eit Peppol-aksesspunkt.
2. **SML/SMP tek over ruting og kapabilitet** — men ikkje nøkkeldistribusjon, difor SR-light ([[kunnskapsbase/omgrep/sr-light-og-dpv-fallback]], [[kunnskapsbase/omgrep/kryptering-og-nokkeldistribusjon]]).
3. **Finkorna adressering på meldingsnivå** ([[kunnskapsbase/omgrep/finkorna-adressering]]).
4. **AS4** mellom aksesspunkta ([[kunnskapsbase/omgrep/transport-og-store-meldingar]]).

## Hjørne 1↔2 og 3↔4: referanse-API (ADR 0013, besluttet)
Peppol standardiserer berre hj.2↔3. Digdir lagar eit **referanse-API** for hj.1↔2 og 3↔4 etter mønsteret frå **DPI-API-et** (JSON/REST sikra med Maskinporten: `POST /messages/out`, `GET /messages/in`, `GET /messages/out/{id}/statuses`), med Digdir-drifta testmiljø. ^[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/0013-referanse-api-hjorne-1-2-og-3-4.md] ^[kunnskapsbase/raw/digdir-docs/dpi-nyinfrastruktur/oversikt/nyinfrastruktur.md]

> [!question] Flytte API-et i staden for å lage eit nytt? *(advisory — Rune, 2026-10-06)*
> Integrasjonspunktet har alt eit standardisert API (eFormidling 2) med sjølvdeklarerte fagsystem. Det kan flyttast frå hj.1 til hj.2 i staden for å lage eit nytt etter DPI-mønsteret. Kostnaden er kvar krypteringa skjer, og fridomen i integrasjonen. Hj.1↔2 ligg utanfor Peppol, og behovet bør sjekkast (Payment fjerna sitt SREST-API i 2021). Sjå [[kunnskapsbase/samanlikningar/adr-0013-eksisterande-api-mot-nytt]].

## Kvar integrasjonspunktet sine oppgåver hamnar
| Oppgåve | Ny heim |
|---|---|
| Innhaldskryptering, signering, SBD/AdministrativeMessage | Avsendar (klientbibliotek) |
| Nøkkel- og adresseoppslag, tenesteval, DPV-fallback | SR-light (+ SML/SMP for AP-ruting) |
| Meldingskø, gjensending, deduplisering, låsing, levetid | Aksesspunktet (levetid i avtaleverk/SLA); fagsystemet bør vere idempotent |
| Transformasjon arkivmelding ↔ Altinn/SvarUt | **Går ut** (tenestenøytral konvolutt) |
| Validering | Avsendar + hj.2 |
| Mottak/buffring av innkomande | AP (hj.3); fagsystem hentar via API |
| Statusvarsling | Fagsystemet pollar; nokre AP kan pushe |
| «På vegne av» | Avsendar; faktisk avsendar i signert hovud (opent #5) |
^[kunnskapsbase/raw/efm-peppol-egovernment-draft/03-maalarkitektur.md]

> [!note] Rådgjevar
> **Dette er prisen for ekte ende-til-ende:** kapabiliteten må finnast hos både avsendaren og mottakaren, i deira eigne system ([[kunnskapsbase/omgrep/prisen-for-ende-til-ende]]).
> Dette er eit stort ansvarsskifte mot **fagsystemleverandørane** (kryptografi, pakking, signering, oppslag) og **AP-leverandørane** (kø, levetid, statusoversetjing). Klientbiblioteka (opent #3) og eit sjølvdeklarerings-/testregime for referanse-API-et blir avgjerande for kvalitet. Sjå [[kunnskapsbase/vurderingar/radgjevar-observasjonar]].

## Sekvensdiagram
Kap. 3a har fullstendige flytar for DPH (fnr og HER-id), DPV-fallback, DPO, DPF til og frå kommune — kvar med og utan integrasjonspunkt i overgangsperioden. Rådiagram: `raw/efm-peppol-egovernment-draft/03a-meldingsflyt.md`.

## Relatert
[[kunnskapsbase/omgrep/migrering]] · [[kunnskapsbase/adr/adr-register]] · [[kunnskapsbase/omgrep/administrativemessage-og-meldingsstruktur]]
