---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/adr/0013-referanse-api-hjorne-1-2-og-3-4.html
ingested: 2026-10-05
sha256: 250b59eaa5e4db7581e3aab73f265d683b338ce97290d5a7bcde83df9d3ee609
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](../index.md)

# ADR 0013: Referanse-API for hjørne 1↔2 og 3↔4

* **Status:** Besluttet
* **Dato:** 2026-09-23
* **Forfatter:** Teamet
* **Erstatter:** ingen
* **Erstattet av:** -
* **Berører:** Arkitektur

## Kontekst

Peppol-spesifikasjonene standardiserer transporten mellom aksesspunktene (hjørne 2↔3). Kommunikasjonen mellom fagsystem og aksesspunkt (hjørne 1↔2) og mellom aksesspunkt og mottaker (hjørne 3↔4) er ikke standardisert i Peppol.

## Vurderte alternativer

* **A — Ingen referanse-API**: aksesspunktleverandør og brukere definerer grensensitt mellom hverandre. Fordel: ingen ny standard å utarbeide og forvalte. Forkastet: Går for alternativ B slik at brukere kan kjappere og lettere ta i bruk eGovernment
* **B — Referanse-API etter DPI-mønsteret**: Digdir lager eit referanseapi som kan benyttes på samme måte som det blei gjort med DPI-Apiet. Målet er å gjøre det raskere og enklere for både kundene og aksesspunktleverandørene å ta eGovernment i bruk.

## Beslutning

Vi velger **alternativ B — referanse-API etter DPI-mønsteret**: Digdir lager et referanse-API aksesspunktleverandørene kan implementere, etter samme mønster som DPI-API-et, for å gjøre det raskere og enklere for kundene og aksesspunktleverandørene å ta eGovernment i bruk.

## Begrunnelse

Et referanse-API gjør det raskere og enklere for kundene og aksesspunktleverandørene å ta eGovernment i bruk. Siden Digdir lager API-et, kan Digdir også bistå aksesspunktleverandørene og sette opp et testmiljø der API-et er identisk med det som brukes i produksjon mellom aksesspunktene som har tatt det i bruk.

## Konsekvenser

* **Positivt:** brukere og aksesspunktleverandørene kan ta eGovernment i bruk raskere, siden de kan bygge mot en kjent, felles spesifikasjon i stedet for å forhandle grensesnitt seg imellom. Siden Digdir lager API-et, kan Digdir også bistå aksesspunktleverandørene og sette opp et testmiljø der API-et er identisk med det som brukes i produksjon mellom aksesspunktene som har tatt det i bruk.

## Praktiske regler

* **Gjør dette:** bygg referanse-API-et med utgangspunkt i DPI-API-et.
