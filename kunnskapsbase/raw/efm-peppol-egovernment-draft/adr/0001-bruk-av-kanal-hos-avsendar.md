---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/adr/0001-bruk-av-kanal-hos-avsendar.html
ingested: 2026-11-30
sha256: 48949424987f59fbab7e09ffc7ca1b40c9a2d9db1c2aa3ab05917b76b2a918e0
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](../index.md)

# ADR 0001: Bruk av kanal hos avsendar

* **Status:** Avgjort
* **Dato:** 2026-09-14
* **Erstattar:** ingen
* **Erstatta av:** -
* **Gjeld:** Arkitektur, Meldingsformat

## Kontekst

Avsendar kan ha fleire system som brukar same aksesspunkt. For at systema skal kunne følgje opp sine eigne meldingar på ein enkel måte, er det ønskjeleg å kunne oppgi «kanalen» meldinga kjem frå.

Dette er ei generell problemstilling og har blitt løyst på ulikt vis i ulike Peppol-domene. Til dømes har DPI ein slik parameter i REST-API-et som heiter «kanal», og SREST-API som blir brukt i Peppol Payment, har «channel». Leverandørar som Tieto og Unit4 har også kanalfunksjonalitet via hjørne 2 REST-API-ar.

Spørsmålet er om kanal skal bli ein del av formatet som hjørne 1 sender, og dermed ein del av standarden.

## Vurderte alternativ

* **A — Kanal i XML-konvolutten**: eit fast felt for kanal i eGovernment-konvolutten.
  + **Fordel:** feltet er lett å lese for alle ledd, utan å dekode JWT-en.
  + **Ikkje valt:**
    - Mottakaren har ikkje noko forhold til kanal og treng ikkje informasjon om det. Kanal er informasjon mellom hjørne 1 og hjørne 2. Å ta han inn i meldinga blandar ansvarsområde, sidan hjørne 2 då måtte fjerne han att før sending.
    - Finkorna adressering kan dekkje noko av det same behovet.
* **B — Kanal i JWT-meldinga**: eit standardisert felt for kanal i den signerte JWT-meldinga.
  + **Fordel:** likt for alle, dersom alle brukar feltet på same måte.
  + **Ikkje valt:**
    - Mottakaren har ikkje noko forhold til kanal og treng ikkje informasjon om det. Kanal er informasjon mellom hjørne 1 og hjørne 2, og å ta han inn i meldinga blandar ansvarsområde.
    - Finkorna adressering kan dekkje noko av det same behovet.
* **C — Ikkje del av formatet**: det er opp til hjørne 1 å bruke finkorna adressering eller ei anna løysing som hjørne 2 tilbyr.
  + **Fordel:**
    - Enklare format.
    - Finkorna adressering kan dekkje noko av behovet for kanal.
  + **Ulempe:** aksesspunkta kan løyse «kanal» på ulike måtar, og det gjer det vanskelegare å byte aksesspunkt.

## Avgjerd

Vi vel **alternativ C — ikkje del av formatet**.

## Grunngiving

* **Mellom hjørne 1 og hjørne 2:** kanal blir brukt mellom avsendaren og aksesspunktet, ikkje mellom avsendar og mottakar. eGovernment spesifiserer meldingane som blir sende, og treng difor ikkje spesifisere kanal.
* **Finkorna adressering:** finkorna adressering kan dekkje noko av behovet for kanal.
* **Ikkje behov:** fleire leverandørar har også kanalfunksjonalitet i aksesspunktet.

## Konsekvensar

* **Positivt:** enklare format, og finkorna adressering kan dekkje noko av behovet for kanal.
* **Negativt:** aksesspunkta løyser «kanal» på ulike måtar, og det gjer det vanskelegare å byte aksesspunkt.
* **Risiko / føresetnader:** finkorna adressering dekkjer ikkje heile behovet for kanal. Det som står att, må løysast i aksesspunktet (hjørne 2).

## Praktiske reglar

* **Gjer dette:** bruk finkorna adressering (ADR 0006) eller ei løysing som aksesspunktet (hjørne 2) tilbyr.
* **Ikkje gjer dette:** ikkje tillat ikkje-standardisert metadata på meldingane som ein omveg.
