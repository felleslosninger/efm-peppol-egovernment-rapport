---
title: Kvitteringar og statusar
created: 2026-10-05
updated: 2026-10-06
type: omgrep
tags: [status, transport, peppol, meldingsformat]
sources:
  - "[[kunnskapsbase/raw/efm-peppol-egovernment-draft/05a-kvitteringar-og-statusar]]"
  - "[[kunnskapsbase/raw/efm-peppol-meldingsformat/draft/formats/message-status]]"
  - "[[kunnskapsbase/raw/efm-peppol-meldingsformat/eGoverment/documenttypes/status/README]]"
  - "[[kunnskapsbase/raw/digdir-docs/eFormidling/Utvikling/Meldingstjenester/eformidlings_meldingstjeneste]]"
provenance: digdir-draft
confidence: medium
contested: true
---

# Kvitteringar og statusar

To slag statusar (kap. 5a):
1. **Frå mottakar (hj.4)** om handsaminga — mottatt, lagt i innboks, lese, handsama. Går som **vanlege Peppol-meldingar** hj.4 → hj.1 med eigne dokumenttypar.
2. **Transportstatusar i Peppol** — AS4-kvittering/feilsignal hj.3 → hj.2, og **Message Level Status (Peppol MLS)** hj.3 → hj.2 etter leveringsforsøk mot hj.4: `AP` (levert m/ stadfesting), `AB` (levert u/ stadfesting), `RE` (avvist, med årsakskode). Hj.2 gir dei vidare til hj.1, t.d. via eit endepunkt hj.1 pollar. ^[kunnskapsbase/raw/efm-peppol-egovernment-draft/05a-kvitteringar-og-statusar.md]

## Transportstatusar hj.2 → hj.1 (forslag i kap. 5a)
| Status | Tyding |
|---|---|
| `RECEIVED_FOR_SENDING` | hj.2 har teke imot |
| `REJECTED_BEFORE_SENDING` | Validering feila hos hj.2 |
| `LOOKUP_FAILED` | Mottakar ikkje i SML/SMP for dokumenttypen |
| `DELIVERED_TO_AP` | AS4-kvittering frå hj.3 |
| `TRANSPORT_FAILED` | AS4 feila |
| `DELIVERED_CONFIRMED` | Peppol MLS `AP` |
| `DELIVERED_UNCONFIRMED` | Peppol MLS `AB` |
| `REJECTED_IN_NETWORK` | Peppol MLS `RE` |

## Tre ulike statusvokabular i kjeldene (ikkje samordna)
| Kjelde | Verdiar |
|---|---|
| Kap. 5a (utkastet) | `RECEIVED_FOR_SENDING` … `REJECTED_IN_NETWORK` (sjå over) |
| `draft/formats/message-status.md` | felt `status` ∈ `RECEIVED_C2`, `DELIVERED_C3`, `ARRIVED_C4`, `FAILED`; i tillegg ei «random forslag»-liste `SUBMITTED`, `RECEIVED_BY_C3`, `RETRYING`, `CONFIRMATION_MISSING`, `DELIVERY_CONFIRMED`, `FORWARDED_UNCONFIRMED`, `AVAILABLE`, `READ`, `IN_PROGRESS`, `PROCESSED`, `REJECTED`, `FAILED` |
| `documenttypes/status/README.md` | `LEVERT`, `FEIL`, `LEVETID_UTLØPT` |
| (Dagens eFormidling, til samanlikning) | `OPPRETTET`, `SENDT`, `MOTTATT`, `LEVERT`, `LEST`, `INNKOMMENDE_MOTTATT`, `INNKOMMENDE_LEVERT` |
^[kunnskapsbase/raw/efm-peppol-meldingsformat/draft/formats/message-status.md]

## message-status-forslaget (spesifikasjonsrepoet)
Felles JSON-format for rapportering frå **alle hjørne** (C2/C3/C4), sendt som JWT i AdministrativeMessage. Felt m.a.: `originalMessageId`, `originalEnvelopeId` (kopling mot Peppol MLS), `reportedBy{corner, systemId}`, `source` (C2/AS4/MLS/C4), `stage` (SUBMISSION…PROCESSING), `originalStatusCode` (bevarer Peppol MLS-kode), `reasonCode`, `retryable`, `retryResponsibility`, `sequenceNumber`, `final`. Idé: obligatoriske kvitteringar som eigne dokumenttypar (`message-status-delivered`) slik at avsendar kan registrere seg for dei og ignorere valfrie. Alternativ som er nemnt: Peppol `ApplicationResponse`.

> [!note] Rådgjevar
> - **Samordne vokabularet** før referanse-API-et (ADR 0013) vert spesifisert (eFormidling 2-API-et har `OPPRETTET`/`SENDT`/`MOTTATT`/`LEVERT`/`LEST`, sjå [[kunnskapsbase/samanlikningar/adr-0013-eksisterande-api-mot-nytt]]) — statusane er det fagsystema faktisk programmerer mot.
> - **Tidslinja for Peppol MLS** (frå Rune sin Peppol-KB): Peppol MLS-spesifikasjonen v1.1.0; innfasing T1 1. jul. 2026, T2 28. feb. 2027, T3 31. mar. 2027. Å *ta imot* Peppol MLS er MUST for alle SP-ar; å *generere positiv* Peppol MLS er opt-in — og PA-ar kan krevje `MLS_TYPE` i eigne krav. Digdir kan som domeneeigar krevje `ALWAYS_SEND` i eGovernment.
> - Peppol MLS har **inga kryptografisk kopling** mellom melding og status, og AS4-kvittering + Peppol MLS er ikkje **ERDS-bevis** (EN 319 522: innsending, overlevering). For forvaltningsmeldingar med rettsverknad (vedtak, fristar) bør statusmodellen vurderast opp mot bevisbehovet. Sjå `Peppol - Generelt/Architecture Governance/Knowledge Base/17 - QERDS Gap Analysis (Detail).md`.
> - ADR 0007 seier at det er ope om statusar skal realiserast i meldingshovudet, som eigne forretningsmeldingar eller via Peppol MLS — men dette står ikkje i kap. 7.

## Relatert
[[kunnskapsbase/omgrep/administrativemessage-og-meldingsstruktur]] · [[kunnskapsbase/omgrep/malarkitektur]] · [[kunnskapsbase/vurderingar/opne-sporsmal]]
