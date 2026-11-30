---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/03a-meldingsflyt.html
ingested: 2026-11-30
sha256: 498c1ba80e44da16ad5ec6ddc651cf65f12ecdfd4291ba3f1536692219642bde
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](index.md)

|  |  |  |
| --- | --- | --- |
| [← Førre: Målarkitektur](03-maalarkitektur.md) | [Innhald](index.md) | [Neste: Målarkitektur for DPO →](03b-dpo-maalarkitektur.md) |

# 3a. Sekvensdiagram for ulike brukstilfelle

Kapittelet inneheld sekvensdiagram for ulike brukstilfelle. [Kapittel 3](03-maalarkitektur.md) viser kva komponentar målarkitekturen består av, og korleis dei heng saman.

## Brukstilfelle

* [DPH](03a-meldingsflyt.md#DPH)
  + [Sending til fastlege med fødselsnummer](03a-meldingsflyt.md#Sending%20til%20fastlege%20med%20f%C3%B8dselsnummer)
    - [Fødselsnummer med aksesspunkt](03a-meldingsflyt.md#F%C3%B8dselsnummer%20med%20aksesspunkt)
    - [Fødselsnummer med integrasjonspunkt i migreringsperioden](03a-meldingsflyt.md#F%C3%B8dselsnummer%20med%20integrasjonspunkt%20i%20migreringsperioden)
  + [Sending til fastlege med HER-id](03a-meldingsflyt.md#Sending%20til%20fastlege%20med%20HER-id)
    - [HER-id med aksesspunkt](03a-meldingsflyt.md#HER-id%20med%20aksesspunkt)
    - [HER-id med integrasjonspunkt i migreringsperioden](03a-meldingsflyt.md#HER-id%20med%20integrasjonspunkt%20i%20migreringsperioden)
* [DPV](03a-meldingsflyt.md#DPV)
  + [Sending når mottakaren ikkje er registrert i SMP](03a-meldingsflyt.md#Sending%20n%C3%A5r%20mottakaren%20ikkje%20er%20registrert%20i%20SMP)
    - [DPV med aksesspunkt](03a-meldingsflyt.md#DPV%20med%20aksesspunkt)
    - [DPV med integrasjonspunkt i migreringsperioden](03a-meldingsflyt.md#DPV%20med%20integrasjonspunkt%20i%20migreringsperioden)
  + [Meldingar til innbyggjarar via Altinn](03a-meldingsflyt.md#Meldingar%20til%20innbyggjarar%20via%20Altinn)
* [DPO](03a-meldingsflyt.md#DPO)
  + [Sending til offentleg verksemd](03a-meldingsflyt.md#Sending%20til%20offentleg%20verksemd)
    - [DPO med aksesspunkt](03a-meldingsflyt.md#DPO%20med%20aksesspunkt)
    - [DPO med integrasjonspunkt i migreringsperioden](03a-meldingsflyt.md#DPO%20med%20integrasjonspunkt%20i%20migreringsperioden)
* [DPF](03a-meldingsflyt.md#DPF)
  + [Sending til kommune](03a-meldingsflyt.md#Sending%20til%20kommune)
    - [Til kommune med aksesspunkt](03a-meldingsflyt.md#Til%20kommune%20med%20aksesspunkt)
    - [Til kommune med integrasjonspunkt i migreringsperioden](03a-meldingsflyt.md#Til%20kommune%20med%20integrasjonspunkt%20i%20migreringsperioden)
  + [Når kommunen sender](03a-meldingsflyt.md#N%C3%A5r%20kommunen%20sender)
    - [Frå kommune med aksesspunkt](03a-meldingsflyt.md#Fr%C3%A5%20kommune%20med%20aksesspunkt)
    - [Frå kommune med integrasjonspunkt i migreringsperioden](03a-meldingsflyt.md#Fr%C3%A5%20kommune%20med%20integrasjonspunkt%20i%20migreringsperioden)

## DPH

### Sending til fastlege med fødselsnummer

#### Fødselsnummer med aksesspunkt

```mermaid
sequenceDiagram
    participant FS as Fagsystem (hjørne 1)
    participant SRL as SR-light
    participant NK as Nøkkelregister
    participant AP2 as Avsendarens aksesspunkt (hjørne 2)
    participant SMP as SML/SMP
    participant AP3 as NHNs aksesspunkt (hjørne 3)
    participant ADP as Adapter (hjørne 4)
    participant FREG as Folkeregisteret
    participant FLR as Fastlegeregisteret
    participant AR as Adresseregisteret
    participant EDI as EDI 2.0 / MSH
    FS ->> SRL: Prosess & dokumenttype + fødselsnummer
    SRL ->> NK: hent krypteringsnøkkel
    NK -->> SRL: NHNs krypteringssertifikat
    SRL -->> FS: NHNs deltakar-ID + krypteringssertifikat
    FS ->> FS: pakkar (ASiC-E), krypterer (CMS), signerer (JWT)
    FS ->> AP2: AdministrativeMessage med fødselsnummer
    AP2 ->> SMP: oppslag på NHNs deltakar-ID
    SMP -->> AP2: endepunkt for hjørne 3
    AP2 ->> AP3: AS4
    AP3 ->> ADP: lever melding
    ADP ->> ADP: dekrypter, verifiser signatur
    ADP ->> FREG: fødselsnummer
    FREG -->> ADP: namn
    ADP ->> FLR: fødselsnummer
    FLR -->> ADP: HER-id
    ADP ->> AR: HER-id
    AR -->> ADP: HER-id
    ADP ->> EDI: Meldingsinfo med HER-id + vedlegg
    EDI -->> ADP: MessageReference
    ADP ->> AP3: statusmelding (levert)
    AP3 ->> AP2: AS4 tilbake til avsendarens deltakar-ID
    FS ->> AP2: hent statusmelding
    AP2 -->> FS: statusmelding
```

#### Fødselsnummer med integrasjonspunkt i migreringsperioden

Diagrammet viser løpet slik det går i dag, med NHN-Adapter mellom integrasjonspunktet og EDI 2.0 (jf. [kap. 6d](06d-migrering-dph.md)).

```mermaid
sequenceDiagram
    participant FS as Fagsystem
    participant IP as Integrasjonspunktet
    participant SR as Service Registry
    participant ADP as NHN-Adapter
    participant AR as Adresseregisteret
    participant FLR as Fastlegeregisteret
    participant EDI as EDI 2.0
    FS ->> IP: SBD + vedlegg
    IP ->> SR: DPH + fødselsnummer
    SR ->> ADP: fødselsnummer
    ADP ->> FLR: fødselsnummer
    FLR ->> ADP: HER-id
    ADP ->> AR: HER-id
    AR ->> ADP: HER-id
    ADP ->> SR: HER-id
    SR ->> IP: sertifikatet til Digdir + HER-id
    IP --) ADP: Meldingsinfo med HER-id + vedlegg
    ADP ->> EDI: Meldingsinfo med HER-id + vedlegg
    EDI ->> ADP: MessageReference
    ADP ->> IP: MessageReference
    IP ->> FS: SBD
```

### Sending til fastlege med HER-id

#### HER-id med aksesspunkt

```mermaid
sequenceDiagram
    participant FS as Fagsystem (hjørne 1)
    participant SRL as SR-light
    participant NK as Nøkkelregister
    participant AP2 as Avsendarens aksesspunkt (hjørne 2)
    participant SMP as SML/SMP
    participant AP3 as NHNs aksesspunkt (hjørne 3)
    participant ADP as Adapter (hjørne 4)
    participant AR as Adresseregisteret
    participant EDI as EDI 2.0 / MSH
    FS ->> SRL: Prosess & dokumenttype + HER-id
    SRL ->> NK: hent krypteringsnøkkel
    NK -->> SRL: NHNs krypteringssertifikat
    SRL -->> FS: NHNs deltakar-ID + krypteringssertifikat
    FS ->> FS: pakkar (ASiC-E), krypterer (CMS), signerer (JWT)
    FS ->> AP2: AdministrativeMessage med HER-id
    AP2 ->> SMP: oppslag på NHNs deltakar-ID
    SMP -->> AP2: endepunkt for hjørne 3
    AP2 ->> AP3: AS4
    AP3 ->> ADP: lever melding
    ADP ->> ADP: dekrypter, verifiser signatur
    ADP ->> AR: HER-id
    AR -->> ADP: HER-id
    ADP ->> EDI: Meldingsinfo med HER-id + ASiC-E
    EDI -->> ADP: MessageReference
    ADP ->> AP3: statusmelding (levert)
    AP3 ->> AP2: AS4 tilbake til avsendarens deltakar-ID
    FS ->> AP2: hent statusmelding
    AP2 -->> FS: statusmelding
```

#### HER-id med integrasjonspunkt i migreringsperioden

Som over, men utan oppslag i Fastlegeregisteret, sidan HER-id alt er kjend.

```mermaid
sequenceDiagram
    participant FS as Fagsystem
    participant IP as Integrasjonspunktet
    participant SR as Service Registry
    participant ADP as NHN-Adapter
    participant AR as Adresseregisteret
    participant EDI as EDI 2.0
    FS ->> IP: SBD + vedlegg
    IP ->> SR: DPH + HER-id
    SR ->> ADP: HER-id
    ADP ->> AR: HER-id
    AR ->> ADP: HER-id
    ADP ->> SR: HER-id
    SR ->> IP: sertifikatet til Digdir + HER-id
    IP --) ADP: Meldingsinfo med HER-id + ASiC-E
    ADP ->> EDI: Meldingsinfo med HER-id + vedlegg
    EDI ->> ADP: MessageReference
    ADP ->> IP: MessageReference
    IP ->> FS: SBD
```

## DPV

### Sending når mottakaren ikkje er registrert i SMP

#### DPV med aksesspunkt

DPV er fallback når mottakaren ikkje er registrert i SMP for prosessen. SR-light returnerer deltakar-ID-en og plattformsertifikatet til Altinn, og krypteringa blir difor terminert hos Altinn (jf. [DPV-fallback, kap. 3](03-maalarkitektur.md#DPV-fallback)).

```mermaid
sequenceDiagram
    participant FS as Fagsystem (hjørne 1)
    participant SRL as SR-light
    participant NK as Nøkkelregister
    participant AP2 as Avsendarens aksesspunkt (hjørne 2)
    participant SMP as SML/SMP
    participant ALTAP as Altinns aksesspunkt (hjørne 3)
    participant PX as Altinn Melding Proxy
    participant ALTM as Altinn Melding (hjørne 4)
    participant MOT as Mottakar
    FS ->> SRL: Prosess & dokumenttype + mottakarens orgnr
    SRL ->> SMP: er mottakaren registrert for prosessen?
    SMP -->> SRL: ikkje registrert
    SRL ->> NK: hent krypteringsnøkkel
    NK -->> SRL: Altinns plattformsertifikat
    SRL -->> FS: Altinns deltakar-ID + plattformsertifikat
    FS ->> FS: pakkar (ASiC-E), krypterer (CMS), signerer (JWT)
    FS ->> AP2: AdministrativeMessage med mottakarens orgnr
    AP2 ->> SMP: oppslag på Altinns deltakar-ID
    SMP -->> AP2: endepunkt for hjørne 3
    AP2 ->> ALTAP: AS4
    ALTAP ->> PX: lever melding
    PX ->> PX: dekrypter med nøkkelen til plattforma, autentiser og autoriser avsendaren
    PX ->> ALTM: lever melding
    ALTM -->> MOT: varsling om ny post i innboksen
    PX ->> ALTM: hent status
    ALTM -->> PX: status
    PX ->> PX: lag statusmelding
    PX ->> ALTAP: statusmelding (Peppol-melding)
    ALTAP ->> AP2: AS4 tilbake til avsendarens deltakar-ID
    FS ->> AP2: hent statusmelding
    AP2 -->> FS: statusmelding
```

#### DPV med integrasjonspunkt i migreringsperioden

Det gamle løpet går uendra gjennom DPV Proxy. Proxyen autentiserer og autoriserer før han leverer til Altinn Melding på vegner av verksemda (jf. [kap. 6b](06b-migrering-dpv.md)).

```mermaid
sequenceDiagram
    participant FS as Fagsystem
    participant IP as Integrasjonspunkt
    participant SR as Service Registry
    participant PX as DPV Proxy
    participant ALTM as Altinn Melding
    participant MOT as Mottakar
    FS ->> IP: melding
    IP ->> SR: oppslag på mottakarens orgnr
    SR -->> IP: ikkje nåbar på DPO eller DPF
    IP ->> PX: melding med Altinn-token
    PX ->> PX: autentiser, autoriser, påfør eige token
    PX ->> ALTM: lever melding
    ALTM -->> MOT: varsling om ny post i innboksen
    IP ->> PX: hent status
    PX ->> ALTM: hent status
    ALTM -->> PX: status
    PX -->> IP: status
    IP -->> FS: status
```

### Meldingar til innbyggjarar via Altinn

Diagrammet viser meldingar til innbyggjarar som blir leverte til Altinn i DPI, når innbyggjaren ikkje har aktiv digital postkasse. Kva Peppol-prosess og Peppol-dokumenttype meldingane får, er ikkje avgjort ([ADR 0035](adr/0035-prosess-og-dokumenttype-for-digital-dpv.md)).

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

## DPO

### Sending til offentleg verksemd

#### DPO med aksesspunkt

```mermaid
sequenceDiagram
    participant FS as Fagsystem (hjørne 1)
    participant SRL as SR-light
    participant NK as Nøkkelregister
    participant AP2 as Avsendarens aksesspunkt (hjørne 2)
    participant SMP as SML/SMP
    participant AP3 as Mottakarens aksesspunkt (hjørne 3)
    participant MFS as Mottakarens fagsystem (hjørne 4)
    FS ->> SRL: Prosess & dokumenttype + mottakarens orgnr
    SRL ->> SMP: er mottakaren registrert for prosessen?
    SMP -->> SRL: registrert
    SRL ->> NK: hent krypteringsnøkkel
    NK -->> SRL: mottakarens verksemdssertifikat
    SRL -->> FS: mottakarens deltakar-ID + verksemdssertifikat
    FS ->> FS: pakkar (ASiC-E), krypterer (CMS), signerer (JWT)
    FS ->> AP2: AdministrativeMessage
    AP2 ->> SMP: oppslag på mottakarens deltakar-ID
    SMP -->> AP2: endepunkt for hjørne 3
    AP2 ->> AP3: AS4
    MFS ->> AP3: hent innkomande
    AP3 -->> MFS: AdministrativeMessage
    MFS ->> MFS: dekrypter med eigen privat nøkkel, verifiser signatur
    MFS ->> AP3: statusmelding (levert, lese)
    AP3 ->> AP2: AS4 tilbake til avsendarens deltakar-ID
    FS ->> AP2: hent statusmelding
    AP2 -->> FS: statusmelding
```

#### DPO med integrasjonspunkt i migreringsperioden

I migreringsperioden ligg vegvalet i integrasjonspunktet. Integrasjonspunktet slår opp mottakaren i SML/SMP. Tek mottakaren ikkje imot over Peppol ([ADR 0033](adr/0033-val-av-transport-i-migreringsperioden.md)), slår det opp i dagens Service Registry og sender på dagens transport ([ADR 0030](adr/0030-bru-i-integrasjonspunktet-under-migreringa.md), [kap. 6a](06a-migrering-dpo.md)).

```mermaid
sequenceDiagram
    participant FS as Fagsystem
    participant IP as Integrasjonspunkt med bru
    participant SMP as SML/SMP
    participant SR as Service Registry
    participant AF as Altinn Formidling
    participant IPM as Mottakarens integrasjonspunkt
    participant MFS as Mottakarens fagsystem
    FS ->> IP: melding
    IP ->> SMP: tek mottakaren imot over Peppol?
    SMP -->> IP: nei
    IP ->> SR: oppslag på mottakarens orgnr
    SR -->> IP: mottakarens sertifikat
    IP ->> IP: pakkar, krypterer, signerer
    IP ->> AF: dagens transport
    IPM ->> AF: hent innkomande
    AF -->> IPM: melding
    IPM ->> MFS: lever melding
    MFS ->> IPM: statusmelding (levert, lese)
    IPM ->> AF: statusmelding
    IP ->> AF: hent status
    AF -->> IP: status
    IP -->> FS: status
```

## DPF

### Sending til kommune

#### Til kommune med aksesspunkt

Kommunen er registrert i SMP med sin eigen deltakar-ID, men krypteringa blir terminert hos KS. SR-light returnerer difor deltakar-ID-en til kommunen saman med plattformsertifikatet til KS.

```mermaid
sequenceDiagram
    participant FS as Fagsystem (hjørne 1)
    participant SRL as SR-light
    participant NK as Nøkkelregister
    participant AP2 as Avsendarens aksesspunkt (hjørne 2)
    participant SMP as SML/SMP
    participant KSAP as KS' aksesspunkt (hjørne 3)
    participant FIKS as KS-plattform (FIKS) (hjørne 4)
    participant KOM as Kommune
    FS ->> SRL: Prosess & dokumenttype + kommunens orgnr
    SRL ->> NK: hent krypteringsnøkkel
    NK -->> SRL: KS' plattformsertifikat
    SRL -->> FS: kommunens deltakar-ID + KS' plattformsertifikat
    FS ->> FS: pakkar (ASiC-E), krypterer (CMS), signerer (JWT)
    FS ->> AP2: AdministrativeMessage
    AP2 ->> SMP: oppslag på kommunens deltakar-ID
    SMP -->> AP2: endepunkt for hjørne 3
    AP2 ->> KSAP: AS4
    KSAP ->> FIKS: lever melding
    FIKS ->> FIKS: dekrypter med nøkkelen til plattforma
    FIKS ->> KOM: SvarInn
    KOM ->> FIKS: statusmelding (levert, lese)
    FIKS ->> KSAP: statusmelding
    KSAP ->> AP2: AS4 tilbake til avsendarens deltakar-ID
    FS ->> AP2: hent statusmelding
    AP2 -->> FS: statusmelding
```

#### Til kommune med integrasjonspunkt i migreringsperioden

Avsendarar som enno ikkje er over på Peppol, sender som i dag. Dei sender gjennom sitt eige integrasjonspunkt, med oppslag i Service Registry og levering til FIKS over SvarUt (jf. [kap. 6c](06c-migrering-dpf.md)).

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
    IP ->> IP: pakkar (ASiC-E), krypterer (CMS), signerer
    IP ->> FIKS: SvarUt
    FIKS ->> FIKS: dekrypter med nøkkelen til plattforma
    FIKS ->> KOM: SvarInn
    KOM ->> FIKS: statusmelding (levert, lese)
    IP ->> FIKS: hent status
    FIKS -->> IP: status
    IP -->> FS: status
```

### Når kommunen sender

#### Frå kommune med aksesspunkt

Går meldinga andre vegen, har FIKS rolla som hjørne 1. Plattforma gjer oppslaget mot SR-light, pakkar og krypterer, og sender via aksesspunktet til KS (jf. [kap. 6c](06c-migrering-dpf.md)).

```mermaid
sequenceDiagram
    participant KOM as Kommune
    participant FIKS as KS-plattform (FIKS) (hjørne 1)
    participant SRL as SR-light
    participant NK as Nøkkelregister
    participant KSAP as KS' aksesspunkt (hjørne 2)
    participant SMP as SML/SMP
    participant AP3 as Mottakarens aksesspunkt (hjørne 3)
    participant MFS as Mottakarens fagsystem (hjørne 4)
    KOM ->> FIKS: melding
    FIKS ->> SRL: Prosess & dokumenttype + mottakarens orgnr
    SRL ->> SMP: er mottakaren registrert for prosessen?
    SMP -->> SRL: registrert
    SRL ->> NK: hent krypteringsnøkkel
    NK -->> SRL: mottakarens verksemdssertifikat
    SRL -->> FIKS: mottakarens deltakar-ID + verksemdssertifikat
    FIKS ->> FIKS: pakkar (ASiC-E), krypterer (CMS), signerer (JWT)
    FIKS ->> KSAP: AdministrativeMessage
    KSAP ->> SMP: oppslag på mottakarens deltakar-ID
    SMP -->> KSAP: endepunkt for hjørne 3
    KSAP ->> AP3: AS4
    MFS ->> AP3: hent innkomande
    AP3 -->> MFS: AdministrativeMessage
    MFS ->> MFS: dekrypter, verifiser signatur
    MFS ->> AP3: statusmelding (levert, lese)
    AP3 ->> KSAP: AS4 tilbake til KS' deltakar-ID
    KSAP ->> FIKS: statusmelding
    KOM ->> FIKS: hent statusmelding
    FIKS -->> KOM: statusmelding
```

#### Frå kommune med integrasjonspunkt i migreringsperioden

FIKS slår opp mottakaren i SML/SMP. Tek mottakaren ikkje imot over Peppol ([ADR 0033](adr/0033-val-av-transport-i-migreringsperioden.md)), slår FIKS opp i dagens Service Registry. Meldinga går då på dagens transport fram til integrasjonspunktet til mottakaren ([ADR 0031](adr/0031-parallelle-lop-hos-altinn-melding-og-ks.md)).

```mermaid
sequenceDiagram
    participant KOM as Kommune
    participant FIKS as KS-plattform (FIKS)
    participant SMP as SML/SMP
    participant SR as Service Registry
    participant IPM as Mottakarens integrasjonspunkt
    participant MFS as Mottakarens fagsystem
    KOM ->> FIKS: melding
    FIKS ->> SMP: tek mottakaren imot over Peppol?
    SMP -->> FIKS: nei
    FIKS ->> SR: oppslag på mottakarens orgnr
    SR -->> FIKS: nåbar i KS, mottakarens sertifikat
    FIKS ->> IPM: SvarUt/SvarInn
    IPM ->> IPM: dekrypter, valider
    IPM ->> MFS: lever melding
    MFS ->> IPM: statusmelding (levert, lese)
    IPM ->> FIKS: statusmelding
    KOM ->> FIKS: hent status
    FIKS -->> KOM: status
```

---

|  |  |  |
| --- | --- | --- |
| [← Førre: Målarkitektur](03-maalarkitektur.md) | [Innhald](index.md) | [Neste: Målarkitektur for DPO →](03b-dpo-maalarkitektur.md) |
