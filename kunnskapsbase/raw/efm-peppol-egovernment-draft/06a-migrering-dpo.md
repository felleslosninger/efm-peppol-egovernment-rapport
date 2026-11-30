---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/06a-migrering-dpo.html
ingested: 2026-11-30
sha256: 566bd2f21eab06a3da56c191f7b070d94304585df6dfea49734ce953f57eae8f
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](index.md)

|  |  |  |
| --- | --- | --- |
| [← Førre: Migreringsstrategi](06-migrering.md) | [Innhald](index.md) | [Neste: Migrering av DPV →](06b-migrering-dpv.md) |

# 6a. Migrering av DPO

## Innhald

* [Mål](06a-migrering-dpo.md#M%C3%A5l)
* [Migreringsløysing](06a-migrering-dpo.md#Migreringsl%C3%B8ysing)
* [Fasar og kva verksemdene må gjere](06a-migrering-dpo.md#Fasar%20og%20kva%20verksemdene%20m%C3%A5%20gjere)
* [Flyt for sending og mottak](06a-migrering-dpo.md#Flyt%20for%20sending%20og%20mottak)
* [DPO-ressursen brukt direkte, utan integrasjonspunkt](06a-migrering-dpo.md#DPO-ressursen%20brukt%20direkte%2C%20utan%20integrasjonspunkt)
* [Kven må gjere kva](06a-migrering-dpo.md#Kven%20m%C3%A5%20gjere%20kva)

## Mål

* Nye verksemder tek i bruk DPO utan å installere eit integrasjonspunkt.
* Integrasjonspunktet blir til slutt fasa heilt ut.
* Overgangen skal vere gradvis slik at verksemder kan migrere i eige tempo innan fristen.

## Migreringsløysing

I overgangen vil nokre verksemder vere på Peppol medan andre framleis er på løysinga med integrasjonspunkt og Altinn Formidling. For at dei to verdene skal henge saman, trengst ei **bru**. Brua er ein komponent som vel rett veg for kvar melding (Peppol eller dagens transport), og som samlar innkomande meldingar frå begge verdene på éin stad. Ho er mellombels og forsvinn når dagens transport blir skrudd av.

For DPO blir brua lagd i **integrasjonspunktet**. Integrasjonspunktet blir oppgradert slik at det sjølv slår opp i SML/SMP og vel veg for kvar melding. Kvar verksemd må difor oppgradere integrasjonspunktet sitt.

[ADR 0030](adr/0030-bru-i-integrasjonspunktet-under-migreringa.md) viser kva andre migreringsløysingar som er vurderte, og kvifor dei ikkje er valde.

Slik fungerer det i begge retningar:

* **Sending.** Når fagsystemet leverer ei melding, slår integrasjonspunktet opp mottakaren i SML/SMP.
  + Er mottakaren registrert for dei nye prosessane og dokumenttypane for Peppol ([ADR 0033](adr/0033-val-av-transport-i-migreringsperioden.md)), hentar integrasjonspunktet leveringsveg og krypteringsnøkkel frå SR-light. Så byggjer det dokumentpakka og sender ho på Peppol via eit aksesspunkt.
  + Er mottakaren ikkje registrert, fell integrasjonspunktet tilbake til dagens transport: oppslag i Service Registry og levering via Altinn Formidling.
* **Henting.** Integrasjonspunktet hentar innkomande meldingar frå både Peppol og Altinn Formidling. Peppol-meldingane kjem via aksesspunktet det er kopla til, og meldingane på dagens transport kjem frå Altinn Formidling. Verksemda får dermed alle meldingane sine gjennom integrasjonspunktet, uansett kva veg avsendaren brukte.

Kvitteringar og svar går over same transport som avsendaren tek imot på. Integrasjonspunktet med bru vel transport for kvitteringar og svar på same måte som for andre meldingar. Ei kvittering til ein avsendar som ikkje har oppgradert, går difor over Altinn Formidling. Referansar og samtale-ID-ar blir førte vidare, same kva transport meldinga gjekk over.

```mermaid
graph LR
    FA[Fagsystem] <--> IP[Integrasjonspunkt med bru]
    IP -->|"Mottakar i Peppol?"| Q{Oppslag}
    Q -->|Ja| PEP[Peppol AS4 via aksesspunkt]
    Q -->|Nei| ALT[Dagens transport Altinn Formidling]
    IP -.->|Endepunktoppslag| SMP[SML/SMP]
    IP -.->|"Leveringsveg og nøkkel (Peppol-løpet)"| SRL[SR-light]
    IP -.->|"Nøkkel- og kapabilitetsoppslag (som i dag)"| SR[Service Registry]
```

**Begge registera er i bruk gjennom overgangen.** Integrasjonspunktet slår opp i SR-light for meldingar som går på Peppol, og i dagens Service Registry for dei som framleis går via Altinn Formidling. Dei to lever altså side om side i bru-perioden. Bruken av Service Registry minkar gradvis, etter kvart som fleire motpartar blir registrerte for dei nye prosessane og dokumenttypane og trafikken flyttar seg over på Peppol-løpet.

På sluttdatoen blir fallbacken til dagens transport fjerna, Altinn Formidling blir skrudd av for eFormidling, og Service Registry blir skrudd av. Digdir sluttar då å forvalte og gi support på integrasjonspunktet.

**Svakheit: nye verksemder som verken brukar integrasjonspunkt eller Altinn Formidling, kan ikkje sende til motpartar som enno ikkje har oppgradert integrasjonspunktet sitt.**

Brua mellom Peppol og dagens transport (Altinn Formidling) ligg inne i integrasjonspunktet. Ei ny verksemd har ikkje integrasjonspunkt. Ho koplar seg rett på eit aksesspunkt, som snakkar Peppol og ikkje har noka bru til Altinn. Den nye verksemda kan difor ikkje sende til motpartar som ikkje er registrerte for dei nye prosessane. Dei som er registrerte for dei, har anten oppgradert integrasjonspunktet sitt eller er sjølve nye på Peppol utan integrasjonspunkt.

Ein motpart som enno ikkje har oppgradert, og som framleis må nåast via Altinn, kan den nye verksemda **ikkje sende til**. Meldingar frå motparten kjem ikkje til systemet til den nye verksemda. Dei går til innboksen hennar i Altinn, med Altinn Melding som fallback ([ADR 0034](adr/0034-meldingar-til-mottakarar-utan-integrasjonspunkt.md)). Avgrensinga varer til alle motpartar har oppgradert.

Risikoen for at dette faktisk skjer, er likevel låg, for det kjem sjeldan til nye verksemder. Må ei ny verksemd likevel nå ein motpart som enno ikkje har oppgradert, kan ho mellombels setje opp sitt eige integrasjonspunkt med bru, eller kople seg på Altinn Formidling, til motparten har oppgradert.

**Kven når kven i overgangen:**

I migreringsperioden finst det ulike typar avsendarar og mottakarar, avhengig av kor langt dei har kome i migreringa. Kven som når kven, avheng av kva transportar kvar part støttar: **Altinn** (A), **Peppol** (P) eller begge. To partar må dele minst éin transport for å nå kvarandre. I tabellen og diagrammet står IP for integrasjonspunkt og AP for aksesspunkt.

Tabellen oppsummerer kven som når kven. Diagrammet under viser korleis partane heng saman via transport-knutepunkta.

| Avsendar ↓ \ Mottakar → | Ikkje oppgradert (A) | Oppgradert IP (P+A) | IP + direkte AP (P+A) | Aksesspunkt utan IP (P) |
| --- | --- | --- | --- | --- |
| **Ikkje oppgradert IP** (A) | ✓ Altinn | ✓ Altinn | ✓ Altinn | Altinn Melding (fallback, [ADR 0034](adr/0034-meldingar-til-mottakarar-utan-integrasjonspunkt.md)) |
| **Oppgradert IP** (P+A) | ✓ Altinn | ✓ Peppol | ✓ Peppol | ✓ Peppol |
| **IP + direkte AP** (P+A) | ✓ Altinn | ✓ Peppol | ✓ Peppol | ✓ Peppol |
| **Aksesspunkt utan IP** (P) | ❌ | ✓ Peppol | ✓ Peppol | ✓ Peppol |

**Om diagrammet:**

* Avsendarane står til venstre, transport-knutepunkta (Peppol og Altinn) i midten og mottakarane til høgre. To partar når kvarandre når dei er kopla til same knutepunkt.
* Ei **raud stipla pil** betyr at parten *ikkje* kan sende eller hente via den transporten, fordi parten manglar støtte for han.
* **Rammefargen** på boksane viser versjonen, og er lik for tilsvarande avsendar og mottakar:
  + blå: aksesspunkt utan IP
  + grøn: oppgradert IP og direkte AP
  + oransje: oppgradert IP, ingen direkte AP
  + raud: ikkje oppgradert IP

```mermaid
%%{init: {'flowchart': {'rankSpacing': 140, 'nodeSpacing': 55}}}%%
graph LR
    subgraph S4["Avsendar - aksesspunkt utan IP"]
        FA4[Fagsystem] --> AP4[Aksesspunkt]
    end
    subgraph S3["Avsendar - oppgradert IP + direkte AP"]
        FA3[Fagsystem] --> AP3[Aksesspunkt]
        FA3 --> IPB3[IP m/ bru]
    end
    subgraph S2["Avsendar - oppgradert IP (ingen direkte AP)"]
        FA2[Fagsystem] --> IPB2[IP m/ bru]
    end
    subgraph S1["Avsendar - ikkje oppgradert IP"]
        FA1[Fagsystem] --> IP1[IP utan bru]
    end
    PEP([Peppol AS4])
    ALT[Altinn Formidling]
    subgraph R4["Mottakar - aksesspunkt utan IP"]
        APr4[Aksesspunkt] --> FAr4[Fagsystem]
    end
    subgraph R3["Mottakar - oppgradert IP + direkte AP"]
        APr3[Aksesspunkt] --> FAr3[Fagsystem]
        IPr3[IP m/ bru] --> FAr3
    end
    subgraph R2["Mottakar - oppgradert IP (ingen direkte AP)"]
        IPr2[IP m/ bru] --> FAr2[Fagsystem]
    end
    subgraph R1["Mottakar - ikkje oppgradert IP"]
        IPr1[IP utan bru] --> FAr1[Fagsystem]
    end
    AP4 --> PEP
    AP4 -.-> ALT
    AP3 --> PEP
    IPB3 --> ALT
    IPB2 --> PEP
    IPB2 --> ALT
    IP1 --> ALT
    PEP --> APr4
    PEP --> APr3
    ALT --> IPr3
    PEP --> IPr2
    ALT --> IPr2
    ALT --> IPr1
    PEP -.-> IPr1
    ALT -.-> APr4
    IP1 -.-> PEP
    linkStyle 11,23,24,25 stroke:#e02424,stroke-width:3px,color:#e02424
    style S4 fill:transparent,stroke:#2e86c1,stroke-width:3px
    style R4 fill:transparent,stroke:#2e86c1,stroke-width:3px
    style S3 fill:transparent,stroke:#28b463,stroke-width:3px
    style R3 fill:transparent,stroke:#28b463,stroke-width:3px
    style S2 fill:transparent,stroke:#e67e22,stroke-width:3px
    style R2 fill:transparent,stroke:#e67e22,stroke-width:3px
    style S1 fill:transparent,stroke:#cb4335,stroke-width:3px
    style R1 fill:transparent,stroke:#cb4335,stroke-width:3px
```

## Fasar og kva verksemdene må gjere

For verksemda går migreringa i tre fasar:

1. Verksemda oppgraderer integrasjonspunktet og når då både motpartar på Peppol og motpartar som framleis brukar Altinn Formidling.
2. Verksemda integrerer systemet i hjørne 1 direkte mot aksesspunktet, slik at integrasjonspunktet kan erstattast.
3. På sluttdatoen blir Altinn Formidling skrudd av for eFormidling, og Digdir sluttar å forvalte og gi support på integrasjonspunktet. Før det må verksemda ha integrert systemet i hjørne 1 direkte mot aksesspunktet.

```mermaid
graph TD
    subgraph F1["Fase 1 · Oppgradert integrasjonspunkt"]
        direction LR
        S1["Inngå avtale med ein aksesspunktleverandør som støttar grensesnittet til integrasjonspunktet"]
        S2["Få tildelt eGovernment-scopet i Maskinporten"]
        S3["Publisere krypteringsnøkkelen i nøkkelregisteret"]
        S4["Oppgradere integrasjonspunktet til versjonen med bru og kople det til aksesspunktet"]
        S5["Registrere seg i ELMA for dei nye prosessane og dokumenttypane"]
        ST["Teste sending og mottak gjennom det oppgraderte integrasjonspunktet"]
        S1 --> S2 --> S3 --> S4 --> S5 --> ST
    end
    subgraph F2["Fase 2 · Integrasjon direkte mot aksesspunktet"]
        direction LR
        T1["Integrere systemet i hjørne 1 direkte mot aksesspunktet"]
        T2["Teste sending og mottak gjennom aksesspunktet"]
        T1 --> T2
    end
    subgraph F3["Fase 3 · Slutt på løysinga med integrasjonspunkt"]
        direction LR
        RM["Skru av og fjerne integrasjonspunktet"]
    end
    F1 --> F2 --> F3
```

| Fase | Kva verksemda gjer | Føresetnader |
| --- | --- | --- |
| 1: Oppgradert integrasjonspunkt | Verksemda held fram med integrasjonspunktet, men oppgraderer det til versjonen med bru. Ho koplar det til eit aksesspunkt som støttar grensesnittet integrasjonspunktet brukar, til dømes referanse-API-et ([ADR 0013](adr/0013-referanse-api-hjorne-1-2-og-3-4.md)). Systemet i hjørne 1 brukar same grensesnitt mot integrasjonspunktet som i dag, og treng i utgangspunktet ikkje endrast i denne fasen. Då når verksemda alle motpartane sine, både dei som er på Peppol, og dei som framleis brukar Altinn Formidling. | Ny versjon av integrasjonspunktet, referanse-API-et ([ADR 0013](adr/0013-referanse-api-hjorne-1-2-og-3-4.md)), nøkkelregisteret og SR-light er klare |
| 2: Integrasjon direkte mot aksesspunktet | Systemet i hjørne 1 gjer no sjølv det integrasjonspunktet har gjort: slår opp mottakaren, pakkar, krypterer og signerer meldinga, og sender og hentar meldingar gjennom aksesspunktet. Meldingar til motpartar på Peppol går dermed rett frå systemet i hjørne 1 til aksesspunktet. Integrasjonspunktet blir verande i drift ei stund til, slik at verksemda framleis når motpartar som ikkje har oppgradert. | Leverandøren av systemet i hjørne 1 har implementert desse oppgåvene ([ADR 0025](adr/0025-felles-bibliotek-for-asic-e-og-cms.md)) |
| 3: Slutt på løysinga med integrasjonspunkt | Frå sluttdatoen har brua ingen funksjon lenger. Verksemda sender og tek imot frå systemet sitt gjennom aksesspunktet, og skrur av og fjernar integrasjonspunktet. | Sluttdatoen er fastsett og kjend for verksemdene. Systemet til verksemda er integrert direkte mot aksesspunktet. |

To ting er viktige i fase 1:

* **Rekkjefølgja.** Integrasjonspunktet må vere kopla til aksesspunktet før verksemda blir registrert for dei nye prosessane og dokumenttypane i ELMA. Andre byrjar å sende over Peppol så snart registreringa er gjord.
* **Registreringane for dagens prosessar.** Verksemda må vere registrert i ELMA for dei prosessane som blir brukte i dag, til sluttdatoen. Fjernar verksemda desse registreringane før det, får avsendarar med integrasjonspunkt som ikkje er oppgradert, beskjed frå Service Registry om at verksemda ikkje er registrert for prosessen. Meldinga går då til Altinn Melding som fallback, og ikkje til systemet i hjørne 4.

Fase 1 startar med ein pilot med utvalde verksemder, og resten følgjer i eige tempo.

## Flyt for sending og mottak

Diagramma viser kva veg meldingane går for kvar type verksemd i overgangen, med sending til venstre og mottak til høgre. Dei utfyller tabellen over [kven som når kven](06a-migrering-dpo.md#Migreringsl%C3%B8ysing). Mottakaren tek imot over Peppol når han er registrert for dei nye prosessane og dokumenttypane for Peppol ([ADR 0033](adr/0033-val-av-transport-i-migreringsperioden.md)).

* [Verksemd med integrasjonspunkt som ikkje er oppgradert](06a-migrering-dpo.md#Verksemd%20med%20integrasjonspunkt%20som%20ikkje%20er%20oppgradert)
* [Verksemd med oppgradert integrasjonspunkt](06a-migrering-dpo.md#Verksemd%20med%20oppgradert%20integrasjonspunkt)
* [Verksemd med oppgradert integrasjonspunkt og direkte integrasjon mot aksesspunktet](06a-migrering-dpo.md#Verksemd%20med%20oppgradert%20integrasjonspunkt%20og%20direkte%20integrasjon%20mot%20aksesspunktet)
* [Verksemd utan integrasjonspunkt](06a-migrering-dpo.md#Verksemd%20utan%20integrasjonspunkt)

### Verksemd med integrasjonspunkt som ikkje er oppgradert

Verksemda sender og tek imot som i dag, over Altinn Formidling. Motpartar utan integrasjonspunkt er ikkje registrerte for dei gamle prosessane, så meldingar til dei går til Altinn Melding som fallback, og ikkje til systemet i hjørne 4. Slik er det fram til sluttdatoen ([ADR 0034](adr/0034-meldingar-til-mottakarar-utan-integrasjonspunkt.md)). Verksemda tek ikkje imot meldingar over Peppol.

```mermaid
graph LR
    subgraph SEND["Sending"]
        direction TB
        s_S["System i hjørne 1"] --> s_IP["Integrasjonspunkt utan bru"]
        s_IP --> s_SR["Oppslag i Service Registry"]
        s_SR --> s_AF["Altinn Formidling"]
        s_SR -.->|"Mottakaren er ikkje registrert for dei gamle prosessane"| s_X["Altinn Melding som fallback (ADR 0034)"]
    end
    subgraph MOT["Mottak"]
        direction TB
        m_AF["Altinn Formidling"] --> m_IP["Integrasjonspunkt utan bru"]
        m_IP --> m_S["System i hjørne 4"]
        m_PEP["Peppol"] -.-x|"tek ikkje imot"| m_IP
    end
    SEND ~~~ MOT
```

### Verksemd med oppgradert integrasjonspunkt

Integrasjonspunktet vel transport for kvar melding som blir send: over Peppol når mottakaren tek imot der, og elles over Altinn Formidling. Ved mottak hentar integrasjonspunktet meldingar både frå aksesspunktet og frå Altinn Formidling.

```mermaid
graph LR
    subgraph SEND["Sending"]
        direction TB
        s_S["System i hjørne 1"] --> s_IP["Integrasjonspunkt med bru"]
        s_IP --> s_Q{"Tek mottakaren imot over Peppol? (ADR 0033)"}
        s_Q -->|Ja| s_SRL["Oppslag i SR-light"]
        s_SRL --> s_AP2["Aksesspunktet til avsendaren"]
        s_AP2 -->|Peppol| s_AP3["Aksesspunktet til mottakaren"]
        s_Q -->|Nei| s_SR["Oppslag i Service Registry"]
        s_SR --> s_AF["Altinn Formidling"]
    end
    subgraph MOT["Mottak"]
        direction TB
        m_PEP["Peppol"] --> m_AP3["Aksesspunktet til verksemda"]
        m_AP3 --> m_IP["Integrasjonspunkt med bru"]
        m_AF["Altinn Formidling"] --> m_IP
        m_IP --> m_S["System i hjørne 4"]
    end
    SEND ~~~ MOT
```

### Verksemd med oppgradert integrasjonspunkt og direkte integrasjon mot aksesspunktet

Systemet i hjørne 1 sender og tek imot direkte gjennom aksesspunktet når motparten brukar Peppol. Meldingar til og frå motpartar på Altinn Formidling går gjennom integrasjonspunktet.

```mermaid
graph LR
    subgraph SEND["Sending"]
        direction TB
        s_S["System i hjørne 1"] --> s_Q{"Tek mottakaren imot over Peppol? (ADR 0033)"}
        s_Q -->|Ja| s_SRL["Oppslag i SR-light"]
        s_SRL --> s_AP2["Aksesspunktet til avsendaren"]
        s_AP2 -->|Peppol| s_AP3["Aksesspunktet til mottakaren"]
        s_Q -->|Nei| s_IP["Integrasjonspunkt med bru"]
        s_IP --> s_SR["Oppslag i Service Registry"]
        s_SR --> s_AF["Altinn Formidling"]
    end
    subgraph MOT["Mottak"]
        direction TB
        m_PEP["Peppol"] --> m_AP3["Aksesspunktet til verksemda"]
        m_AP3 --> m_S["System i hjørne 4"]
        m_AF["Altinn Formidling"] --> m_IP["Integrasjonspunkt med bru"]
        m_IP --> m_S
    end
    SEND ~~~ MOT
```

### Verksemd utan integrasjonspunkt

Verksemda sender og tek imot over Peppol, gjennom aksesspunktet. Verksemda når ikkje motpartar som brukar Altinn Formidling og ikkje Peppol, og tek ikkje imot meldingar derifrå.

```mermaid
graph LR
    subgraph SEND["Sending"]
        direction TB
        s_S["System i hjørne 1"] --> s_Q{"Tek mottakaren imot over Peppol? (ADR 0033)"}
        s_Q -->|Ja| s_SRL["Oppslag i SR-light"]
        s_SRL --> s_AP2["Aksesspunktet til avsendaren"]
        s_AP2 -->|Peppol| s_AP3["Aksesspunktet til mottakaren"]
        s_Q -.-x|Nei| s_X["Når ikkje mottakaren"]
    end
    subgraph MOT["Mottak"]
        direction TB
        m_PEP["Peppol"] --> m_AP3["Aksesspunktet til verksemda"]
        m_AP3 --> m_S["System i hjørne 4"]
        m_AF["Altinn Formidling"] -.-x|"tek ikkje imot"| m_S
    end
    SEND ~~~ MOT
```

## DPO-ressursen brukt direkte, utan integrasjonspunkt

Ikkje alle som brukar DPO i dag, gjer det via eit integrasjonspunkt. Nokre aktørar integrerer **direkte mot DPO-ressursen i Altinn Formidling** (API-et til Altinn), utan å ha eit integrasjonspunkt i eiga drift. Migreringsløysinga over føreset derimot at brukaren har eit integrasjonspunkt å oppgradere, sidan det er der brua til Peppol blir lagd. For desse aktørane finst det ikkje noko integrasjonspunkt å oppgradere, og dei fell difor utanfor den skisserte vegen.

Korleis denne gruppa skal migrerast, må avklarast (jf. [ope spørsmål #10](07-opne-sporsmaal.md)). Aktuelle vegar:

* **Bruke ei bru mellom Peppol og Altinn Formidling** gjennom overgangen. Då når aktøren motpartane sine anten dei er på Peppol eller framleis på Altinn Formidling. Brua kan vere
  + brua i integrasjonspunktet: aktøren tek integrasjonspunktet i bruk mellombels, på linje med andre verksemder, og fasar det ut når dagens transport blir skrudd av
  + ei eiga bru: desse aktørane integrerer allereie direkte mot Altinn Formidling, og kan utvide løysinga si med eit Peppol-løp og sjølve velje veg per melding. Då må dei sjølve utvikle og vedlikehalde dobbeltløpet
* **Gå rett på eit aksesspunkt (Peppol utan Altinn)** og akseptere at motpartar som framleis må nåast via Altinn, ikkje kan nåast i migreringsperioden. Det er same avgrensing som for nye verksemder utan integrasjonspunkt ([Migreringsløysing](06a-migrering-dpo.md#Migreringsl%C3%B8ysing)).
* **Halde fram mot DPO-ressursen i Altinn Formidling inntil vidare** og gå over til Peppol når dagens transport skal skruast av. I mellomtida kan ikkje aktøren nå verksemder som har aksesspunkt utan integrasjonspunkt.

## Kven må gjere kva

Tabellen dekkjer både føresetnadene som må på plass sentralt, og sjølve migreringa hos verksemdene.

| Aktør | Oppgåve |
| --- | --- |
| **Digdir (forvaltar)** | Definere nye prosessar og dokumenttypar for meldingane over Peppol ([ADR 0033](adr/0033-val-av-transport-i-migreringsperioden.md)). Få på plass SR-light med adresse- og nøkkeloppslag ([kap. 3](03-maalarkitektur.md#Adresseoppslag), [kap. 4a](04a-kryptering.md)). Standardisere grensesnittet mot aksesspunkt. Lage ny versjon av integrasjonspunktet med bru |
| **Aksesspunktleverandør** | Tilby aksesspunkt for eGovernment som støttar meldingar opptil 1 GB ([ADR 0019](adr/0019-handtering-av-store-meldingar.md)) |
| **Verksemder** | Oppgradere integrasjonspunktet til versjonen med bru og registrere seg i ELMA for dei nye prosessane og dokumenttypane. Seinare kople fagsystemet direkte til aksesspunktet og skru av integrasjonspunktet ([Fasar og kva verksemdene må gjere](06a-migrering-dpo.md#Fasar%20og%20kva%20verksemdene%20m%C3%A5%20gjere)) |
| **Fagsystemleverandør** | Leggje til støtte for Peppol (direkte aksesspunkt-tilkopling) i fagsystemet, slik at integrasjonspunktet kan fjernast på sikt. Byggje ASiC-E og kryptere med CMS sjølve ([ADR 0025](adr/0025-felles-bibliotek-for-asic-e-og-cms.md)). Tilpasse felt ved behov |

---

|  |  |  |
| --- | --- | --- |
| [← Førre: Migreringsstrategi](06-migrering.md) | [Innhald](index.md) | [Neste: Migrering av DPV →](06b-migrering-dpv.md) |
