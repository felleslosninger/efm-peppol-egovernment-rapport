---
title: Forhandling i staden for oppslag — WMP, kapabilitetar og SMP
created: 2026-10-06
updated: 2026-10-06
type: samanlikning
tags: [analyse, adressering, oppslag, governance, kryptering, status, peppol]
sources:
  - "[[kunnskapsbase/raw/wmp/README]]"
  - "[[kunnskapsbase/raw/wmp/spec/wmp-core]]"
  - "[[kunnskapsbase/raw/wmp/spec/wmp-edelivery]]"
  - "[[kunnskapsbase/raw/wmp/spec/wmp-evidence]]"
  - "[[kunnskapsbase/raw/wmp/spec/wmp-invitation]]"
  - "[[kunnskapsbase/raw/wmp/spec/wmp-mls]]"
  - "[[kunnskapsbase/raw/wmp/spec/wmp-transport]]"
  - "[[kunnskapsbase/raw/wmp/spec/wmp-usecases]]"
provenance: advisory
confidence: medium
---

# Forhandling i staden for oppslag — WMP og SMP

> [!info] Utgangspunkt og proveniens
> Rune (2026-10-06): Ein meir «moderne» måte å løyse adressering bak verksemdsnivå på er **forhandling**, slik Wallet Messaging Protocol (WMP) legg opp til etter mønster frå Model Context Protocol (MCP). Kan eit slikt endepunkt publiserast i SMP, på lik linje med ein ERDS-kapabilitet?
> Fakta om WMP er henta frå spesifikasjonane (SIROS Foundation, commit `952237a`, 2026-10-07) og er *anchored*. Vurderingane er *advisory*.

## Kort svar
**Ja, og WMP-utkastet har allereie spesifisert det.** WMP sin eDelivery-profil definerer eigne transportprofilar for SMP (`bdxr-transport-wmp-ws-v0p1`, `bdxr-transport-wmp-https-v0p1`) og prosessidentifikatorar per WMP-kapabilitet (`wmp-general`, `wmp-evidence`, `wmp-mcp` …), som kan liggje **side om side med AS4** under same deltakar-ID. ^[kunnskapsbase/raw/wmp/spec/wmp-edelivery.md] Det **tekniske** spørsmålet er difor løyst på papiret. Det **governance-messige** er ikkje: Peppol-kodelista v9.7 har berre éin aktiv transportprofil (AS4), så eit WMP-endepunkt i Peppol-SMP krev endring på nettverksnivå. Det er ei av dørene Rune som Peppol-arkitekt prøver å halde lukka.

## Kva WMP er
- «A multi-party messaging protocol built on **JSON-RPC 2.0** and **MLS** (RFC 9420), designed for wallet-to-wallet, human-to-agent, and human-to-organization communication.» ^[kunnskapsbase/raw/wmp/README.md]
- **Status:** «Draft — This is an early-stage specification … The drafts is the result of an interactive dialoge with an AI coding agent. The intent is that this be used as the basis of discussion and possibly the starting point of specification work targeting the EU business wallet messaging requirements.» SIROS Foundation eig spesifikasjonen og vil gi han vidare til eit standardiseringsorgan.
- Credenco (sekundærkjelde): uavhengig utkast v0.1.0 frå april 2026, ikkje del av EUDI-ARF, og ingen gjennomføringsakt viser til han. Ein bør følgje med på han, men ikkje byggje mot han.
- Profilar: kjerne, transport, IETF MLS, OpenID4VCI/VP, **evidence (ERDS)**, **eDelivery (SMP/BDXL, AS4)**, **invitation**, WebAuthn.

### Forhandlingsmodellen
- «Modeled after MCP's `initialize` handshake. The initiator offers capabilities; the responder selects the intersection it supports.» ^[kunnskapsbase/raw/wmp/spec/wmp-core.md]
- Standardkapabilitetar: `messaging`, `flows`, `sign`, `mcp`, `relay`, `offline`, `resolve`. Profilar legg til fleire (t.d. `oid4vp`, `evidence`).
- **Tryggingsmodus blir òg forhandla:** `tls` (mottakaren behandlar klartekst), `mls` (ende-til-ende) eller `mls-optional` (per kapabilitet). Kapabilitetar kan forhandlast på nytt undervegs (`wmp.capability.update`).
- `wmp.resolve` slår opp metadata i økta, og **invitation**-profilen bootstrappar første kontakt med ein signert, eingongs invitasjon (QR, lenkje, e-post).

### Kopling til eDelivery og ERDS
| WMP | eDelivery / ERDS |
|---|---|
| Identifikator `ebcore:iso6523:0192:<orgnr>`, kan mappast til `iso6523-actorid-upis::0192:<orgnr>` | Peppol-deltakar-ID |
| BDXL → SMP → WMP-endepunkt + sertifikat | SML/SMP-oppslag |
| AS4/WMP-gateway, migrering i fire fasar (dobbel registrering → kapabilitetar → WMP først → AS4 ut) | Sameksistens med AS4 |
| Evidence-profil: lagra og vidaresend, firehjørne og utvida modell etter EN 319 522 | ERDS-bevis (lag 2) |
| «WMP eDelivery + ERDS Conformance»: kvalifiserte sertifikat i SMP, kvalifiserte tidsstempel | QERDS |

**Parallellen til ERDS-kapabilitet:** EN 319 522-4-3 har ei `ERDSMetadata`-utviding til OASIS SMP 2.0 som annonserer ERDS-identifikator, styringsorgan, profil, tryggingsnivå og om tenesta er EU-kvalifisert (Rune sin Peppol-KB: `Peppol - Generelt/Architecture Governance/Knowledge Base/17 - QERDS Gap Analysis (Detail).md`). Begge er *kapabilitetsannonsering i SMP*, og begge krev at Peppol aksepterer meir enn AS4 i SMP-en.

## Kvifor forhandling løyser adresseringsproblemet
ADR 0006 sin største svakheit er at avsendaren må kjenne mottakaren sine interne verdiar, og at det ikkje finst noko oppslag ([[kunnskapsbase/omgrep/finkorna-adressering]], O15). Forhandling snur dette:

| Oppslag (i dag) | Forhandling (WMP-mønster) |
|---|---|
| Avsendaren må vite på førehand kva mottakaren støttar | Avsendaren tilbyr, og mottakaren svarar med det hen kan |
| Statisk i SMP/CertPub | Dynamisk per økt eller sak, og kan endrast undervegs |
| Nøkkel er éin statisk publisert verdi | Tryggingsmodus og nøkkel (IETF MLS) blir etablerte i økta |
| Interne destinasjonar: eksponerte eller ukjende | Mottakaren kan tilby roller eller einingar *for denne saka* utan å publisere strukturen |
| Hentemelding må byggjast eige (O14) | Invitation-profilen *er* ein hentemelding |

Forhandling er altså den lausaste koplinga: avsendaren treng berre vite *at* mottakaren kan forhandle.

## Tre (fire) vegar å publisere endepunktet på
| Veg | Kva | Styring | For | Mot |
|---|---|---|---|---|
| **A · WMP-transportprofil i Peppol-SMP** | Slik WMP-profilen spesifiserer | OpenPeppol: eDelivery CMB, RFC, kodeliste for transportprofilar | Éitt oppslag; same SMP for AS4 og WMP; i tråd med ERDSMetadata-sporet | Endring på nettverksnivå, tek tid; «andre transport» fragmenterer nettverket; WMP er umoden |
| **B · Forhandling som meldingar over AS4** | Eigne dokumenttypar i eGovernment (spørjing → tilbod → aksept) | Digdir sin domene-CMB | Heilt innanfor domenet; ingen endring i Peppol | Asynkront og tregt; mistar det interaktive; mange rundar over AS4 |
| **C · Forhandlingsendepunkt utanfor Peppol** | Endepunktet publisert i SR-light/CertPub eller `/.well-known/wmp-configuration` | Digdir, eller Bits for CertPub | Rask å prøve ut; ingen Peppol-endring; WMP sin eDelivery-profil støttar `.well-known` | Endå eit oppslag; to økosystem å forvalte |
| **D · Hybrid (framlegg)** | Forhandling via C (eller A på sikt) som kontrollplan; levering av store meldingar over Peppol AS4 med dei forhandla parametrane | Digdir no, OpenPeppol seinare | Brukar kvar teknologi der han er sterk: WMP sin standard maksstorleik er 64 KiB, medan eFormidling-meldingar kan vere opptil 1 GB | To protokollar i same flyt |

**Kopling til trelagsmodellen** ([[kunnskapsbase/omgrep/trelagsmodellen]]): Peppol AS4 er lag 1 (Delivery Service). WMP-økta er kontrollplanet for lag 3: ho forhandlar IETF MLS-gruppe, roller og tryggingsmodus. WMP evidence kan gi bevis i lag 2. Dette er den lagdelte balansen: ein vel *ikkje* mellom AS4 og ein moderne protokoll, men lèt dei ta kvar sitt lag.

## Det som må vurderast
- **Modenskap:** v0.1, éin aktør, eit utkast laga i dialog med ein KI-agent. Eignar seg for å utforske og som innspel, ikkje som grunnlag for produksjon no.
- **Rolleskilje:** Veg A er eit OpenPeppol-spørsmål. Digdir kan peike på behovet, men det må handsamast i OpenPeppol og ikkje gjennom denne rådgjevinga.
- **Nedgraderingsangrep:** Ei forhandling må vere autentisert slik at eit mellomledd ikkje kan presse partane ned frå `mls` til `tls`. Spesifikasjonen tek ikkje opp dette eksplisitt; det må sjekkast.
- **Styring av vokabularet:** Kapabilitetar og roller som skal forhandlast, treng den same styrte katalogen som rolleadressering (O15). Forhandling flyttar styringa, men fjernar henne ikkje.
- **Fullmakter og agentar:** Ein MCP-kapabilitet (`wmp-mcp`) opnar for at agentar handlar på vegner av verksemder. Det krev fullmakter, til dømes attestasjonar frå EBW (jf. WE BUILD).
- **Begge partar må vere tilgjengelege:** Forhandling krev at mottakaren (eller ein relé) svarar. `offline` og relé finst i WMP, men det er ein annan driftsmodell enn AS4.

## Framlegg til Digdir
1. Ta forhandling med som **vurdert alternativ** i ein revidert ADR 0006 (eller ein ny ADR) om adressering.
2. Pilotér veg **C/D** på éin prosess: forhandling av rolle og tryggingsmodus for ein DPO-samtale, og levering over Peppol. Det kan gjerast saman med IETF MLS-piloten (trelagsmodellen, steg 5).
3. Følg WMP og ERDSMetadata-sporet i EBW og WE BUILD; veg A blir aktuell først når Peppol opnar for kapabilitetsannonsering utover AS4.

## Relatert
[[kunnskapsbase/omgrep/finkorna-adressering]] · [[kunnskapsbase/vurderingar/radgjevar-observasjonar]] (O14, O15, O16) · [[kunnskapsbase/einingar/certpub]] · [[kunnskapsbase/omgrep/trelagsmodellen]]
