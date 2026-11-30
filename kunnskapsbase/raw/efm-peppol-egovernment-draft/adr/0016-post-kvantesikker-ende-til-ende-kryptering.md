---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/adr/0016-post-kvantesikker-ende-til-ende-kryptering.html
ingested: 2026-11-30
sha256: 32132a9ee308a3a888aeab6c9a7a7bca9e98bbf8e717549fae2ee9782cb2d8d4
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](../index.md)

# ADR 0016: Post-kvantesikker ende-til-ende-kryptering med CMS

* **Status:** Avgjort
* **Dato:** 2026-10-23
* **Erstattar:** ingen
* **Erstatta av:** -
* **Gjeld:** Sikkerheit, Meldingsformat

## Kontekst

Dokumentpakka blir i dag kryptert med CMS (kap. 4a). Innhaldet blir kryptert med ein eingongsnøkkel (AES-256), og eingongsnøkkelen blir kryptert til den offentlege nøkkelen til mottakaren med RSA-OAEP. Heile ASiC-E-containeren blir lagd i CMS-konvolutten (ADR 0009).

* **Kvantetrusselen:** ei tilstrekkeleg stor kvantedatamaskin vil kunne bryte RSA og elliptiske kurver. Symmetrisk kryptering som AES-256 blir framleis rekna som robust.
* **Lagre no, dekryptere seinare:** den som kopierer krypterte meldingar i dag, kan dekryptere dei når kvantedatamaskina finst. Tenestene i eFormidling fraktar innhald som skal vere konfidensielt i mange år (taushetsbelagt, helseopplysningar). Dette innhaldet er difor utsett allereie no, før nokon kvantedatamaskin finst.
* **Føringar:** [NSM](https://nsm.no/kvantemigrasjon) oppmodar verksemder om å ha teke hand om kvantetrusselen innan 2030. Det [koordinerte vegkartet til EU for overgang til PQC](https://digital-strategy.ec.europa.eu/en/library/coordinated-implementation-roadmap-transition-post-quantum-cryptography) peikar i same retning.
* **Standardar:** NIST har standardisert nøkkelinnkapslinga ML-KEM ([FIPS 203](https://csrc.nist.gov/pubs/fips/203/final)). IETF har standardisert korleis slike mekanismar blir brukte i CMS ([RFC 9629](https://www.rfc-editor.org/rfc/rfc9629.html), `KEMRecipientInfo`) og korleis ML-KEM blir brukt i CMS ([RFC 9936](https://www.rfc-editor.org/rfc/rfc9936.html)).
* **Peppol må òg handtere kvantesikring:** dagens AS4-stack i Peppol støttar ikkje dei post-kvantesikre algoritmane. Transporten mellom aksesspunkta må difor òg kvantesikrast, men det er Peppol sitt ansvar. Kvantesikring i Peppol hjelper likevel ikkje åleine: ho sikrar transporten mellom hjørne 2 og hjørne 3 og ikkje noko meir. Er ikkje ende-til-ende-krypteringa kvantesikker, er innhaldet like utsett.
* **Avgrensing:** transporten mellom aksesspunkta (AS4) og HTTPS blir styrt av Peppol og leverandørane og er ikkje vårt ansvar. Signaturane (CAdES, JWT) er omtalte i ADR 0024. Ingen av dei er omfatta av denne ADR-en.

## Vurderte alternativ

* **A — Vente og behalde RSA-OAEP:** krypteringa blir ikkje endra før det finst føringar eller verktøystøtte.
  + **Fordel:** ingen ny kostnad no.
  + **Ikkje valt:** innhald som blir sendt i dag, er utsett for lagring og seinare dekryptering, uansett når vi byter.
* **B — CMS med post-kvantesikker nøkkelinnkapsling:** dokumentpakka blir framleis kryptert med CMS, men eingongsnøkkelen blir innkapsla med ML-KEM gjennom `KEMRecipientInfo` (RFC 9629, RFC 9936) i staden for RSA-OAEP.
  + **Fordel:**
    - Same format og lagdeling som i dag (ADR 0009).
    - Standardisert av IETF.
  + **Ulempe:**
    - Mottakarar og plattformer må ha nøkkelpar for ML-KEM, og nøkkelregisteret må kunne distribuere dei.
    - Bibliotek og fagsystem må støtte `KEMRecipientInfo`.
* **C — Byte format, til dømes JWE med PQC:** dokumentpakka blir kryptert med eit anna format.
  + **Ikkje valt:**
    - Det bryt med CMS-konvolutten rundt ASiC-E (ADR 0009) og med DPI-mønsteret.
    - CMS har allereie publiserte standardar for ML-KEM.
* **D — Stole på PQC i transporten:** AS4 og TLS mellom aksesspunkta blir oppgraderte til post-kvantesikre algoritmar.
  + **Ikkje valt:**
    - Transportsikring er ikkje ende-til-ende. Aksesspunkta ser innhaldet i klartekst.
    - Algoritmevalet ligg hos Peppol og leverandørane, ikkje hos oss.

## Avgjerd

Vi vel **alternativ B — ende-til-ende-krypteringa blir gjord med CMS, og eingongsnøkkelen til mottakaren blir innkapsla med ein post-kvantesikker algoritme (ML-KEM gjennom `KEMRecipientInfo`) i staden for RSA-OAEP**.

## Grunngiving

* **Lagre no, dekryptere seinare:** ingenting anna enn ei endring i sjølve krypteringa vernar innhald som blir sendt i dag.
* **Same format:** CMS rundt ASiC-E blir behalde (ADR 0009). Det einaste som blir bytt, er nøkkelinnkapslinga.
* **Kryptosmidigheit:** CMS er sjølvskildrande. Algoritmane står som identifikatorar i sjølve meldinga, så mottakaren ser kva algoritme som er brukt. Seinare algoritmebyte krev dermed inga formatendring.
* **Standardisert:** ML-KEM og bruken av han i CMS er standardisert av NIST og IETF.

## Konsekvensar

* **Positivt:**
  + Det sensitive innhaldet blir verna mot lagring og seinare dekryptering.
  + Overgangen kan gjerast mottakar for mottakar: avsendaren vel algoritme etter kva nøkkel mottakaren har i nøkkelregisteret (ADR 0003).
  + Det som må gjerast på nytt ved eit seinare algoritmebyte, er å publisere nye nøklar, ikkje å endre meldingsformatet.
* **Negativt:**
  + Mottakarar og plattformer (Altinn, KS, NHN) må ha nøkkelpar for ML-KEM.
  + Nøkkelregisteret må kunne distribuere slike nøklar.
  + Bibliotek og fagsystem må støtte `KEMRecipientInfo`.
  + Nøklane og den innkapsla nøkkelen er større enn med RSA, men det er lite samanlikna med dokumentpakka.
* **Risiko / føresetnader:**
  + Under overgangen kan ei melding ha mottakaroppføringar både med RSA og med ML-KEM. Då er ho ikkje sterkare enn RSA-oppføringa. Målet må difor vere at innhald til ein mottakar som har ML-KEM-nøkkel, blir kryptert med ML-KEM og ikkje med RSA.
  + Tre ting er ikkje avklarte, og blir avgjorde i spesifikasjonsrepoet:
    - om ML-KEM skal brukast åleine eller i ei hybrid løysing saman med ein klassisk algoritme
    - parametersettet, til dømes ML-KEM-768 eller ML-KEM-1024
    - om innhaldskrypteringa skal gå frå AES-CBC til autentisert kryptering (AES-GCM)
  + Det føreset at sertifikatutstedarane kan utstede ML-KEM-nøklar, og at nøkkelregisteret (CertPub, eller Virksert som reserve, jf. ADR 0003) kan distribuere dei. Det må avklarast.
  + Post-kvantesikre signaturar (CAdES, JWT) er omtalte i ADR 0024.

## Praktiske reglar

* **Gjer dette:**
  + Krypter dokumentpakka med CMS, og kapsle inn eingongsnøkkelen med ML-KEM gjennom `KEMRecipientInfo`.
  + Vel algoritme ut frå den nøkkelen mottakaren har publisert.
* **Ikkje gjer dette:**
  + Ikkje byt ut CMS med eit anna krypteringsformat.
  + Ikkje rekn PQC i AS4 eller TLS som ende-til-ende-vern.
