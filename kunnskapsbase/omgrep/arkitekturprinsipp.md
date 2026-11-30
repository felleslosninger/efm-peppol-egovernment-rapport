---
title: Prinsipp for vegen vidare — tre lag, laus kopling, opne dører
created: 2026-10-13
updated: 2026-11-30
type: omgrep
tags: [analyse, prinsipp, trelagsmodell, rapport]
sources:
  - "[[kunnskapsbase/raw/articles/digdir-overordnede-arkitekturprinsipper]]"
  - "[[kunnskapsbase/raw/efm-peppol-egovernment-draft/04b-integritet]]"
  - "[[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/0017-avgrense-misbruk-av-maskinporten-token-i-meldingshovudet]]"
provenance: advisory
confidence: medium
---

# Prinsipp for vegen vidare

> [!info] Opphav
> Formulert av Rune i ein diskusjon med Randi Eggum (Digdir) om ADR 0004, 13.10.2026. Rådgjevarsyn (*advisory*), ikkje Peppol- eller Digdir-prinsipp. Grunnstamme for sesjon 2 (fredag 16.10).

## Rune si oppsummering (ordrett)
> «Tre lag med meldingsutveksling der ein skrur til stikka for kvart lag (PoP - Plain Old Peppol, ERDS og ende til ende/sikker kommunikasjon med EUBW), laus kobling mellom avsendar og mottakar som mogleg (og løys kompleksitet så nærme kjelda som mogleg) og til slutt hald dører opne framfor å stenge dei. Kjem til å argumentere hardt for at kostnaden stig eksponensielt med laga, primært med rot i at det lagar tette koblingar (t.d. ein må vite sertifikatet) og stenger fort dører.»

## Fire prinsipp
| # | Prinsipp | Kva det betyr | Nærmaste etablerte prinsipp |
|---|---|---|---|
| P1 | **Tre lag — stram til per lag** | PoP (Plain Old Peppol, dør til dør), ERDS (bevis med rettsverknad), ende-til-ende / sikker kommunikasjon (EUBW). Krava blir strengare for kvart lag, og eit lag blir berre teke i bruk når behovet krev det. | Peppol: *Clear separation between Payload and Transfer*; EIF: proporsjonalitet |
| P2 | **Lausast mogleg kopling mellom avsendar og mottakar** | Avsendaren skal ikkje måtte kjenne mottakaren si interne organisering, plattform eller sertifikat. «Det viktige for avsendar er at meldinga faktisk kjem fram – ikkje kvar den går via.» | Peppol: *Loose coupling*, *Dynamic discovery*, CH *Connect once – reach all* |
| P3 | **Løys kompleksitet så nær kjelda som mogleg** | Det som berre mottakaren treng (intern ruting, roller, nøklar), blir løyst hos mottakaren, ikkje lagt på avsendaren eller nettverket. | Digdir 2: *Ta arkitekturbeslutninger på rett nivå*; EIF: subsidiaritet |
| P4 | **Hald dører opne framfor å stengje dei** | Vel løysingar som tillet seinare overgang (t.d. EUBW-lommebok, ekte ende-til-ende), og unngå reglar som stengjer vegen. | Peppol: CH *Flexible – Adaptable*; PCIW *Maintenance friendly* |

## Påstanden om kostnad
**Kostnaden stig eksponensielt med laga**, fordi kvart lag skaper tettare kopling (avsendaren må t.d. kjenne sertifikatet til mottakaren) og fort stengjer dører. *Dette er ein tese som skal argumenterast for, ikkje eit dokumentert funn.* Den kan underbyggjast med:
- Lag 1: berre oppslag i SMP, ingen kjennskap til mottakaren utover ID.
- Lag 2: krav til bevis, tidsstempel, identifisering — og plattformer som må godkjennast (ERDS/QERDS).
- Lag 3: nøkkeldistribusjon, kapabilitet hos *begge* partar, innhaldsinteroperabilitet og pakking i ytterpunktet ([[kunnskapsbase/omgrep/prisen-for-ende-til-ende]]).

## Brukt på ADR 0004 (døme frå diskusjonen)
| Prinsipp | Kva det seier om ADR 0004 |
|---|---|
| P1 | Diskusjonen høyrer heime i øvste lag. Dei fleste meldingar treng ikkje det. |
| P2 | Same oppslag for avsendaren uansett om mottakaren er Altinn, eigen kapabilitet eller ei lommebok (jf. CertPub, O13). |
| P3 | Plattforma (hj.4) løyser tilgangsstyring internt — men då må det seiast at ende-til-ende sluttar der. |
| P4 | Ikkje skriv at ekte ende-til-ende «ikke» er eit mål; plant EUBW-lommebok som framtidig alternativ. |

## Brukt på autorisasjon av avsendaren (ADR 0012/0017) — døme 2
**Utgangspunkt:** Meldingshovudet er ein avsendarsignert JWT i dokumentpakken med `maskinportenToken` som «bevis på at avsender hadde sendetillatelse» (kap. 4b). ADR 0017 føreset at tokenet ligg der, og avviser audience-avgrensing fordi tokenet «skal kunne verifiseres av flere ledd (hjørne 2, 3 og 4)». ^[kunnskapsbase/raw/efm-peppol-egovernment-draft/04b-integritet.md] ^[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/0017-avgrense-misbruk-av-maskinporten-token-i-meldingshovudet.md]

**Poenget (Rune, 13.10):** Når aksesspunkta skal verifisere forretningsautorisasjon i nyttelasta, endrar det strengt teke Peppol. Mønsteret er at mottakaren (eller tenesteeigaren) har autorisert avsendaren til ei oppgåve — same mønster som «approved supplier»-attestasjonen i EUBW/WE BUILD. Spørsmålet er om dei som treng slik autorisasjon, bør skyvast opp på lag 3.

| Prinsipp | Vurdering |
|---|---|
| P3 Kompleksitet nær kjelda | Regelen er eigd av mottakar/tenesteeigar → verifiser hos hj.4, ikkje hos AP |
| P2 Laus kopling | Token i alle meldingar bind alle avsendarar til norsk Maskinporten per teneste; stengjer for EU-avsendarar |
| P1 Tre lag | *Identifisering* av avsendaren: lag 2 (ERDS). *Løyve* til å sende ein type melding: lag 3, saman med signatur og kryptering |
| Peppol payload/transfer | AP-ar autoriserer ikkje sluttbrukarar; verifisering berre hos hj.4 krev inga Peppol-endring |
| P4 Opne dører | Attestasjon (approved supplier / autoritet) passar EUBW; token er norsk særløysing |
| Kostnadstesen | Berre tenester som treng det, betaler for lag 3; vanleg post går som PoP |

**Kven utferdar autorisasjonen:** bilateralt → mottakaren (approved supplier); DPI → Digdir; DPH → helsesektoren/NHN. Maskinporten-scope er ein sentral variant av det same. Ein attestasjon lever lenger, kan trekkjast og verifiserast ved framkomst — det løyser levetidsproblemet ADR 0017 peikar på.

**Konklusjon (advisory):** Autorisasjon av avsendaren er ein lag 3-eigenskap. Tenestene som treng han (DPI, DPH, taushetsbelagt), har alt ende-til-ende-sikring, så tillegget er lite. ADR 0017 blir nesten overflødig dersom tokenet ligg i den krypterte delen til hj.4. Spørsmålet høyrer heime i ADR 0012.

**Revidert standpunkt (Rune, 30.11):** Konklusjonen over er for streng. Det er eit reelt **«fail fast»-argument**: uønskt trafikk bør stoppast så tidleg som mogleg, også hos hj.2 og hj.3, slik ADR 0012 (avgjort 2026-10-20) opnar for. Scopet er nasjonale Digdir-tenester, ikkje alle typar aktørar. Det avgjerande er difor ikkje *kvar* kontrollen skjer, men at kravet **heng saman med endepunktet** (teneste, prosess eller dokumenttype) og ikkje blir eit blankokrav på alle meldingar. Hj.4 har framleis det siste ordet. Sjå rapporten 4.1 og [[kunnskapsbase/sporsmal/adr-0017-dpop-og-autorisasjon]].

**Motargument (opphavleg, 13.10):** hj.3 kan ville stoppe uautorisert trafikk før levering (svar: AP-ansvar er kontraktsregulert); volumet er stort (DPI 22,9 mill. i 2023, men alt E2E); attestasjonar for DPI/DPH finst ikkje enno — token no, attestasjon på sikt (kan forankrast via digitaliseringsrundskrivet). Detaljane i WE BUILD-scenarioet er *ikkje sjekka mot spesifikasjonen*.

Opne spørsmål frå diskusjonen (ADR 0004): kva kriterium gjer ei plattform til ein du kan stole på; aktivt val vs. default; mottakaren sin rett til å velje kanal. Sjå [[kunnskapsbase/vurderingar/radgjevar-observasjonar]] (O14, oppfølging 13.10).

## Relatert
[[kunnskapsbase/omgrep/trelagsmodellen]] · [[kunnskapsbase/omgrep/prisen-for-ende-til-ende]]
