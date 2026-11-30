---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/adr/0021-sikkerheitsniva-4-til-altinn.html
ingested: 2026-11-30
sha256: b4be0e6b7694a3205029bae948ebb17a16d1a50dc1c48486d49169783fc25dae
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](../index.md)

# ADR 0021: Sikkerheitsnivå 4 kan rutast til Altinn

* **Status:** Avgjort
* **Dato:** 2026-10-23
* **Erstattar:** ingen
* **Erstatta av:** -
* **Gjeld:** Arkitektur, Sikkerheit

## Kontekst

I løysinga med integrasjonspunkt blir ikkje meldingar som krev sikkerheitsnivå 4, sende til Altinn som fallback. Det er Service Registry som handhevar regelen: Service Registry returnerer ikkje Altinn som leveringsveg når meldinga krev sikkerheitsnivå 4. Det gjer Service Registry sjølv om Altinn støtta sikkerheitsnivå 4.

I Peppol-modellen returnerer SR-light Altinn som fallback når mottakaren ikkje er registrert for prosessen (ADR 0002). Spørsmålet er om regelen frå løysinga med integrasjonspunkt skal vidareførast, og i så fall kvar han skal handhevast.

## Vurderte alternativ

* **A — Kontroll i SR-light åleine**: SR-light returnerer ikkje Altinn som fallback når meldinga krev sikkerheitsnivå 4.
  + **Fordel:** éin stad å forvalte regelen, og avsendaren får feil før sending.
  + **Ikkje valt:**
    - Ved overgangen til Peppol tek eGovernment i bruk sikkerheitsnivå 4 med Altinn, så det er ikkje behov for å halde slike meldingar borte frå Altinn.
    - Regelen kan omgåast, sidan ein avsendar kan adressere Altinn direkte.
* **B — Kontroll hos Altinn åleine**: Altinn avviser meldingar som krev sikkerheitsnivå 4.
  + **Fordel:** kan ikkje omgåast.
  + **Ikkje valt:**
    - Ved overgangen til Peppol tek eGovernment i bruk sikkerheitsnivå 4 med Altinn, så det er ikkje behov for å avvise slike meldingar.
    - Avsendaren får først feil etter sending.
* **C — Både SR-light og Altinn**: SR-light returnerer ikkje Altinn ved sikkerheitsnivå 4, og Altinn avviser slike meldingar om dei likevel kjem.
  + **Fordel:**
    - Avsendaren får feil før sending.
    - Regelen kan ikkje omgåast.
  + **Ikkje valt:**
    - Ved overgangen til Peppol tek eGovernment i bruk sikkerheitsnivå 4 med Altinn, så det er ikkje behov for regelen.
    - Regelen måtte handhevast to stader og haldast lik.
* **D — Kontroll hos avsendaren**: avsendaren sjekkar sjølv at meldingar på sikkerheitsnivå 4 ikkje går til Altinn.
  + **Fordel:** ingen sentral kontroll trengst.
  + **Ikkje valt:**
    - Ved overgangen til Peppol tek eGovernment i bruk sikkerheitsnivå 4 med Altinn, så det er ikkje behov for regelen.
    - Avsendaren kan omgå kravet, og fallback-logikk skal ikkje liggje hos avsendaren (ADR 0002).
* **E — Sikkerheitsnivå 4 kan rutast til Altinn**: regelen blir ikkje vidareført, og meldingar som krev sikkerheitsnivå 4, kan sendast til Altinn som fallback.
  + **Fordel:**
    - Meldinga kan leverast til Altinn, også når ho krev sikkerheitsnivå 4.
    - Ingen kontroll å handheve i SR-light eller hos Altinn.
  + **Ulempe:** regelen frå løysinga med integrasjonspunkt blir endra, og avsendarar og mottakarar må gjerast kjende med det.

## Avgjerd

Vi vel **alternativ E — meldingar som krev sikkerheitsnivå 4, kan sendast til Altinn som fallback**. Altinn støttar sikkerheitsnivå 4, og eGovernment tek det no i bruk med Altinn.

## Grunngiving

* **Altinn har alltid støtta sikkerheitsnivå 4:** eGovernment kan ta sikkerheitsnivå 4 i bruk med Altinn, så det er ikkje behov for regelen frå løysinga med integrasjonspunkt.
* **Enklare fallback:** SR-light treng ikkje skilje på sikkerheitsnivå når Altinn blir returnert som fallback, og Altinn treng ikkje avvise meldingar.

## Konsekvensar

* **Positivt:** fleire meldingar kan leverast, og fallback-logikken i SR-light blir enklare.
* **Negativt:** regelen blir endra frå løysinga med integrasjonspunkt.
* **Risiko / føresetnader:** eGovernment har teke i bruk sikkerheitsnivå 4 med Altinn før meldingar på nivå 4 blir sende dit.

## Praktiske reglar

* **Gjer dette:** la SR-light returnere Altinn som fallback uavhengig av sikkerheitsnivå.
* **Ikkje gjer dette:** ikkje stopp meldingar på sikkerheitsnivå 4 frå å bli sende til Altinn.
