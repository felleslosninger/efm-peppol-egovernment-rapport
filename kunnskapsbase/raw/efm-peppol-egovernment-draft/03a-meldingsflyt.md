---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/03a-meldingsflyt.html
ingested: 2026-10-12
sha256: 701cbfd2ba141dcf556b21b96cec8f9efa5ef9145adc981383fd4fe532bf28e3
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](index.md)

|  |  |  |
| --- | --- | --- |
| [← Forrige: Målarkitektur](03-maalarkitektur.md) | [Innhold](index.md) | [Neste: Målarkitektur for DPO →](03b-dpo-maalarkitektur.md) |

# 3a. Sekvensdiagram for ulike use cases

Kapittelet inneholder sekvensdiagram for ulike use cases.
[Kapittel 3](03-maalarkitektur.md) viser hvilke komponenter målarkitekturen består av og hvordan de henger sammen.

## Use cases

* [DPH](03a-meldingsflyt.md#DPH)
  + [Sending til fastlege med FNR](03a-meldingsflyt.md#Sending%20til%20fastlege%20med%20FNR)
    - [FNR med aksesspunkt](03a-meldingsflyt.md#FNR%20med%20aksesspunkt)
    - [FNR med integrasjonspunkt i overgangsperioden](03a-meldingsflyt.md#FNR%20med%20integrasjonspunkt%20i%20overgangsperioden)
  + [Sending til fastlege med HER-id](03a-meldingsflyt.md#Sending%20til%20fastlege%20med%20HER-id)
    - [HER-id med aksesspunkt](03a-meldingsflyt.md#HER-id%20med%20aksesspunkt)
    - [HER-id med integrasjonspunkt i overgangsperioden](03a-meldingsflyt.md#HER-id%20med%20integrasjonspunkt%20i%20overgangsperioden)
* [DPV](03a-meldingsflyt.md#DPV)
  + [Sending når mottaker ikke er registrert i SMP](03a-meldingsflyt.md#Sending%20n%C3%A5r%20mottaker%20ikke%20er%20registrert%20i%20SMP)
    - [DPV med aksesspunkt](03a-meldingsflyt.md#DPV%20med%20aksesspunkt)
    - [DPV med integrasjonspunkt i overgangsperioden](03a-meldingsflyt.md#DPV%20med%20integrasjonspunkt%20i%20overgangsperioden)
* [DPO](03a-meldingsflyt.md#DPO)
  + [Sending til offentlig virksomhet](03a-meldingsflyt.md#Sending%20til%20offentlig%20virksomhet)
    - [DPO med aksesspunkt](03a-meldingsflyt.md#DPO%20med%20aksesspunkt)
    - [DPO med integrasjonspunkt i overgangsperioden](03a-meldingsflyt.md#DPO%20med%20integrasjonspunkt%20i%20overgangsperioden)
* [DPF](03a-meldingsflyt.md#DPF)
  + [Sending til kommune](03a-meldingsflyt.md#Sending%20til%20kommune)
    - [Til kommune med aksesspunkt](03a-meldingsflyt.md#Til%20kommune%20med%20aksesspunkt)
    - [Til kommune med integrasjonspunkt i overgangsperioden](03a-meldingsflyt.md#Til%20kommune%20med%20integrasjonspunkt%20i%20overgangsperioden)
  + [Når kommunen sender](03a-meldingsflyt.md#N%C3%A5r%20kommunen%20sender)
    - [Fra kommune med aksesspunkt](03a-meldingsflyt.md#Fra%20kommune%20med%20aksesspunkt)
    - [Fra kommune med integrasjonspunkt i overgangsperioden](03a-meldingsflyt.md#Fra%20kommune%20med%20integrasjonspunkt%20i%20overgangsperioden)

## DPH

### Sending til fastlege med FNR

#### FNR med aksesspunkt

```mermaid
sequenceDiagram
    participant FS as Fagsystem (hjørne 1)
    participant SRL as SR-light
    participant NK as Nøkkelregister
    participant AP2 as Avsenders aksesspunkt (hjørne 2)
    participant SMP as SML / SMP
    participant AP3 as NHNs aksesspunkt (hjørne 3)
    participant FREG as Folkeregisteret
    participant FLR as Fastlegeregisteret
    participant AR as Adresseregisteret
    participant EDI as EDI 2.0 / MSH (hjørne 4)
    FS ->> SRL: Prosess & dokumenttype + FNr
    SRL ->> NK: hent krypteringsnøkkel
    NK -->> SRL: NHNs krypteringssertifikat
    SRL -->> FS: NHNs participant-ID + krypteringssertifikat
    FS ->> FS: pakker (ASiC-E), krypterer (CMS), signerer (JWT)
    FS ->> AP2: AdministrativeMessage med FNr
    AP2 ->> SMP: oppslag på NHNs participant-ID
    SMP -->> AP2: endepunkt for hjørne 3
    AP2 ->> AP3: AS4
    AP3 ->> AP3: dekrypter, verifiser signatur
    AP3 ->> FREG: FNr
    FREG -->> AP3: navn
    AP3 ->> FLR: FNr
    FLR -->> AP3: HerId
    AP3 ->> AR: HerId
    AR -->> AP3: HerId
    AP3 ->> EDI: Meldingsinfo med HerId + vedlegg
    EDI -->> AP3: MessageReference
    AP3 -->> AP2: kvittering
    FS ->> AP2: hent status
    AP2 -->> FS: status
```

#### FNR med integrasjonspunkt i overgangsperioden

Slik løpet går i dag, med NHN Adapter mellom integrasjonspunktet og EDI 2.0 (jf. [kap. 6d](06d-migrering-dph.md)).

```mermaid
sequenceDiagram
    participant FS as Fagsystem
    participant IP as Integrasjonspunktet
    participant SR as Service Registry
    participant ADP as NHN Adapter
    participant AR as Adresseregisteret
    participant FLR as Fastlegeregisteret
    participant EDI as EDI 2.0
    FS ->> IP: SBH + vedlegg
    IP ->> SR: DPH + FNR
    SR ->> ADP: FNr
    ADP ->> FLR: FNr
    FLR ->> ADP : HerId
    ADP ->> AR: HerId
    AR ->> ADP: HerId
    ADP ->> SR: HerId
    SR ->> IP: Digdir sertifikat + HerId
    IP --) ADP: Meldingsinfo med HerId + vedlegg
    ADP ->> EDI: Meldingsinfo med HerId + vedlegg
    EDI ->> ADP: MessageReference
    ADP ->> IP: MessageReference
    IP ->> FS: SBH
```

### Sending til fastlege med HER-id

#### HER-id med aksesspunkt

```mermaid
sequenceDiagram
    participant FS as Fagsystem (hjørne 1)
    participant SRL as SR-light
    participant NK as Nøkkelregister
    participant AP2 as Avsenders aksesspunkt (hjørne 2)
    participant SMP as SML / SMP
    participant AP3 as NHNs aksesspunkt (hjørne 3)
    participant AR as Adresseregisteret
    participant EDI as EDI 2.0 / MSH (hjørne 4)
    FS ->> SRL: Prosess & dokumenttype + HerId
    SRL ->> NK: hent krypteringsnøkkel
    NK -->> SRL: NHNs krypteringssertifikat
    SRL -->> FS: NHNs participant-ID + krypteringssertifikat
    FS ->> FS: pakker (ASiC-E), krypterer (CMS), signerer (JWT)
    FS ->> AP2: AdministrativeMessage med HerId
    AP2 ->> SMP: oppslag på NHNs participant-ID
    SMP -->> AP2: endepunkt for hjørne 3
    AP2 ->> AP3: AS4
    AP3 ->> AP3: dekrypter, verifiser signatur
    AP3 ->> AR: HerId
    AR -->> AP3: HerId
    AP3 ->> EDI: Meldingsinfo med HerId + ASiCe
    EDI -->> AP3: MessageReference
    AP3 -->> AP2: kvittering
    FS ->> AP2: hent status
    AP2 -->> FS: status
```

#### HER-id med integrasjonspunkt i overgangsperioden

Som over, men uten oppslag i Fastlegeregisteret, siden HER-id allerede er kjent.

```mermaid
sequenceDiagram
    participant FS as Fagsystem
    participant IP as Integrasjonspunktet
    participant SR as Service Registry
    participant ADP as NHN Adapter
    participant AR as Adresseregisteret
    participant EDI as EDI 2.0
    FS ->> IP: SBH + vedlegg
    IP ->> SR: DPH + HerId
    SR ->> ADP: HerId
    ADP ->> AR: HerId
    AR ->> ADP: HerId
    ADP ->> SR: HerId
    SR ->> IP: Digdir sertifikat + HerId
    IP --) ADP: Meldingsinfo med HerId + ASiCe
    ADP ->> EDI: Meldingsinfo med HerId + vedlegg
    EDI ->> ADP: MessageReference
    ADP ->> IP: MessageReference
    IP ->> FS: SBH
```

## DPV

### Sending når mottaker ikke er registrert i SMP

#### DPV med aksesspunkt

DPV er fallback når mottakeren ikke er nåbar på DPO eller DPF. SR-light returnerer Altinns participant-ID og plattformsertifikat, og krypteringen termineres derfor hos Altinn (jf. [DPV-fallback, kap. 3](03-maalarkitektur.md#DPV-fallback)).

```mermaid
sequenceDiagram
    participant FS as Fagsystem (hjørne 1)
    participant SRL as SR-light
    participant NK as Nøkkelregister
    participant AP2 as Avsenders aksesspunkt (hjørne 2)
    participant SMP as SML / SMP
    participant ALTAP as Altinns aksesspunkt (hjørne 3)
    participant ALTM as Altinn Melding (hjørne 4)
    participant MOT as Mottaker
    FS ->> SRL: Prosess & dokumenttype + mottakers orgnr
    SRL ->> SMP: er mottaker registrert for prosessen?
    SMP -->> SRL: ikke registrert
    SRL ->> NK: hent krypteringsnøkkel
    NK -->> SRL: Altinns plattformsertifikat
    SRL -->> FS: Altinns participant-ID + plattformsertifikat
    FS ->> FS: pakker (ASiC-E), krypterer (CMS), signerer (JWT)
    FS ->> AP2: AdministrativeMessage med mottakers orgnr
    AP2 ->> SMP: oppslag på Altinns participant-ID
    SMP -->> AP2: endepunkt for hjørne 3
    AP2 ->> ALTAP: AS4
    ALTAP ->> ALTM: lever melding
    ALTM ->> ALTM: dekrypter med plattformens nøkkel
    ALTM -->> MOT: varsling om ny post i innboksen
    ALTAP ->> ALTM: hent status
    ALTM -->> ALTAP: status
    ALTAP -->> AP2: status som kvittering
    FS ->> AP2: hent status
    AP2 -->> FS: status
```

#### DPV med integrasjonspunkt i overgangsperioden

Det gamle løpet går uendret gjennom DPV Proxy, som autentiserer og autoriserer før den leverer til Altinn Melding på virksomhetens vegne (jf. [kap. 6b](06b-migrering-dpv.md)).

```mermaid
sequenceDiagram
    participant FS as Fagsystem
    participant IP as Integrasjonspunkt
    participant SR as Service Registry
    participant PX as DPV Proxy
    participant ALTM as Altinn Melding
    participant MOT as Mottaker
    FS ->> IP: melding
    IP ->> SR: oppslag på mottakers orgnr
    SR -->> IP: ikke nåbar på DPO eller DPF
    IP ->> PX: melding med Altinn-token
    PX ->> PX: autentiser, autoriser, påfør eget token
    PX ->> ALTM: lever melding
    ALTM -->> MOT: varsling om ny post i innboksen
    IP ->> PX: hent status
    PX ->> ALTM: hent status
    ALTM -->> PX: status
    PX -->> IP: status
    IP -->> FS: status
```

## DPO

### Sending til offentlig virksomhet

#### DPO med aksesspunkt

```mermaid
sequenceDiagram
    participant FS as Fagsystem (hjørne 1)
    participant SRL as SR-light
    participant NK as Nøkkelregister
    participant AP2 as Avsenders aksesspunkt (hjørne 2)
    participant SMP as SML / SMP
    participant AP3 as Mottakers aksesspunkt (hjørne 3)
    participant MFS as Mottakers fagsystem (hjørne 4)
    FS ->> SRL: Prosess & dokumenttype + mottakers orgnr
    SRL ->> SMP: er mottaker registrert for prosessen?
    SMP -->> SRL: registrert
    SRL ->> NK: hent krypteringsnøkkel
    NK -->> SRL: mottakers virksomhetssertifikat
    SRL -->> FS: mottakers participant-ID + virksomhetssertifikat
    FS ->> FS: pakker (ASiC-E), krypterer (CMS), signerer (JWT)
    FS ->> AP2: AdministrativeMessage
    AP2 ->> SMP: oppslag på mottakers participant-ID
    SMP -->> AP2: endepunkt for hjørne 3
    AP2 ->> AP3: AS4
    MFS ->> AP3: hent innkommende
    AP3 -->> MFS: AdministrativeMessage
    MFS ->> MFS: dekrypter med egen privat nøkkel, verifiser signatur
    MFS ->> AP3: statusmelding (levert, lest)
    AP3 ->> AP2: AS4 tilbake til avsenders participant-ID
    FS ->> AP2: hent status
    AP2 -->> FS: status
```

#### DPO med integrasjonspunkt i overgangsperioden

I bro-perioden ligger veivalget i integrasjonspunktet, som gjør oppslaget i dagens Service Registry. Er mottakeren ikke nåbar på Peppol, går meldingen på dagens transport (jf. [kap. 6a](06a-migrering-dpo.md)).

```mermaid
sequenceDiagram
    participant FS as Fagsystem
    participant IP as Integrasjonspunkt med bro
    participant SR as Service Registry
    participant AF as Altinn Formidling
    participant IPM as Mottakers integrasjonspunkt
    participant MFS as Mottakers fagsystem
    FS ->> IP: melding
    IP ->> SR: oppslag på mottakers orgnr
    SR -->> IP: ikke nåbar på Peppol, mottakers sertifikat
    IP ->> IP: pakker, krypterer, signerer
    IP ->> AF: dagens transport
    IPM ->> AF: hent innkommende
    AF -->> IPM: melding
    IPM ->> MFS: lever melding
    MFS ->> IPM: statusmelding (levert, lest)
    IPM ->> AF: statusmelding
    IP ->> AF: hent status
    AF -->> IP: status
    IP -->> FS: status
```

## DPF

### Sending til kommune

#### Til kommune med aksesspunkt

Kommunen er registrert i SMP med sin egen participant-ID, men krypteringen termineres hos KS. SR-light returnerer derfor kommunens participant-ID sammen med KS’ plattformsertifikat.

```mermaid
sequenceDiagram
    participant FS as Fagsystem (hjørne 1)
    participant SRL as SR-light
    participant NK as Nøkkelregister
    participant AP2 as Avsenders aksesspunkt (hjørne 2)
    participant SMP as SML / SMP
    participant KSAP as KS' aksesspunkt (hjørne 3)
    participant FIKS as KS-plattform (FIKS)
    participant KOM as Kommune (hjørne 4)
    FS ->> SRL: Prosess & dokumenttype + kommunens orgnr
    SRL ->> NK: hent krypteringsnøkkel
    NK -->> SRL: KS' plattformsertifikat
    SRL -->> FS: kommunens participant-ID + KS' plattformsertifikat
    FS ->> FS: pakker (ASiC-E), krypterer (CMS), signerer (JWT)
    FS ->> AP2: AdministrativeMessage
    AP2 ->> SMP: oppslag på kommunens participant-ID
    SMP -->> AP2: endepunkt for hjørne 3
    AP2 ->> KSAP: AS4
    KSAP ->> FIKS: lever melding
    FIKS ->> FIKS: dekrypter med plattformens nøkkel
    FIKS ->> KOM: SvarInn
    KOM ->> FIKS: statusmelding (levert, lest)
    FIKS ->> KSAP: statusmelding
    KSAP ->> AP2: AS4 tilbake til avsenders participant-ID
    FS ->> AP2: hent status
    AP2 -->> FS: status
```

#### Til kommune med integrasjonspunkt i overgangsperioden

Avsendere som ennå ikke er over på Peppol, sender som i dag: gjennom sitt eget integrasjonspunkt, med oppslag i Service Registry og levering til FIKS over SvarUt (jf. [kap. 6c](06c-migrering-dpf.md)).

```mermaid
sequenceDiagram
    participant FS as Fagsystem
    participant IP as Integrasjonspunkt
    participant SR as Service Registry
    participant FIKS as KS-plattform (FIKS)
    participant KOM as Kommune
    FS ->> IP: melding
    IP ->> SR: oppslag på kommunens orgnr
    SR -->> IP: KS' plattformsertifikat
    IP ->> IP: pakker (ASiC-E), krypterer (CMS), signerer
    IP ->> FIKS: SvarUt
    FIKS ->> FIKS: dekrypter med plattformens nøkkel
    FIKS ->> KOM: SvarInn
    KOM ->> FIKS: statusmelding (levert, lest)
    IP ->> FIKS: hent status
    FIKS -->> IP: status
    IP -->> FS: status
```

### Når kommunen sender

#### Fra kommune med aksesspunkt

Går meldingen andre veien, har FIKS rollen som hjørne 1: plattformen gjør oppslaget mot SR-light, pakker og krypterer, og sender via KS’ aksesspunkt (jf. [kap. 6c](06c-migrering-dpf.md)).

```mermaid
sequenceDiagram
    participant KOM as Kommune
    participant FIKS as KS-plattform (FIKS)
    participant SRL as SR-light
    participant NK as Nøkkelregister
    participant KSAP as KS' aksesspunkt (hjørne 2)
    participant SMP as SML / SMP
    participant AP3 as Mottakers aksesspunkt (hjørne 3)
    participant MFS as Mottakers fagsystem (hjørne 4)
    KOM ->> FIKS: melding
    FIKS ->> SRL: Prosess & dokumenttype + mottakers orgnr
    SRL ->> SMP: er mottaker registrert for prosessen?
    SMP -->> SRL: registrert
    SRL ->> NK: hent krypteringsnøkkel
    NK -->> SRL: mottakers virksomhetssertifikat
    SRL -->> FIKS: mottakers participant-ID + virksomhetssertifikat
    FIKS ->> FIKS: pakker (ASiC-E), krypterer (CMS), signerer (JWT)
    FIKS ->> KSAP: AdministrativeMessage
    KSAP ->> SMP: oppslag på mottakers participant-ID
    SMP -->> KSAP: endepunkt for hjørne 3
    KSAP ->> AP3: AS4
    MFS ->> AP3: hent innkommende
    AP3 -->> MFS: AdministrativeMessage
    MFS ->> MFS: dekrypter, verifiser signatur
    MFS ->> AP3: statusmelding (levert, lest)
    AP3 ->> KSAP: AS4 tilbake til KS' participant-ID
    KSAP ->> FIKS: statusmelding
    KOM ->> FIKS: hent status
    FIKS -->> KOM: status
```

#### Fra kommune med integrasjonspunkt i overgangsperioden

FIKS slår opp mottakeren i dagens Service Registry og får svar om at mottakeren er nåbar i KS. Meldingen går da på dagens transport, fram til mottakerens integrasjonspunkt.

```mermaid
sequenceDiagram
    participant KOM as Kommune
    participant FIKS as KS-plattform (FIKS)
    participant SR as Service Registry
    participant IPM as Mottakers integrasjonspunkt
    participant MFS as Mottakers fagsystem
    KOM ->> FIKS: melding
    FIKS ->> SR: oppslag på mottakers orgnr
    SR -->> FIKS: nåbar i KS, mottakers sertifikat
    FIKS ->> IPM: SvarUt/SvarInn
    IPM ->> IPM: dekrypter, valider
    IPM ->> MFS: lever melding
    MFS ->> IPM: statusmelding (levert, lest)
    IPM ->> FIKS: statusmelding
    KOM ->> FIKS: hent status
    FIKS -->> KOM: status
```

---

|  |  |  |
| --- | --- | --- |
| [← Forrige: Målarkitektur](03-maalarkitektur.md) | [Innhold](index.md) | [Neste: Målarkitektur for DPO →](03b-dpo-maalarkitektur.md) |
