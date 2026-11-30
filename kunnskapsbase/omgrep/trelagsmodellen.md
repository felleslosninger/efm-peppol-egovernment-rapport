---
title: Veg vidare — trelagsmodellen (eDelivery · ERDS · ende-til-ende)
created: 2026-10-05
updated: 2026-10-12
type: omgrep
tags: [analyse, malarkitektur, governance, kryptering, integritet, status, peppol]
sources:
  - "[[kunnskapsbase/raw/efm-peppol-egovernment-draft/index]]"
  - "[[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/0007-innhaldet-i-det-signerte-meldingshovudet]]"
  - "[[kunnskapsbase/raw/efm-peppol-egovernment-draft/04a-kryptering]]"
  - "[[kunnskapsbase/raw/efm-peppol-egovernment-draft/05a-kvitteringar-og-statusar]]"
provenance: advisory
confidence: medium
---

# Veg vidare — trelagsmodellen

> [!info] Status
> Arbeidshypotese frå Rune (2026-10-05), utdjupa med Hermes. **Rådgjevarposisjon — ikkje Digdir-posisjon.** Dette er hovudinngangen for oppdraget: målet er ein veg vidare som byggjer på Digdir-utkastet, ikkje ei feilliste. Feillista ([[kunnskapsbase/vurderingar/inkonsistensar-i-utkastet]]) er arbeidsmateriale.

## Modellen
| Lag | Relasjon | Ansvar | Synleg for |
|---|---|---|---|
| **3 · Ende-til-ende** | Bilateralt (eller lukka gruppe) | Konfidensialitet og integritet mellom partane, nøkkelstyring | Berre partane |
| **2 · ERDS** | Mange-til-mange **med rettsverknad** | Bevis for innsending, overlevering, avvising; identitet; tid | Bevis og hashar, ikkje innhald |
| **1 · eDelivery** | Mange-til-mange, **dør til dør** | Ruting (SML/SMP), AS4, Peppol PKI | Transportmetadata (SBDH) |

### Skilje i metadata — per lag, ikkje binært
Digdir sin ADR 0007 deler i to (sensitivt / ikkje-sensitivt, alt ikkje-sensitivt ope for alle hjørne). Trelagsmodellen deler etter **kven som treng det**:

| Kategori | Døme | Synleg for |
|---|---|---|
| Transportmetadata | Deltakar-ID, prosess, dokumenttype | Aksesspunkta (lag 1) |
| Bevismetadata | Meldings-ID, hash av innhald, tid, partar | ERDS-funksjonen (lag 2) |
| Ruting bak døra | Avdeling, HER-id, fnr, tenesteeigar | Berre mottakaren si dør (hj.4 / plattform) |
| Innhald | Forretningsdokument, vedlegg | Berre partane (lag 3) |

```mermaid
graph TB
    subgraph L3["Lag 3 · Ende-til-ende (bilateralt)"]
        A[Avsendar] <-. "IETF MLS-gruppe / HPKE·CMS" .-> B[Mottakar]
    end
    subgraph L2["Lag 2 · ERDS (rettsverknad)"]
        E1[Bevis: innsending] --> E2[Bevis: overlevering / avvising]
    end
    subgraph L1["Lag 1 · eDelivery (dør til dør)"]
        C2[AP hj.2] -- AS4 --> C3[AP hj.3]
        C2 -.-> SMP[SML/SMP]
    end
    A --> C2
    C3 --> B
    C2 -.-> E1
    C3 -.-> E2
```

## Kvar Digdir-utkastet allereie står
| Lag | I utkastet | Vurdering |
|---|---|---|
| 1 | SBDH, AS4, SML/SMP, referanse-API (ADR 0013) | **På plass** |
| 2 | Statusar + Peppol MLS ([[kunnskapsbase/omgrep/kvitteringar-og-status]]) | **Manglar** — statusar er ikkje bevis |
| 3 | ASiC-E + CMS til statisk nøkkel frå Virksert (ADR 0003/0004); signert JWT (ADR 0005–0007) | **Til stades i klassisk form** — utan forward secrecy, nøkkelforvaltning via register |
| Metadata | JWT blandar lag 2-metadata, ruting bak døra og autorisasjon | **Bør delast per lag** |

Konklusjon: utkastet har to og eit halvt lag. ADR-ane kan i hovudsak stå; dette er ei innramming og ei utviding, ikkje ein omstart.

> [!tip] Norsk presedens: Peppol Payment har alle tre lag
> Enhanced Peppol eDelivery (Payment) har AS4/SML/SMP (lag 1), REM-bevis og RC4/RC4b (lag 2) og dobbel ASiC med CMS til CertPub-nøkkel (lag 3). Metadata for behandling hos mottakaren (`CustomerIdentifier`, `UserIdentifier`) ligg i den krypterte delen. Sjå [[kunnskapsbase/samanlikningar/adr-0005-0007-mot-peppol-payment]].

## IETF MLS som lag 3
- **Peppol kan vere MLS sin Delivery Service.** IETF MLS skil Authentication Service (kven er kven) frå Delivery Service (frakt). Lag 1 treng ikkje endrast. Det er her den lagdelte modellen skil seg frå DG CNECT si kandidatliste (CIWG D3.1: AS4-over-JSON, Signal, DIDComm, Matrix + IETF MLS …), som stiller transport og E2E-protokoll opp som *alternativ* til kvarandre.
- **CertPub/Virksert → Authentication Service.** CertPub Publisher har same Difi-opphav som Virksert (namnerom `urn:fdc:difi.no:2017:virksert:v1`) og gir oppslag på deltakar × prosess × rolle; sjå [[kunnskapsbase/einingar/certpub]].
- **Virksert/SR-light → Authentication Service.** Nøkkelproblemet utkastet løyser med SR-light + Virksert er det IETF MLS løyser med KeyPackages + AS. ADR 0003 (Virksert) står; *innhaldet* i registeret utviklar seg frå sertifikat til credentials + KeyPackages.
- **Forward secrecy og post-compromise security** — éin lekt virksomhetsnøkkel opnar i dag all historisk trafikk. Gjer opent spm. #4 (PQC) til ein arkitekturgevinst, ikkje berre eit algoritmeval.
- **Grupper** uttrykkjer saker med fleire etatar, fleire fagsystem i same verksemd («kanal», ADR 0001) og einingar bak døra (finkorna adressering, ADR 0006) — med medlemskap som kan endrast.
- **Plattformmodellen vert eksplisitt:** KS/Altinn/NHN som gruppemedlem gjer tilliten synleg, og opnar ein glidande veg mot ekte E2E for sluttmottakarar som kan ta det imot (jf. ADR 0004). Hentemelding og mellombels mottakarnøkkel i Altinn er ein konkret mekanisme for dette ([[kunnskapsbase/vurderingar/radgjevar-observasjonar]] O14).
- **Forhandling som kontrollplan for lag 3.** WMP forhandlar kapabilitetar og tryggingsmodus (`tls`/`mls`) etter MCP-mønsteret, og kan publisere endepunktet i SMP ved sidan av AS4. Sjå [[kunnskapsbase/samanlikningar/forhandling-wmp-og-smp]] (O16).

> [!note] Kjelde for EU-koplinga
> **Wallet Messaging Protocol (WMP)** byggjer på JSON-RPC 2.0 og IETF MLS (RFC 9420), og har profilar for eDelivery (SMP/BDXL, AS4) og ERDS-bevis. Han er eit uavhengig utkast (v0.1, SIROS Foundation) som er meint som utgangspunkt for meldingskrava til EBW, men er ikkje del av ARF ([[kunnskapsbase/samanlikningar/forhandling-wmp-og-smp]]). At DG CNECT vurderer IETF MLS, er Rune si opplysning. CIWG D3.1 listar Matrix + IETF MLS som éin av fleire kandidatar (`Peppol - Generelt/Architecture Governance/Knowledge Base/16 - CIWG WS3 D3.x Series.md`).

> [!important] Prisen for ekte ende-til-ende
> Ekte E2E krev at kapabiliteten (nøklar, kryptering, signering, nøkkelforvaltning) finst hos **både avsendaren og mottakaren, i deira eigne system**. Det er den reelle splitten: kva som blir bygd hos partane, og kva som blir sett ut til plattform eller AP. Sjå [[kunnskapsbase/omgrep/prisen-for-ende-til-ende]].

## Det som er vanskeleg (må løysast, ikkje skjulast)
| Utfordring | Kvifor | Retning |
|---|---|---|
| **Rekkjefølgje på commits** | IETF MLS krev semje om rekkjefølgja på gruppeendringar; AS4 gir ingen ordningsgaranti | Sekvenseringsfunksjon per gruppe (hos Digdir eller deterministisk avgjerd) — **største tekniske spørsmålet** |
| **Eingongsbrev** | Mesteparten av eFormidling-trafikken er éin sending; IETF MLS gir lite meir enn moderne kryptering til publisert nøkkel | Hybrid: HPKE/CMS for brev, IETF MLS for samtalar og saksgangar |
| **Tilstand i serversystem** | IETF MLS er laga for klientar med tilstand; fagsystem køyrer i klynger | Felles klientbibliotek (opent #3) blir ein føresetnad |
| **Arkiv vs forward secrecy** | Noark og innsynsrett krev langsiktig tilgang | E2E sluttar i mottakaren sitt fagsystem/arkiv — seie det eksplisitt |
| **Kapabilitet i begge endar** | Ekte E2E krev nøklar og krypto i *både* avsendaren og mottakaren sine system; i dag gjer integrasjonspunktet dette for begge | Pris og planlegg det; vel endepunkt per prosess ([[kunnskapsbase/omgrep/prisen-for-ende-til-ende]]) |
| **Kvantesikring per lag** | Lag 3: ML-KEM i CMS (ADR 0016) kan Digdir gjere no. Lag 1 og 2: dagens AS4-stack (H2↔H3) støttar ikkje dei rette algoritmane, så Peppol må løyse det som heilskap | Del ansvaret eksplisitt: Digdir for lag 3, OpenPeppol for lag 1–2 |
| **Lag 2 ser ikkje lag 3** | ERDS-bevis kan ikkje vise til innhald ein ikkje ser | Bind bevis til hashar — same mønster som referanseattestasjonen (EBW recital 27) |

## Kan Noreg finne balansen DG CNECT ikkje finn?
Truleg ja, av tre grunnar:
1. **Lokalt Peppol-domene med Digdir-styrt CMB** — Noreg kan definere ein profil utan å vente.
2. **Ingen formattransformasjon** — utkastet har vald ein tenestenøytral konvolutt, så spenninga E2E vs SP-transformasjon er nesten fråverande. eGovernment er den beste staden i Europa å bevise lag 3 på.
3. **Byggjeklossane finst** — DPI-mønsteret, Maskinporten, Altinn-autorisasjon og Virksert dekkjer mykje av ei Authentication Service.

DG CNECT startar på blanke ark og har ein QERDS-kanal i EBW artikkel 5, som gjer lag 1–3 til *eitt* val med Q-en som juridisk kompensasjon for manglande tillit til innhaldet. Trelagsmodellen gjer «ERDS, ikkje QERDS» konkret: når lag 3 og attestasjonar gir tillit til innhaldet, treng kanalen berre vere påliteleg.

**Risiko:** norsk særveg. **Svar:** gjer det til ein *profil* som kan visast fram i EBW-ekspertgruppa — med klart skilje mellom rådgjevingsavtalen og OpenPeppol-rolla; Digdir-materiale går berre vidare når det er publisert/klarert.

## Framlegg til vegkart for Digdir
| Steg | Innhald | Byggjer på |
|---|---|---|
| 1 · Ramme | Nytt innleiingskapittel som plasserer utkastet i tre lag; ADR-ane står | Heile utkastet |
| 2 · Lag 2 | Gjer `message-status` om til ERDS-bevistypar (EN 319 522) med hash-binding; Peppol MLS vert eitt av fleire grunnlag | [[kunnskapsbase/omgrep/kvitteringar-og-status]] |
| 3 · Metadata | Del meldingshovudet per lag; krypter ruting bak døra (fnr, HER-id) til mottakaren si dør | ADR 0006/0007, [[kunnskapsbase/omgrep/finkorna-adressering]] |
| 4 · Lag 3, v1 | Behald CMS + statisk nøkkel (ADR 0004). Nøkkeloppslag via CertPub (deltakar × prosess × rolle), med Virksert som Publisher, så avsendaren får same mønster for alle mottakarar; datamodell som på sikt kan halde IETF MLS-nøkkelpakkar | [[kunnskapsbase/einingar/certpub]], O13 |
| 5 · Lag 3, pilot | Pilotér IETF MLS på éin samtaleprosess mellom to etatar (DPO-saksbehandling), med sekvensering løyst eksplisitt; vurder forhandling (WMP-mønsteret) som kontrollplan | ADR 0013 referanse-API, [[kunnskapsbase/samanlikningar/forhandling-wmp-og-smp]] |
| 6 · Posisjonering | Dokumenter den norske profilen slik at han kan brukast som innspel til EBW | [[kunnskapsbase/vurderingar/radgjevar-observasjonar]] O11–O12 |

## Opne spørsmål til vidare arbeid
- Kven driftar sekvensering og Authentication Service — Digdir, eller distribuert hos plattformene?
- Kva prosessar er «samtalar» (IETF MLS) og kva er «brev» (HPKE/CMS)? Treng ei kartlegging av DPO-trafikken.
- Kva rettsverknad treng forvaltningsmeldingar (forvaltningslova, eForvaltningsforskrifta) — avgjer kor tungt lag 2 må vere.
- Korleis lag 2-bevis i Peppol eGovernment kan anerkjennast som ERDS utan krav om kvalifisert tilbydar.

## Relatert
[[kunnskapsbase/omgrep/malarkitektur]] · [[kunnskapsbase/omgrep/signert-meldingshovud]] · [[kunnskapsbase/vurderingar/radgjevar-observasjonar]] · [[kunnskapsbase/adr/adr-register]] · [[kunnskapsbase/samanlikningar/forhandling-wmp-og-smp]]
