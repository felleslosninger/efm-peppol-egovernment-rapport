---
title: Indeks
created: 2026-10-05
updated: 2026-11-30
type: indeks
tags: [ordliste]
sources:
  - "eigen syntese"
provenance: advisory
---

# Indeks — kunnskapsbase for rapporten om meldingsutveksling og Peppol

> Innhaldskatalog. Kvar side står under typen sin med éi line samandrag. Les denne først.
> Sist oppdatert: 2026-10-20 | Sider: 44

**Start her:** [[kunnskapsbase/omgrep/trelagsmodellen]] · [[kunnskapsbase/omgrep/meldingsutveksling-som-overlevering]] · [[kunnskapsbase/omgrep/arkitekturprinsipp]] · [[rapport/rapport|Rapporten]]

## Rapporten ↔ kunnskapsbasen
| Del i rapporten | Viktigaste sider |
|---|---|
| 1 Meldingsutveksling | [[kunnskapsbase/omgrep/meldingsutveksling-som-overlevering]], [[kunnskapsbase/omgrep/transport-og-store-meldingar]] |
| 2 Trendar | [[kunnskapsbase/einingar/ebw]], [[kunnskapsbase/einingar/wmp]], [[kunnskapsbase/einingar/openpeppol]] |
| 3 Arkitekturprinsipp | [[kunnskapsbase/omgrep/arkitekturprinsipp]] |
| 4 Trelagsmodellen | [[kunnskapsbase/omgrep/trelagsmodellen]], [[kunnskapsbase/omgrep/prisen-for-ende-til-ende]], [[kunnskapsbase/omgrep/kvitteringar-og-status]] |
| 5 Tilrådingar | [[kunnskapsbase/adr/adr-register]], [[kunnskapsbase/vurderingar/radgjevar-observasjonar]], samanlikningane |

## Einingar
- [[kunnskapsbase/einingar/altinn]] — Digdir-plattform for DPV; hj.4 med Altinn Melding Proxy; reserveveg og handheving (ADR 0014/0015)
- [[kunnskapsbase/einingar/certpub]] — Dynamisk sertifikatoppslag (deltakar × prosess × rolle); Bits vidarefører Locator — premiss for ADR 0003
- [[kunnskapsbase/einingar/digdir]] — Forvaltar fellesløysingane; eIDAS 2-ansvar; verkemiddel som digitaliseringsrundskrivet
- [[kunnskapsbase/einingar/ebw]] — EBW-forslaget: sikker kanal = QERDS, katalog, plikter for offentlege organ; ikkje i EØS
- [[kunnskapsbase/einingar/ks-fiks]] — Kommunane sin plattform (DPF); fleire postkassar som roller; bekymringsmeldinga
- [[kunnskapsbase/einingar/norsk-helsenett]] — Hj.3/4 for DPH; drivar for DPoP-krav (Normen)
- [[kunnskapsbase/einingar/openpeppol]] — Forvaltar Peppol; omfangstal mai 2026; ISO 27001-krav
- [[kunnskapsbase/einingar/peppol-payment]] — Norsk presedens for alle tre lag: transport, REM-bevis, CMS-kryptering via CertPub
- [[kunnskapsbase/einingar/wmp]] — Uavhengig protokollutkast (JSON-RPC + IETF MLS) for dialog og forhandling

## Omgrep
- [[kunnskapsbase/omgrep/administrativemessage-og-meldingsstruktur]] — Den tenestenøytrale konvolutten i utkastet
- [[kunnskapsbase/omgrep/arkitekturprinsipp]] — P1–P4 (tre lag, laus kopling, kompleksitet nær kjelda, opne dører) brukte på ADR 0004 og autorisasjon
- [[kunnskapsbase/omgrep/dph-helsemeldingar]] — Helsemeldingar via NHN og HER-id
- [[kunnskapsbase/omgrep/dpi-som-presedens]] — DPI som modell: KRR koplar innbyggjar til postkasseleverandør (hj.4)
- [[kunnskapsbase/omgrep/eformidling-i-dag]] — Integrasjonspunktet, SR og kanalane DPO/DPV/DPF/DPH/DPI
- [[kunnskapsbase/omgrep/finkorna-adressering]] — Seks mekanismar for adressering bak døra (ADR 0006)
- [[kunnskapsbase/omgrep/hjorne-ansvar]] — Kven gjer kva i firehjørnemodellen; kryptering stoppar transformasjon, signering ikkje
- [[kunnskapsbase/omgrep/kryptering-og-nokkeldistribusjon]] — CMS, plattformsertifikat, nøkkeloppslag, PQC
- [[kunnskapsbase/omgrep/kvitteringar-og-status]] — AS4-kvittering, Peppol MLS og kvifor det ikkje er ERDS-bevis
- [[kunnskapsbase/omgrep/malarkitektur]] — Firehjørnemodellen for eFormidling i utkastet
- [[kunnskapsbase/omgrep/meldingsutveksling-som-overlevering]] — Stafettpinnen: meldingsutveksling som overlevering av ansvar; skilje mot datadeling
- [[kunnskapsbase/omgrep/migrering]] — Migreringsfasar per kanal
- [[kunnskapsbase/omgrep/peppol-egovernment-domenet]] — Det norske lokale domenet (2022)
- [[kunnskapsbase/omgrep/prisen-for-ende-til-ende]] — Ekte E2E krev kapabilitet hos begge partar; sei alltid kvar E2E sluttar
- [[kunnskapsbase/omgrep/signert-meldingshovud]] — JWT-hovudet, Maskinporten-token, DPoP vs meldingsnivå
- [[kunnskapsbase/omgrep/sr-light-og-dpv-fallback]] — SR-light som oppslag og regelmotor; reservevegar
- [[kunnskapsbase/omgrep/strukturerte-data-og-innebygde-attestasjonar]] — Bli kvitt PDF-ar; verifiserbare fakta (VC) i nyttelasta
- [[kunnskapsbase/omgrep/taushetsbelagt-som-kapabilitet]] — Taushetsbelagt som kapabilitet med plikter, inkl. varsling
- [[kunnskapsbase/omgrep/transport-og-store-meldingar]] — AS4, storleiksgrenser; store filer som referanse
- [[kunnskapsbase/omgrep/trelagsmodellen]] — Hovudinngang: eDelivery · ERDS · ende-til-ende, metadata per lag, vegkart

## Samanlikningar
- [[kunnskapsbase/samanlikningar/adr-0005-0007-mot-peppol-payment]] — Konvolutt og hovud i utkastet mot Payment; D1/D2-framlegg
- [[kunnskapsbase/samanlikningar/adr-0013-eksisterande-api-mot-nytt]] — Flytte eFormidling 2-API-et til hj.2 vs nytt referanse-API
- [[kunnskapsbase/samanlikningar/endringar-utkast-2026-09-24-mot-2026-10-08]] — Kva som er nytt i utkastet 08.10 (ADR 0014–0018)
- [[kunnskapsbase/samanlikningar/endringar-utkast-2026-10-08-mot-2026-11-26]] — Kva som er nytt i utkastet 26.11 (ADR 0019–0037, endra avgjerder i 0002–0018)
- [[kunnskapsbase/samanlikningar/forhandling-wmp-og-smp]] — Oppslag vs forhandling; vegane A–D

## Spørsmål
- [[kunnskapsbase/sporsmal/adr-0017-dpop-og-autorisasjon]] — DPoP er kanaltryggleik; alternativ F; autorisasjon høyrer til lag 3

## Vurderingar (rådgjevar)
- [[kunnskapsbase/vurderingar/inkonsistensar-i-utkastet]] — Arbeidsliste over hol og motseiingar, med status
- [[kunnskapsbase/vurderingar/opne-sporsmal]] — Samla register over opne spørsmål
- [[kunnskapsbase/vurderingar/radgjevar-observasjonar]] — Rådgjevarobservasjonar O1–O21

## ADR
- [[kunnskapsbase/adr/adr-register]] — Alle ADR 0001–0018 med status, avhengnader og merknader

## Kjelder
- [[kunnskapsbase/kjelder/digdir-docs]] — docs.digdir.no og Samarbeidsportalen
- [[kunnskapsbase/kjelder/digdir-strategi-og-mulighetsstudie]] — Strategi 2023 og mulighetsstudie 2025 — ikkje i repoet, berre korte sitat
- [[kunnskapsbase/kjelder/ebw-forslaget]] — COM(2025) 838 ordrett frå EUR-Lex
- [[kunnskapsbase/kjelder/efm-peppol-egovernment-draft]] — Digdir sitt arbeidsutkast — versjonar og oppfrisking
- [[kunnskapsbase/kjelder/efm-peppol-meldingsformat]] — Spesifikasjonsrepoet for meldingsformat

## Anna
- [[kunnskapsbase/ordliste]] — Omgrep og forkortingar
- [[kunnskapsbase/SCHEMA]] — konvensjonar og taksonomi
- [[kunnskapsbase/log]] — logg
