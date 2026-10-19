---
title: "Kjelde: Digdir docs og Samarbeidsportalen (eFormidling, eGovernment, DPI)"
created: 2026-10-05
updated: 2026-10-05
type: kjelde
tags: [kjelde, dpo, dpv, dpf, dpi, dpe, peppol]
sources:
  - "raw/digdir-docs/"
  - "[[kunnskapsbase/raw/articles/samarbeid-dette-er-eformidling]]"
provenance: anchored
confidence: high
---

# Kjelde: publisert Digdir-dokumentasjon

Dette er **gjeldande, publisert** dokumentasjon — grunnlaget for «dagens situasjon» i wikien. Snapshot av `felleslosninger/docs` ved commit `f97e4da` (2026-10-02), berre markdown.

## Kva som ligg i `raw/digdir-docs/`
| Del | Omfang | Mest relevant for |
|---|---|---|
| `eFormidling/` | ~75 sider: introduksjon, meldingstenester, dokumenttypar, transformasjonar, API, installasjon, krav/testing | [[kunnskapsbase/omgrep/eformidling-i-dag]] |
| `eGovernment/` | 5 sider: «Dette er Peppol eGovernment», kom i gang, prosessar/dokumenttypar, tenesteleverandørar | [[kunnskapsbase/omgrep/peppol-egovernment-domenet]] |
| `dpi-nyinfrastruktur/` | DPI-transportinfrastruktur på Peppol: arkitektur, REST-API hjørne 1↔2, sikkerheit, sertifikathandtering, identifikatorar | [[kunnskapsbase/omgrep/dpi-som-presedens]] |

Sider som er særleg nyttige å slå opp i:
- `eFormidling/Utvikling/serviceregistry_api.md` — Service Registry som fasade mot SML/SMP, FIKS, KRR, ER, FREG og Virksert; Maskinporten-scope `move/dp{o,e,i,f,v}.read`.
- `eFormidling/Utvikling/kanal.md` — dagens «kanal»-omgrep (bakgrunn for ADR 0001).
- `eFormidling/Utvikling/pa_vegne_av.md` — «på vegne av» i dag.
- `eFormidling/Utvikling/Meldingstjenester/einnsyns_meldingstjeneste.md` — **DPE** i dag; skal over på direkte eInnsyn-API (ikkje Peppol).
- `eFormidling/Utvikling/Meldingstjenester/meldingsutveksling_for_fastlegar.md` — DPH i dag (beta).
- `eFormidling/Utvikling/Dokumenttyper/standard_sbd.md`, `standard_dokumentpakke.md` — dagens SBD og ASiC-E/CMS.
- `eFormidling/Testing/krav.md` — krava bak sjølvdeklareringsregimet.

## Samarbeidsportalen
`raw/articles/samarbeid-dette-er-eformidling.md` — «Dette er eFormidling» (sist endra 17. jan. 2025): tenestene DPO/DPV/DPF/DPI, sjølvdeklarering av støtte for eFormidling 2.0, «på vegne av».

## Oppfrisking
Sjå tabellen i `SCHEMA.md`. Sidene vert redigerte i GitHub (`felleslosninger/docs`, grein `gh-pages`) — `git log` på ein sti viser endringar.
