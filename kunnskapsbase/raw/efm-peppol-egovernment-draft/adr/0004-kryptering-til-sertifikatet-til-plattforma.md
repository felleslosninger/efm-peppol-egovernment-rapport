---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/adr/0004-kryptering-til-sertifikatet-til-plattforma.html
ingested: 2026-11-30
sha256: b600de011b07672d0d66927c98367526145e204af24e0787e30e160613b95ff3
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](../index.md)

# ADR 0004: Kryptering til sertifikatet til plattforma når mottakaren tek imot gjennom ei plattform

* **Status:** Avgjort
* **Dato:** 2026-10-21
* **Erstattar:** ingen
* **Erstatta av:** -
* **Gjeld:** Arkitektur, Sikkerheit

## Kontekst

Meldingar som skal krypterast, blir krypterte hos avsendaren, med ein nøkkel frå nøkkelregisteret (ADR 0003, ADR 0026).

Mottakaren kan ta imot sjølv, med eigen deltakar-ID og eigen krypteringsnøkkel, eller ta imot gjennom ei plattform: Altinn, KS eller Norsk helsenett. Plattforma leverer meldinga vidare i sin eigen kanal og må difor kunne lese innhaldet. Mottakaren bak plattforma har ikkje alltid eigen deltakar-ID eller eigen krypteringsnøkkel.

I løysinga med integrasjonspunkt blir meldingar til KS og Norsk helsenett krypterte til plattforma, medan meldingar til Altinn ikkje blir krypterte.

Spørsmålet er kva nøkkel innhaldet skal krypterast til når mottakaren tek imot gjennom ei plattform.

## Vurderte alternativ

* **A — Ukryptert innhald, transportsikring åleine**: innhaldet blir send ukryptert, og det einaste vernet er AS4 og TLS mellom aksesspunkta.
  + **Fordel:**
    - Ingen kryptering å forvalte.
    - Plattforma får klartekst direkte.
  + **Ikkje valt:** i Peppol er aksesspunkta kommersielle tredjepartar, og dei ville då sett klarteksten.
* **B — Ende-til-ende til den endelege mottakaren**: avsendaren krypterer til nøkkelen til kommunen, fastlegen eller verksemda, og plattforma sender innhaldet vidare utan å lese det.
  + **Fordel:** ingen mellomledd kan lese innhaldet.
  + **Ikkje valt:**
    - Plattforma må kunne lese innhaldet for å levere det.
    - Mange mottakarar har ingen eigen nøkkel.
    - Nøkkelregisteret måtte ha nøklar for alle mottakarane bak plattformene, som kommunar og fastlegar.
* **C — Lagdelt kryptering**: avsendaren krypterer innhaldet to gonger, først til nøkkelen til den endelege mottakaren og så til nøkkelen til plattforma. Plattforma kan då opne det ytste laget og rute meldinga utan å lese innhaldet.
  + **Fordel:** plattforma kan rute utan å lese innhaldet.
  + **Ikkje valt:**
    - Det innarste laget har dei same problema som B: plattforma treng innhaldet, og mange mottakarar har ikkje eigen nøkkel.
    - To lag med kryptering gjer implementasjonen hos avsendaren meir komplisert.
    - Det finst inga presedens for dette i norske Peppol-domene.
* **D — Sertifikatet til plattforma**: avsendaren krypterer innhaldet til sertifikatet til plattforma som er hjørne 4. Plattforma dekrypterer og leverer vidare i sin eigen kanal, med eiga sikring.
  + **Fordel:**
    - Meldingar som skal krypterast, kan krypterast til plattforma, sjølv om mottakaren bak plattforma ikkje har eigen nøkkel eller Peppol-registrering.
    - Avsendaren brukar same klient og same oppslag for alle tenestene.
    - Byter plattforma sertifikat, blir det nye sertifikatet brukt frå neste sending, utan at avsendarane må endre noko.
  + **Ulempe:**
    - Plattforma ser klartekst, så krypteringa går ikkje heilt fram til kommunen, fastlegen eller verksemda i Altinn.
    - Tilliten til plattforma (Altinn, KS, Norsk helsenett) blir ein føresetnad for konfidensialiteten.
    - Altinn må dekryptere meldingane, noko Altinn ikkje gjer i dag.

## Avgjerd

Vi vel **alternativ D — sertifikatet til plattforma**.

* Tek den endelege mottakaren imot gjennom ei plattform, blir innhaldet kryptert til sertifikatet til plattforma som er hjørne 4. Plattformene er Altinn, KS og Norsk helsenett.
* Plattforma dekrypterer meldinga.
* Er mottakaren sjølv registrert med eigen nøkkel, blir det kryptert til det eigne sertifikatet til mottakaren.

## Grunngiving

* **Presedens i digital post til innbyggjarar:** KRR returnerer nøkkelen til postkasseleverandøren, ikkje den eigne nøkkelen til innbyggjaren. Det er same mønster, og det er allereie i produksjon på Peppol.
* **Plattforma må lese innhaldet:** ho er ikkje eit transportledd, men den som leverer meldinga vidare i sin eigen kanal (innboks, SvarUt, EPJ). Kryptering forbi plattforma krev endringar i tenestene.
* **Kryptering der det trengst:** meldingar som skal krypterast, kan krypterast uansett kva plattform mottakaren brukar, også Altinn. Aksesspunkta kan då ikkje lese innhaldet.
* **Eitt oppslagsmønster:** organisasjonsnummer og prosess gir rett sertifikat uansett (ADR 0003). SR-light returnerer deltakar-ID og nøkkel i same svar (ADR 0002), så deltakar-ID-en og plattformsertifikatet kan ikkje kome i utakt.

## Konsekvensar

* **Positivt:**
  + Meldingar som skal krypterast, kan krypterast til plattforma, sjølv om mottakaren bak plattforma ikkje har eigen nøkkel eller Peppol-registrering.
  + Avsendaren brukar same klient og same oppslag for alle tenestene.
  + Sertifikatet til plattforma blir henta gjennom SR-light ved kvar sending (ADR 0002). Byter plattforma sertifikat, blir det nye sertifikatet difor brukt frå neste sending, utan at avsendarane må endre noko.
* **Negativt:**
  + Plattforma ser klartekst, så krypteringa går ikkje heilt fram til kommunen, fastlegen eller verksemda i Altinn.
  + Tilliten til plattforma (Altinn, KS, Norsk helsenett) blir ein føresetnad for konfidensialiteten.
  + Altinn må dekryptere meldingane, noko Altinn ikkje gjer i dag.
* **Risiko / føresetnader:**
  + Altinn, KS og Norsk helsenett må kunne dekryptere meldingane og handtere innhaldet forsvarleg.
  + Det må vere tydeleg når ei melding skal krypterast (ADR 0026).
  + Éin plattformnøkkel dekkjer mange mottakarar. Kjem han på avvegar, kan meldingar til alle mottakarane bak plattforma bli lesne.
  + Det avgjerande er kva krypteringsnøkkel som er registrert for organisasjonsnummeret og prosessen, ikkje om mottakaren er registrert i Peppol. Ein kommune bak KS er registrert i SMP med sitt eige organisasjonsnummer, men nøkkelregisteret gir sertifikatet til KS.

## Praktiske reglar

* **Gjer dette:**
  + Når ei melding til Altinn, KS eller Norsk helsenett skal krypterast, krypter ho til plattformsertifikatet.
  + Hent sertifikatet gjennom SR-light ved kvar sending, med oppslag på organisasjonsnummer og prosess (ADR 0002, 0003).
* **Ikkje gjer dette:**
  + Ikkje konfigurer plattformsertifikatet fast hos avsendaren.
  + Ikkje slå opp det eigne sertifikatet til den endelege mottakaren, til dømes verksemdssertifikatet til kommunen, når mottakaren tek imot gjennom ei plattform. Det gir feil sertifikat.
