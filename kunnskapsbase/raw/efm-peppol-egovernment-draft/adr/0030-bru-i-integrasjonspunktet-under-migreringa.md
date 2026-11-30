---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/adr/0030-bru-i-integrasjonspunktet-under-migreringa.html
ingested: 2026-11-30
sha256: d71b7e5bfcb750b9692dbaf5673bdc56a4caecea85708c09199e983afffcf830
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](../index.md)

# ADR 0030: Bru i integrasjonspunktet under migreringa

* **Status:** Avgjort
* **Dato:** 2026-10-27
* **Erstattar:** ingen
* **Erstatta av:** -
* **Gjeld:** Migrering, Arkitektur

## Kontekst

I løysinga med integrasjonspunkt er eFormidlings meldingsteneste (DPO) realisert med Altinn Formidling, som blir brukt som transport. Integrasjonspunktet til avsendaren slår opp mottakaren i Service Registry, krypterer meldinga og leverer ho til Altinn Formidling. Integrasjonspunktet til mottakaren hentar ho der.

I målarkitekturen går meldingane over Peppol i staden. Avsendaren slår opp mottakaren i SML/SMP og sender gjennom aksesspunkta. Altinn Formidling og Peppol er to skilde transportar som ikkje er kopla saman. Ei melding som blir send over Peppol, kjem ikkje fram til ein mottakar som framleis hentar meldingane sine frå Altinn Formidling. Ei melding som blir lagd i Altinn Formidling, kjem ikkje fram til ein mottakar som har gått over til Peppol.

I praksis er det lite truleg at alle verksemdene går over samtidig. I migreringsperioden vil difor nokre vere på Peppol, medan andre framleis brukar Altinn Formidling. Utan noko som koplar transportane saman, når dei ikkje kvarandre. Det trengst ei bru som vel transport for kvar melding, og som samlar innkomande meldingar frå begge transportane.

Måla for migreringa er at:

* nye verksemder kan ta i bruk tenesta utan å installere eit integrasjonspunkt
* verksemdene kan gå over i eige tempo innan fristen.

Spørsmålet er kvar brua skal liggje, eller om det skal vere ei bru i det heile.

## Vurderte alternativ

* **A — Hard overgang på fast dato**: alle verksemder byter frå løysinga med integrasjonspunkt til Peppol samtidig, utan noka bru.
  + **Fordel:** ingen mellombels bru, og løysinga med integrasjonspunkt kan skruast av med ein gong.
  + **Ikkje valt:**
    - Alle må vere klare samtidig, og det finst ingen fallback om noko går gale.
    - Nøkkelregisteret og SR-light må vere ferdige frå første dag.
* **B — Bru sentralt i aksesspunktet**: aksesspunktet vel veg for kvar melding, og integrasjonen mot Altinn Formidling for sending og henting ligg i aksesspunktet.
  + **Fordel:**
    - Verksemdene treng ikkje oppgradere integrasjonspunktet.
    - Nye verksemder med aksesspunkt og utan integrasjonspunkt når òg motpartar som framleis er på løysinga med integrasjonspunkt.
  + **Ikkje valt:** aksesspunktleverandørane måtte byggje og drifte ein toveis integrasjon mot Altinn Formidling gjennom heile migreringsperioden. Det er eit krav ut over Peppol.
* **C — Bru i integrasjonspunktet**: integrasjonspunktet slår opp mottakaren i SML/SMP for kvar melding. Tek mottakaren imot over Peppol (ADR 0033), går meldinga over Peppol, elles over Altinn Formidling. Integrasjonspunktet hentar innkomande meldingar frå begge stader.
  + **Fordel:**
    - Verksemdene kan gå over i eige tempo, og motpartar som ikkje har oppgradert, blir framleis nådde.
    - Logikken for dokumentpakke og ende-til-ende-kryptering i integrasjonspunktet blir brukt vidare.
    - Aksesspunkta får ingen krav ut over Peppol.
  + **Ulempe:**
    - Kvar verksemd må oppgradere integrasjonspunktet sitt.
    - Nye verksemder med aksesspunkt og utan integrasjonspunkt når ikkje motpartar som ikkje har oppgradert.
    - Service Registry og SR-light må vere i drift samtidig gjennom migreringsperioden.

## Avgjerd

Vi vel **alternativ C — brua mellom løysinga med integrasjonspunkt og Peppol ligg i integrasjonspunktet**.

Integrasjonspunktet med bru blir laga slik at det kommuniserer med aksesspunktet gjennom referanse-API-et (ADR 0013). For å bruke integrasjonspunktet med bru treng verksemda difor eit aksesspunkt som støttar referanse-API-et.

## Grunngiving

* **Gradvis overgang:** verksemdene kan gå over i eige tempo, med Altinn Formidling som fallback.
* **Gjenbruk:** integrasjonspunktet har allereie logikken for dokumentpakke og ende-til-ende-kryptering.
* **Ingen nye krav til aksesspunkta:** aksesspunkta skal ikkje støtte anna enn Peppol.

## Konsekvensar

* **Positivt:**
  + Overgangen kan gjerast gradvis.
  + Meldingar mellom verksemder som er komne ulikt langt, kjem fram.
* **Negativt:**
  + Alle verksemder med integrasjonspunkt må oppgradere det.
  + To register må driftast samtidig.
* **Risiko / føresetnader:**
  + Nye verksemder med aksesspunkt og utan integrasjonspunkt når ikkje motpartar som ikkje har oppgradert integrasjonspunktet sitt til versjonen med bru. Dei kan då:
    - mellombels setje opp eit integrasjonspunkt med bru,
    - kople seg på Altinn Formidling, eller
    - akseptere at dei ikkje når motparten.
  + Verksemder som brukar Altinn Formidling direkte, utan integrasjonspunkt, er ikkje dekte av brua. Korleis dei skal gå over, er ikkje avklart.
  + Det finst aksesspunktleverandørar som støttar referanse-API-et, slik at verksemdene kan kople integrasjonspunktet med bru til eit aksesspunkt (ADR 0013).
  + Brua og fallbacken til Altinn Formidling blir fjerna på ein sluttdato. Då blir Altinn Formidling skrudd av for eFormidling, og Digdir sluttar å forvalte og gi support på integrasjonspunktet. Før den datoen må verksemdene ha integrert systemet i hjørne 1 direkte mot aksesspunktet.
  + I migreringsperioden held det med eitt oppslag i SR-light. SR-light slår opp i SML/SMP og returnerer anten ein leveringsveg over Peppol med krypteringsnøkkel, eller at meldinga ikkje kan sendast over Peppol. Då går ho på løysinga med integrasjonspunkt. Avsendaren kan òg slå opp i SML/SMP sjølv.

## Praktiske reglar

* **Gjer dette:**
  + I migreringsperioden, send over Peppol når mottakaren tek imot over Peppol (ADR 0033), og elles over Altinn Formidling.
  + Kommuniser tydeleg til verksemdene at nye verksemder med aksesspunkt og utan integrasjonspunkt ikkje når motpartar som ikkje har oppgradert integrasjonspunktet sitt. Verksemdene skal vere klare over risikoen og konsekvensane.
* **Ikkje gjer dette:**
  + Ikkje legg bru-logikken mot Altinn Formidling i aksesspunktet.
  + Ikkje fjern registreringa for dei prosessane som blir brukte i dag, før sluttdatoen (ADR 0033).
