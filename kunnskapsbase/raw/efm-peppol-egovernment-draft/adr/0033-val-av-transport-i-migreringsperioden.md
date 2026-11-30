---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/adr/0033-val-av-transport-i-migreringsperioden.html
ingested: 2026-11-30
sha256: 1227b517b839d394ea34592262d26f50aa8bc62296324666d35a0b0f266b4df7
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](../index.md)

# ADR 0033: Val av transport i migreringsperioden

* **Status:** Avgjort
* **Dato:** 2026-11-03
* **Erstattar:** ingen
* **Erstatta av:** -
* **Gjeld:** Migrering, Meldingsformat

## Kontekst

Migreringsperioden varer frå dei første verksemdene tek i bruk Peppol, til sluttdatoen (ADR 0030). I den perioden går meldingar mellom verksemder anten over Peppol eller over Altinn Formidling. For kvar melding må avsendaren avgjere kva transport meldinga skal gå over.

I dag er brukarane av Altinn Formidling (DPO) registrerte i ELMA. Alle er knytte til det fiktive aksesspunktet «eFormidling», som er registrert med transportprofilen `Altinn`. Service Registry sjekkar om mottakaren er registrert i ELMA for prosessen meldinga gjeld, men ikkje kva aksesspunkt eller transportprofil mottakaren er registrert med. Er mottakaren registrert for prosessen, blir meldinga send over Altinn Formidling.

Når nokre mottakarar går over til Peppol, blir dei registrerte i ELMA med aksesspunktet sitt. Mottakarane som framleis brukar Altinn Formidling, er registrerte med aksesspunktet «eFormidling». ELMA vil då innehalde registreringar for begge transportane. Verksemder med oppgradert integrasjonspunkt tek imot over både Altinn Formidling og Peppol.

Kva registreringane kan vise, avheng av om meldingar over Peppol får andre ID-ar for prosessar og dokumenttypar enn eFormidling har i dag:

* **Andre ID-ar:** dei fleste organisasjonsnummera vil då vere registrerte for begge transportane, og ID-ane viser kva transport kvar registrering gjeld.
* **Same ID-ar:** det er ikkje nok for avsendaren å sjå at mottakaren er registrert. Avsendaren må òg sjekke noko i registreringa, til dømes transportprofilen, for å vite kva transport som skal brukast. For eit organisasjonsnummer kan ein prosess og dokumenttype vere registrert med eitt aksesspunkt og ikkje fleire. Registreringa peikar anten på aksesspunktet «eFormidling» eller på aksesspunktet til mottakaren, og kan då ikkje vise at mottakaren tek imot over begge transportane.

Avsendarar med integrasjonspunkt som ikkje er oppgradert, slår opp i Service Registry. Er mottakaren ikkje registrert i ELMA for prosessen, går meldinga til Altinn Melding som fallback, og ikkje til systemet til mottakaren. Mottakaren må difor vere registrert for dei prosessane som blir brukte i dag, gjennom heile migreringsperioden. Ei løysing som fjernar desse registreringane, må sikre at Service Registry framleis veit at mottakaren tek imot meldingar for prosessen.

Spørsmålet er korleis avsendaren skal finne ut om ein mottakar tek imot over Peppol eller over Altinn Formidling.

## Vurderte alternativ

* **A — Nye prosessar og dokumenttypar for Peppol**: meldingar som går over Peppol, får nye prosessar og dokumenttypar. Dei gamle blir brukte for meldingar som går over Altinn Formidling. Avsendaren sjekkar om mottakaren er registrert for dei nye eller dei gamle, og vel transport ut frå det.
  + **Fordel:**
    - Registreringa viser eintydig om mottakaren tek imot over Peppol.
    - Det trengst ingen spesiell bruk av felt i SMP.
    - Eit organisasjonsnummer kan vere registrert i ELMA for både Altinn Formidling og Peppol. Dei gamle prosessane ligg då på aksesspunktet «eFormidling» og dei nye på aksesspunktet til mottakaren.
    - Ein mottakar utan integrasjonspunkt er registrert for dei nye og ikkje for dei gamle. Avsendarar med integrasjonspunkt som ikkje er oppgradert, sender difor ikkje til han over Altinn Formidling, der ingen hentar meldinga. Kva som skjer med meldinga i staden, står i ADR 0034.
  + **Ulempe:**
    - Avsendaren må sjekke kva prosessar og dokumenttypar mottakaren er registrert for, før meldinga blir laga.
    - To sett med prosessar og dokumenttypar må forvaltast i migreringsperioden.
* **B — Same prosessar og dokumenttypar, med Altinn Formidling markert med transportprofil i ELMA**: mottakarar på Peppol og mottakarar på Altinn Formidling er registrerte med dei same prosessane og dokumenttypane. Transportprofilen i svaret frå SMP viser om mottakaren brukar Altinn Formidling (`Altinn`) eller Peppol (AS4-profilen til Peppol). Mottakarane på Altinn Formidling er allereie registrerte med transportprofilen `Altinn` i dag.
  + **Fordel:**
    - Prosessane og dokumenttypane er dei same i og etter migreringsperioden.
    - Dagens registreringar kan brukast som dei er.
  + **Ikkje valt:**
    - Ein mottakar kan ha éin transportprofil og ikkje fleire for ein prosess og dokumenttype. Han kan difor ikkje vise at han tek imot over både Altinn Formidling og Peppol.
    - Service Registry ser om mottakaren er registrert for prosessen, ikkje kva transport. Ein mottakar utan integrasjonspunkt blir då funnen av avsendarar med integrasjonspunkt som ikkje er oppgradert. Meldinga blir send over Altinn Formidling, der ingen hentar ho.
* **C — SR-light avgjer transporten**: Service Registry eller SR-light held oversikt over kven som har gått over til Peppol, og seier i svaret til avsendaren om meldinga skal gå over Peppol eller Altinn Formidling.
  + **Fordel:**
    - Avsendaren treng ikkje tolke noko i SMP.
    - Logikken ligg på éin stad, og passar med oppslaget i SR-light som avsendaren gjer uansett (ADR 0002, 0030).
  + **Ikkje valt:** SR-light må ha eit eige register over kven som har gått over til Peppol, og det må haldast oppdatert. Med nye prosessar og dokumenttypar viser registreringa i ELMA det same, utan eit eige register.
* **D — Fjerne Altinn Formidling-mottakarane frå ELMA**: når migreringsperioden startar, blir registreringane til mottakarane på Altinn Formidling fjerna frå ELMA. Service Registry held sjølv oversikt over kven som brukar Altinn Formidling. Registrering i ELMA betyr då alltid Peppol.
  + **Fordel:** regelen er enkel. Er mottakaren registrert i ELMA, går meldinga over Peppol.
  + **Ikkje valt:**
    - Registreringane må flyttast.
    - Service Registry må ha eit eige register over kven som brukar Altinn Formidling.
    - Fallback-logikken som i dag sjekkar ELMA, må endrast.

## Avgjerd

Vi vel **alternativ A — nye prosessar og dokumenttypar for Peppol**, medan dei gamle blir brukte over Altinn Formidling.

## Grunngiving

* **Dagens ID-ar passar ikkje i Peppol:** ID-ane til prosessane og dokumenttypane i eFormidling i dag er ikkje slik vi ønskjer å ha dei over Peppol. Dei må difor endrast uansett.
* **Same innhald, nye ID-ar:** valet utelukkar ikkje at innhaldet i prosessane og dokumenttypane er det same som i dag. Det er ID-ane som er ulike.
* **Begge transportane i ELMA:** med ulike ID-ar kan eit organisasjonsnummer vere registrert i ELMA for både Altinn Formidling og Peppol. Dei gamle prosessane ligg då på aksesspunktet «eFormidling» og dei nye på aksesspunktet til mottakaren.
* **Mottakarar utan integrasjonspunkt blir skilde ut:** dei er registrerte for dei nye prosessane og ikkje for dei gamle. Avsendarar med integrasjonspunkt som ikkje er oppgradert, sender difor ikkje til dei over Altinn Formidling.

## Konsekvensar

* **Positivt:**
  + Registreringa i ELMA viser eintydig kva transport mottakaren tek imot over.
  + Ein mottakar kan vere registrert for begge transportane i migreringsperioden.
* **Negativt:**
  + To sett med prosessar og dokumenttypar må forvaltast i migreringsperioden.
  + Avsendaren må sjekke kva prosessar og dokumenttypar mottakaren er registrert for, før meldinga blir laga.
* **Risiko / føresetnader:**
  + Valet påverkar korleis integrasjonspunktet med bru (ADR 0030) og SR-light (ADR 0002) avgjer transport i migreringsperioden.
  + Dei nye prosessane og dokumenttypane må vere definerte før dei første verksemdene tek i bruk Peppol.
  + Meldingar frå integrasjonspunkt som ikkje er oppgradert, til mottakarar utan integrasjonspunkt, går til Altinn Melding som fallback fram til sluttdatoen (ADR 0034).

## Praktiske reglar

* **Gjer dette:**
  + Bruk dei nye prosessane og dokumenttypane for meldingar over Peppol, og dei gamle for meldingar over Altinn Formidling.
  + Send over Peppol når mottakaren er registrert for dei nye prosessane og dokumenttypane, og elles over Altinn Formidling.
  + Når integrasjonspunktet er oppgradert, registrer verksemda for både dei gamle og dei nye prosessane og dokumenttypane fram til sluttdatoen.
* **Ikkje gjer dette:**
  + Ikkje bruk dei gamle prosessane og dokumenttypane over Peppol.
  + Ikkje fjern registreringa for dei gamle prosessane og dokumenttypane før sluttdatoen.
