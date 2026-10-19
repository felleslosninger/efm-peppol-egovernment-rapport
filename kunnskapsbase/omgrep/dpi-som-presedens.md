---
title: DPI som presedens
created: 2026-10-05
updated: 2026-10-12
type: omgrep
tags: [dpi, presedens, autorisasjon, integritet]
sources:
  - "[[kunnskapsbase/raw/digdir-docs/dpi-nyinfrastruktur/oversikt/nyinfrastruktur]]"
  - "[[kunnskapsbase/raw/digdir-docs/dpi-nyinfrastruktur/oversikt/sikkerhet]]"
  - "[[kunnskapsbase/raw/efm-peppol-egovernment-draft/06e-migrering-dpi]]"
  - "[[kunnskapsbase/raw/efm-peppol-meldingsformat/eGoverment/processes/innbyggerpost (DPI)/README]]"
provenance: anchored
confidence: high
---

# DPI som presedens

DPI er allereie på Peppol eGovernment og er den viktigaste presedensen utkastet lener seg på. Den proprietære meldingsformidlaren vart erstatta av firehjørnemodellen: hj.1 avsendar (ev. databehandlar), hj.2 avsendar sin AP, hj.3 postkasse-/utskriftsleverandør sin AP, hj.4 postkasse-/utskriftsleverandør. ^[kunnskapsbase/raw/digdir-docs/dpi-nyinfrastruktur/oversikt/nyinfrastruktur.md]

## Kva DPI gjorde — og kva eGovernment-utkastet gjenbrukar
| DPI-mønster                                                                                                                                  | Gjenbrukt i utkastet som                                                          |
| -------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------- |
| REST-API hj.1↔2 sikra med Maskinporten (`POST /messages/out`, `GET /messages/in`, statusar) — Digdir definerte fordi dei anskaffa AP-teneste | Referanse-API (ADR 0013)                                                          |
| Forretningsmelding JSON-ifisert, heile SBD signert som **JWT**                                                                               | Signert meldingshovud ([[kunnskapsbase/omgrep/signert-meldingshovud]])                          |
| **Maskinporten-token inne i forretningsmeldinga** som prov på sendeløyve                                                                     | `maskinportenToken` i JWT                                                         |
| Dokumentpakke ASiC-E uendra, CMS-kryptert                                                                                                    | Same dokumentpakke                                                                |
| XML-konvolutt «Innbyggerpost» rundt JWT + pakke                                                                                              | AdministrativeMessage (ADR 0005)                                                  |
| KRR gir postkasseleverandøren sin nøkkel (ikkje innbyggaren sin)                                                                             | Plattformsertifikat (ADR 0004), nøkkel utanfor SMP (ADR 0003)                     |
| `kanal`-parameter i API-et                                                                                                                   | *Ikkje* gjenbrukt (ADR 0001)                                                      |
| Prosess-ID `urn:fdc:digdir.no:2020:profile:egovernment:innbyggerpost:*:ver1.0`                                                               | Same familie (men utkast-ID-ane avvik, sjå [[kunnskapsbase/kjelder/efm-peppol-meldingsformat]]) |

> [!note] KRR som mapping *(Rune, 12.10)*
> KRR koplar innbyggaren til den juridiske personen (postkasseleverandøren) hen har valt. Det er postkassen som er H4 og som det blir kommunisert med, og det er det som gjer at eFormidling og Peppol kan gjenbrukast for innbyggarar (ADR 0014/0015).

## Ansvar som DPI flytta til hj.4
Validere **E2E-integritet**; validere at avsendar **har løyve** til å sende; validere at ein **databehandlar** har lov å opptre på vegner av avsendar (delegering via **Altinn Autorisasjon**, Maskinporten-scope `digitalpostinnbygger:send` eigd av Digdir); sikre at kvitteringar går til rett system. ^[kunnskapsbase/raw/digdir-docs/dpi-nyinfrastruktur/oversikt/nyinfrastruktur.md]

> [!note] Rådgjevar
> Dette er nøyaktig dei same spørsmåla som står opne for DPO/DPV/DPF: «på vegne av» (opent #5) og autorisasjon hos mottakar (ADR 0012). DPI har ei fungerande løysing i produksjon (Maskinporten + Altinn-delegering + validering i hj.4). **Første spørsmål til Digdir bør vere kvifor DPI-modellen ikkje berre vert generalisert** — og kva som eventuelt skil DPO-mottakarar (vanlege verksemder utan plattform) frå postkasseleverandørar i evna til å validere.

## Sikkerheitsnivå i DPI (frå sikkerheitsdokumentasjonen)
Signatur RSA-SHA256 (PKCS#1 v1.5, XAdES) på dokumentpakka; CMS med AES-CBC-PKCS5Padding og nøkkel pakka med PKCS#1 v2.1; TLS i tillegg. Postkasseleverandøren vel om nøkkelen er eigen per innbyggjar eller felles virksomhetssertifikat — i praksis felles. ^[kunnskapsbase/raw/digdir-docs/dpi-nyinfrastruktur/oversikt/sikkerhet.md]

## Relatert
[[kunnskapsbase/omgrep/peppol-egovernment-domenet]] · [[kunnskapsbase/omgrep/migrering]] · [[kunnskapsbase/omgrep/kryptering-og-nokkeldistribusjon]]
