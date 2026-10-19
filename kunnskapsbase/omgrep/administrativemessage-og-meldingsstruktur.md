---
title: AdministrativeMessage og meldingsstruktur
created: 2026-10-05
updated: 2026-10-06
type: omgrep
tags: [meldingsformat, adr, presedens]
sources:
  - "[[kunnskapsbase/raw/efm-peppol-egovernment-draft/05-meldingsdefinisjon]]"
  - "[[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/0005-administrativemessage-som-felles-peppol-konvolutt]]"
  - "[[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/0009-forretningsmeldingen-ligger-i-asic-containeren]]"
  - "[[kunnskapsbase/raw/efm-peppol-meldingsformat/eGoverment/examples/administration/message/StandardBusinessDocument.xml]]"
provenance: digdir-draft
confidence: high
---

# AdministrativeMessage og meldingsstruktur

## Lagdelinga
```
StandardBusinessDocument (Peppol, uendra)
├── SBDH  ← hj.2/3 rutar på sender/receiver (0192:orgnr), prosess-ID, dokumenttype-ID
└── Payload = AdministrativeMessage (eGovernment, felles for alle tenester)
    ├── Signert meldingshovud (JWT)          ← obligatorisk, lesbart for hj.2–4, signert
    └── Dokumentpakke (ASiC-E, ev. CMS-kryptert) ← valfri; forretningsmelding + vedlegg
```
| Del | Brukt av | Formål |
|---|---|---|
| Peppol SBDH | hj.2, hj.3 | Ruting |
| AdministrativeMessage | hj.1–4 | Konvolutt — **ingen eigne felt** |
| Signert meldingshovud | hj.1–4 | All metadata om sendinga, signert ([[kunnskapsbase/omgrep/signert-meldingshovud]]) |
| Dokumentpakke | hj.1, hj.4 | Forretningsinnhaldet |
^[kunnskapsbase/raw/efm-peppol-egovernment-draft/05-meldingsdefinisjon.md]

## Prinsipp: konvolutt vs nyttelast
Dagens `arkivmelding` blandar generisk adressering med tenestespesifikke felt (`sikkerhetsnivaa`, `dpf.forsendelseType`, `dpv.varselType/varselTekst`), som integrasjonspunktet «berikar og transformerer». Målet er å skilje: konvolutt + signert hovud er **tenestenøytrale**; nyttelasta varierer med dokumenttypen. Generisk «avtalt» skal erstattast av **veldefinerte prosessar**; minste felles multiplum er ein generell saksbehandlingsprosess.

## ADR 0005 — AdministrativeMessage som rein konvolutt (besluttet 18.09.2026)
SBD ber berre éin payload; vi må levere JWT + pakke saman. Valt alt. E: tenestenøytral XML-konvolutt med JWT (alltid) og ASiC-E (når det trengst) — **og ingenting anna**. Presedens: DPI sin «Innbyggerpost». ^[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/0005-administrativemessage-som-felles-peppol-konvolutt.md]

| Forkasta | Kvifor |
|---|---|
| A: ASiC-E direkte som payload, hovud inne i pakka | Hovudet vert ulesbart når pakka er kryptert («Payment gjer det slik»). ⚠ **Upresist:** Payment har ein signert, ukryptert ytre ASiC med SBDH-kopi rundt ein kryptert indre ASiC; sjå [[kunnskapsbase/samanlikningar/adr-0005-0007-mot-peppol-payment]] |
| B: Alt inne i éin JWT | Base64-oppblåsing, ingen strøyming av store pakkar |
| C: XML-konvolutt med XML-DSig | Tyngre, kanonisering/wrapping-angrep |
| D: Metadata i SBDH-utvidingar | Kan ignorerast av AP; ikkje E2E-signert |
| F: Konvolutt med eigne klartekstfelt | Usignert eller duplisert — to sanningskjelder |

Kvitteringar og statusar kan sendast **utan dokumentpakke**. Kva dokumenttypar som krev pakke, og om ho kan vere ukryptert, vert definert per type i spesifikasjonsrepoet; forvaltningsmeldingar er alltid krypterte (ADR 0004).

## ADR 0009 — forretningsmeldinga ligg alltid i ASiC-E (besluttet 14.09.2026)
Same struktur uansett om sendinga er kryptert eller ikkje — forretningsmeldinga flyttar seg ikkje til JWT-en sjølv om ho er ukryptert.

## Identifikatorar
Utkastet: prosessar og dokumenttypar skal registrerast i Peppol eGovernment-domenet «under same `egovernment`-profil som DPI» (`urn:fdc:digdir.no:2020:profile:egovernment:…`). Faktiske utkast-ID-ar står i [[kunnskapsbase/kjelder/efm-peppol-meldingsformat]].

> [!note] Rådgjevar
> - Payload-elementet heiter `<Egovernment>` (med `SignedMessageHeader` / `DocumentPackage`) i repo-dømet, men `AdministrativeMessage` i kapitla og i dokumenttype-ID-en. Bør samordnast før nokon implementerer.
> - ADR 0005 seier «ingen klartekstkopi i konvolutten», medan ADR 0006 held opning for ein ikkje-autoritativ kopi. Sjå [[kunnskapsbase/vurderingar/inkonsistensar-i-utkastet]] pkt. 3.
> - Krava «store pakkar må kunne strøymast» og AS4 sin éin-forsending-modell heng saman — sjå [[kunnskapsbase/omgrep/transport-og-store-meldingar]].

## Relatert
[[kunnskapsbase/omgrep/finkorna-adressering]] · [[kunnskapsbase/omgrep/kvitteringar-og-status]] · [[kunnskapsbase/adr/adr-register]]
