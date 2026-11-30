---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/adr/0024-post-kvantesikre-signaturar.html
ingested: 2026-11-30
sha256: 494b7de1ed1e967c24f840f6a2931aebc3262c3fa5b6ecb1491f59c1df373a23
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](../index.md)

# ADR 0024: Post-kvantesikre signaturar

* **Status:** Avgjort
* **Dato:** 2026-10-26
* **Erstattar:** ingen
* **Erstatta av:** -
* **Gjeld:** Sikkerheit, Meldingsformat

## Kontekst

Meldingane blir signerte to stader:

* Forretningsmeldinga og vedlegga i ASiC-E-containeren er signerte, i dag med CAdES. Signaturformatet blir fastsett i spesifikasjonen (ADR 0027).
* Meldingshovudet (JWT) er signert med verksemdssertifikatet til avsendaren (kap. 4b).

Begge signaturane brukar i dag klassiske algoritmar, som RSA og elliptiske kurver.

* **Kvantetrusselen:** ei tilstrekkeleg stor kvantedatamaskin vil kunne forfalske signaturar laga med klassiske algoritmar.
* **Ingen fare før kvantedatamaskina finst:** for kryptering er innhaldet utsett alt no, fordi det kan lagrast og dekrypterast seinare (ADR 0016). For signaturar er det annleis. Ein signatur kan ikkje forfalskast før kvantedatamaskina finst, så meldingar som blir signerte i dag, er ikkje utsette på same måte.
* **Standardar:** NIST har standardisert post-kvantesikre signaturalgoritmar, ML-DSA ([FIPS 204](https://csrc.nist.gov/pubs/fips/204/final)) og SLH-DSA ([FIPS 205](https://csrc.nist.gov/pubs/fips/205/final)).
* **Avgrensing:** ADR 0016 gjeld kryptering. Denne ADR-en gjeld signaturane i meldinga. Signaturar i transporten mellom aksesspunkta (AS4) er Peppol sitt ansvar.

Spørsmålet er om signaturane skal gjerast post-kvantesikre no, eller seinare.

## Vurderte alternativ

* **A — Post-kvantesikre signaturar no**: signaturane i ASiC-E-containeren og i JWT-en blir laga med ein post-kvantesikker algoritme, til dømes ML-DSA.
  + **Fordel:** meldingane er klare når kvantedatamaskina finst.
  + **Ikkje valt:**
    - Det er ingen fare før kvantedatamaskina finst.
    - Sertifikatutstedarane, nøkkelregisteret, bibliotek og fagsystem må støtte dei nye algoritmane, og det er ikkje på plass i dag.
* **B — Hybride signaturar no**: meldingane blir signerte både med ein klassisk og ein post-kvantesikker algoritme.
  + **Fordel:** signaturen held så lenge éin av algoritmane held.
  + **Ikkje valt:**
    - Det er ingen fare før kvantedatamaskina finst.
    - Det gir meir kompleksitet og større meldingar enn A.
* **C — Ta det på eit seinare tidspunkt**: signaturane blir ikkje endra no. Overgangen til post-kvantesikre signaturar blir teken på eit seinare tidspunkt.
  + **Fordel:**
    - Ingen kostnad no.
    - Standardar, sertifikat og verktøy kan modnast før overgangen.
  + **Ulempe:** overgangen må planleggjast i god tid før kvantedatamaskina finst.

## Avgjerd

Vi vel **alternativ C — signaturane blir ikkje gjorde post-kvantesikre i denne omgangen, men på eit seinare tidspunkt**.

## Grunngiving

* **Ingen fare før kvantedatamaskina finst:** i motsetnad til kryptering kan signaturar ikkje lagrast no og forfalskast seinare.
* **Modning:** standardar, sertifikat og verktøy for post-kvantesikre signaturar er nye, og overgangen blir enklare når dei er modne.
* **Kryptosmidigheit:** algoritmen står i signaturen, så eit seinare byte krev nye nøklar og sertifikat, ikkje eit nytt format.

## Konsekvensar

* **Positivt:** ingen endringar i signeringa no.
* **Negativt:** overgangen må gjerast seinare, og må planleggjast i god tid.
* **Risiko / føresetnader:**
  + Overgangen blir teken før kvantedatamaskina finst.
  + Signaturar som skal kunne verifiserast i mange år, til dømes i arkiv, kan måtte fornyast når overgangen blir gjord.

## Praktiske reglar

* **Gjer dette:** behald dei klassiske signaturalgoritmane i denne omgangen.
* **Ikkje gjer dette:** ikkje innfør post-kvantesikre signaturar no.
