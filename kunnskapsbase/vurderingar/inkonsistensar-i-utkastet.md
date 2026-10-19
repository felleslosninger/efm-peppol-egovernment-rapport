---
title: Inkonsistensar og hol i utkastet
created: 2026-10-05
updated: 2026-10-12
type: vurdering
tags: [analyse, adr, meldingsformat, apne-sporsmal]
sources:
  - "raw/efm-peppol-egovernment-draft/"
  - "raw/efm-peppol-meldingsformat/"
  - "raw/digdir-docs/"
provenance: advisory
confidence: high
---

# Inkonsistensar og hol i utkastet

> [!info] Arbeidsmateriale
> Status per utkast 08.10.2026 er markert på radene og samla i [[kunnskapsbase/samanlikningar/endringar-utkast-2026-09-24-mot-2026-10-08]]. Linjetilvisingar gjeld snapshotet 24.09 i `raw/_arkiv/`.
> Oppdraget er å finne ein veg vidare, ikkje å finne feil. Denne lista er støttemateriale — konkrete, små rettingar som kan gjevast som kommentarar. Hovudbodskapen står i [[kunnskapsbase/omgrep/trelagsmodellen]].

Lint av Digdir-utkastet (sist oppdatert 2026-09-24) og spesifikasjonsrepoet (commit 6d57aa1), gjort 2026-10-05. Kvart punkt er verifisert mot råfilene med sitat/stad. Rangert etter kor mykje det kan villeie ein implementør. **Rådgjevarvurdering — ikkje Digdir-posisjon.**

## A. Interne motseiingar
| # | Funn | Bevis | Framlegg |
|---|---|---|---|
| 1 | ✅ *Retta 08.10 i samandraget.* **Opent spm. #1 (nøkkeldistribusjon) vert omtalt som ope, men er avgjort.** Samandraget og kap. 4 seier «alternativer som fortsatt er åpne (#1)»; #1 finst ikkje i kap. 7; ADR 0003 (Besluttet 17.09) valde Virksert. | `index.md:43`, `04-ende-til-ende-sikkerhet.md:17` | Fjern «(#1)» og vis til ADR 0003 |
| 2 | **ADR 0002 og 0004 seier registervalet er «fortsatt åpent»**, etter at ADR 0003 avgjorde det. | `adr/0002…:78`, `adr/0004…:101` | Sidan besluttede ADR-ar ikkje skal endrast: legg til merknad eller lag ny ADR som erstattar formuleringa |
| 3 | **ADR 0005 vs 0006 om klartekstkopi i konvolutten.** 0005: «ingen klartekstkopi av felt fra JWT-en». 0006: «om en kopi også skal ligge i klartekst i AdministrativeMessage … er en del av det åpne spørsmålet» og regelen «en klartekstkopi i konvolutten skal alltid stemme med JWT-en». | `adr/0005…`, `adr/0006…` (Risiko + Praktiske regler) | 0006 bør tilpassast 0005 (same dato, 0005 er strengast) |
| 4 | **Opne spørsmål som er vist til, men ikkje finst i kap. 7:** #6 (korleis statusar vert realiserte — 3e og ADR 0007), #9 (meldingskø/status — kap. 3-tabellen). Nummereringa hoppar over 1, 6 og 9 utan logg over kva som vart gjort med dei. | `03e…:102`, `03-maalarkitektur.md:177`, `adr/0007…` | Gjeninnfør eller marker som lukka med tilvising |
| 5 | **Brua i 06a vs diagrammet i 3a.** 06a: IP slår opp i **SML/SMP** for å avgjere Peppol eller ikkje. 3a «DPO med integrasjonspunkt»: IP spør **Service Registry**, som svarar «ikke nåbar på Peppol». | `06a…:37`, `03a…` | Avklar kven som avgjer veg i bru-perioden |

## B. Utkast vs spesifikasjonsrepo
| # | Funn | Bevis |
|---|---|---|
| 6 | **JWT-skjemaet manglar `instanceIdentifier` og `creationDateAndTime`**, som replay-vernet i kap. 4b kviler på — og `additionalProperties: false` forbyr dei. Manglar òg prioritet/referansar (ADR 0007). | `schema/jsonforjwt.json` |
| 7 | **Identifikator-namnerom sprikjer:** `urn:fdc:egovernment.no:2026:…` (administration-prosessane), `urn:fdc:digdir.no:2026:…` (helse, alle dokumenttypar), medan kap. 5 seier «same `egovernment`-profil som DPI» (`urn:fdc:digdir.no:2020:profile:egovernment:…`). `fdc`-URN (RFC 4198) føreset at utferdaren eig domenet — `egovernment.no` bør verifiserast. | `processes/*/README.md`, `05-meldingsdefinisjon.md` |
| 8 | **Payload-namnet:** repo-dømet brukar `<Egovernment>` med `SignedMessageHeader`/`DocumentPackage`; kapitla og dokumenttype-ID-en seier `AdministrativeMessage`. | `examples/administration/message/StandardBusinessDocument.xml` |
| 9 | **Tre ulike statusvokabular** (kap. 5a, `message-status.md`, `documenttypes/status`). | Sjå [[kunnskapsbase/omgrep/kvitteringar-og-status]] |
| 9b | `address`-mønsteret `^0192:[0-9]{9}$` lèt berre norsk orgnr passere — i spenning med drivaren om grensekryssande utveksling (kap. 1). | `schema/jsonforjwt.json` |

## C. Hol i omfang
| # | Funn |
|---|---|
| 10 | **«SML/SMP (ELMA)»** vert brukt som om ELMA er *det* SMP-et. Norske deltakarar kan liggje i andre sertifiserte SMP-ar (Digdir si eiga ELMA-side seier ELMA «tidlegare» var det einaste). SR-light sitt «er mottakaren registrert?» må gå via SML/DNS. *(confidence: medium)* |
| 11 | 🟡 *08.10: 3c er fylt ut; 3b, 3d, 6d framleis tomme.* **Kap. 3b–3d er tomme rammer**; 6d DPH er placeholder; ADR 0011 og 0012 har inga avgjerd (0012 har ikkje eingong alternativ). |
| 12 | ~~DPE ikkje dekt~~ **Avklart 2026-10-05 (Rune):** DPE er medvite teken ut — eInnsyn vert flytta til eit direkte API hos eInnsyn-tenesta. Att står berre ein dokumentasjonsmerknad: utkastet bør nemne avgrensinga og grunnen i kap. 1, sidan lesarar som kjenner eFormidling vil sakne DPE. |
| 13 | **«Avtalt»-prosessen** skal erstattast av veldefinerte prosessar (kap. 5), men det finst ingen migreringsveg for eksisterande avtalt-brukarar. |
| 14 | 🟡 *08.10: fallback-tabellen er erstatta av eit diagram, men taushetsbelagt er framleis ikkje med.* **Taushetsbelagt × DPV-fallback**: korleis ADR 0011 (eigen prosess) samspelar med fallback-tabellen («I SMP, men feil prosess, ikke nivå 4 → DPV») og ADR 0010 (varslingskrav på plattforma) er ikkje skildra. Framlegg til løysing: [[kunnskapsbase/omgrep/taushetsbelagt-som-kapabilitet]] |
| 15 | **Sjølvdeklarering / testregime** — eFormidling har eit etablert regime; utkastet seier ikkje om det vert vidareført for referanse-API og klientbibliotek. |
| 16 | **DPI-alignment** er ikkje kartlagd (kap. 6e seier det sjølv). |
| 17 | ⏳ *08.10: ikkje teke inn.* **ADR 0003 byggjer på eit feil premiss om CertPub.** Alternativ D blir forkasta fordi Locator «faller bort når BITS overtar CertPub». Bits-brevet 10.09.2026 (ei veke før ADR-en): «funksjonaliteten i CertPub Locator videreføres», same svar, nytt endepunkt. CertPub dekkjer òg orgnr + prosess (+ rolle), og er i bruk i DSOP og NICS, ikkje berre Payment. | `adr/0003…:28`, `adr/0003…:51`; Bits, informasjonsbrev til berørte aktørar 10.09.2026 (ikkje publisert) | Ny ADR som erstattar 0003, eller vurder D på nytt. Sjå [[kunnskapsbase/einingar/certpub]] og O13 |
| 18 | **ADR 0005 skildrar Payment-presedensen upresist.** Alternativ A blir forkasta fordi hovudet «blir ulesbart» i ein kryptert pakke, «Peppol Payment løser betalingsfiler i ASiC-E slik». Payment brukar to ASiC-lag: ytre ASiC (ukryptert, CAdES-signert, med `sbdh.xml`, manifesthash etter kryptering) rundt indre ASiC (CMS AES256-GCM). Alternativet «ytre ASiC med signert hovud + kryptert indre ASiC» er ikkje vurdert. | `adr/0005…` alt. A; [[kunnskapsbase/raw/payment-rulebook/step-5-outer-asic]] | Rett skildringa og vurder A' eksplisitt; sjå [[kunnskapsbase/samanlikningar/adr-0005-0007-mot-peppol-payment]] |

## Korleis bruke lista
Punkt 1–9 er lette å rette og bør sendast som konkrete kommentarar. Punkt 10–16 er spørsmål til Digdir. Lista vert halden ved like her; endringar i utkastet → oppdater og logg.

## Relatert
[[kunnskapsbase/vurderingar/opne-sporsmal]] · [[kunnskapsbase/vurderingar/radgjevar-observasjonar]] · [[kunnskapsbase/adr/adr-register]]
