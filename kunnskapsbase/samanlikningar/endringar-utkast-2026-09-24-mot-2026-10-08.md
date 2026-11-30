---
title: Endringar i Digdir-utkastet 24.09 → 08.10.2026 (ADR 0014–0018)
created: 2026-10-12
updated: 2026-10-12
type: samanlikning
tags: [analyse, adr, kjelde, kryptering, autorisasjon, dpv, dpi]
sources:
  - "[[kunnskapsbase/raw/_arkiv/efm-peppol-egovernment-draft-2026-10-08/index]]"
  - "[[kunnskapsbase/raw/_arkiv/efm-peppol-egovernment-draft-2026-10-08/adr/0014-vedtak-til-innbygger-altinn-fallback]]"
  - "[[kunnskapsbase/raw/_arkiv/efm-peppol-egovernment-draft-2026-10-08/adr/0015-informasjon-til-innbygger-overstyring-av-reservasjon]]"
  - "[[kunnskapsbase/raw/_arkiv/efm-peppol-egovernment-draft-2026-10-08/adr/0016-pqc-for-ende-til-ende-kryptering]]"
  - "[[kunnskapsbase/raw/_arkiv/efm-peppol-egovernment-draft-2026-10-08/adr/0017-begrense-misbruk-av-maskinporten-token-i-meldingshodet]]"
  - "[[kunnskapsbase/raw/_arkiv/efm-peppol-egovernment-draft-2026-10-08/adr/0018-scope-per-meldingstjeneste]]"
  - "[[kunnskapsbase/raw/_arkiv/efm-peppol-egovernment-draft-2026-10-08/03-maalarkitektur]]"
  - "[[kunnskapsbase/raw/_arkiv/efm-peppol-egovernment-draft-2026-10-08/03c-dpv-maalarkitektur]]"
  - "[[kunnskapsbase/raw/_arkiv/efm-peppol-egovernment-draft-2026-10-08/04a-kryptering]]"
  - "[[kunnskapsbase/raw/_arkiv/efm-peppol-egovernment-draft-2026-10-08/07-aapne-sporsmaal]]"
provenance: advisory
confidence: high
---

# Endringar i utkastet 24.09 → 08.10.2026

> [!info] Kjelde
> Utkastet blei henta på nytt 2026-10-12 (sist oppdatert 2026-10-08 12:25:52 UTC, 41 sider). Den førre versjonen ligg i `raw/_arkiv/efm-peppol-egovernment-draft-2026-09-24/`, sidan eldre analysesider viser til linjer der. Fakta om utkastet er *digdir-draft*; vurderingane er *advisory*.

## Fem nye ADR-ar
| Nr | Tittel | Status | Kva | Kopling til våre observasjonar |
|---|---|---|---|---|
| **0014** | Vedtak til innbygger: Altinn-fallback | Besluttet 05.10 | Fallback-logikken (KRR: reservert → varsling → postkasse) ligg i **SR-light**. I punkt 4 returnerer SR-light to svar (utskrift og DPV), og avsendaren vel. | SR-light blir ein regelmotor, ikkje berre eit oppslag, og ein sentral køyretidsavhengnad ([[kunnskapsbase/omgrep/sr-light-og-dpv-fallback]]). **Rune:** KRR er ein *mapping* mellom innbyggaren og den juridiske personen (postkasseleverandøren) hen har valt. Det er postkassen som er H4 og som det blir kommunisert med, og det er det som gjer at eFormidling og Peppol kan gjenbrukast. |
| **0015** | Informasjon til innbygger: overstyring av reservasjon | Besluttet 05.10 | Altinn handhevar kven som kan overstyre reservasjon, t.d. med eige Maskinporten-scope, fordi Altinn er nåbar for alle via SMP. | Godt grep, men det same som O17: ein *kapabilitet med plikter* handheva hos mottakaren. Autentiseringa fram til Altinn er framleis uavklart (ADR 0012). |
| **0016** | Post-kvantesikker E2E med CMS | *Foreslått* 07.10 | Behald CMS, byt RSA-OAEP med **ML-KEM** via `KEMRecipientInfo` (RFC 9629/9936). Overgang mottakar for mottakar etter publisert nøkkel. Hybrid, parametersett og AES-GCM er opne. | Svarar på O10 for lag 3. **Rune:** Kvantesikring må òg handterast av Peppol som heilskap. Dagens AS4-versjon og teknologistack støttar ikkje dei rette algoritmane. Det gjeld primært H2↔H3 og påverkar lag 1 og 2 i trelagsmodellen. Ende-til-ende kan løysast slik ADR-en føreslår. Gir **ikkje** forward secrecy. Krev at nøkkelregisteret og utferdarane kan handtere ML-KEM-nøklar, noko CertPub-spørsmålet (O13) må ta stilling til. Prisen er kapabilitet hos *begge* partar (O19). |
| **0017** | Avgrense misbruk av Maskinporten-tokenet | *Foreslått* 08.10 | Færrast mogleg scope (B) og **DPoP** (C) der det er støtta. Forkasta: audience-avgrensing som hovudtiltak, eige token. | Svarar på merknaden vår om berartoken i klartekst. **Ikkje vurdert:** å kryptere tokenet til hj.4 eller erstatte det med ein signert påstand (Payment-lærdom 3, [[kunnskapsbase/samanlikningar/adr-0005-0007-mot-peppol-payment]]). ADR-en peikar sjølv på at DPoP er laga for HTTP-kall, ikkje meldingar. |
| **0018** | Scope per meldingsteneste | *Foreslått* 08.10 | Eitt felles «eGovernment»-scope for DPO, DPV og DPF, og eigne scope for DPI og DPH, fordi avsendaren ikkje veit leveringsvegen før SR-light-oppslaget. | Følgjer av fallback-modellen. Skilnaden mellom plattformer må styrast med tilgangslister hos plattforma, altså kapabilitet og autorisasjon hos mottakaren (O17). |

## Endringar i kapitla
| Stad | Endring | Merknad |
|---|---|---|
| Samandrag (`index`) | Seier no at SR-light hentar nøkkelen frå **Virksert** (ADR 0003). Ny bolk om Digital DPV og innbyggarar. | Opent spørsmål #1 er ikkje lenger omtalt som ope (funn 1 er retta). **CertPub-korreksjonen (funn 17) er ikkje teken inn**; ADR 0003 er uendra. |
| Kap. 3 | Fallback-tabellen er erstatta av eit avgjerdsdiagram. Ny bolk om DPI-vedtak. Nye DPV-volumtal frå Altinn 3 (feb.–sep. 2026). | DPV taushetsbelagt: ~33 000 meldingar, 89 % under 1 MB. DPV administrasjon: ~235 000, 93,5 % under 1 MB. Taushetsbelagt er framleis ikkje med i diagrammet (funn 14). |
| Kap. 3c DPV | Ikkje lenger tom: **Altinn Melding Proxy** mellom Altinn sin AP (hj.3) og Altinn Melding (hj.4), med autentisering (Maskinporten-token), omsetjing, ruting og kvitteringar. **Digital DPV** blir migrert inn i DPI. | Proxyen verifiserer tokenet, så hj.4-sida treng det, og det kan krypterast til henne (ADR 0017). Digital DPV vs Digital: varslingsfelta (revarsel, kanal) kan gå tapt. |
| Kap. 4a | Ny bolk om PQC (jf. ADR 0016). | Avgrensa til E2E; AS4 og TLS er utanfor. |
| Kap. 6b DPV | Det opne vegvalet om autentisering og autorisering er fjerna; fasane er forenkla. | Avgjort *implisitt* gjennom Altinn Melding Proxy. Bør stå som ADR. |
| Kap. 6c DPF | Føresetnaden «FIKS forblir den sentrale fellesplattformen» er fjerna; KS vel veg. | — |
| Kap. 6e DPI | Ny vinkling: brukarar som når DPI via integrasjonspunktet, må leggje om. Digital DPV er nemnd. | — |
| Kap. 7 #7 | **Test av store filer:** modifisert Oxalis-NG 1.5.0 med full strøyming klarte 8 samtidige på 500 MB og opptil 1 GB. Det som står att: diskplass, tidsavbrot, om andre AP-ar tåler det, krav i avtaleverket. Ekstern lagring som alternativ. | Viktig nytt faktum: minnebruken er ei implementasjonsgrense, ikkje ei AS4-grense ([[kunnskapsbase/omgrep/transport-og-store-meldingar]]). **Rune:** Fokuser på reelle og ønskte bruksmønster. Meldingsutveksling eignar seg dårleg for store filer. |
| ADR 0000–0013 | Berre feltet «Forfatter» er fjerna. Innhaldet er uendra. | ADR 0003, 0005, 0006 og 0007 er altså ikkje endra etter innspela våre. |

## Status for funn i [[kunnskapsbase/vurderingar/inkonsistensar-i-utkastet]]
| Funn | Status 08.10 |
|---|---|
| 1 · #1 omtalt som ope | **Retta** i samandraget |
| 2 · «fortsatt åpent» i ADR 0002/0004 | Står att (ADR-ane er uendra) |
| 11 · tomme rammer | 3c er fylt ut; 3b, 3d og 6d er framleis tomme |
| 14 · taushetsbelagt × fallback | Står att (diagrammet har ikkje taushetsbelagt) |
| 17 · CertPub | Står att |
| 18 · Payment i ADR 0005 | Står att |

## Kva dette betyr for oppdraget
- Teamet arbeider raskt og tek tak i tryggleik (PQC, token, scope). Fleire av observasjonane våre (O10, Maskinporten-tokenet) blir no handsama, men med andre verkemiddel enn dei vi peikte på.
- **Mønsteret går igjen:** autorisasjon og plikter blir lagde hos mottakaren eller plattforma (0015, 0018, Altinn Melding Proxy). Det styrkjer argumentet for *kapabilitetar med plikter* (O17) og for å kryptere det som berre hj.4 treng (ADR 0007, D2).
- **SR-light veks** (0014, 0018): frå oppslag til regelmotor. Det bør drøftast opent: sentral avhengnad, SLA, og forholdet til CertPub.
- Innspela våre om ADR 0003, 0005, 0006 og 0007 er ikkje tekne inn enno, og kan takast opp i oppstartsmøtet.

## Relatert
[[kunnskapsbase/adr/adr-register]] · [[kunnskapsbase/kjelder/efm-peppol-egovernment-draft]] · [[kunnskapsbase/vurderingar/radgjevar-observasjonar]]
