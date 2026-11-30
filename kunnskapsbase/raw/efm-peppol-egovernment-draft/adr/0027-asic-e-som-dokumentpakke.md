---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/adr/0027-asic-e-som-dokumentpakke.html
ingested: 2026-11-30
sha256: 648514ad3e641e7c2531acd267e4979d38389709e9213370a7e60eb8fbcda3f9
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](../index.md)

# ADR 0027: ASiC-E som format for dokumentpakka

* **Status:** Avgjort
* **Dato:** 2026-10-26
* **Erstattar:** ingen
* **Erstatta av:** -
* **Gjeld:** Meldingsformat, Sikkerheit

## Kontekst

Dokumentpakka skal samle forretningsmeldinga og vedlegga i éin container (ADR 0009) og vere signert, slik at mottakaren kan verifisere innhaldet etter dekryptering. I løysinga med integrasjonspunkt er dokumentpakka ein ASiC-E-container signert med CAdES (kap. 4a). DPI brukar òg ASiC-E.

ASiC er standardisert av ETSI i [EN 319 162-1 V1.1.1](https://www.etsi.org/deliver/etsi_en/319100_319199/31916201/01.01.01_60/en_31916201v010101p.pdf) og finst i to variantar: ASiC-S for éi fil og ASiC-E for fleire filer. Signaturen kan vere CAdES eller XAdES. ASiC definerer ikkje kryptering. Det er handtert i ADR 0028.

## Vurderte alternativ

* **A — ASiC-E**: dokumentpakka er ein ASiC-E-container med forretningsmeldinga, vedlegga og signaturen.
  + **Fordel:**
    - Fleire filer i éin container, med éin signatur over alle.
    - Standardisert av ETSI.
    - Same format som eFormidling og DPI brukar i dag.
  + **Ulempe:**
    - Meir krevjande å byggje enn ei vanleg ZIP-fil, sidan manifest, mimetype og signaturfiler må vere rette.
    - Standarden har fleire variantar, så eGovernment må seie kva delar som skal brukast. Det blir fastsett i spesifikasjonen.
* **B — ASiC-S**: dokumentpakka er ein ASiC-S-container.
  + **Fordel:** enklare struktur.
  + **Ikkje valt:** ASiC-S held éi fil, så forretningsmeldinga og vedlegga måtte pakkast i ei eiga fil inne i containeren.
* **C — Vanleg ZIP-fil utan eigen signatur**: dokumentpakka er ei ZIP-fil, og integriteten blir sikra gjennom fingeravtrykket (digest) i det signerte meldingshovudet (JWT).
  + **Fordel:** enklast å byggje.
  + **Ikkje valt:**
    - Innhaldet har ingen eigen signatur, så mottakaren kan ikkje verifisere dokumentpakka utan meldingshovudet.
    - Det blir eit eige format som ikkje følgjer nokon standard.

## Avgjerd

Vi vel **alternativ A — dokumentpakka er ein ASiC-E-container**.

## Grunngiving

* **Fleire filer:** forretningsmeldinga og vedlegga ligg i same container (ADR 0009).
* **Eigen signatur:** innhaldet kan verifiserast etter dekryptering, uavhengig av meldingshovudet.
* **Standardisert:** ASiC-E er ein ETSI-standard.
* **Kjent format:** eFormidling og DPI brukar ASiC-E i dag.

## Konsekvensar

* **Positivt:** mottakarar som tek imot frå integrasjonspunktet i dag, kjenner formatet.
* **Negativt:** avsendaren må byggje og signere ASiC-E-containeren rett sjølv (ADR 0025).
* **Risiko / føresetnader:**
  + eGovernment må spesifisere signaturformat (CAdES eller XAdES), profil og filstruktur.
  + Integrasjonspunktet kan ha spesialtilpassingar som ikkje følgjer standard ASiC-E (ADR 0025).

## Praktiske reglar

* **Gjer dette:** legg forretningsmeldinga og vedlegga i ein ASiC-E-container og signer han etter spesifikasjonen.
* **Ikkje gjer dette:** ikkje bruk ASiC-S eller ei vanleg ZIP-fil som dokumentpakke.
