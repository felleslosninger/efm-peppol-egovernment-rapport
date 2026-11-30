---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/adr/0035-prosess-og-dokumenttype-for-digital-dpv.html
ingested: 2026-11-30
sha256: 560fc5fb70e19699169908a4e2eb62379a811a2059d4676f8e3d48c4abf682a6
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](../index.md)

# ADR 0035: Prosess og dokumenttype for Digital DPV

* **Status:** Foreslått
* **Dato:** 2026-11-05
* **Erstattar:** ingen
* **Erstatta av:** -
* **Gjeld:** Migrering, Meldingsformat

## Kontekst

Digital DPV er digital post til innbyggjarar som blir levert til innboksen til innbyggjaren i Altinn, i staden for til ein digital postkasse. I dag finst Digital DPV i løysinga med integrasjonspunkt, og ikkje andre stader. Integrasjonspunktet gjer om meldinga og sender ho direkte til Altinn Melding. Meldinga går ikkje over Peppol. Digital DPV brukar eFormidling-prosessar og ein eFormidling-dokumenttype, ikkje Peppol-prosessar og Peppol-dokumenttypar.

I eFormidling i dag:

* **eFormidling-dokumenttype:** `urn:no:difi:digitalpost:xsd:digital::digital_dpv` ([Digital DPV](https://docs.digdir.no/docs/eFormidling/Utvikling/Dokumenttyper/digital_dpv) på docs.digdir.no).
* **eFormidling-prosess:** avsendaren vel vedtak til innbygger (`urn:no:difi:profile:digitalpost:vedtak:ver1.0`) eller informasjon til innbygger (`urn:no:difi:profile:digitalpost:info:ver1.0`). Dei same eFormidling-prosessane blir brukte for eFormidling-dokumenttypane `digital` og `print`.
* **Adressering:** frå organisasjonsnummeret til avsendaren til fødselsnummeret til innbyggjaren.
* **Innhald:** `tittel`, `sammendrag` og `innhold`, vedlegg i alle format, og val for varsling: revarsel, kanal, varseltekst, varseltekst for taushetsbelagt og svarfrist.
* **Leveringsveg:** har innbyggjaren ikkje aktiv digital postkasse, returnerer Service Registry både `digital_dpv` og `print`, og avsendaren vel. For informasjon til innbygger set integrasjonspunktet at Altinn skal sjå bort frå reservasjonen.

DPI på Peppol har eigne prosessar og dokumenttypar, til dømes `urn:fdc:digdir.no:2020:profile:egovernment:innbyggerpost:digital:ver1.0` med dokumenttypen `…innbyggerpost:schema:digital::1.0`, og tilsvarande for utskrift. Skiljet mellom vedtak og informasjon til innbygger finst i eFormidling, og ikkje på Peppol.

Felta i Digital DPV og i digital post i DPI er ulike:

* **Tittel, samandrag og innhald:** Digital DPV har `tittel`, `sammendrag` og `innhold`. Digital post har `tittel`, men ikkje `sammendrag` og `innhold`.
* **Varsling:** i Digital DPV kan avsendaren velje om innbyggjaren skal få revarsel, og etter kor mange dagar (`varselType`, `dagerTilSvarfrist`). Avsendaren kan òg velje om varselet skal gå på e-post, SMS eller begge delar (`varselTransportType`), og skrive eigen varseltekst (`varselTekst`). Digital post let avsendaren skrive eigen tekst for varsel på e-post og SMS (`varsler.epostTekst`, `varsler.smsTekst`), men ikkje styre noko anna ved varslinga.

Sjå [Digital DPV](https://docs.digdir.no/docs/eFormidling/Utvikling/Dokumenttyper/digital_dpv) og [Digital](https://docs.digdir.no/docs/eFormidling/Utvikling/Dokumenttyper/digital) på docs.digdir.no for alle felta.

Når Digital DPV blir migrert inn i DPI (kap. 6e), må det avgjerast kva prosess og dokumenttype meldingane til Altinn skal ha på Peppol. Valet påverkar:

* **Altinn:** korleis Altinn veit om reservasjonen kan overstyrast for meldinga. Informasjon til innbygger overstyrer reservasjonen, og Altinn kontrollerer kven som får gjere det (ADR 0015). Då må Altinn kunne sjå at overstyringa gjeld for akkurat denne meldinga.
* **SR-light:** korleis SR-light veit om reglane for vedtak eller informasjon til innbygger gjeld. Avsendaren slår opp i SR-light med Peppol-prosess og Peppol-dokumenttype (ADR 0014).
* **DPI-kvitteringane:** kva DPI-kvitteringar Altinn må lage (kap. 3c).

Uansett alternativ må Altinn vere registrert i ein SMP for dei Peppol-prosessane og Peppol-dokumenttypane som blir valde. Meldingane blir adresserte til deltakar-ID-en til Altinn over Peppol, og innbyggjaren er mottakar i den finkorna adresseringa ([ADR 0006](0006-plassering-av-finkorna-adressering.md), [kap. 5](../05-meldingsdefinisjon.md#Finkorna%20%28utvida%29%20adressering)). Meldingane blir krypterte til plattformsertifikatet til Altinn, og ikkje til innbyggjaren ([ADR 0004](0004-kryptering-til-sertifikatet-til-plattforma.md)).

Flyten frå avsendaren i hjørne 1 til meldinga ligg i Altinn i hjørne 4, er den same uansett alternativ:

```mermaid
sequenceDiagram
    participant FS as Fagsystem (hjørne 1)
    participant SRL as SR-light
    participant AP2 as Avsendarens aksesspunkt (hjørne 2)
    participant SMP as SML/SMP
    participant AP3 as Altinns aksesspunkt (hjørne 3)
    participant PX as Altinn Melding Proxy
    participant ALTM as Altinn Melding (hjørne 4)
    FS ->> SRL: Peppol-prosess og Peppol-dokumenttype + fødselsnummer
    Note over SRL: innbyggjaren har ikkje aktiv digital postkasse
    SRL -->> FS: utskriftstenesta og Altinn Melding, kvar med deltakar-ID og krypteringssertifikat
    FS ->> FS: vel Altinn Melding
    FS ->> FS: pakkar (ASiC-E), krypterer (CMS) til plattformsertifikatet til Altinn, signerer (JWT), fødselsnummer i finkorna adressering
    FS ->> AP2: melding til Altinns deltakar-ID
    AP2 ->> SMP: oppslag på Altinns deltakar-ID, prosess og dokumenttype
    SMP -->> AP2: endepunkt for hjørne 3
    AP2 ->> AP3: AS4
    PX ->> AP3: hent melding
    AP3 -->> PX: melding
    PX ->> PX: dekrypter, autentiser og autoriser, kontroller overstyring av reservasjon (ADR 0015)
    PX ->> ALTM: melding til fødselsnummeret
    ALTM ->> ALTM: legg meldinga i innboksen til innbyggjaren
```

Avsendarar som brukar Digital DPV i dag, må uansett gå over til å sende meldingane til aksesspunktet. Alternativa skil seg i kor mykje dei i tillegg må endre i sjølve meldinga.

Spørsmålet er kva prosess og dokumenttype Digital DPV skal ha på Peppol.

## Vurderte alternativ

* **A — Same prosess og dokumenttype som digital post i DPI**: meldingar til Altinn får prosessen og dokumenttypen for digital post i DPI. Altinn blir behandla som ein postkasse.
  + **Fordel:**
    - Avsendaren lagar same melding uansett om ho går til ein postkasse eller til Altinn.
    - Ingen nye identifikatorar i DPI.
    - Avsendaren får dei same kvitteringane uansett leveringsveg.
  + **Ulempe:**
    - Dokumenttypen for digital post har ikkje `sammendrag`, `innhold` eller vala for varsling som Digital DPV har. Anten må digital post utvidast, eller så må Altinn bruke eit generisk samandrag og innhald og faste standardverdiar for varsling.
    - Avsendarar som brukar Digital DPV i dag, må byggje om meldinga til digital post i DPI, med hovuddokument.
    - Altinn må kunne vise ei melding med hovuddokument.
    - Prosessen og dokumenttypen seier ikkje om reservasjonen kan overstyrast. Det må stå i meldinga, eller gå fram av tokenet (ADR 0015, ADR 0018).
* **B — Prosessen for digital post, med eigen dokumenttype for Altinn**: meldingar til Altinn får prosessen for digital post i DPI, men ein eigen dokumenttype med felta frå Digital DPV.
  + **Fordel:**
    - Minst endring for avsendarar som brukar Digital DPV i dag. Dei kan bruke dei same felta som før, og prosessen er den same som for digital post i DPI.
    - Altinn ser av dokumenttypen at meldinga er laga for Altinn.
  + **Ulempe:**
    - Avsendaren må lage to ulike meldingar, ei for postkassen og ei for Altinn.
    - Ein ny dokumenttype i DPI må forvaltast.
    - Om reservasjonen kan overstyrast, må framleis stå i meldinga eller gå fram av tokenet.
* **C — Eigen prosess i DPI for meldingar som overstyrer reservasjonen**: meldingar som overstyrer reservasjonen, får ein eigen prosess i DPI, med same dokumenttype som digital post. Andre meldingar brukar prosessen for digital post.
  + **Fordel:**
    - Altinn ser av prosessen om reservasjonen kan overstyrast, og kan knyte kontrollen i ADR 0015 til prosessen.
    - Avsendaren lagar same melding for postkassen og for Altinn.
  + **Ulempe:**
    - Ein ny prosess i DPI, som postkasseleverandørane òg må ta stilling til.
    - Dokumenttypen for digital post har ikkje `sammendrag`, `innhold` eller vala for varsling som Digital DPV har. Anten må digital post utvidast, eller så må Altinn bruke eit generisk samandrag og innhald og faste standardverdiar for varsling.
    - Avsendarar som brukar Digital DPV i dag, må byggje om meldinga til digital post i DPI, med hovuddokument.

## Avgjerd

Ingen av alternativa er valde enno.

## Grunngiving

Blir fylt ut når eit alternativ er valt.

## Konsekvensar

* **Positivt:** blir fylt ut når eit alternativ er valt.
* **Negativt:** blir fylt ut når eit alternativ er valt.
* **Risiko / føresetnader:**
  + Valet påverkar korleis Altinn veit om reservasjonen kan overstyrast for ei melding (ADR 0015).
  + Valet påverkar kva DPI-kvitteringar Altinn må lage (kap. 3c).

## Praktiske reglar

* **Gjer dette:**
  + Registrer Altinn i ein SMP for dei Peppol-prosessane og Peppol-dokumenttypane som blir valde.
  + Adresser meldingane til deltakar-ID-en til Altinn over Peppol, med innbyggjaren som mottakar i den finkorna adresseringa ([ADR 0006](0006-plassering-av-finkorna-adressering.md), [kap. 5](../05-meldingsdefinisjon.md#Finkorna%20%28utvida%29%20adressering)).
  + Krypter meldingane til plattformsertifikatet til Altinn ([ADR 0004](0004-kryptering-til-sertifikatet-til-plattforma.md)).
* **Ikkje gjer dette:**
  + Ikkje krypter meldingane til innbyggjaren.
  + Ikkje bruk fødselsnummeret til innbyggjaren som deltakar-ID i Peppol.
