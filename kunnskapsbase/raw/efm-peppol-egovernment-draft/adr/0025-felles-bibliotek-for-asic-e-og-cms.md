---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/adr/0025-felles-bibliotek-for-asic-e-og-cms.html
ingested: 2026-11-30
sha256: bef0ea06075f776cbc86b5fb895b1d02949791ed85f1f7a8c8e8a1b21196c20a
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](../index.md)

# ADR 0025: Felles bibliotek for ASiC-E og CMS

* **Status:** Avgjort
* **Dato:** 2026-10-28
* **Erstattar:** ingen
* **Erstatta av:** -
* **Gjeld:** Arkitektur, Sikkerheit, Meldingsformat

## Kontekst

I løysinga med integrasjonspunkt byggjer integrasjonspunktet dokumentpakka (ASiC-E) og krypterer ho med CMS. Når integrasjonspunktet blir fasa ut, må avsendaren gjere dette sjølv (kap. 3). Dokumentpakka må byggjast, signerast og krypterast rett for at mottakaren skal kunne opne og verifisere ho (ADR 0027, ADR 0028).

Spørsmålet er om fagsystemleverandørane skal implementere dette sjølve, eller om det skal finnast felles bibliotek.

## Vurderte alternativ

* **A — Kvar leverandør implementerer sjølv**: fagsystemleverandørane byggjer ASiC-E og krypterer med CMS etter spesifikasjonen, utan felles bibliotek.
  + **Fordel:**
    - Digdir treng ikkje forvalte bibliotek.
    - Basert på dagens trendar innan KI kan KI lage gode implementasjonar ut frå spesifikasjonane.
    - Leverandørane kan implementere i det programmeringsspråket og rammeverket dei brukar.
  + **Ulempe:**
    - Kvar leverandør må implementere ASiC-E, signering og CMS-kryptering rett, og det aukar risikoen for ulike tolkingar og feil.
    - Algoritmebyte må gjerast hos kvar leverandør.
* **B — Aksesspunktet byggjer og krypterer**: avsendaren leverer innhaldet til aksesspunktet, som byggjer dokumentpakka og krypterer ho.
  + **Fordel:** avsendaren treng ikkje gjere noko sjølv.
  + **Ikkje valt:** aksesspunktet ville sjå innhaldet i klartekst, og då er det ikkje ende-til-ende-kryptering (ADR 0004).
* **C — Felles bibliotek frå Digdir**: Digdir tilbyr og forvaltar eit bibliotek for å byggje ASiC-E og eit bibliotek for å kryptere med CMS, som fagsystemleverandørane kan bruke.
  + **Fordel:**
    - Dokumentpakka blir bygd og kryptert likt hos alle avsendarar.
    - Lågare terskel for å ta i bruk eGovernment.
    - Algoritmebyte kan gjerast éin stad.
  + **Ikkje valt:**
    - Digdir må forvalte og vidareutvikle biblioteka for dei programmeringsspråka leverandørane brukar, og leverandørane må halde biblioteka oppdaterte.
    - Med KI kan leverandørane lage gode implementasjonar sjølve, så lenge det finst gode spesifikasjonar.

## Avgjerd

Vi vel **alternativ A — kvar fagsystemleverandør implementerer ASiC-E og CMS-kryptering sjølv etter spesifikasjonen**.

Digdir tek ikkje formelt ansvar for ein referanseimplementasjon. Integrasjonspunktet kan kanskje brukast som grunnlag for å lage ASiC-E og CMS, men det må undersøkjast. Integrasjonspunktet kan ha spesialtilpassingar som ikkje følgjer standard ASiC-E og CMS.

eGovernment må seie kva delar av ASiC og CMS som skal brukast, fordi begge standardane har fleire variantar:

* **ASiC** finst som ASiC-S, for éi fil, og ASiC-E, for fleire filer. Signaturen kan vere CAdES eller XAdES.
* **CMS** har fleire innhaldstypar, til dømes SignedData, EnvelopedData og AuthEnvelopedData, og fleire måtar å gi mottakaren eingongsnøkkelen på (`RecipientInfo`).

Denne ADR-en fastset ikkje kva delar som skal brukast. Det blir fastsett i spesifikasjonen (ASiC-E: ADR 0027, CMS: ADR 0028).

## Grunngiving

* **KI kan lage implementasjonane:** basert på dagens trendar innan KI kan KI lage implementasjonar av ASiC-E og CMS.
* **Gode spesifikasjonar:** det må liggje gode spesifikasjonar til grunn som KI-agentane kan bruke.
* **Ingen bibliotek å forvalte:** Digdir slepp å forvalte og vidareutvikle bibliotek for fleire programmeringsspråk.
* **Ende-til-ende:** krypteringa skjer hos avsendaren, ikkje i aksesspunktet (ADR 0004).

## Konsekvensar

* **Positivt:** Digdir slepp å forvalte bibliotek, og leverandørane kan implementere i det programmeringsspråket dei brukar.
* **Negativt:** kvar leverandør må implementere og halde ved like ASiC-E, signering og CMS-kryptering sjølv, òg når algoritmane blir bytte.
* **Risiko / føresetnader:**
  + Spesifikasjonane for ASiC-E og CMS må vere gode og presise nok til at KI-agentane kan lage rette implementasjonar.
  + Ulike tolkingar av spesifikasjonane kan gi dokumentpakker som mottakaren ikkje kan opne.
  + Det må undersøkjast om integrasjonspunktet kan brukast som grunnlag, sidan det kan ha spesialtilpassingar som ikkje følgjer standard ASiC-E og CMS.

## Praktiske reglar

* **Gjer dette:** bygg ASiC-E og krypter med CMS etter spesifikasjonen.
* **Ikkje gjer dette:** ikkje la aksesspunktet byggje eller kryptere dokumentpakka.
