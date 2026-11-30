---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/adr/0029-adressering-til-norsk-helsenett.html
ingested: 2026-11-30
sha256: d5ecf319bfaedff512f0b50b8800266e93039cee341e331b3a79bd49ec28067a
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](../index.md)

# ADR 0029: Adressering av meldingar til Norsk helsenett

* **Status:** Foreslått
* **Dato:** 2026-10-26
* **Erstattar:** ingen
* **Erstatta av:** -
* **Gjeld:** Arkitektur, Adressering

## Kontekst

Helsemeldingar blir adresserte anten til HER-id-en til fastlegen i Adresseregisteret til Norsk helsenett, eller til fødselsnummeret til pasienten. Med fødselsnummer finn Norsk helsenett fastlegen gjennom Folkeregisteret og Fastlegeregisteret. I begge tilfella slår Norsk helsenett opp den overliggande HER-id-en til legekontoret i Adresseregisteret (kap. 3e). Mottakarane, til dømes fastlegar og helseføretak, er i helsenettet og ikkje sjølve registrerte i Peppol.

Peppol adresserer på verksemdsnivå, med organisasjonsnummeret som deltakar-ID (ADR 0006). Norsk helsenett er ei plattform som er hjørne 4 og leverer vidare inn i helsenettet (ADR 0004).

Spørsmålet er korleis meldinga skal adresserast i Peppol, og kvar oppslaget frå HER-id eller fødselsnummer til mottakar skal gjerast.

## Vurderte alternativ

* **A — Digdir-komponent som slår opp i Adresseregisteret**: Digdir driftar ein komponent som er kopla til helsenettet, til dømes NHN-Adapteren, og som gjer om HER-id eller fødselsnummer til organisasjonsnummer før meldinga blir send over Peppol.
  + **Fordel:** meldinga blir adressert til organisasjonsnummeret til mottakaren.
  + **Ikkje valt:**
    - Digdir må drifte ein ny komponent som er kopla til helsenettet.
    - Mottakarane er ikkje registrerte i Peppol, så meldinga må uansett leverast gjennom Norsk helsenett.
* **B — Oppslags-API frå Norsk helsenett**: Norsk helsenett tilbyr eit API der avsendaren finn HER-id-en til mottakaren før sending.
  + **Fordel:** avsendaren kjenner mottakaren før sending.
  + **Ikkje valt:**
    - Avsendaren må integrere mot eit nytt API i tillegg til SR-light.
    - Meldinga må uansett leverast gjennom Norsk helsenett.
* **C — HER-id som Peppol-deltakar-ID**: HER-id blir brukt som deltakar-ID i Peppol, med eit eige identifikatorskjema for helseidentifikatorar.
  + **Fordel:** meldinga blir ruta direkte på HER-id i Peppol.
  + **Ikkje valt:**
    - Det krev at eit identifikatorskjema for helseidentifikatorar blir registrert i Peppol, og at kvar HER-id blir registrert i SMP.
    - Fødselsnummer kan ikkje brukast som deltakar-ID.
    - HER-id-en blir synleg i klartekst for SML/SMP og aksesspunkta (ADR 0006).
* **D — Norsk helsenett som plattform, med HER-id eller fødselsnummer som finkorna adressering**: meldinga blir adressert til deltakar-ID-en til Norsk helsenett, og HER-id eller fødselsnummer ligg som finkorna adressering (ADR 0006). Norsk helsenett gjer oppslaga og rutar vidare inn i helsenettet.
  + **Fordel:**
    - Avsendaren treng å kjenne HER-id eller fødselsnummer, ikkje organisasjonsnummeret til mottakaren.
    - Oppslaga blir gjorde der registera finst.
    - Same plattformmodell som for Altinn og KS (ADR 0004).
    - Norsk helsenett er éin deltakar i Peppol.
  + **Ulempe:**
    - Norsk helsenett må gjere oppslaga og rute meldinga internt.
    - Avsendaren kan ikkje sjå før sending om mottakaren finst. Ein feil blir først oppdaga hos Norsk helsenett.

## Avgjerd

Vi foreslår **alternativ D — meldingar til helsenettet blir adresserte til deltakar-ID-en til Norsk helsenett, med HER-id-en til fastlegen eller fødselsnummeret til pasienten som finkorna adressering**.

## Grunngiving

* **Oppslaga der registera finst:** Adresseregisteret, Fastlegeregisteret og Folkeregisteret blir brukte av Norsk helsenett, som allereie har tilgang til dei.
* **Enkelt for avsendaren:** avsendaren treng ikkje eit eige oppslag, men får deltakar-ID-en til Norsk helsenett frå SR-light (ADR 0002).
* **Ingen nye register i Peppol:** HER-id-ar og fødselsnummer blir ikkje registrerte i SML/SMP.
* **Same modell som andre plattformer:** Norsk helsenett er hjørne 4, slik Altinn og KS er det (ADR 0004).

## Konsekvensar

* **Positivt:** avsendaren kan sende med HER-id eller fødselsnummer utan å kjenne organisasjonsnummeret til mottakaren.
* **Negativt:**
  + Norsk helsenett må gjere oppslaga og rute meldinga internt.
  + Feil adressering blir først oppdaga hos Norsk helsenett.
* **Risiko / føresetnader:**
  + HER-id og fødselsnummer er personopplysningar og bør krypterast til hjørne 4 i dokumentpakka (ADR 0006).
  + Norsk helsenett må gi avsendaren melding tilbake når mottakaren ikkje finst (ADR 0022).

## Praktiske reglar

* **Gjer dette:**
  + Adresser meldingar til helsenettet til deltakar-ID-en til Norsk helsenett.
  + Legg HER-id-en til fastlegen eller fødselsnummeret til pasienten som finkorna adressering.
* **Ikkje gjer dette:** ikkje bruk HER-id som deltakar-ID i Peppol.
