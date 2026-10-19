---
title: ADR 0013 — flytte integrasjonspunktet sitt API frå hj.1 til hj.2?
created: 2026-10-06
updated: 2026-10-12
type: samanlikning
tags: [analyse, adr, malarkitektur, migrering, governance]
sources:
  - "[[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/0013-referanse-api-hjorne-1-2-og-3-4]]"
  - "[[kunnskapsbase/raw/digdir-docs/eFormidling/Utvikling/integrasjonspunkt_eformidling2_api]]"
  - "[[kunnskapsbase/raw/digdir-docs/eFormidling/Introduksjon/fagsystem]]"
  - "[[kunnskapsbase/raw/efm-peppol-egovernment-draft/06a-migrering-dpo]]"
  - "[[kunnskapsbase/raw/payment-rulebook/rulebook-1.1.0]]"
provenance: advisory
confidence: medium
---

# ADR 0013 — flytte API-et i staden for å lage eit nytt?

> [!info] Utgangspunkt
> Rune (2026-10-06): Integrasjonspunktet var i utgangspunktet tenkt som eit slikt standardisert API. Det bør vurderast å *flytte* API-et frå hj.1 til hj.2 i staden for å etablere eit nytt. Merk at dette ligg **utanfor Peppol sitt ansvarsområde**, og at det kostar fridom i integrasjonen. Ein bør sjekke om behovet faktisk finst.
> Fakta: *anchored*/*digdir-draft*. Vurderingane: *advisory*.

## Kva ADR 0013 seier
Digdir lagar eit referanse-API for hj.1↔2 og 3↔4 «etter samme mønster som DPI-API-et», for at det skal bli «raskere og enklere for kundene og aksesspunktleverandørene». Forkasta: ingen referanse-API. ADR-en drøftar verken eksisterande API-ar, kostnader eller behov. ^[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/0013-referanse-api-hjorne-1-2-og-3-4.md]

## Det som allereie finst: eFormidling 2-API-et
Integrasjonspunktet har eit dokumentert REST-API som fagsystema programmerer mot: ^[kunnskapsbase/raw/digdir-docs/eFormidling/Utvikling/integrasjonspunkt_eformidling2_api.md]
- `GET api/capabilities/{receiverid}`: kapabilitetsoppslag før sending
- `POST api/messages/out/multipart` (ettstegs, opptil 5 MB), eller `POST api/messages` + `PUT/POST api/messages/out/{id}` (fleirstegs, store meldingar)
- `GET api/statuses…` (oppslag, søk, `peek` + `DELETE`) og webhook-abonnement
- `GET api/messages/in/peek` → `pop` → `DELETE`, og abonnement på innkomande meldingar

**Sjølvdeklarering** (sidan november 2023) dokumenterer kva fagsystem som støttar API-et og prosessane. Til dømes Acos WebSak, Sikri Elements og Tieto Public360. Ho dokumenterer òg leveransemodell, mellom anna «Leverandør drifter eget integrasjonspunkt på vegne av sine kunder» (støtta av Sikri). ^[kunnskapsbase/raw/digdir-docs/eFormidling/Introduksjon/fagsystem.md] Det vil seie at integrasjonspunktet allereie blir drifta som ei teneste hos ein tredjepart, altså i praksis ei hj.2-liknande rolle.

## Framlegget: flytt API-et til hj.2
| | Nytt API etter DPI-mønsteret (ADR 0013) | eFormidling 2-API-et flytta til hj.2 |
|---|---|---|
| Fagsystemleverandørar | Må integrere på nytt | Kan behalde integrasjonen; sjølvdeklareringa gjeld vidare |
| Migrering | Fagsystemet må «legge til støtte for Peppol (direkte aksesspunkt-tilkobling)» (kap. 6a) ^[kunnskapsbase/raw/efm-peppol-egovernment-draft/06a-migrering-dpo.md] | Integrasjonspunktet blir fasa ut ved at API-et flyttar til AP-en, og fagsystemet byter berre endepunkt |
| Spesifikasjon | Ny, må lagast og forvaltast | Finst, må ryddast og versjonerast |
| Testregime | Nytt testmiljø | Gjenbruk krav og testskildringar frå sjølvdeklareringa |

## Kostnaden
1. **Kryptering og tillit (største spørsmålet).** Dette er eit konkret tilfelle av prisen for ekte ende-til-ende ([[kunnskapsbase/omgrep/prisen-for-ende-til-ende]]). Integrasjonspunktet gjer meir enn transport: oppslag, kryptering, signering, pakking og omforming av arkivmeldinga. Det skjer *i verksemda sitt domene*. Flyttar ein API-et uendra til ein kommersiell AP, krypterer AP-en, og AP-en ser klartekst. Det strir mot ADR 0004. Tre måtar å løyse det på:
   - **Delt:** Kryptering, signering og pakking blir i eit klientbibliotek hos hj.1 (opent #3), og hj.2-API-et tek imot ferdig kryptert AdministrativeMessage. API-et blir då *nesten*, men ikkje heilt, likt dagens.
   - **AP som databehandlar for avsendaren:** AP-en krypterer på vegner av verksemda etter databehandlaravtale, slik «leverandør drifter integrasjonspunkt på vegne av kunder» alt gjer. Lag 3 sluttar då hos AP-en og ikkje hos verksemda, og det må vere eit medvite val.
   - **Begge:** Avsendaren vel, og API-et støttar både ferdig krypterte og ukrypterte innsendingar.
2. **Fridom i integrasjonen.** Eit standard-API som Digdir *krev* av AP-ane, avgrensar korleis AP-ane kan konkurrere og innovere. Peppol let hj.1↔2 vere fritt. Eit krav må gå gjennom DFØ som eit PA-spesifikt krav, og då gjeld berre det som er nødvendig. Eit *referanse*-API som AP-ane står fritt til å bruke, er mindre inngripande.
3. **Utanfor Peppol sitt ansvarsområde.** Peppol regulerer ikkje hj.1↔2. Digdir kan definere API-et i eigen regi, men ikkje gjennom Peppol-spesifikasjonane.
4. **Statusvokabular.** API-et har sitt eige statusvokabular (`OPPRETTET`, `SENDT`, `MOTTATT`, `LEVERT`, `LEST`, `LEVETID_UTLOPT`, `FEIL`). Det må samordnast med Peppol MLS og lag 2-bevis ([[kunnskapsbase/omgrep/kvitteringar-og-status]]).

## Er behovet reelt? Det må sjekkast
**Signal mot:**
- ~~**Payment fjerna sitt API.**~~ *Retta 2026-10-12:* Kjelda held ikkje. Endringsloggen for Rulebook v1.0.1 (15.02.2021) seier berre «Removing information regarding SREST (8.4.2)». Kap. 8.4 handlar om open kjeldekode-komponentar (Oxalis, VEFA Peppol), så det vart fjerna ei *omtale* frå rulebooken, ikkje stadfesta at API-et er avvikla. Digdir sin ADR 0001 skriv tvert om at SREST-API-et «benyttes i Peppol Payment» (notid). Det kan stå at Enhanced Peppol ikkje standardiserer hj.1↔2 i rulebooken. ^[kunnskapsbase/raw/payment-rulebook/rulebook-1.1.0.md] ^[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/0001-bruk-av-kanal-hos-avsender.md]
- DPI-API-et vart definert fordi Digdir sjølv kjøpte AP-tenesta ([[kunnskapsbase/omgrep/dpi-som-presedens]]). Det er ikkje det same som at marknaden trong det.
- AP-leverandørane har eigne API-ar og kundeforhold. ADR 0001 seier sjølv at Tieto og Unit4 har «kanal» i API-et sitt mot hj.2.

**Signal for:**
- Mange fagsystem og verksemder har *allereie* investert i eFormidling 2-API-et og sjølvdeklareringa. Å byte API er ein kostnad for heile sektoren.
- Låg terskel for å byte AP: med eit felles API kan ei verksemd byte AP utan å endre fagsystemet.

**Spørsmål å stille før ADR-en blir låst:**
1. Kor mange verksemder og fagsystem brukar eFormidling 2-API-et i dag, og kor mange via leverandørdrifta integrasjonspunkt?
2. Vil AP-leverandørane (t.d. Tietoevry, KS) implementere eit felles API, og kva tilbyr dei i dag?
3. Kva blei erfaringa med DPI-API-et: kor mange AP-ar implementerte det?
4. Kvar skal krypteringa skje: hos hj.1 eller hos AP-en som databehandlar?

## Framlegg til ADR 0013
1. Ta med **«flytt eFormidling 2-API-et til hj.2»** som vurdert alternativ C, og grunngje valet mellom det og eit nytt API etter DPI-mønsteret.
2. Avklar **delinga av lag 3**: klientbibliotek hos hj.1 med eit API for ferdig krypterte meldingar, eller AP-en som databehandlar.
3. Hald API-et som **referanse, ikkje krav**, til behovet er dokumentert. Bruk sjølvdeklareringa som samsvarsverktøy.
4. Gjer ei **behovskartlegging** (spørsmåla over) før spesifikasjonsarbeidet startar.

## Relatert
[[kunnskapsbase/omgrep/malarkitektur]] · [[kunnskapsbase/omgrep/dpi-som-presedens]] · [[kunnskapsbase/omgrep/migrering]] · [[kunnskapsbase/omgrep/kvitteringar-og-status]] · [[kunnskapsbase/vurderingar/radgjevar-observasjonar]] (O18)
