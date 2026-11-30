---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/adr/0013-referanse-api-hjorne-1-2-og-3-4.html
ingested: 2026-11-30
sha256: 457b64d3aa8bcbf9f98a57399ad9a5ff34a8032686db44f34627dc32ad7ff25c
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](../index.md)

# ADR 0013: Referanse-API for hjørne 1↔2 og 3↔4

* **Status:** Avgjort
* **Dato:** 2026-11-05
* **Erstattar:** ingen
* **Erstatta av:** -
* **Gjeld:** Arkitektur

## Kontekst

Peppol-spesifikasjonane standardiserer transporten mellom aksesspunkta (hjørne 2↔3). Kommunikasjonen mellom fagsystem og aksesspunkt (hjørne 1↔2) og mellom aksesspunkt og mottakar (hjørne 3↔4) er ikkje standardisert i Peppol.

For DPI finst det allereie eit API mellom fagsystem og aksesspunkt, DPI-API-et, og mange brukar det i dag. Dekkjer ikkje det nye referanse-API-et òg DPI, må avsendarar som sender både til innbyggjarar og til verksemder, integrere seg mot to API.

## Vurderte alternativ

* **A — Ikkje noko referanse-API**: aksesspunktleverandør og brukarar definerer grensesnitt seg imellom.
  + **Fordel:** ingen ny standard å utarbeide og forvalte.
  + **Ikkje valt:** alternativ B gjer det raskare og enklare for brukarane å ta i bruk eGovernment.
* **B — Referanse-API etter DPI-mønsteret**: Digdir lagar eit referanse-API som kan brukast på same måte som det blei gjort med DPI-API-et. Målet er å gjere det raskare og enklare for både kundane og aksesspunktleverandørane å ta eGovernment i bruk.
  + **Fordel:**
    - Brukarar og aksesspunktleverandørar kan ta eGovernment i bruk raskare, sidan dei byggjer mot ein kjend, felles spesifikasjon.
    - Digdir kan hjelpe aksesspunktleverandørane og setje opp eit testmiljø som er likt produksjon.
    - Standardiserte transportstatusar i referanse-API-et gjer det enklare å følgje opp eigne meldingar.
  + **Ulempe:** referanse-API-et må lagast og forvaltast, og Digdir må sørgje for at minst eitt aksesspunkt tilbyr det.

## Avgjerd

Vi vel **alternativ B — referanse-API etter DPI-mønsteret**.

* Digdir utarbeider spesifikasjonen for eit referanse-API etter same mønster som DPI-API-et, og sørgjer for at minst eitt aksesspunkt tilbyr det til alle som vil bruke det.
* Andre aksesspunktleverandørar kan velje å tilby det same.
* Referanse-API-et skal dekkje heile eGovernment, også DPI.
* Det eksisterande DPI-API-et blir fasa ut når alle har teke i bruk det nye referanse-API-et.

## Grunngiving

* **Raskare i bruk:** eit referanse-API gjer det raskare og enklare for kundane og aksesspunktleverandørane å ta eGovernment i bruk. Sidan Digdir lagar API-et, kan Digdir òg hjelpe aksesspunktleverandørane og setje opp eit testmiljø med det same API-et som aksesspunkta tilbyr i produksjon.
* **Eitt API for heile eGovernment:** avsendarar som sender både til innbyggjarar og til verksemder, integrerer seg mot eitt API, og aksesspunkta tilbyr eitt API.
* **Lett å byte aksesspunkt:** når fleire aksesspunkt tilbyr det same API-et, kan kundane byte leverandør utan å endre systema sine. Det gir aksesspunktleverandørane ein grunn til å tilby API-et.

## Konsekvensar

* **Positivt:**
  + Brukarar og aksesspunktleverandørane kan ta eGovernment i bruk raskare, sidan dei kan byggje mot ein kjend, felles spesifikasjon i staden for å forhandle grensesnitt seg imellom.
  + Sidan Digdir lagar API-et, kan Digdir òg hjelpe aksesspunktleverandørane og setje opp eit testmiljø med det same API-et som aksesspunkta tilbyr i produksjon.
* **Negativt:**
  + Digdir må utarbeide og forvalte spesifikasjonen, og sørgje for at minst eitt aksesspunkt tilbyr API-et.
  + Dagens brukarar av DPI-API-et må på sikt byte til referanse-API-et, og i overgangen må aksesspunkta tilby begge API-a.
* **Risiko / føresetnader:**
  + Detaljane i API-et er ikkje på plass.
  + Korleis DPoP skal brukast mot det, er ikkje avklart (sjå kap. 7).
  + Kven som skal forvalte seinare versjonar av API-et, blir avgjort seinare.
  + Andre aksesspunkt er ikkje pliktige å tilby API-et, så kundar som vil bruke det, kan ha færre leverandørar å velje mellom.
  + Utfasinga føreset at referanse-API-et dekkjer det DPI treng, og at alle har teke i bruk referanse-API-et.

## Praktiske reglar

* **Gjer dette:**
  + Bygg referanse-API-et med utgangspunkt i DPI-API-et.
  + Bygg nye integrasjonar mot referanse-API-et, også for DPI.
* **Ikkje gjer dette:**
  + Ikkje gjer referanse-API-et til eit krav for å vere aksesspunkt i eGovernment.
  + Ikkje fas ut DPI-API-et før alle har teke i bruk referanse-API-et.
