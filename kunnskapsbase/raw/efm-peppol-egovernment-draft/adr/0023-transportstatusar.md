---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/adr/0023-transportstatusar.html
ingested: 2026-11-30
sha256: b2eaa2215bc7fcf1cfb5e4b9b26199ef89f05849c015cfc39fd19025ed60c02f
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](../index.md)

# ADR 0023: Transportstatusar

* **Status:** Avgjort
* **Dato:** 2026-10-23
* **Erstattar:** ingen
* **Erstatta av:** -
* **Gjeld:** Arkitektur, Drift

## Kontekst

Ein transportstatus seier kvar meldinga er på vegen frå avsendaren til mottakaren. Døme:

* Meldinga er levert til aksesspunktet til avsendaren (hjørne 2).
* Meldinga er overført til aksesspunktet til mottakaren (hjørne 3).

Peppol har eigne mekanismar for transportstatusane mellom aksesspunkta: den tekniske kvitteringa på at meldinga er overført (MDN), og Message Level Status (MLS). Ein transportstatus seier ikkje kva mottakaren har gjort med meldinga.

Det gjer kvitteringane og statusane frå mottakaren, som er svar på forretningsnivå (business level response, BLR, ADR 0022). Mottakaren sender dei som eigne Peppol-meldingar heilt fram til avsendaren, til dømes at meldinga er motteken, lagd i innboksen eller lesen. Sender Bergen kommune ei melding til Digdir, er det ein transportstatus at aksesspunktet til Digdir har teke imot meldinga. At meldinga er lesen hos Digdir, er ein status frå mottakaren.

Har avsendaren tillit til at transporten fungerer, bør han ikkje ha behov for å følgje med på kva som skjer med meldinga undervegs. Det avsendaren kan ha behov for å vite, er at meldinga har kome fram til mottakaren. Det får han som kvitteringar og statusar frå mottakaren (ADR 0022).

Spørsmålet er om eGovernment skal spesifisere om, og i så fall korleis, transportstatusane skal givast vidare til avsendaren.

## Vurderte alternativ

* **A — eGovernment standardiserer transportstatusane til avsendaren**: eGovernment spesifiserer korleis aksesspunktet gir transportstatusane vidare til avsendaren.
  + **Fordel:** avsendarar får same informasjon om transporten, uansett aksesspunkt.
  + **Ikkje valt:**
    - Ansvaret for transporten ligg hos aksesspunktet. Avsendaren treng difor ikkje nødvendigvis følgje med på transportstatusane.
    - Det gir meir å spesifisere og forvalte i eGovernment.
* **B — Avsendaren følgjer med på transporten gjennom transportstatusane i Peppol**: aksesspunktet gir alle transportstatusane vidare til avsendaren, som MDN og MLS, slik at avsendaren kan følgje meldinga undervegs.
  + **Fordel:**
    - Statusane finst alt i Peppol.
    - Avsendaren får innsyn i heile transporten.
  + **Ikkje valt:**
    - Transportstatusane endar hos aksesspunktet til avsendaren, og er ikkje laga for å givast vidare.
    - Avsendaren treng ikkje nødvendigvis følgje med på transporten.
* **C — Transportstatusane er ansvaret til aksesspunktet**: transportstatusane blir verande mellom aksesspunkta. Om og korleis aksesspunktet gir dei vidare, til dømes gjennom eit API, avtaler aksesspunktet og kundane seg imellom.
  + **Fordel:**
    - Ansvaret for transporten ligg tydeleg hos aksesspunktet.
    - Avsendaren treng ikkje følgje med på transporten.
    - Ingen ekstra standard å spesifisere og forvalte.
  + **Ulempe:**
    - Avsendarar kan få ulik informasjon om transporten, avhengig av aksesspunkt.
    - Feilsøking i transporten krev at avsendaren tek kontakt med aksesspunktet sitt.
* **D — Aksesspunkta tilbyr ERDS-bevis gjennom eit API**: aksesspunktet er ei elektronisk rekommandert leveringsteneste (ERDS) etter eIDAS, og lagar bevis for at meldinga er send og motteken. Aksesspunktet tilbyr eit API der avsendaren hentar ut desse bevisa.
  + **Fordel:**
    - Bevisa har rettsleg verknad etter eIDAS.
    - Avsendaren kan hente bevisa ved behov, utan å følgje med på transporten.
  + **Ikkje valt:**
    - Det kan tilbydast innanfor C. Aksesspunktet og kundane avtaler seg imellom om aksesspunktet tilbyr bevis gjennom eit API. Det treng ikkje standardiserast i eGovernment.
    - eGovernment måtte då spesifisere eit API for bevisa, og ansvaret for transporten ligg hos aksesspunktet.
    - Avsendaren treng ikkje nødvendigvis bevis frå transporten. At meldinga har kome fram, får avsendaren frå mottakaren (ADR 0022).

## Avgjerd

Vi vel **alternativ C — transportstatusane er ansvaret til aksesspunktet, og eGovernment standardiserer ikkje korleis dei blir gitt vidare til avsendaren**.

Aksesspunkta og kundane kan ha eigne avtalar seg imellom om transportstatusar. Dei kan til dømes avtale om og korleis transportstatusane blir gitt vidare, eller om aksesspunktet tilbyr ERDS-bevis gjennom eit API.

Referanse-API-et kan tilby transportstatusar på ein felles måte for dei aksesspunkta som tilbyr API-et (ADR 0013). Det er ikkje eit krav til aksesspunkta.

## Grunngiving

* **Transporten er ansvaret til aksesspunktet:** går noko gale i transporten, tek avsendaren det opp med aksesspunktet sitt.
* **Avsendaren treng ikkje følgje med på transporten:** det avsendaren har behov for, er å vite at meldinga har kome fram. Det må kome frå mottakaren.
* **Mindre å standardisere:** aksesspunktet og kundane kan avtale det som passar dei, til dømes til feilsøking.

## Konsekvensar

* **Positivt:** klar ansvarsdeling mellom avsendaren og aksesspunktet, og ingen ekstra standard i eGovernment.
* **Negativt:** avsendarar kan få ulik informasjon om transporten, og feilsøking går gjennom aksesspunktet.
* **Risiko / føresetnader:**
  + Avsendaren har tillit til at aksesspunkta handterer transporten.
  + Aksesspunktet følgjer opp feil i transporten og hjelper kundane med feilsøking.

## Praktiske reglar

* **Gjer dette:** ta feil i transporten opp med aksesspunktet.
* **Ikkje gjer dette:**
  + Ikkje krev at aksesspunkta gir transportstatusar vidare til avsendaren.
  + Ikkje bruk transportstatusane som statusar frå mottakaren.
