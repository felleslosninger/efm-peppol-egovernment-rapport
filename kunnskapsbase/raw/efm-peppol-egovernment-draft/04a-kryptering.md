---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/04a-kryptering.html
ingested: 2026-10-12
sha256: 2136f62edfd4e0b4ff31bcddc0c7bbd82570bdaf6224e5f36336d424c21cc3a3
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](index.md)

|  |  |  |
| --- | --- | --- |
| [← Forrige: Ende-til-ende-sikkerhet](04-ende-til-ende-sikkerhet.md) | [Innhold](index.md) | [Neste: Integritet ende-til-ende →](04b-integritet.md) |

# 4a. Ende-til-ende-kryptering

## Innhold

* [Sikkerhetsmodell i dag](04a-kryptering.md#Sikkerhetsmodell%20i%20dag)
* [Nøkkeloppslag i Peppol](04a-kryptering.md#N%C3%B8kkeloppslag%20i%20Peppol)
* [Hvordan DPI løser det](04a-kryptering.md#Hvordan%20DPI%20l%C3%B8ser%20det)
* [Krypteringsnivå per meldingstjeneste](04a-kryptering.md#Krypteringsniv%C3%A5%20per%20meldingstjeneste)
* [Nøkkeldistribusjon](04a-kryptering.md#N%C3%B8kkeldistribusjon)
* [Post-kvantesikker kryptering (PQC)](04a-kryptering.md#Post-kvantesikker%20kryptering%20%28PQC%29)
* [Meldingsflyt](04a-kryptering.md#Meldingsflyt)
* [Vurderte alternativer vi har gått bort fra](04a-kryptering.md#Vurderte%20alternativer%20vi%20har%20g%C3%A5tt%20bort%20fra)

## Sikkerhetsmodell i dag

For DPO bygger avsenders integrasjonspunkt en [dokumentpakke](https://docs.digdir.no/docs/eFormidling/Utvikling/Dokumenttyper/standard_dokumentpakke): ASiC-E-container signert med CAdES, kryptert med CMS (AES-256-CBC engangsnøkkel, nøkkelen kryptert med mottakers offentlige nøkkel via RSA-OAEP). **Mottakers offentlige nøkkel hentes gjennom Service Registry.** Dette gir ende-til-ende-konfidensialitet mellom integrasjonspunktene. Altinn Formidling ser aldri innholdet.

**DPF** krypterer innholdet på innholdsnivå til **KS SvarUts plattformsertifikat**, ikke til mottakerkommunens eget. Innholdet er dermed kryptert fram til KS/FIKS-plattformen, som kan lese det og levere videre til kommunen (jf. [Krypteringsnivå per meldingstjeneste](04a-kryptering.md#Krypteringsniv%C3%A5%20per%20meldingstjeneste)).

**DPV** krypterer **ikke** innholdet; beskyttelsen ligger på transport- og plattformnivå (TLS og Altinn som betrodd plattform), og Altinn ser innholdet i klartekst.

## Nøkkeloppslag i Peppol

Peppol har ingen logikk for ende-til-ende-kryptering av innholdet. Det ligger utenfor Peppols ansvarsområde: Peppol sikrer transporten mellom aksesspunktene (AS4), mens innholdskryptering helt frem til mottaker er noe avsender og mottaker må håndtere selv.

For å kryptere innhold til mottaker trenger avsenderen mottakerens offentlige **krypteringsnøkkel**. Den kan distribueres enten som et fullt sertifikat (X.509) eller som en ren offentlig nøkkel. I dette kapittelet brukes «krypteringsnøkkel» som fellesbetegnelse, og «sertifikat» bare der det faktisk må være et sertifikat.

Det som publiseres i SMP-en, er **aksesspunktets AS4-sertifikat** (hjørne 3), utstedt av Peppol PKI og brukt til transportsikring mellom aksesspunktene (se [Peppol AS4 Profile](https://docs.peppol.eu/edelivery/as4/specification/)).

Avsenderen henter derfor krypteringsnøkkelen fra **SR-light**, i samme oppslag som gir leveringsveien (jf. [kap. 3](03-maalarkitektur.md#Adresseoppslag)). SR-light lagrer aldri nøkkelmateriale selv; den henter alltid nøkkelen fra et register. Alternativene lenger ned i kapittelet handler om hvilket register det skal være, ikke om grensesnittet avsenderen forholder seg til.

## Hvordan DPI løser det

Avsender slår opp i **Kontaktregisteret (KRR)** og får postkasseleverandørens organisasjonsnummer **og krypteringsnøkkel** derfra. Dokumentpakken (ASiC-E) krypteres til denne nøkkelen før den sendes til hjørne 2. SMP brukes kun til ruting (hvilket aksesspunkt som betjener mottaker). Se [DPI Transportinfrastruktur](https://docs.digdir.no/dpi_nyinfrastruktur.html) og [DPI Sertifikathåndtering](https://docs.digdir.no/dpi_sertifikathandtering.html).

## Krypteringsnivå per meldingstjeneste

Tjenestene har ulikt krypteringsnivå i dag. DPO, DPF og DPH viderefører sitt nivå i Peppol, mens DPV endrer nivå. DPV er ukryptert i dag, men krypteres til Altinns plattformsertifikat i målmodellen.

### DPO: ende-til-ende til mottakervirksomheten

DPO er ende-til-ende-kryptert. Integrasjonspunktet slår opp mottakerens eget virksomhetssertifikat (per organisasjonsnummer) og CMS-krypterer innholdet til det før sending; mottakeren dekrypterer med sin egen private nøkkel.

I Peppol endrer bare oppslagskilden seg: sertifikatet hentes gjennom SR-light i stedet for fra dagens Service Registry.

### DPF: til KS’ plattformsertifikat

DPF krypteres til **KS SvarUts plattformsertifikat**, ikke til kommunens eget. Krypteringen termineres altså på plattformen (fram til KS/FIKS). KS leser innholdet og står for videre levering til kommunen.

Nøkkeloppslaget gjøres på mottakerens orgnr + prosess. For en kommune som betjenes via KS, holder registeret **KS’ sertifikat** for de aktuelle prosessene, mens samme prosess for en annen mottaker gir mottakerens eget sertifikat. Oppslaget trenger dermed ikke å kjenne leveringsveien separat. Hvilket sertifikat som returneres, følger av kombinasjonen orgnr + prosess, ikke av prosessen eller orgnr-et alene. Dette tilsvarer DPI-mønsteret, der KRR-oppslaget returnerer *postkasseleverandørens* nøkkel, ikke innbyggerens egen.

### DPH: til NHNs plattformsertifikat

DPH følger samme plattform-modell som DPF: innholdet krypteres til **NHNs plattformsertifikat**, ikke til fastlegens/EPJ-systemets eget. NHN er den betrodde plattformen i hjørne 4 (jf. [kap. 6d](06d-migrering-dph.md)).

### DPV: kryptert til Altinns plattformsertifikat

DPV har ikke innholdskryptering i dag. Transporten er sikret med TLS, men innholdet er ikke kryptert ende-til-ende. Meldingen går fra integrasjonspunktet via en Digdir-eid DPV-proxy til Altinn, og Altinn ser innholdet i klartekst når meldingen er mottatt. Beskyttelsen hviler på transportsikringen og på at både proxyen og Altinn er betrodde komponenter. Det fungerer fordi DPV i dag går gjennom Digdir-eid infrastruktur helt frem til Altinn, uten kommersielle mellomledd.

Ved overgang til Peppol rutes meldingen via **aksesspunkt (hjørne 2/3)**, som er kommersielle tredjeparter, og ukryptert DPV ville da eksponert klarteksten for dem. Derfor **krypteres DPV til Altinns plattformsertifikat** i Peppol-modellen. Krypteringen termineres på Altinn-plattformen, og nøkkeloppslaget må returnere Altinns sertifikat for DPV-mottakere.

## Nøkkeldistribusjon

Avsenderen slår opp gjennom SR-light uansett, og SR-light henter nøkkelen fra registeret. Nøkkelregisteret er **Virksert** — samme mekanisme som i dag — besluttet i [ADR 0003](adr/0003-nokkeldistribusjon-utenfor-peppol.md), som også viser alternativene som ble vurdert og hvorfor de ble forkastet. Virksert vil trolig trenge noe videreutvikling for målmodellen, blant annet bedre støtte for selvbetjening.

## Post-kvantesikker kryptering (PQC)

En tilstrekkelig stor kvantedatamaskin vil kunne bryte RSA, som i dag brukes til å kryptere engangsnøkkelen til mottakeren. AES-256, som krypterer selve innholdet, regnes fortsatt som robust. Trusselen er likevel aktuell allerede nå: den som lagrer krypterte meldinger i dag, kan dekryptere dem når kvantedatamaskinen finnes («lagre nå, dekryptere senere»). Meldingstjenestene frakter innhold som skal være konfidensielt i mange år, som taushetsbelagt og helseopplysninger. [NSM](https://nsm.no/kvantemigrasjon) oppfordrer derfor virksomheter til å ha tatt hånd om kvantetrusselen innen 2030.

**Vi ser bare på ende-til-ende-krypteringen.** PQC i transporten mellom aksesspunktene (AS4) og i HTTPS styres av Peppol og aksesspunktleverandørene og er utenfor vårt omfang. Transportsikring beskytter heller ikke mot at aksesspunktene ser innholdet.

[ADR 0016](adr/0016-pqc-for-ende-til-ende-kryptering.md) (*Foreslått*) beholder CMS, men bytter RSA-OAEP ut med den post-kvantesikre nøkkelinnkapslingen ML-KEM ([FIPS 203](https://csrc.nist.gov/pubs/fips/203/final)), slik det er standardisert for CMS i [RFC 9629](https://www.rfc-editor.org/rfc/rfc9629.html) og [RFC 9936](https://www.rfc-editor.org/rfc/rfc9936.html). Formatet og lagdelingen er de samme som i dag, med CMS rundt ASiC-E ([ADR 0009](adr/0009-forretningsmeldingen-ligger-i-asic-containeren.md)).

**Kryptosmidighet.** CMS er selvbeskrivende: algoritmene står som identifikatorer i selve meldingen, så mottakeren ser hvilken algoritme som er brukt. Det gir rom for å bytte algoritme uten å endre formatet. Avsenderen velger algoritme ut fra hvilken krypteringsnøkkel mottakeren har publisert i nøkkelregisteret, og overgangen kan dermed skje mottaker for mottaker. Det som må gjøres på nytt ved et senere bytte, er å publisere nye nøkler, ikke å endre meldingsformatet. Én begrensning: en melding som er kryptert både til en RSA-nøkkel og til en ML-KEM-nøkkel, er ikke sterkere enn RSA-delen.

Hvilken algoritme, hvilket parametersett og om det skal være en hybrid løsning, er fortsatt åpent (jf. [åpent spørsmål #4](07-aapne-sporsmaal.md)). Det samme gjelder post-kvantesikre signaturer.

## Meldingsflyt

### DPO

```mermaid
sequenceDiagram
    participant F as Avsender hjørne 1
    participant REG as SR-light
    participant AP as Aksesspunkt hjørne 2 og 3
    participant V as Mottakervirksomhet hjørne 4
    F->>REG: Slår opp leveringsvei og nøkkel
    REG-->>F: Mottakers deltaker-ID og eget sertifikat
    F->>F: Krypter innholdet (CMS)
    F->>AP: Send kryptert innhold
    Note over AP: Ser kun metadata for ruting
    AP->>V: Lever kryptert innhold
    V->>V: Dekrypter med egen privat nøkkel
```

### DPF

```mermaid
sequenceDiagram
    participant F as Avsender hjørne 1
    participant REG as SR-light
    participant AP as Aksesspunkt hjørne 2 og 3
    participant KS as KS SvarUt hjørne 4
    participant K as Kommune
    F->>REG: Slår opp leveringsvei og nøkkel
    REG-->>F: Kommunens deltaker-ID og KS' plattformsertifikat
    F->>F: Krypter innholdet (CMS)
    F->>AP: Send kryptert innhold
    Note over AP: Ser kun metadata for ruting
    AP->>KS: Lever kryptert innhold
    KS->>KS: Dekrypter med plattformens nøkkel
    KS->>K: Videre levering (SvarInn / utskrift)
```

### DPH

```mermaid
sequenceDiagram
    participant F as Avsender hjørne 1
    participant REG as SR-light
    participant AP2 as Avsenders aksesspunkt (hjørne 2)
    participant NHN as NHN-siden (aksesspunkt eller komponent etter det)
    participant L as Fastlege / EPJ
    F->>REG: Slår opp leveringsvei og nøkkel
    REG-->>F: NHNs deltaker-ID og plattformsertifikat
    F->>F: Krypter innholdet (CMS)
    F->>AP2: Send kryptert innhold
    Note over AP2: Ser kun metadata for ruting
    AP2->>NHN: AS4
    NHN->>NHN: Verifiser og dekrypter med plattformens nøkkel
    NHN->>L: Videre levering til EPJ
```

### DPV

Uten innholdskryptering i dag (bare transportkryptert til Altinn), men i Peppol-modellen krypteres DPV til Altinns plattformsertifikat, siden meldingen da rutes via kommersielle aksesspunkt. Altinn dekrypterer og viser innholdet i innboksen.

```mermaid
sequenceDiagram
    participant F as Avsender hjørne 1
    participant REG as SR-light
    participant AP as Aksesspunkt hjørne 2 og 3
    participant A as Altinn hjørne 4
    participant V as Altinn melding
    F->>REG: Slår opp leveringsvei og nøkkel
    REG-->>F: Altinns deltaker-ID og plattformsertifikat
    F->>F: Krypter innholdet (CMS)
    F->>AP: Send kryptert innhold
    Note over AP: Ser bare metadata for ruting
    AP->>A: Lever kryptert innhold
    A->>A: Dekrypter med plattformens nøkkel
    A->>V: Vises i Altinn-innboksen
```

## Vurderte alternativer vi har gått bort fra

Underveis har vi vurdert to andre måter å distribuere mottakerens krypteringsnøkkel på, og gått bort fra begge.

**Nøkkel i SMP Extension-element.** Tanken var å legge krypteringssertifikatet i `Extension`-elementet i SMP-en, slik at ett SMP-oppslag ga både leveringsadresse og nøkkel. Vi gikk bort fra det fordi Peppol-spesifikasjonen krever at extensions skal kunne *ignoreres* av enhver klient — man kan derfor ikke bygge en påkrevd, interoperabel nøkkeldistribusjon på det innenfor standard Peppol. Det ville dessuten kreve at alle SMP-/AP-leverandører støtter egendefinert innhold, at governance avklares med OpenPeppol, og nøkkelens tillit ville hvile på SMP-leverandørens signatur framfor en tydelig PKI-kjede. Ingen av presedensene gjør dette heller: DPI legger nøkkelen i KRR, og Payment-domenet bygde CertPub som en egen løsning.

**Sertifikatutsteders kataloger (LDAP).** Her skulle avsenderen hente mottakerens virksomhetssertifikat direkte fra Buypass’/Commfides’ LDAP-kataloger. Vi gikk bort fra det fordi et oppslag ikke entydig sier *hvilket* sertifikat som er riktig for meldingsmottak (en virksomhet kan ha flere), det er to kataloger å forholde seg til, og det finnes ingen kobling til mottakerens kapabiliteter. Viktigst: det dekker bare ekte E2E (DPO). For de plattform-terminerte tjenestene (DPF/DPH) skal det krypteres til *plattformens* sertifikat, og et oppslag på mottakerens organisasjonsnummer gir da feil sertifikat. LDAP kan på sin høyde være en råkilde bak et register (alt. A), ikke en oppslagsmekanisme avsenderen forholder seg direkte til.

---

|  |  |  |
| --- | --- | --- |
| [← Forrige: Ende-til-ende-sikkerhet](04-ende-til-ende-sikkerhet.md) | [Innhold](index.md) | [Neste: Integritet ende-til-ende →](04b-integritet.md) |
