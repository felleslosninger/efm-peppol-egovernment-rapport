---
title: Ordliste
created: 2026-10-05
updated: 2026-10-20
type: indeks
tags: [ordliste]
sources:
  - "raw/efm-peppol-egovernment-draft/"
  - "raw/digdir-docs/"
provenance: anchored
---

# Ordliste

| Omgrep | Tyding | Sjå |
|---|---|---|
| **AdministrativeMessage** | Tenestenøytral XML-konvolutt som er SBD-payload: signert meldingshovud (JWT) + valfri dokumentpakke | [[kunnskapsbase/omgrep/administrativemessage-og-meldingsstruktur]] |
| **AP / aksesspunkt** | Peppol Access Point, hj.2 og hj.3; AS4-transport | [[kunnskapsbase/omgrep/malarkitektur]] |
| **AS4** | OASIS ebMS3/AS4-profil for transport mellom AP-ar | [[kunnskapsbase/omgrep/transport-og-store-meldingar]] |
| **ASiC-E** | Associated Signature Container (ETSI); zip med dokument + CAdES-signatur — dokumentpakka | [[kunnskapsbase/omgrep/kryptering-og-nokkeldistribusjon]] |
| **CMS** | Cryptographic Message Syntax; innhaldskryptering av ASiC-E | [[kunnskapsbase/omgrep/kryptering-og-nokkeldistribusjon]] |
| **CertPub** | Dynamisk oppslag av sertifikat (Locator + Publisher, etter SML/SMP-mønsteret) på deltakar + prosess + rolle. Bits overtek Locator frå DFØ med same funksjon (frist 15.3.2027) og tilbyr eigen Publisher våren 2027. Brukt i Peppol Payment, DSOP og NICS. Same Difi-opphav som Virksert | [[kunnskapsbase/einingar/certpub]] |
| **DPE** | eInnsyns meldingsteneste (innsynskrav, publisering) — vert flytta til direkte eInnsyn-API, difor utanfor utkastet | [[kunnskapsbase/omgrep/eformidling-i-dag]] |
| **DPF** | Digital post til KS FIKS (SvarUt/SvarInn) | [[kunnskapsbase/omgrep/migrering]] |
| **DPH** | Helsemeldingar via NHN (beta) | [[kunnskapsbase/omgrep/dph-helsemeldingar]] |
| **DPI** | Digital post til innbyggjar — allereie på Peppol | [[kunnskapsbase/omgrep/dpi-som-presedens]] |
| **DPO** | eFormidlings meldingsteneste mellom offentlege verksemder (Altinn Formidling i dag) | [[kunnskapsbase/omgrep/migrering]] |
| **DPV** | Digital post til verksemd i Altinn-innboks (Altinn Melding via DPV Proxy i dag) | [[kunnskapsbase/omgrep/sr-light-og-dpv-fallback]] |
| **DPV-fallback** | SR-light returnerer Altinn som leveringsveg når mottakar ikkje er i SMP for prosessen (ikkje nivå 4) | [[kunnskapsbase/omgrep/sr-light-og-dpv-fallback]] |
| **DPV Proxy** | Digdir-teneste framfor Altinn Melding: autentiserer, autoriserer, påfører eige token | [[kunnskapsbase/omgrep/migrering]] |
| **ELMA** | Digdir sitt Peppol-SMP | [[kunnskapsbase/omgrep/peppol-egovernment-domenet]] |
| **Enhanced Peppol** | Norsk utvida AP-profil i Payment-domenet (2 GB, 99,5 % oppetid …) | [[kunnskapsbase/omgrep/transport-og-store-meldingar]] |
| **Finkorna adressering** | Avdeling/HER-id/fnr o.l. under verksemdsnivå, i signert JWT (`internalAddress`) | [[kunnskapsbase/omgrep/finkorna-adressering]] |
| **Hjørne 1–4 (hj./C1–C4)** | Avsendar · avsendar sitt AP · mottakar sitt AP · mottakar/plattform | [[kunnskapsbase/omgrep/malarkitektur]] |
| **Integrasjonspunkt (IP)** | Lokalt drifta eFormidling-programvare; skal fasast ut | [[kunnskapsbase/omgrep/eformidling-i-dag]] |
| **Maskinporten** | Digdir sin OAuth2-teneste for maskin-til-maskin-tilgang | [[kunnskapsbase/omgrep/signert-meldingshovud]] |
| **Kapabilitetsadressering** | Peppol-prinsippet: ein adresserer eit steg i ein prosess (deltakar × prosess × dokumenttype), ikkje mottakaren sin struktur | [[kunnskapsbase/omgrep/finkorna-adressering]] |
| **Rolleadressering** | Adressering til ein styrt funksjon (arkiv, HR, juridisk …); DG CNECT «secure communication channel», KS FIKS-postkassar | [[kunnskapsbase/omgrep/finkorna-adressering]] |
| **Underenheit** | Eining i Einingsregisteret for kvar stad med økonomisk aktivitet (eige orgnr); hovudeininga ligg ved hovudkontoret | [[kunnskapsbase/omgrep/finkorna-adressering]] |
| **ISO 6523, tredje ledd** | Organisasjonsdel i verksemdsidentifikatoren; brukt i Finland 0216, Tyskland 0204 (Leitweg-ID), Frankrike 0225 | [[kunnskapsbase/omgrep/finkorna-adressering]] |
| **WMP** | Wallet Messaging Protocol: JSON-RPC 2.0 + IETF MLS, kapabilitetsforhandling etter MCP; profilar for eDelivery/SMP og ERDS. Utkast v0.1 (SIROS Foundation), ikkje del av ARF | [[kunnskapsbase/samanlikningar/forhandling-wmp-og-smp]] |
| **MCP** | Model Context Protocol: JSON-RPC-protokoll for KI-agentar; WMP gjenbrukar konvolutten og `initialize`-forhandlinga | [[kunnskapsbase/samanlikningar/forhandling-wmp-og-smp]] |
| **ERDSMetadata** | SMP 2.0-utviding i EN 319 522-4-3 for å annonsere ERDS-kapabilitet | [[kunnskapsbase/samanlikningar/forhandling-wmp-og-smp]] |
| **Taushetsbelagt-kapabilitet** | Framlegg: eigen prosess i SMP som erklærer plikter (tilgangsstyring, varsling etter ADR 0010, eigen nøkkel, inga nedgradering) over dei same dokumenttypane | [[kunnskapsbase/omgrep/taushetsbelagt-som-kapabilitet]] |
| **eFormidling 2-API-et** | REST-API-et til integrasjonspunktet (`api/capabilities`, `api/messages`, `api/statuses`, abonnement); grunnlaget for sjølvdeklareringa | [[kunnskapsbase/samanlikningar/adr-0013-eksisterande-api-mot-nytt]] |
| **Ekte ende-til-ende** | Kryptering mellom partane sine *eigne* system (fagsystem/klientbibliotek), med kapabilitet i begge endar; skil frå E2E til verksemdskomponent, AP eller plattform | [[kunnskapsbase/omgrep/prisen-for-ende-til-ende]] |
| **Hentemelding** | Varsel til mottakaren om at ei melding ventar, som får mottakaren til å registrere nøkkel før innhaldet blir sendt ende-til-ende (framlegg, O14) | [[kunnskapsbase/vurderingar/radgjevar-observasjonar]] |
| **REM-bevis / RC4 / RC4b** | Peppol Payment: ETSI REM-bevis laga av AP (MDN pakka inn og signert); RC4 = mottaksstadfesting og RC4b = unntak frå sluttmottakaren | [[kunnskapsbase/samanlikningar/adr-0005-0007-mot-peppol-payment]] |
| **IETF MLS** | Messaging Layer Security (RFC 9420): asynkron nøkkeletablering for par og grupper med forward secrecy og post-compromise security. Skil Authentication Service frå Delivery Service. Kandidat for lag 3 | [[kunnskapsbase/omgrep/trelagsmodellen]] |
| **Peppol MLS** | Peppol Message Level Status: `AP`/`AB`/`RE` frå hj.3 til hj.2. **Aldri skriv berre «MLS».** | [[kunnskapsbase/omgrep/kvitteringar-og-status]] |
| **Plattformsertifikat** | Altinn/KS/NHN sitt krypteringssertifikat når krypteringa terminerer på plattforma | [[kunnskapsbase/omgrep/kryptering-og-nokkeldistribusjon]] |
| **Referanse-API** | Digdir-definert API for hj.1↔2 og 3↔4 etter DPI-mønsteret (ADR 0013) | [[kunnskapsbase/omgrep/malarkitektur]] |
| **SBD / SBDH** | Standard Business Document (Header) — Peppol-konvolutten AP-ane rutar på | [[kunnskapsbase/omgrep/administrativemessage-og-meldingsstruktur]] |
| **Service Registry** | Dagens adresseteneste i eFormidling; fasade mot SML/SMP, KRR, FIKS, ER, FREG, Virksert | [[kunnskapsbase/omgrep/eformidling-i-dag]] |
| **Signert meldingshovud** | JWT signert med virksomhetssertifikat; metadata + Maskinporten-token + digest av pakka | [[kunnskapsbase/omgrep/signert-meldingshovud]] |
| **DSOP** | Digital samhandling offentleg–privat (Bits, Finans Noreg, offentlege etatar, inkl. Digdir); DSOP Finansdata brukar CertPub | [[kunnskapsbase/einingar/certpub]] |
| **NICS** | Norwegian Interbank Clearing System (Bits); brukar CertPub | [[kunnskapsbase/einingar/certpub]] |
| **SML / SMP** | Service Metadata Locator (OpenPeppol, DNS) / Publisher (kapabilitet og endepunkt) | [[kunnskapsbase/omgrep/peppol-egovernment-domenet]] |
| **SR-light** | Slanka Service Registry: eitt oppslag som gir leveringsveg + nøkkel | [[kunnskapsbase/omgrep/sr-light-og-dpv-fallback]] |
| **Taushetsbelagt** | Teiepliktig innhald; eigen prosess i utkastet (`administration-confidential`), varslingskrav | [[kunnskapsbase/adr/adr-register]] |
| **Virksert** | Digdir sin sertifikatkatalog; nøkkelregister i målmodellen (ADR 0003) | [[kunnskapsbase/omgrep/kryptering-og-nokkeldistribusjon]] |
| **Identifikasjon / oppdaging / tilkopling** | Tre steg i oppslag (WE BUILD EDD-ADR): kven er mottakaren · kva nettverk og prosess · kva endepunkt og sertifikat | [[kunnskapsbase/omgrep/finkorna-adressering]] |
| **Fraktbrev** | Informasjon frå avsendaren i konvolutten som mottakaren brukar til intern ruting | [[kunnskapsbase/omgrep/finkorna-adressering]] |
