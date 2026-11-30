---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/adr/0016-pqc-for-ende-til-ende-kryptering.html
ingested: 2026-10-12
sha256: c79180ca9efc434c781bca5833de8d5ecb3a4a3c8def5af44d3f3d480fffe6b8
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](../index.md)

# ADR 0016: Post-kvantesikker ende-til-ende-kryptering med CMS

* **Status:** Foreslått
* **Dato:** 2026-10-07
* **Erstatter:** ingen
* **Erstattet av:** –
* **Berører:** Sikkerhet, Meldingsformat

## Kontekst

Dokumentpakken krypteres i dag med CMS: innholdet krypteres med en engangsnøkkel (AES-256), og engangsnøkkelen krypteres til mottakerens offentlige nøkkel med RSA-OAEP (kap. 4a). Hele ASiC-E-containeren legges i CMS-konvolutten (ADR 0009).

* **Kvantetrusselen:** en tilstrekkelig stor kvantedatamaskin vil kunne bryte RSA og elliptiske kurver. Symmetrisk kryptering som AES-256 regnes fortsatt som robust.
* **Lagre nå, dekryptere senere:** den som kopierer krypterte meldinger i dag, kan dekryptere dem når kvantedatamaskinen finnes. Meldingstjenestene frakter innhold som skal være konfidensielt i mange år (taushetsbelagt, helseopplysninger). Dette innholdet er derfor utsatt allerede nå, før noen kvantedatamaskin finnes.
* **Føringer:** [NSM](https://nsm.no/kvantemigrasjon) oppfordrer virksomheter til å ha tatt hånd om kvantetrusselen innen 2030. EUs [koordinerte veikart for overgang til PQC](https://digital-strategy.ec.europa.eu/en/library/coordinated-implementation-roadmap-transition-post-quantum-cryptography) peker i samme retning.
* **Standarder:** NIST har standardisert nøkkelinnkapslingen ML-KEM ([FIPS 203](https://csrc.nist.gov/pubs/fips/203/final)). IETF har standardisert hvordan slike mekanismer brukes i CMS ([RFC 9629](https://www.rfc-editor.org/rfc/rfc9629.html), `KEMRecipientInfo`) og hvordan ML-KEM brukes i CMS ([RFC 9936](https://www.rfc-editor.org/rfc/rfc9936.html)).
* **Avgrensning:** transporten mellom aksesspunktene (AS4) og HTTPS styres av Peppol og leverandørene og er ikke vårt ansvar. Det samme gjelder signaturene (CAdES, JWT). Ingen av dem omfattes av denne ADR-en.

## Vurderte alternativer

* **A — Vente og beholde RSA-OAEP:** krypteringen endres ikke før det finnes føringer eller verktøystøtte. *Fordel:* ingen ny kostnad nå. *Forkastet fordi* innhold som sendes i dag, er utsatt for lagring og senere dekryptering, uansett når vi bytter.
* **B — CMS med post-kvantesikker nøkkelinnkapsling:** dokumentpakken krypteres fortsatt med CMS, men engangsnøkkelen innkapsles med ML-KEM gjennom `KEMRecipientInfo` (RFC 9629, RFC 9936) i stedet for RSA-OAEP. *Fordel:* samme format og lagdeling som i dag (ADR 0009), og standardisert av IETF.
* **C — Bytte format, for eksempel JWE med PQC:** dokumentpakken krypteres med et annet format. *Forkastet fordi* det bryter med CMS-konvolutten rundt ASiC-E (ADR 0009) og med DPI-mønsteret. CMS har dessuten allerede publiserte standarder for ML-KEM.
* **D — Stole på PQC i transporten:** AS4 og TLS mellom aksesspunktene oppgraderes til post-kvantesikre algoritmer. *Forkastet fordi* transportsikring ikke er ende-til-ende: aksesspunktene ser innholdet i klartekst, og algoritmevalget ligger hos Peppol og leverandørene, ikke hos oss.

## Beslutning

Vi velger **alternativ B — ende-til-ende-krypteringen gjøres med CMS, og mottakerens engangsnøkkel innkapsles med en post-kvantesikker algoritme (ML-KEM gjennom `KEMRecipientInfo`) i stedet for RSA-OAEP**.

## Begrunnelse

* ***Lagre nå, dekryptere senere:*** bare en endring i selve krypteringen beskytter innhold som sendes i dag.
* ***Samme format:*** CMS rundt ASiC-E beholdes (ADR 0009). Bare nøkkelinnkapslingen byttes.
* ***Kryptosmidighet:*** CMS er selvbeskrivende. Algoritmene står som identifikatorer i selve meldingen, så mottakeren ser hvilken algoritme som er brukt. Senere algoritmebytter krever dermed ingen formatendring.
* ***Standardisert:*** ML-KEM og bruken av den i CMS er standardisert av NIST og IETF.

## Konsekvenser

* **Positivt:** det sensitive innholdet beskyttes mot lagring og senere dekryptering. Overgangen kan gjøres mottaker for mottaker: avsenderen velger algoritme etter hvilken nøkkel mottakeren har i nøkkelregisteret (ADR 0003). Det som må gjøres på nytt ved et senere algoritmebytte, er å publisere nye nøkler, ikke å endre meldingsformatet.
* **Negativt:** mottakere og plattformer (Altinn, KS, NHN) må ha nøkkelpar for ML-KEM. Nøkkelregisteret må kunne distribuere slike nøkler. Biblioteker og fagsystemer må støtte `KEMRecipientInfo`. Nøklene og den innkapslede nøkkelen er større enn med RSA, men det er lite i forhold til dokumentpakken.
* **Risiko / forutsetninger:**
  + Under overgangen kan en melding ha mottakeroppføringer både med RSA og med ML-KEM. Da er den ikke sterkere enn RSA-oppføringen, så målet må være at innhold til en mottaker som har ML-KEM-nøkkel, krypteres bare med ML-KEM.
  + Det er ikke avklart om ML-KEM skal brukes alene eller i en hybrid løsning sammen med en klassisk algoritme. Heller ikke parametersettet (for eksempel ML-KEM-768 eller ML-KEM-1024) er avklart, og heller ikke om innholdskrypteringen skal gå fra AES-CBC til autentisert kryptering (AES-GCM). Dette avgjøres i spesifikasjonsrepoet.
  + Det forutsetter at sertifikatutstederne og Virksert kan utstede og distribuere ML-KEM-nøkler. Det må avklares.
  + Post-kvantesikre signaturer (CAdES, JWT) er ikke avklart og trenger en egen beslutning.

## Praktiske regler

* **Gjør dette:** krypter dokumentpakken med CMS og innkaps engangsnøkkelen med ML-KEM gjennom `KEMRecipientInfo`. Velg algoritme ut fra den nøkkelen mottakeren har publisert.
* **Ikke gjør dette:** ikke bytt ut CMS med et annet krypteringsformat, og ikke regn PQC i AS4 eller TLS som ende-til-ende-beskyttelse.
