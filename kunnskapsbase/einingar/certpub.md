---
title: CertPub — dynamisk oppslag av sertifikat per deltakar, prosess og rolle
created: 2026-10-06
updated: 2026-10-06
type: eining
tags: [oppslag, kryptering, nokkeldistribusjon, adr, governance]
sources:
  - "[[kunnskapsbase/raw/certpub-docs/publisher-1.0]]"
  - "[[kunnskapsbase/raw/certpub-docs/publisher-1.0-signing]]"
  - "[[kunnskapsbase/raw/certpub-docs/locator-1.0]]"
  - "[[kunnskapsbase/raw/certpub-docs/providers]]"
  - "[[kunnskapsbase/raw/certpub-docs/environment-production]]"
  - "[[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/0003-nokkeldistribusjon-utanfor-peppol]]"
provenance: anchored
confidence: high
---

# CertPub

> [!info] Proveniens
> Fakta frå Bits-brevet 10.09.2026 og certpub.com/docs: *anchored*. Arkitekturvurderingane i siste del er Rune sitt syn og rådgjevarsyn (*advisory*).

## Kva CertPub er
To komponentar, modellert etter Peppol SML/SMP:

| Komponent | Rolle | Spesifikasjon |
|---|---|---|
| **CertPub Locator** (BCL) | Finn kva Publisher ein deltakar brukar | «The model and principals follows the OASIS BDXL 1.0 standard adapted to HTTPS/REST.» Spesifikasjonen er «currently not written»; berre OpenAPI. ^[kunnskapsbase/raw/certpub-docs/locator-1.0.md] |
| **CertPub Publisher** (BCP) | Publiserer krypteringssertifikat for deltakaren | Publisher 1.0 (v1.0.2, 2019). «inspired by OASIS BDXR SMP» ^[kunnskapsbase/raw/certpub-docs/publisher-1.0.md] |
| **Publisher Signing** | Kvitliste over signeringssertifikat per prosess, med tidsintervall | Utviding av Publisher 1.0 ^[kunnskapsbase/raw/certpub-docs/publisher-1.0-signing.md] |

Publisher-tenesta er laga for E2E-kryptering i firehjørnemodellen, uttrykkjeleg på tvers av sektorar: «retrieve the qualified certificate for use in end to end encryption of business communication (b2b, g2b, b2g and g2g), known in the four-corner model (link) as corner 1 and 4.» ^[kunnskapsbase/raw/certpub-docs/publisher-1.0.md]

**Publisherar i drift i dag:** Buypass og Commfides. Produksjons-Locator: `bcl.difi.blufo.net`. ^[kunnskapsbase/raw/certpub-docs/providers.md] ^[kunnskapsbase/raw/certpub-docs/environment-production.md]

## Granularitet: deltakar × prosess × rolle
- **Deltakar:** Peppol-deltakar-ID (ISO 6523), t.d. `iso6523-actorid-upis::9908:910076787`.
- **Prosess:** Peppol/BII-prosessidentifikator.
- **Rolle:** `REQUEST` (mottakaren av første melding i prosessen) eller `RESPONSE` (svarretninga). Rolle gjer at ein deltakar kan ha ulike sertifikat for ulike retningar i same prosess.
- Oppslag: `api/v1/[PPID]` (støtta prosessar) og `api/v1/[PPID]/[PID]/[Role]` (sertifikat). ^[kunnskapsbase/raw/certpub-docs/publisher-1.0.md]
- Avgrensing: «BCP is currently limited to processes containing maximum two participants, where processes containing more than two participants should be divided into narrower processes.»

> [!note] Om «melding»
> Spesifikasjonen gir granularitet på prosess og **retning** (rolle) — ikkje på dokumenttype-ID. Fleire sertifikat kan publiserast per kombinasjon («In a case where multiple certificates are received may any valid certificate be used»). Om meldingsnivå skal vere finare enn rolle, må det modellerast som eigne prosessar.

**Ansvar og tillit:**
- Publisher validerer sertifikata med jamne mellomrom (t.d. 48 t for kryptering; CRL/OCSP minst kvar 24. time for signering). Klienten må alltid validere sjølv, etter kjeda og reglane i domenet («Norwegian Business Certificates»).
- Caching etter avtale i domenet; 404 eller ingen gyldige sertifikat ⇒ tøm cachen. ^[kunnskapsbase/raw/certpub-docs/publisher-1.0.md]
- Signeringsutvidinga lagrar *kva sertifikat som var aktivt då meldinga vart signert* — relevant for bevis (lag 2). ^[kunnskapsbase/raw/certpub-docs/publisher-1.0-signing.md]

## Felles opphav med Virksert
XML-namnerommet i Publisher 1.0 er `urn:fdc:difi.no:2017:virksert:v1`. ^[kunnskapsbase/raw/certpub-docs/publisher-1.0.md] CertPub Publisher og Virksert har altså same Difi-opphav frå 2017. Valet mellom dei er difor mindre enn ADR 0003 gir inntrykk av.

## Status og eigarskap (Bits-brevet 10.09.2026)

- Bits overtek **forvaltning og drift av Locator** frå DFØ. Funksjonaliteten blir vidareført; endringa gjeld først og fremst infrastruktur og eigarskap.
- Ny Locator gir same svar som før; det einaste brukarane må gjere er å byte endepunkt: `https://certpub.bits.no/certpub/lookup/v2/` (test: `certpub-test.bits.no`).
- Tilgjengeleg frå **1. oktober 2026**, frist for overgang **15. mars 2027**.
- **Våren 2027:** Bits tilbyr ein eigen **Bits CertPub Publisher** som alternativ til dagens Publisherar. Han skal på sikt opne for fleire sertifikatutferdarar.

## Avvik frå ADR 0003
ADR 0003 (besluttet 17.09.2026, ei veke etter brevet) forkastar CertPub fordi «den dynamiske oppslagstjenesten faller bort når BITS overtar CertPub». Bits-brevet seier det motsette. ^[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/0003-nokkeldistribusjon-utanfor-peppol.md]

| Motargument i ADR 0003 (alt. D) | Status etter Bits-brevet og spesifikasjonen |
|---|---|
| Locator «faller bort» | **Feil.** Locator blir vidareført av Bits med same funksjon |
| Brukt berre i Payment (banker/ERP) | **Ufullstendig.** Brukt òg i DSOP Finansdata og NICS |
| Krev governance-avklaring med DFØ og Bits | **Står, men er lettare.** Digdir er allereie med i DSOP |
| (implisitt) dekkjer ikkje orgnr + prosess | **Feil.** CertPub slår opp på deltakar + prosess (+ rolle) |
| (implisitt) plattformnøkkel for KS/Altinn/NHN | **Dekt.** Plattforma registrerer same sertifikat på kvar deltakar ho tek imot for |

## Arkitekturpoenget *(advisory — Rune, 2026-10-06)*
- **Same bruksmønster uansett korleis mottakaren er organisert.** Avsendaren gjer alltid same oppslaget: deltakar + prosess (+ rolle) → sertifikat. Om mottakaren har eigne sertifikat per fagsystem eller tek imot gjennom KS, Altinn eller NHN, er synleg berre i *kva* sertifikat som blir publisert, ikkje i *korleis* avsendaren slår opp.
- **Finkorna når det trengst, enkelt når det ikkje gjer det.** Ein kompleks mottakar kan ha mange individuelle sertifikat; ein plattform registrerer same sertifikat på alle.
- **Held døra open for B2B, G2B og B2G.** Same oppslag kan brukast av næringslivet; eGovernment blir ikkje ei øy.
- **Digdir er allereie i DSOP**, så tilgang og bruk er neppe eit hinder.

## Opne spørsmål
- **Volum for DPV:** Altinn er mottakar for alle verksemder utan eiga integrasjon. Skal Altinn sitt sertifikat publiserast på alle norske organisasjonsnummer, eller treng ein ein standard/fallback-regel (som SR-light har i dag)?
- **Kven registrerer for plattformkundar?** KS, NHN og Altinn må kunne publisere på vegner av sine verksemder — via Bits CertPub Publisher eller ein Digdir-drifta Publisher (Virksert)?
- **Locator-spesifikasjonen er ikkje skriven** — governance og versjonering må avklarast med Bits før Digdir byggjer på han.
- **Fleirpartsprosessar:** maks to partar per prosess; fleirpartssaker må delast opp (jf. IETF MLS-grupper i [[kunnskapsbase/omgrep/trelagsmodellen]]).
- **Prosess-ID-ar for eGovernment** må registrerast i CertPub (i dag er prosesslistene CertPub Community og DFØ).

## Relatert
[[kunnskapsbase/omgrep/kryptering-og-nokkeldistribusjon]] · [[kunnskapsbase/omgrep/sr-light-og-dpv-fallback]] · [[kunnskapsbase/vurderingar/radgjevar-observasjonar]] (O13) · [[kunnskapsbase/adr/adr-register]] · [[kunnskapsbase/omgrep/trelagsmodellen]]
