---
title: "Kjelde: eFormidling til Peppol (efm-peppol-egovernment-draft)"
created: 2026-10-05
updated: 2026-11-30
type: kjelde
tags: [kjelde, malarkitektur, migrering, adr]
sources:
  - "[[kunnskapsbase/raw/efm-peppol-egovernment-draft/index]]"
provenance: digdir-draft
confidence: high
---

# Kjelde: eFormidling til Peppol — Digdir sitt arbeidsutkast

**URL:** https://felleslosninger.github.io/efm-peppol-egovernment-draft/
**Status i kjelda:** «Utkast», sist oppdatert **2026-11-26 12:19 UTC** (henta på nytt 2026-11-30; 62 sider, ADR 0001–0037, no på nynorsk). Førre snapshot (2026-10-08) ligg i `raw/_arkiv/efm-peppol-egovernment-draft-2026-10-08/`, og den før det i `raw/_arkiv/efm-peppol-egovernment-draft-2026-09-24/`. Endringane er oppsummerte i [[kunnskapsbase/samanlikningar/endringar-utkast-2026-10-08-mot-2026-11-26]] og [[kunnskapsbase/samanlikningar/endringar-utkast-2026-09-24-mot-2026-10-08]]. Kjeldekoden ligg ikkje offentleg, så vi crawlar GitHub Pages-utgåva.
**Råfiler:** `raw/efm-peppol-egovernment-draft/` (36 sider, ~200 000 teikn, mermaid-diagram bevarte), figurar i `raw/assets/efm-peppol-egovernment-draft/`.

## Kva det er
Forslag til korleis meldingstenestene **DPO, DPV, DPF og DPH** kan flyttast frå dagens integrasjonspunkt-baserte løysing til Peppol eGovernment. DPI er allereie på Peppol og vert berre «aligna». Dokumentet er skrive som eit levande arkitekturdokument med ADR-vedlegg; ADR-ane er bindande for kapitla når dei har status *Besluttet*.

## Kapittel og kva wiki-side som dekkjer dei
| Kap. | Tema | Wiki-side |
|---|---|---|
| 1 | Bakgrunn, drivarar, mål | [[kunnskapsbase/omgrep/eformidling-i-dag]], [[kunnskapsbase/omgrep/malarkitektur]] |
| 2 | Dagens arkitektur | [[kunnskapsbase/omgrep/eformidling-i-dag]] |
| 3 | Målarkitektur (firehjørne, komponentar, ansvarsdeling, AS4/storleik) | [[kunnskapsbase/omgrep/malarkitektur]], [[kunnskapsbase/omgrep/transport-og-store-meldingar]] |
| 3 (adresseoppslag) | SR-light, DPV-fallback | [[kunnskapsbase/omgrep/sr-light-og-dpv-fallback]] |
| 3a | Sekvensdiagram per brukstilfelle | [[kunnskapsbase/omgrep/malarkitektur]] (lenkjer), rådiagram i raw |
| 3b–3d | DPO/DPV/DPF-spesifikt | 3b og 3d er **tomme rammer**; 3c (DPV) er fylt ut 08.10: Altinn Melding Proxy, Digital DPV inn i DPI ([[kunnskapsbase/samanlikningar/endringar-utkast-2026-09-24-mot-2026-10-08]]) |
| 3e | DPH-målarkitektur | [[kunnskapsbase/omgrep/dph-helsemeldingar]] |
| 4, 4a | Ende-til-ende-kryptering | [[kunnskapsbase/omgrep/kryptering-og-nokkeldistribusjon]] |
| 4b | Integritet, signert meldingshovud | [[kunnskapsbase/omgrep/signert-meldingshovud]] |
| 5 | Meldingsdefinisjon, AdministrativeMessage, finkorna adressering | [[kunnskapsbase/omgrep/administrativemessage-og-meldingsstruktur]], [[kunnskapsbase/omgrep/finkorna-adressering]] |
| 5a | Kvitteringar og statusar | [[kunnskapsbase/omgrep/kvitteringar-og-status]] |
| 6, 6a–6e | Migreringsstrategi per teneste | [[kunnskapsbase/omgrep/migrering]] |
| 7 | Opne spørsmål | [[kunnskapsbase/vurderingar/opne-sporsmal]] |
| ADR | 13 ADR-ar + mal | [[kunnskapsbase/adr/adr-register]] |

## Kjernebodskap (samandrag frå kjelda)
- Integrasjonspunktet vert erstatta av Peppol-aksesspunkt; SML/SMP («ELMA») tek over ruting og kapabilitetsoppslag.
- SMP gir ikkje mottakaren sin krypteringsnøkkel → hjørne 1 gjer **eitt oppslag mot SR-light**, som returnerer leveringsveg (inkl. DPV-fallback) og nøkkel.
- Meldinga vert pakka i **AdministrativeMessage** (etter DPI-mønsteret «Innbyggerpost») = signert meldingshovud (JWT) + kryptert dokumentpakke (ASiC-E/CMS), og ikkje noko anna.
- Finkorna adressering (avdeling, HER-id, fnr) ligg i JWT-en; Peppol-adressa er alltid på verksemdsnivå.
- Transport mellom aksesspunkta standardiserast til AS4.
^[kunnskapsbase/raw/efm-peppol-egovernment-draft/index.md]

## Modenheit (vår vurdering)
- Sterkast utarbeidd: kap. 3, 4a, 5 og ADR 0002–0007.
- Tynnast: 3b–3d (tomme), 6d DPH (placeholder), ADR 0011–0012 (berre kontekst), DPI-alignment (ikkje kartlagt).
- Fleire interne inkonsistensar — sjå [[kunnskapsbase/vurderingar/inkonsistensar-i-utkastet]].
