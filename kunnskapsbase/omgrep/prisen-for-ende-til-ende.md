---
title: Prisen for ekte ende-til-ende — kapabiliteten må finnast hos begge partar
created: 2026-10-06
updated: 2026-10-13
type: omgrep
tags: [analyse, kryptering, malarkitektur, migrering, governance]
sources:
  - "[[kunnskapsbase/raw/efm-peppol-egovernment-draft/04a-kryptering]]"
  - "[[kunnskapsbase/raw/efm-peppol-egovernment-draft/03-maalarkitektur]]"
  - "[[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/0004-kryptering-til-sertifikatet-til-plattforma]]"
  - "[[kunnskapsbase/raw/digdir-docs/eFormidling/Utvikling/integrasjonspunkt_eformidling2_api]]"
provenance: advisory
confidence: high
---

# Prisen for ekte ende-til-ende

> [!abstract] Bodskapen
> **Ekte ende-til-ende-kryptering krev at kapabiliteten blir etablert hos *både* avsendaren og mottakaren, i deira eigne system.** Nøklar, kryptering, signering, nøkkelforvaltning og validering må finnast i fagsystemet (eller i ein komponent verksemda sjølv kontrollerer) i begge endar. Det er den *reelle* splitten i målarkitekturen: kva som blir bygd i partane sine system, og kva som blir sett ut til nokon andre. Alt anna er val av *kvar ende-til-ende sluttar*. *(Rune, 2026-10-06)*

## Kvifor dette må seiast tydeleg
Utkastet seier «ende-til-ende», men kvar krypteringa faktisk sluttar, varierer:
- **I dag** gjer integrasjonspunktet jobben for *begge* partar: kryptering, signering, oppslag og dekryptering, og så leverer det klartekst til fagsystemet over eFormidling 2-API-et. ^[kunnskapsbase/raw/digdir-docs/eFormidling/Utvikling/integrasjonspunkt_eformidling2_api.md] Ende-til-ende er altså frå integrasjonspunkt til integrasjonspunkt, ikkje frå fagsystem til fagsystem.
- **I målarkitekturen** blir integrasjonspunktet borte, og oppgåvene går til «avsender (klientbibliotek)» ([[kunnskapsbase/omgrep/malarkitektur]]). Kapabiliteten må difor *byggjast inn* hos fagsystemleverandørane på begge sider (opent #3).
- **For DPV, DPF og DPH** sluttar krypteringa hos plattforma (ADR 0004). Då treng berre avsendaren og plattforma kapabiliteten, ikkje sluttmottakaren.

Utan denne presiseringa ser det ut som om ende-til-ende er gratis. Det er det ikkje.

## Kvar ende-til-ende kan slutte, og kven som må byggje kapabiliteten
| Endepunkt for lag 3 | Avsendaren må ha kapabiliteten i | Mottakaren må ha kapabiliteten i | Kven ser klartekst utanom partane | Døme |
|---|---|---|---|---|
| **Fagsystem ↔ fagsystem** (ekte E2E) | Eige fagsystem / klientbibliotek | Eige fagsystem / klientbibliotek | Ingen | Målet i DPO; IETF MLS-pilot |
| **Verksemdskomponent ↔ verksemdskomponent** | Eit integrasjonspunkt (eller tilsvarande) i eige domene | Same | Ingen utanfor verksemdene | eFormidling i dag (DPO) |
| **AP som databehandlar** | AP-en, på vegner av avsendaren (avtale) | AP-en, på vegner av mottakaren | AP-en (avtaleregulert) | Leverandørdrifta integrasjonspunkt; [[kunnskapsbase/samanlikningar/adr-0013-eksisterande-api-mot-nytt]] |
| **Plattform** | Avsendaren | Plattforma (Altinn, KS, NHN) | Plattforma | ADR 0004: DPV, DPF, DPH; DPI (postkasseleverandør) |
| **Plattform med mellombels nøkkel** | Avsendaren | Plattforma *mellombels*, deretter mottakaren | Plattforma kan teknisk, men lagrar kryptert | O14 (hentemelding) |

**Regelen:** Kvar gong endepunktet flyttar seg vekk frå partane sine eigne system, blir det billegare å ta i bruk, og tilliten flyttar seg til den som held nøkkelen.

## Kva «kapabiliteten» faktisk inneber
I partane sine eigne system må følgjande finnast:
- nøkkelpar og sertifikat, med fornying og rotasjon, og publisering (CertPub/Virksert, [[kunnskapsbase/einingar/certpub]])
- oppslag av motparten sin nøkkel, og validering av kjede og status
- kryptering og dekryptering (CMS/HPKE, på sikt IETF MLS med tilstand per gruppe)
- signering og verifikasjon av meldingshovud og pakke
- trygg lagring av privatnøklar (HSM eller tilsvarande) og tilgangsstyring internt
- handtering av feil: feil nøkkel, utgått sertifikat, mislukka dekryptering

Dette er like mykje ei **organisatorisk** og **leverandørmessig** oppgåve som ei teknisk. Det må inn i *kvart* fagsystem som skal vere eit endepunkt.

## Konsekvensar på tvers av sakene
| Sak | Kva prisen betyr der |
|---|---|
| **Migrering** ([[kunnskapsbase/omgrep/migrering]]) | Utfasing av integrasjonspunktet flyttar heile kryptokapabiliteten til fagsystemleverandørane. Det er den eigentlege kostnaden ved målarkitekturen, og han må prisast og planleggjast. |
| **ADR 0004** (plattform) | Valet er i realiteten: *kven skal slippe å byggje kapabiliteten*. Sluttmottakarar bak plattforma slepp, mot at plattforma ser klartekst. |
| **ADR 0013** (API) | Kvar API-et ligg, avgjer kvar kapabiliteten ligg: eit API på hj.2 for ukrypterte innsendingar gjer AP-en til endepunkt. |
| **O14** (hentemelding) | Hentemeldinga *er* ein mekanisme for å få mottakaren til å etablere kapabiliteten. Mellombels nøkkel dekkjer tida før det skjer. |
| **O17** (taushetsbelagt) | Ein eigen nøkkel for kapabiliteten krev kapabilitet hos mottakaren *for den handsaminga*. |
| **IETF MLS** ([[kunnskapsbase/omgrep/trelagsmodellen]]) | Krev klientar med tilstand i begge endar, så kapabiliteten blir endå tyngre. Det er difor hybriden (brev med HPKE/CMS, samtalar med IETF MLS) er rett. |

## Framlegg til korleis Digdir kommuniserer dette
1. **Bruk presise nemningar:** «ende-til-ende til verksemda», «… til plattforma», «… til fagsystemet», ikkje berre «ende-til-ende».
2. **Gjer splitten eksplisitt i kapittel 4:** For kvar teneste: kven må byggje kapabiliteten, og kven ser klartekst.
3. **Pris kapabiliteten i migreringsplanen:** klientbibliotek, sjølvdeklarering for kryptokapabilitet og overgangsløysingar (AP som databehandlar, plattform).
4. **La ekte E2E vere eit val per prosess**, ikkje eit generelt løfte. Der partane har kapabiliteten (t.d. DPO mellom større etatar), kan det krevjast. Elles gjeld plattform eller databehandlar som medvitne mellomsteg.

> [!note] 13.10: meir enn nøklar *(Rune)*
> Ekte ende-til-ende krev meir enn nøkkelhandtering, kryptering og signering i ytterpunktet: ein må òg handtere interoperabilitet i innhald og pakking. «Ende-til-ende fordummar aksesspunktet til rein transport.» Aksesspunktet er likevel ikkje utan ansvar — forholdet er kontraktsregulert, og godkjenning av tenesteleverandørar og standardkontraktar er alternative verkemiddel til teknologi. Utkastet definerer i praksis ende-til-ende som hj.1–hj.4 med plattforma som hj.4; det bør seiast eksplisitt (Slack med Randi Eggum, sjå O14).

## Relatert
[[kunnskapsbase/omgrep/kryptering-og-nokkeldistribusjon]] · [[kunnskapsbase/omgrep/malarkitektur]] · [[kunnskapsbase/omgrep/trelagsmodellen]] · [[kunnskapsbase/vurderingar/radgjevar-observasjonar]] (O19)
