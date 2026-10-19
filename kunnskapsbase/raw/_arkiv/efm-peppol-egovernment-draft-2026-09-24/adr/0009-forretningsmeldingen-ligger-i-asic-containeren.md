---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/adr/0009-forretningsmeldingen-ligger-i-asic-containeren.html
ingested: 2026-10-05
sha256: 7e8b3ac38fa2a36c53dd4d692c1d24b083e88acbb888c265e05058de79073dc7
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](../index.md)

# ADR 0009: Forretningsmeldingen ligger alltid i ASiC-E-containeren

* **Status:** Besluttet
* **Dato:** 2026-09-14
* **Forfatter:** Teamet
* **Erstatter:** ingen
* **Erstattet av:** -
* **Berører:** Arkitektur, Meldingsformat, Sikkerhet

## Kontekst

Det som sendes over Peppol, er en AdministrativeMessage. Den samler det signerte meldingshodet (JWT) og dokumentpakken i én payload (ADR 0005). Dokumentpakken er en ASiC-E-container med forretningsmeldingen, det strukturerte innholdet mottakeren skal behandle, for eksempel en arkivmelding eller en dialogmelding, sammen med eventuelle vedlegg og signaturene deres.

Ikke alle forretningsmeldinger krever nødvendigvis kryptering. Hvilke dokumenttyper som skal krypteres, defineres per type i spesifikasjonsrepoet (ADR 0005), og for de som skal det, legges hele ASiC-E-containeren i en krypteringskonvolutt. JWT-en er lesbar for alle ledd uansett, også før dekryptering, så en ukryptert forretningsmelding kunne i prinsippet ligge der i stedet. Spørsmålet er om den skal gjøre det, eller om forretningsmeldingen skal ligge i ASiC-E-containeren uansett kryptering.

## Vurderte alternativer

* **A — Plassering avhengig av kryptering**: forretningsmeldingen ligger i ASiC-E-containeren når den skal krypteres, og i JWT-en når den ikke skal krypteres. Fordel: en ukryptert melding slipper å pakkes i ASiC-E. Ulempe: to ulike strukturer for samme type forsendelse, som både avsender og mottaker må håndtere hver for seg.
* **B — Alltid i ASiC-E-containeren**: forretningsmeldingen ligger i ASIC-E uansett om den er kryptert eller ikke

## Beslutning

Vi velger **alternativ B — alltid i ASiC-E-containeren**: forretningsmeldingen ligger i ASiC-E-containeren, så forretningsmeldingen ligger samme sted enten forsendelsen er kryptert eller ikke.

## Begrunnelse

* **Samme kode i begge tilfellene:** avsender bygger containeren likt og mottaker leser den likt.
* **Forretningsmeldingen ligger på samme plass** Forretnigsmeldingen ligger på samme plass i meldingsstrukturen.

## Konsekvenser

* **Positivt:** én struktur å spesifisere, bygge og validere.

## Praktiske regler

* **Gjør dette:** legg forretningsmeldingen i ASiC-E-containeren, og legg containeren i en krypteringskonvolutt når dokumenttypen krever kryptering.
* **Ikke gjør dette:** ikke flytt forretningsmeldingen ut av containeren fordi forsendelsen er ukryptert.
