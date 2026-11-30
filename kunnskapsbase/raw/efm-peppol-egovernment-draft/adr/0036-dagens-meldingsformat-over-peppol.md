---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/adr/0036-dagens-meldingsformat-over-peppol.html
ingested: 2026-11-30
sha256: 850cffe23ae111ce09ed403919742b249d85a5fc42ca68b2bed94acbf8c6e5d5
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](../index.md)

# ADR 0036: Dagens meldingsformat over Peppol

* **Status:** Avgjort
* **Dato:** 2026-11-13
* **Erstattar:** ingen
* **Erstatta av:** -
* **Gjeld:** Meldingsformat, Migrering

## Kontekst

I eFormidling blir det i dag brukt fleire eFormidling-dokumenttypar, mellom anna arkivmeldinga og avtalt, og fagsystema er integrerte mot dei. Fleire av dei har felt som gjeld bestemte meldingstenester. Arkivmeldinga har til dømes `sikkerhetsnivaa`, `dpf.forsendelseType`, som KS SvarUt brukar, og `dpv.*`-felta, som Altinn brukar til mellom anna varsling.

Meldingane over Peppol får nye Peppol-prosessar og Peppol-dokumenttypar, men innhaldet kan vere det same som i dag (ADR 0033). På sikt er målet at instruksjonar om sendinga ligg i meldingshovudet og er like for alle tenestene (ADR 0007). Særskilde behov skal då bli eigne, veldefinerte prosessar med eigne dokumenttypar. Å spesifisere nye prosessar og dokumenttypar tek tid.

Spørsmålet er kva meldingsformat som skal brukast over Peppol når tenestene blir migrerte.

## Vurderte alternativ

* **A — Nye standardiserte meldingar frå starten**: dagens meldingsformat blir ikkje brukte over Peppol. Tenestene går over til nye, standardiserte meldingar samtidig med at dei går over til Peppol.
  + **Fordel:**
    - Instruksjonane om sendinga ligg i meldingshovudet frå første dag.
    - Ingen meldingar med felt for bestemte tenester blir sende over Peppol.
  + **Ikkje valt:**
    - Fagsystema må byggje om både transporten og innhaldet i meldingane samtidig.
    - Overgangen til Peppol stoppar opp til dei nye meldingane er ferdig spesifiserte.
* **B — Dagens meldingsformat først, nye meldingar i eit parallelt arbeid**: dagens meldingsformat, inkludert arkivmeldinga med felta for bestemte tenester, blir støtta over Peppol frå starten. Nye, standardiserte meldingar blir definerte i eit eige arbeid som kan gå parallelt.
  + **Fordel:**
    - Fagsystema kan sende det same innhaldet som i dag.
    - Overgangen til Peppol ventar ikkje på at dei nye meldingane er ferdige.
    - Dei nye meldingane kan takast i bruk når dei er klare.
  + **Ulempe:**
    - Meldingar med felt for bestemte tenester blir sende over Peppol i ein periode.

## Avgjerd

Vi vel **alternativ B — dagens meldingsformat først, nye meldingar i eit parallelt arbeid**: dagens meldingsformat, inkludert arkivmeldinga med felta for bestemte tenester, blir støtta over Peppol frå starten. Nye, standardiserte meldingar blir definerte i eit eige arbeid som kan gå parallelt.

## Grunngiving

* **Overgangen stoppar ikkje opp:** tenestene kan gå over til Peppol utan å vente på at nye prosessar og dokumenttypar er spesifiserte.
* **Minst endring for fagsystema:** fagsystema kan sende det same innhaldet som i dag, og det som må endrast, er transporten.
* **I tråd med ADR 0033:** meldingane over Peppol får nye identifikatorar, men innhaldet kan vere det same som i dag.

## Konsekvensar

* **Positivt:** overgangen til Peppol kan starte med det innhaldet fagsystema alt sender.
* **Negativt:** i ein periode blir det sendt meldingar over Peppol med felt for bestemte tenester.
* **Risiko / føresetnader:**
  + Står den same instruksjonen både i forretningsmeldinga og i meldingshovudet, til dømes sikkerheitsnivå, må spesifikasjonen seie kva som gjeld.
  + Det er ikkje fastsett når dei nye meldingane skal vere klare, eller når dagens meldingsformat skal fasast ut.

## Praktiske reglar

* **Gjer dette:**
  + Støtt dagens meldingsformat, inkludert arkivmeldinga med felta for bestemte tenester, over Peppol.
  + Definer nye, standardiserte meldingar i eit eige arbeid.
* **Ikkje gjer dette:** ikkje gjer overgangen til Peppol avhengig av at dei nye meldingane er ferdige.
