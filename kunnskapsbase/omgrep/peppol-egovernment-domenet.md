---
title: Peppol eGovernment-domenet
created: 2026-10-05
updated: 2026-10-05
type: omgrep
tags: [peppol, governance, dpi]
sources:
  - "[[kunnskapsbase/raw/digdir-docs/eGovernment/introduksjon]]"
  - "[[kunnskapsbase/raw/digdir-docs/eGovernment/kom_i_gang]]"
  - "[[kunnskapsbase/raw/digdir-docs/eGovernment/Oversikt/tenesteleverandorar]]"
  - "[[kunnskapsbase/raw/digdir-docs/eGovernment/Oversikt/prosesser_og_dokumenttyper]]"
provenance: anchored
confidence: high
---

# Peppol eGovernment-domenet

**Peppol eGovernment** vart oppretta i 2022 som eit nytt domene i Peppol, for meldingsutveksling knytt til saksbehandling i det offentlege. Det er **registrert som eit lokalt norsk domene**, men følgjer eDelivery-referansearkitekturen og kan difor utvidast over landegrenser. ^[kunnskapsbase/raw/digdir-docs/eGovernment/introduksjon.md]

## Nøkkelfakta (publisert)
- Første bruksområde: transport for **DPI**. Pr. 2024: ~900 offentlege verksemder; **22,9 mill. meldingar i 2023**.
- Statlege verksemder er knytte til via **aksesspunktavtale levert av Tietoevry**; **KS** har eige aksesspunkt for kommunane.
- Tenesteleverandørar i dag (berre DPI): avsendar-AP Tietoevry og KS Digitale Fellestjenester; mottakar-AP digital post Posten Norge; mottakar-AP utskrift Tietoevry.
- **Digdir styrer CMB-en** for prosessar og dokumenttypar i domenet, og er ansvarleg for at dei er dokumenterte og vedlikehaldne.
- **DFØ er norsk Peppol-myndigheit (PA)**: tenesteleverandørar må signere TIA hos DFØ og føre opp «Peppol eGovernment» i Annex 4 (Authorised Peppol Service Domains), rapportere månadleg til DFØ.
- Digitaliseringsrundskrivet 2024 tilrår **eMelding** (norsk skildring av mønsteret) ved nye løysingar med meldingsutveksling.
^[kunnskapsbase/raw/digdir-docs/eGovernment/kom_i_gang.md] ^[kunnskapsbase/raw/digdir-docs/eGovernment/Oversikt/tenesteleverandorar.md]

## ELMA
ELMA er Digdir sitt SMP. Merk: Digdir sin eigen dokumentasjon seier at ELMA *tidlegare* var det einaste Peppol-SMP-et der norske organisasjonar var registrerte — i dag kan dei liggje i andre sertifiserte SMP-ar. Utkastet skriv «SML/SMP (ELMA)» som om det er eitt register. Sjå [[kunnskapsbase/vurderingar/inkonsistensar-i-utkastet]] pkt. 10.
(Kjelde: docs.digdir.no/docs/ELMA/elma_open_data, via websøk 2026-10-05; ikkje henta inn i raw.)

## Kvifor dette betyr noko for overgangen
- Sidan domenet er **lokalt og Digdir-styrt**, kan Noreg sjølv vedta prosessar, dokumenttypar, Altinn/KS/NHN som plattform-mottakarar og eventuelle «enhanced»-krav til aksesspunkt — innanfor rammene til OpenPeppol (Network Policy, Peppol MLS, PKI, rapportering).
- AP-marknaden i domenet er **tynn** (tre–fire aktørar, alle DPI-orienterte). Å flytte DPO (~1,4 mill. meldingar/år) og DPV krev at fleire AP-leverandørar tek inn domenet. Sjå [[kunnskapsbase/vurderingar/radgjevar-observasjonar]].

## Relatert
[[kunnskapsbase/omgrep/dpi-som-presedens]] · [[kunnskapsbase/omgrep/malarkitektur]] · [[kunnskapsbase/omgrep/administrativemessage-og-meldingsstruktur]]
