---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/adr/0009-forretningsmeldinga-ligg-i-asic-containeren.html
ingested: 2026-11-30
sha256: 7b81cfd265beb783fcfc97b6d9e5ea0db4ab505b1d2b755d1bfcee074bd1a311
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](../index.md)

# ADR 0009: Forretningsmeldinga ligg alltid i ASiC-E-containeren

* **Status:** Avgjort
* **Dato:** 2026-09-22
* **Erstattar:** ingen
* **Erstatta av:** -
* **Gjeld:** Arkitektur, Meldingsformat, Sikkerheit

## Kontekst

Det som blir sendt over Peppol, er ei AdministrativeMessage. Ho samlar det signerte meldingshovudet (JWT) og dokumentpakka i éin payload (ADR 0005). Dokumentpakka er ein ASiC-E-container med forretningsmeldinga, eventuelle vedlegg og signaturane deira. Forretningsmeldinga er det strukturerte innhaldet mottakaren skal behandle, til dømes ei arkivmelding eller ei dialogmelding.

Ikkje alle forretningsmeldingar krev nødvendigvis kryptering. For kvart brukstilfelle seier spesifikasjonen om det er prosessen eller dokumenttypen som avgjer om meldinga blir kryptert (ADR 0026). For dei som skal krypterast, blir heile ASiC-E-containeren lagd i ein krypteringskonvolutt. JWT-en er lesbar for alle ledd uansett, òg før dekryptering, så ei ukryptert forretningsmelding kunne i prinsippet liggje der i staden. Spørsmålet er om ho skal gjere det, eller om forretningsmeldinga skal liggje i ASiC-E-containeren uansett kryptering.

## Vurderte alternativ

* **A — Plassering avhengig av kryptering**: forretningsmeldinga ligg i ASiC-E-containeren når ho skal krypterast, og i JWT-en når ho ikkje skal krypterast.
  + **Fordel:** ei ukryptert melding slepp å bli pakka i ASiC-E.
  + **Ikkje valt:** to ulike strukturar for same type forsending, som både avsendar og mottakar må handtere kvar for seg.
* **B — Alltid i ASiC-E-containeren**: forretningsmeldinga ligg i ASiC-E uansett om ho er kryptert eller ikkje.
  + **Fordel:** éin struktur å spesifisere, byggje og validere.
  + **Ulempe:** ei ukryptert forretningsmelding må òg pakkast i ASiC-E-containeren.

## Avgjerd

Vi vel **alternativ B — alltid i ASiC-E-containeren**: forretningsmeldinga ligg i ASiC-E-containeren, anten forsendinga er kryptert eller ikkje.

## Grunngiving

* **Same kode i begge tilfella:** avsendar byggjer containeren likt og mottakar les han likt.
* **Forretningsmeldinga ligg på same plass:** ho ligg same stad i meldingsstrukturen i begge tilfella.

## Konsekvensar

* **Positivt:** éin struktur å spesifisere, byggje og validere.
* **Negativt:** mottakaren må alltid pakke ut ASiC-E-containeren, også for små og ukrypterte meldingar, og det gir litt meir arbeid enn ei melding utan container.
* **Risiko / føresetnader:** spesifikasjonen må fastsetje kvar i containeren forretningsmeldinga ligg, slik at mottakaren finn ho (ADR 0027).

## Praktiske reglar

* **Gjer dette:** legg forretningsmeldinga i ASiC-E-containeren, og legg containeren i ein krypteringskonvolutt når meldinga skal krypterast (ADR 0026).
* **Ikkje gjer dette:** ikkje flytt forretningsmeldinga ut av containeren fordi forsendinga er ukryptert.
