---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/adr/0011-taushetsbelagt-egen-prosess-i-smp.html
ingested: 2026-10-12
sha256: 8acf105b1e939e6b490d3ecad668bfe67585a809a5e42d6914cab603a76664c5
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](../index.md)

# ADR 0011: Taushetsbelagt skal være egen, identifiserbar enhet i SMP

* **Status:** Foreslått
* **Dato:** 2026-09-22
* **Erstatter:** ingen
* **Erstattet av:** -
* **Berører:** Arkitektur, Meldingsformat

## Kontekst

Avsenderen skal kunne se av registreringen i SMP om en gitt mottaker kan ta imot taushetsbelagt. I eFormidling med integrasjonspunkt er taushetsbelagt saksbehandling en egen prosess, atskilt fra vanlig saksbehandling, men med samme dokumenttype, arkivmelding (kap. 5). Om målmodellen trenger en egen prosess, en egen dokumenttype, eller begge, er ikke avklart.

## Vurderte alternativer

* **A — Ingen eget skille**: taushetsbelagt merkes bare med et flagg eller en attributt inne i en delt saksbehandling-prosess. Fordel: færre enheter å holde styr på i SMP. Ulempe: avsenderen kan ikke se av SMP-registreringen alene om mottakeren støtter taushetsbelagt.
* **B — Egen, registrerbar enhet**: taushetsbelagt skilles ut som en egen prosess og/eller dokumenttype i SMP.

## Beslutning

## Begrunnelse

## Konsekvenser

## Praktiske regler
