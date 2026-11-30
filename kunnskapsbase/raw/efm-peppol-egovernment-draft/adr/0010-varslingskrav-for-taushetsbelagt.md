---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/adr/0010-varslingskrav-for-taushetsbelagt.html
ingested: 2026-11-30
sha256: 5bad025cb0af7cfa8d009bedc888645bafa661dd82996d6e894147976f94f5a6
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](../index.md)

# ADR 0010: Krav om varslingsevne for å ta imot taushetsbelagt

* **Status:** Avgjort
* **Dato:** 2026-10-20
* **Erstattar:** ingen
* **Erstatta av:** -
* **Gjeld:** Arkitektur, Sikkerheit, Meldingsformat

## Kontekst

Ei taushetsbelagt melding må ikkje bli liggjande ubehandla hos mottakaren. Den faktiske mottakaren må difor få vite at meldinga har kome inn, utan at innhaldet blir røpt. Ein mottakar som registrerer seg for den taushetsbelagde prosessen i SMP, tek på seg pliktene som følgjer med prosessen (ADR 0011).

Spørsmålet er om det skal vere eit krav at mottakaren kan varsle, og kven som skal lage varslingsteksten.

## Vurderte alternativ

* **A — Ingen krav om varsling**: hjørne 4 kan ta imot taushetsbelagt utan å varsle mottakaren.
  + **Fordel:** Hjørne 4 slepp å varsle.
  + **Ikkje valt:** meldinga kan bli liggjande ubehandla hos hjørne 4 utan at nokon oppdagar det.
* **B — Krav om varslingsevne hos hjørne 4, delegerbart til andre**: hjørne 4 må kunne varsle den faktiske mottakaren. Hjørne 4 kan overlate sjølve varslinga til andre, til dømes hjørne 3, ei plattform eller noko anna. Varslingsteksten blir laga av den som varslar, ikkje av avsendaren.
  + **Fordel:** mottakaren blir varsla om taushetsbelagt.
  + **Ulempe:**
    - Hjørne 4, eller den hjørne 4 har delegert varslinga til, må byggje og halde ved like logikk for å lage varslingsteksten sjølv.
    - Ein hjørne 4 utan varslingsevne må byggje det, eller delegere varslinga, før han kan ta imot taushetsbelagt.

## Avgjerd

Vi vel **alternativ B — krav om varslingsevne hos hjørne 4, delegerbart til andre**.

* For å kunne ta imot taushetsbelagt må hjørne 4 kunne varsle den faktiske mottakaren om at ei melding har kome inn.
* Hjørne 4 kan overlate sjølve varslinga til andre, til dømes hjørne 3, ei plattform eller noko anna. Ansvaret ligg framleis hos hjørne 4.
* Det finst ikkje noko eige varslingsfelt i meldingshovudet. Den som varslar, må difor lage varslingsteksten sjølv.
* Kravet blir ført inn i spesifikasjonen for dei prosessane og dokumenttypane som er taushetsbelagde.

## Grunngiving

* **Taushetsbelagt innhald krev varsling:** utan varsling kan ei taushetsbelagt melding bli liggjande ubehandla utan at nokon oppdagar det.

## Konsekvensar

* **Positivt:** mottakaren blir varsla om taushetsbelagt.
* **Negativt:**
  + Hjørne 4, eller den hjørne 4 har delegert varslinga til, må byggje og halde ved like eigen logikk for å lage varslingstekst. Dei får ikkje ferdig tekst frå avsendaren.
  + Ein hjørne 4 utan varslingsevne må byggje det, eller delegere varslinga, før han kan ta imot taushetsbelagt.
* **Risiko / føresetnader:**
  + Når hjørne 4 registrerer seg for den taushetsbelagde prosessen i SMP, erklærer han at han har varslingsevne (ADR 0011).
  + Avsendaren kan sjå erklæringa, men ikkje verifisere ved sendetidspunktet at hjørne 4 faktisk held ho.
  + Om varslingskravet er eller skal vere forankra i avtaleverk eller i lovverk, må undersøkast.

## Praktiske reglar

* **Gjer dette:** dokumenter i spesifikasjonen for taushetsbelagt at hjørne 4 skal varsle mottakaren.
* **Ikkje gjer dette:** ikkje legg eit eige varslingsfelt med ferdig tekst i meldingshovudet.
