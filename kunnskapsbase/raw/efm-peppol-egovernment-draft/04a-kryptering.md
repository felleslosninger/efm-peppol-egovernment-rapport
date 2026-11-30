---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/04a-kryptering.html
ingested: 2026-11-30
sha256: 3b6ff5b10d2ff08ce9e07296af8623b96d667b39383de74ff561413cd672bd77
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](index.md)

|  |  |  |
| --- | --- | --- |
| [← Førre: Ende-til-ende-sikkerheit](04-ende-til-ende-sikkerheit.md) | [Innhald](index.md) | [Neste: Integritet ende-til-ende →](04b-integritet.md) |

# 4a. Ende-til-ende-kryptering

## Innhald

* [Sikkerheitsmodell i dag](04a-kryptering.md#Sikkerheitsmodell%20i%20dag)
* [Nøkkeloppslag i Peppol](04a-kryptering.md#N%C3%B8kkeloppslag%20i%20Peppol)
* [Korleis DPI løyser det](04a-kryptering.md#Korleis%20DPI%20l%C3%B8yser%20det)
* [Krypteringsnivå per meldingsteneste](04a-kryptering.md#Krypteringsniv%C3%A5%20per%20meldingsteneste)
* [Nøkkeldistribusjon](04a-kryptering.md#N%C3%B8kkeldistribusjon)
* [Post-kvantesikker kryptering (PQC)](04a-kryptering.md#Post-kvantesikker%20kryptering%20%28PQC%29)
* [Meldingsflyt](04a-kryptering.md#Meldingsflyt)
* [Vurderte alternativ vi har gått bort frå](04a-kryptering.md#Vurderte%20alternativ%20vi%20har%20g%C3%A5tt%20bort%20fr%C3%A5)

## Sikkerheitsmodell i dag

For DPO byggjer integrasjonspunktet til avsendaren ei [dokumentpakke](https://docs.digdir.no/docs/eFormidling/Utvikling/Dokumenttyper/standard_dokumentpakke). Ho er ein ASiC-E-container som er signert med CAdES og kryptert med CMS. Innhaldet blir kryptert med ein eingongsnøkkel (AES-256-CBC), og eingongsnøkkelen blir kryptert med den offentlege nøkkelen til mottakaren (RSA-OAEP).

**Den offentlege nøkkelen til mottakaren blir henta gjennom Service Registry.** Dette gir ende-til-ende-konfidensialitet mellom integrasjonspunkta. Altinn Formidling ser aldri innhaldet.

**DPF** krypterer innhaldet til **plattformsertifikatet til KS SvarUt**, ikkje til det eigne sertifikatet til mottakarkommunen. Innhaldet er dermed kryptert fram til KS/FIKS-plattforma, som kan lese det og levere vidare til kommunen (jf. [Krypteringsnivå per meldingsteneste](04a-kryptering.md#Krypteringsniv%C3%A5%20per%20meldingsteneste)).

**DPV** krypterer **ikkje** innhaldet. Vernet ligg på transport- og plattformnivå (TLS og Altinn som betrudd plattform), og Altinn ser innhaldet i klartekst.

## Nøkkeloppslag i Peppol

Peppol har ingen logikk for ende-til-ende-kryptering av innhaldet. Det ligg utanfor ansvarsområdet til Peppol. Peppol sikrar transporten mellom aksesspunkta (AS4). Innhaldskryptering heilt fram til mottakaren må avsendaren og mottakaren handtere sjølve.

For å kryptere innhald til mottakaren treng avsendaren den offentlege **krypteringsnøkkelen** til mottakaren. Han kan distribuerast anten som eit fullt sertifikat (X.509) eller som ein rein offentleg nøkkel. I dette kapittelet blir «krypteringsnøkkel» brukt som fellesnemning, og «sertifikat» der det faktisk må vere eit sertifikat.

Det som blir publisert i SMP-en, er **AS4-sertifikatet til aksesspunktet** (hjørne 3). Det er utstedt av Peppol PKI og blir brukt til transportsikring mellom aksesspunkta (sjå [Peppol AS4 Profile](https://docs.peppol.eu/edelivery/as4/specification/)).

Avsendaren hentar difor krypteringsnøkkelen frå **SR-light**, i same oppslaget som gir leveringsvegen (jf. [kap. 3](03-maalarkitektur.md#Adresseoppslag)). SR-light lagrar aldri nøklar sjølv. Han hentar alltid nøkkelen frå eit register. Registeret er CertPub, med Virksert som reserve ([ADR 0003](adr/0003-nokkeldistribusjon-utanfor-peppol.md)).

## Korleis DPI løyser det

Avsendaren slår opp i **Kontaktregisteret (KRR)** og får organisasjonsnummeret **og krypteringsnøkkelen** til postkasseleverandøren derifrå. Dokumentpakka (ASiC-E) blir kryptert til denne nøkkelen før ho blir send til hjørne 2. SMP blir brukt til ruting (kva aksesspunkt som betener mottakaren), ikkje til nøkkeloppslag. Sjå [DPI Transportinfrastruktur](https://docs.digdir.no/dpi_nyinfrastruktur.html) og [DPI Sertifikathåndtering](https://docs.digdir.no/dpi_sertifikathandtering.html).

## Krypteringsnivå per meldingsteneste

Tenestene har ulikt krypteringsnivå i dag. DPO, DPF og DPH vidarefører nivået sitt i Peppol, medan DPV endrar nivå. DPV er ukryptert i dag. I målarkitekturen blir meldingar som skal krypterast, krypterte til plattformsertifikatet til Altinn. For kvart brukstilfelle seier spesifikasjonen om det er prosessen eller dokumenttypen som avgjer om meldinga blir kryptert ([ADR 0026](adr/0026-kva-som-avgjer-om-ei-melding-blir-kryptert.md)).

### DPO: ende-til-ende til mottakarverksemda

DPO er ende-til-ende-kryptert. Integrasjonspunktet slår opp den eigne krypteringsnøkkelen til mottakaren (per organisasjonsnummer) og CMS-krypterer innhaldet til han før sending. Mottakaren dekrypterer med sin eigen private nøkkel.

I Peppol er det oppslagskjelda som endrar seg: krypteringsnøkkelen blir henta gjennom SR-light i staden for frå dagens Service Registry.

### DPF: til plattformsertifikatet til KS

DPF blir kryptert til **plattformsertifikatet til KS SvarUt**, ikkje til det eigne sertifikatet til kommunen. Krypteringa blir altså terminert på plattforma (fram til KS/FIKS). KS les innhaldet og står for vidare levering til kommunen.

Nøkkeloppslaget blir gjort på organisasjonsnummer + prosess for mottakaren. For ein kommune som blir betent via KS, held registeret **sertifikatet til KS** for dei aktuelle prosessane. Same prosess for ein annan mottakar gir det eigne sertifikatet til mottakaren. Oppslaget treng dermed ikkje kjenne leveringsvegen separat. Kva sertifikat som blir returnert, følgjer av kombinasjonen organisasjonsnummer + prosess, ikkje av prosessen eller organisasjonsnummeret åleine.

Dette svarar til DPI-mønsteret, der KRR-oppslaget returnerer nøkkelen til *postkasseleverandøren*, ikkje den eigne nøkkelen til innbyggjaren.

### DPH: til plattformsertifikatet til NHN

DPH følgjer same plattformmodell som DPF. Innhaldet blir kryptert til **plattformsertifikatet til NHN**, ikkje til det eigne sertifikatet til fastlegen/EPJ-systemet. NHN er den betrudde plattforma i hjørne 4 (jf. [kap. 6d](06d-migrering-dph.md)).

### DPV: kryptert til plattformsertifikatet til Altinn

DPV har ikkje innhaldskryptering i dag. Transporten er sikra med TLS, men innhaldet er ikkje kryptert ende-til-ende. Meldinga går frå integrasjonspunktet via ein Digdir-eigd DPV-proxy til Altinn, og Altinn ser innhaldet i klartekst når meldinga er motteken. Vernet kviler på transportsikringa og på at både proxyen og Altinn er betrudde komponentar. Det fungerer fordi DPV i dag går gjennom Digdir-eigd infrastruktur heilt fram til Altinn, utan kommersielle mellomledd.

Ved overgang til Peppol blir meldinga ruta via **aksesspunkt (hjørne 2/3)**, som er kommersielle tredjepartar. Med ukryptert DPV ville dei kunne lese innhaldet i klartekst. Difor **blir DPV-meldingar som skal krypterast, krypterte til plattformsertifikatet til Altinn** i Peppol-modellen. Krypteringa blir terminert på Altinn-plattforma, og nøkkeloppslaget må returnere sertifikatet til Altinn for DPV-mottakarar.

## Nøkkeldistribusjon

Avsendaren slår opp gjennom SR-light uansett, og SR-light hentar nøkkelen frå registeret. Nøkkelregisteret er **CertPub**, same mekanisme som i Peppol Payment-domenet ([ADR 0003](adr/0003-nokkeldistribusjon-utanfor-peppol.md)). ADR-en viser òg alternativa som vart vurderte. Korleis CertPub skal brukast for meldingstenestene i praksis, må avklarast i samarbeid med Payment-domenet.

Blir ikkje CertPub eit reelt alternativ, blir **Virksert** vidareført. Virksert vil då truleg trenge noko vidareutvikling for målarkitekturen, mellom anna betre støtte for sjølvbetening.

## Post-kvantesikker kryptering (PQC)

Ei tilstrekkeleg stor kvantedatamaskin vil kunne bryte RSA, som i dag blir brukt til å kryptere eingongsnøkkelen til mottakaren. AES-256, som krypterer sjølve innhaldet, blir framleis rekna som robust.

Trusselen er likevel aktuell alt no: den som lagrar krypterte meldingar i dag, kan dekryptere dei når kvantedatamaskina finst («lagre no, dekryptere seinare»). Meldingstenestene fraktar innhald som skal vere konfidensielt i mange år, som taushetsbelagt og helseopplysningar. [NSM](https://nsm.no/kvantemigrasjon) oppmodar difor verksemder om å ha teke hand om kvantetrusselen innan 2030.

**Vi ser på ende-til-ende-krypteringa, ikkje på transporten.** PQC i transporten mellom aksesspunkta (AS4) og i HTTPS blir styrt av Peppol og aksesspunktleverandørane og er utanfor omfanget vårt. Transportsikring vernar heller ikkje mot at aksesspunkta ser innhaldet.

[ADR 0016](adr/0016-post-kvantesikker-ende-til-ende-kryptering.md) beheld CMS, men byter ut RSA-OAEP med den post-kvantesikre nøkkelinnkapslinga ML-KEM ([FIPS 203](https://csrc.nist.gov/pubs/fips/203/final)). Det er standardisert for CMS i [RFC 9629](https://www.rfc-editor.org/rfc/rfc9629.html) og [RFC 9936](https://www.rfc-editor.org/rfc/rfc9936.html). Formatet og lagdelinga er dei same som i dag, med CMS rundt ASiC-E ([ADR 0027](adr/0027-asic-e-som-dokumentpakke.md), [ADR 0028](adr/0028-cms-for-ende-til-ende-kryptering.md), [ADR 0009](adr/0009-forretningsmeldinga-ligg-i-asic-containeren.md)).

**Kryptosmidigheit.** CMS er sjølvskildrande: algoritmane står som identifikatorar i sjølve meldinga, så mottakaren ser kva algoritme som er brukt. Det gir rom for å byte algoritme utan å endre formatet. Avsendaren vel algoritme ut frå kva krypteringsnøkkel mottakaren har publisert i nøkkelregisteret, og overgangen kan dermed skje mottakar for mottakar. Det som må gjerast på nytt ved eit seinare byte, er å publisere nye nøklar, ikkje å endre meldingsformatet.

Éi avgrensing: ei melding som er kryptert både til ein RSA-nøkkel og til ein ML-KEM-nøkkel, er ikkje sterkare enn RSA-delen.

Tre ting blir avgjorde i spesifikasjonsrepoet (jf. [ADR 0016](adr/0016-post-kvantesikker-ende-til-ende-kryptering.md)): parametersettet, om det skal vere ei hybrid løysing, og om innhaldskrypteringa skal gå frå AES-CBC til AES-GCM. Post-kvantesikre signaturar tek vi på eit seinare tidspunkt ([ADR 0024](adr/0024-post-kvantesikre-signaturar.md)).

## Meldingsflyt

### DPO

```mermaid
sequenceDiagram
    participant F as Avsendar hjørne 1
    participant REG as SR-light
    participant AP as Aksesspunkt hjørne 2 og 3
    participant V as Mottakarverksemd hjørne 4
    F->>REG: Slår opp leveringsveg og nøkkel
    REG-->>F: Deltakar-ID og eige sertifikat til mottakaren
    F->>F: Krypter innhaldet (CMS)
    F->>AP: Send kryptert innhald
    Note over AP: Ser metadata for ruting, ikkje innhaldet
    AP->>V: Lever kryptert innhald
    V->>V: Dekrypter med eigen privat nøkkel
```

### DPF

```mermaid
sequenceDiagram
    participant F as Avsendar hjørne 1
    participant REG as SR-light
    participant AP as Aksesspunkt hjørne 2 og 3
    participant KS as KS SvarUt hjørne 4
    participant K as Kommune
    F->>REG: Slår opp leveringsveg og nøkkel
    REG-->>F: Deltakar-ID til kommunen og plattformsertifikatet til KS
    F->>F: Krypter innhaldet (CMS)
    F->>AP: Send kryptert innhald
    Note over AP: Ser metadata for ruting, ikkje innhaldet
    AP->>KS: Lever kryptert innhald
    KS->>KS: Dekrypter med nøkkelen til plattforma
    KS->>K: Vidare levering (SvarInn / utskrift)
```

### DPH

```mermaid
sequenceDiagram
    participant F as Avsendar hjørne 1
    participant REG as SR-light
    participant AP2 as Aksesspunktet til avsendaren (hjørne 2)
    participant AP3 as Aksesspunktet til NHN (hjørne 3)
    participant NHN as Adapter
    participant L as Fastlege / EPJ
    F->>REG: Slår opp leveringsveg og nøkkel
    REG-->>F: Deltakar-ID og plattformsertifikat til NHN
    F->>F: Krypter innhaldet (CMS)
    F->>AP2: Send kryptert innhald
    Note over AP2: Ser metadata for ruting, ikkje innhaldet
    AP2->>AP3: AS4
    AP3->>NHN: Lever kryptert innhald
    NHN->>NHN: Verifiser og dekrypter med nøkkelen til plattforma
    NHN->>L: Vidare levering til EPJ
```

### DPV

DPV har ikkje innhaldskryptering i dag: transporten til Altinn er kryptert, innhaldet ikkje. I Peppol-modellen blir meldingar som skal krypterast, krypterte til plattformsertifikatet til Altinn, sidan meldinga då blir ruta via kommersielle aksesspunkt. Altinn dekrypterer og viser innhaldet i innboksen.

```mermaid
sequenceDiagram
    participant F as Avsendar hjørne 1
    participant REG as SR-light
    participant AP as Aksesspunkt hjørne 2 og 3
    participant A as Altinn Melding Proxy
    participant V as Altinn Melding hjørne 4
    F->>REG: Slår opp leveringsveg og nøkkel
    REG-->>F: Deltakar-ID og plattformsertifikat til Altinn
    F->>F: Krypter innhaldet (CMS)
    F->>AP: Send kryptert innhald
    Note over AP: Ser metadata for ruting, ikkje innhaldet
    AP->>A: Lever kryptert innhald
    A->>A: Dekrypter med nøkkelen til plattforma
    A->>V: Lever til innboksen
```

## Vurderte alternativ vi har gått bort frå

Andre måtar å distribuere krypteringsnøkkelen til mottakaren på er vurderte. Kva dei er, og kvifor dei ikkje er valde, står i [ADR 0003](adr/0003-nokkeldistribusjon-utanfor-peppol.md).

Andre format for ende-til-ende-kryptering er òg vurderte, mellom anna Messaging Layer Security (MLS). Dei står i [ADR 0028](adr/0028-cms-for-ende-til-ende-kryptering.md). Messaging Layer Security er ikkje det same som Message Level Status (MLS) i Peppol.

---

|  |  |  |
| --- | --- | --- |
| [← Førre: Ende-til-ende-sikkerheit](04-ende-til-ende-sikkerheit.md) | [Innhald](index.md) | [Neste: Integritet ende-til-ende →](04b-integritet.md) |
