---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/adr/0001-bruk-av-kanal-hos-avsender.html
ingested: 2026-10-05
sha256: 51de5379be76ca495e42b81a97cfa9c386547c638ec6bfbbbb9877bd797c6794
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](../index.md)

# ADR 0001: Bruk av kanal hos avsender

* **Status:** Besluttet
* **Dato:** 2026-09-14
* **Forfatter:** Workshop 2026-09-14
* **Erstatter:** ingen
* **Erstattet av:** -
* **Berører:** Arkitektur, Meldingsformat

## Kontekst

Avsender kan ha flere avgiversystemer som bruker samme aksesspunkt. For at systemene skal kunne
følge opp sine egne meldinger på en enkel måte er det ønskelig å kunne angi “kanalen” meldingen
stammer fra.

Dette er en generell problemstilling og har blitt løst på ulikt vis i ulike Peppol domener.
Eksempelvis har DPI et slikt parameter i REST-API-et som heter “kanal” og SREST-API som benyttes
i Peppol Payment har “channel”. Leverandører som Tieto og Unit4 har også kanalfunksjonalitet
via hjørne 2 REST-API-er.

Avklaringen nå er om vi skal innføre kanal som en del av formatet som hjørne 1 sender,
slik at det blir en del av standarden.

## Vurderte alternativer

* **A — kanal XML-konvolutten**: Fast felt i egovernment XML-konvolutten, forkastet da den kun skal holde på andre filer.
* **B — kanal i JWT meldingen**: Standardisert felt i den signerte JWT meldingen, fordel om alle gjør det på samme vis men vi har allerede finkornet adressering.
* **C — ikke del av formatet**: Lar dette være opp til hjørne 1 å benytte finkornet adressering eller annen løsning som hjørne 2 tilbyr.

## Beslutning

Vi velger **alternativ C — ikke del av formatet**.

## Begrunnelse

* **Finkornet adressering:** Finkornet adressering løser tilsvarende problematikk
* **Ikke behov:** Flere leverandører har også kanalfunksjonalitet i aksesspunktet

## Konsekvenser

* **Positivt:** Enklere format, konseptet kanal kan dekkes av finkornet adressering
* **Negativt:** Aksesspunkt løser “kanal” på ulikt vis (vanskeligere å bytte aksesspunkt)
* **Risiko / forutsetninger:** Forutsetter at finkornet adressering dekker behovet.

## Praktiske regler

* **Gjør dette:** Bruk finkornet adressering i JWT meldingen eller løsning som aksesspunktet (hjørne 2) tilbyr
* **Ikke gjør dette:** Ikke tillat ikke-standardisert metadata på meldingene som en hack eller workaround
