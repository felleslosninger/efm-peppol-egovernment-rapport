---
title: Signert meldingshovud (JWT) og integritet ende-til-ende
created: 2026-10-05
updated: 2026-10-13
type: omgrep
tags: [integritet, autorisasjon, meldingsformat, adr]
sources:
  - "[[kunnskapsbase/raw/efm-peppol-egovernment-draft/04b-integritet]]"
  - "[[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/0007-innhaldet-i-det-signerte-meldingshovudet]]"
  - "[[kunnskapsbase/raw/efm-peppol-meldingsformat/eGoverment/schema/jsonforjwt.json]]"
  - "[[kunnskapsbase/raw/digdir-docs/dpi-nyinfrastruktur/oversikt/nyinfrastruktur]]"
provenance: digdir-draft
confidence: high
---

# Signert meldingshovud (JWT)

Meldinga går gjennom kommersielle aksesspunkt som kan bli kompromitterte. Vernet må difor liggje **i meldinga, ikkje i transporten** — same mønster som DPI. Avsendaren lagar eit eige meldingshovud og signerer det som ein **JWT med virksomhetssertifikatet**. Hovudet inneheld ein **digest av dokumentpakken** og **Maskinporten-tokenet** som prov på sendeløyve. Hjørne 4 kontrollerer at signatursertifikatet samsvarer med autorisert avsendar (consumer/supplier-claim). Då kan eit kompromittert AP verken endre ruting/metadata eller injisere meldingar utan at det vert oppdaga. ^[kunnskapsbase/raw/efm-peppol-egovernment-draft/04b-integritet.md]

## Felta kap. 4b grunngir (illustrerande namn)
| Felt | Kvifor |
|---|---|
| `instanceIdentifier` | Unik ID; kopling av kvitteringar; gjentek SBDH-feltet slik at det vert E2E-signert |
| `creationDateAndTime` | Ikkje-benekting; avvising av for gamle meldingar |
| `originalSender` / `finalRecipient` | Dei **autoritative** partane hj.4 kontrollerer mot |
| `maskinportenToken` | Prov på sendeløyve |
| `documentPackageFingerprint` | Bind hovudet til akkurat denne pakken (SHA-256) |

**Replay-vern** = tidsvindauge på `creationDateAndTime` + hugse `instanceIdentifier` innanfor vindauget.

## ADR 0007 — kva hovudet skal bere (status: *Foreslått*)
Tenestenøytral, **ikkje-sensitiv** metadata som hj.2–4 skal kunne handle på utan å opne innhaldet:
identitet og tid · partar og (finkorna) adressering · autentisering/autorisasjon · binding til dokumentpakken · ruting og handsaming (prioritet, varsling, sikkerheitsnivå) · referansar · statusinformasjon.
Grensa går mellom **det som kan liggje ope for aksesspunkta** og det som ikkje kan — ikkje mellom «metadata» og «dokument». Feltnamn og format vert ikkje låst i ADR-en. ^[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/0007-innhaldet-i-det-signerte-meldingshovudet.md]

> [!tip] Lærdom frå Peppol Payment *(advisory)*
> Payment har i praksis valt det minimale hovudet som ADR 0007 forkastar. Den signerte klartekstdelen er berre ein SBDH-kopi, medan instruksjonar, metadata for mottakaren og autorisasjon (banksignatur) ligg krypterte. Argumentet mot A slår saman AP-ane (hj.2/3) og plattforma (hj.4), men hj.4 dekrypterer uansett (ADR 0004). Framlegg: del hovudet i ein klartekstdel for AP-ane og ein kryptert del for hj.4. Sjå [[kunnskapsbase/samanlikningar/adr-0005-0007-mot-peppol-payment]].

## Gap mot spesifikasjonsrepoet
`jsonforjwt.json` (commit 6d57aa1) har `sender`, `receiver`, `metadata{encryption, securityLevel}`, `asicEntryPoint`, `maskinportenToken`, `documentPackageFingerprint` — og `additionalProperties: false`. **Det manglar `instanceIdentifier` og `creationDateAndTime`**, så replay-vernet i kap. 4b kan ikkje realiserast med skjemaet slik det står. Manglar òg prioritet og referansar (ADR 0007). ^[kunnskapsbase/raw/efm-peppol-meldingsformat/eGoverment/schema/jsonforjwt.json]

> [!note] 13.10: DPoP er kanaltryggleik — meldinga treng objekttryggleik *(Rune + rådgjevar)*
> Ifølgje Rune er NHN drivaren for krav om DPoP, truleg ut frå Normen og redsla for å gjere feil (*ikkje stadfesta skriftleg* at Normen krev DPoP spesifikt). DPoP bind eit token til eit HTTP-kall (metode, URL, tidspunkt). I meldingsflyten er det ikkje noko HTTP-kall frå hj.1 til hj.4, noko ADR 0017 sjølv peikar på. Ei melding som er **signert** av avsendaren (med signert meldings-ID og tidspunkt) og **kryptert** til hj.4, vernar seg sjølv: signaturen er eit «proof of possession» på meldingsnivå. Kryptering åleine er ikkje nok, sidan alle kan kryptere til ein offentleg nøkkel. Autorisasjon må då vere ein signert påstand i meldinga, eller tokenet må krypterast til hj.4. DPoP høyrer heime på API-ledda (hj.1↔2, hj.3↔4, plattform ↔ EPJ). Framlegg: nytt alternativ **F** i ADR 0017 (token kryptert til hj.4; ADR-en har alt A–E), og autorisasjon som attestasjon i ADR 0012. Sjå [[kunnskapsbase/omgrep/arkitekturprinsipp]] (døme 2).

> [!note] 08.10: Digdir har føreslått ADR 0017 (færrast scope + DPoP) og ADR 0018 (scope per teneste). Kryptering av tokenet til hj.4 er ikkje vurdert. Sjå [[kunnskapsbase/samanlikningar/endringar-utkast-2026-09-24-mot-2026-10-08]].

> [!note] Rådgjevar — Maskinporten-tokenet i klartekst
> - JWT-payloaden er **koda, ikkje kryptert**. Maskinporten-tokenet er eit **bearer-token** og ligg dermed lesbart for kommersielle AP-ar (hj.2 og hj.3). Innanfor levetida kan det i prinsippet brukast mot andre API-ar som godtek same scope/audience. DPI gjer det same (presedens), men risikoen aukar når fleire tenester og fleire AP-ar kjem til. Tiltak å vurdere: smalt `aud`/eige scope per prosess, kort levetid, eller å erstatte tokenet med ei signert autorisasjonspåstand som ikkje kan gjenbrukast som bearer.
> - **Levetid vs asynkron levering:** Maskinporten-token har kort levetid; meldingar kan liggje i AP-kø og verte gjensende (Enhanced Peppol: 3 forsøk over 2 timar). Hj.4 må validere tokenet *slik det var ved sending*, ikkje som eit gyldig token no — dette må spesifiserast.
> - Opent spm. #8 (feilhandtering når fingeravtrykket ikkje stemmer, replay i praksis) heng direkte saman med gapa over.
> Sjå [[kunnskapsbase/vurderingar/radgjevar-observasjonar]].

## Relatert
[[kunnskapsbase/omgrep/administrativemessage-og-meldingsstruktur]] · [[kunnskapsbase/omgrep/finkorna-adressering]] · [[kunnskapsbase/omgrep/dpi-som-presedens]]
