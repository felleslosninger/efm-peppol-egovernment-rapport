---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/03-maalarkitektur.html
ingested: 2026-11-30
sha256: 0e1ce067d4455681f79c9624bc4862ad39a4bc505d72dd56d36cb92da7e9f204
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](index.md)

|  |  |  |
| --- | --- | --- |
| [← Førre: Dagens arkitektur](02-dagens-arkitektur.md) | [Innhald](index.md) | [Neste: Sekvensdiagram for ulike brukstilfelle →](03a-meldingsflyt.md) |

# 3. Målarkitektur: Peppol firehjørnemodell

## Innhald

* [Firehjørnemodellen](03-maalarkitektur.md#Firehj%C3%B8rnemodellen)
* [Målarkitektur](03-maalarkitektur.md#M%C3%A5larkitektur)
  + [Adresseoppslag](03-maalarkitektur.md#Adresseoppslag)
    - [DPV-fallback](03-maalarkitektur.md#DPV-fallback)
      * [DPO og DPF](03-maalarkitektur.md#DPO%20og%20DPF)
      * [Vedtak til innbygger](03-maalarkitektur.md#Vedtak%20til%20innbygger)
      * [Informasjon til innbygger](03-maalarkitektur.md#Informasjon%20til%20innbygger)
  + [Nøkkeloppslag](03-maalarkitektur.md#N%C3%B8kkeloppslag)
* [Sentrale endringar](03-maalarkitektur.md#Sentrale%20endringar)
* [Hjørne 1-2 og 3-4: ikkje standardisert i Peppol (referanse-API)](03-maalarkitektur.md#Hj%C3%B8rne%201-2%20og%203-4%20ikkje%20standardisert%20i%20Peppol%20%28referanse-API%29)
* [Ansvarsdeling når integrasjonspunktet blir fjerna](03-maalarkitektur.md#Ansvarsdeling%20n%C3%A5r%20integrasjonspunktet%20blir%20fjerna)
* [Transportmodellen: AS4 og store meldingar](03-maalarkitektur.md#Transportmodellen%20AS4%20og%20store%20meldingar)

## Firehjørnemodellen

Peppol byggjer på **firehjørnemodellen**. Fagsystemet til avsendaren (hjørne 1) leverer meldinga til aksesspunktet sitt (hjørne 2). Det sender meldinga til aksesspunktet til mottakaren (hjørne 3), som leverer ho til mottakaren (hjørne 4). Aksesspunkta finn kvarandre ved å slå opp mottakaren i SML/SMP.

Peppol standardiserer transporten mellom aksesspunkta (hjørne 2↔3, med AS4) og oppslaget i SML/SMP, men ikkje kommunikasjonen mellom fagsystem og aksesspunkt (hjørne 1↔2 og hjørne 3↔4).

```mermaid
graph LR
    subgraph "Hjørne 1: Avsendar"
        FA[Fagsystem]
    end
    subgraph "Hjørne 2"
        APA[Aksesspunktet til avsendaren]
    end
    subgraph "Hjørne 3"
        APM[Aksesspunktet til mottakaren]
    end
    subgraph "Hjørne 4: Mottakar"
        FM[Fagsystem / mottaksplattform]
    end
    FA -->|"sender"| APA
    APA -->|AS4 / eDelivery| APM
    APM -->|"sender"| FM
    APA <-.->|SML-oppslag| SML[SML]
    APA <-.->|Endepunkt- og kapabilitetsoppslag| SMP[SMP]
```

## Målarkitektur

Diagrammet viser komponentane i målarkitekturen og korleis dei heng saman. [Artefact registeret](artefact-register.md) viser ansvarsområde, eigar og avhengigheiter for kvar komponent, og kva som er endra frå løysinga med integrasjonspunkt.

```mermaid
graph LR
    AV["Avsendarsystem"]
    SRL["SR-light (adresse- og nøkkeloppslag)"]
    NK["Nøkkelregister"]
    SMLSMP["SML/SMP"]
    APA["Aksesspunktet til avsendaren"]
    APM["Aksesspunktet til mottakaren"]
    KSAP["Aksesspunktet til KS"]
    KSPLATT["KS-plattform (FIKS)"]
    ALTAP["Aksesspunktet til Altinn"]
    NHNAP["Aksesspunktet til NHN"]
    NHNADP["Adapter"]
    ALTPX["Altinn Melding Proxy"]
    ALT["Altinn Melding (DPV)"]
    MV["Mottakarsystem (DPO)"]
    KOM["Kommune (DPF)"]
    NHNEPJ["Mottakar i helsenettet (DPH)"]
    AV <-.->|"leveringsveg og krypteringsnøkkel"| SRL
    SRL <-.->|nøkkeloppslag| NK
    SRL <-.->|"er mottakaren registrert?"| SMLSMP
    AV -->|melding| APA
    APA <-.->|rutingsoppslag| SMLSMP
    APA <--> APM
    APA <--> KSAP
    APA <--> ALTAP
    APA <--> NHNAP
    APM <--> MV
    KSAP <-->|internt| KSPLATT
    KSPLATT <-->|SvarInn| KOM
    ALTAP <--> ALTPX
    ALTPX <--> ALT
    NHNAP <-->|internt| NHNADP
    NHNADP <-->|MSH| NHNEPJ
```

Kvar organisasjon er knytt til eit aksesspunkt. Aksesspunkta snakkar med kvarandre over Peppol. Eit aksesspunkt kan både sende og ta imot.

### Adresseoppslag

Før ei melding kan sendast, må avsendaren vite to ting:

* kva deltakar-ID meldinga skal adresserast til (leveringsvegen)
* kva krypteringsnøkkel innhaldet skal krypterast til

Begge delar kjem frå **eitt oppslag mot SR-light**. Avsendaren oppgir mottakaren og prosessen, og SR-light svarar med leveringsveg og nøkkel. Deretter skjer rutinga mellom aksesspunkta på vanleg Peppol-vis: aksesspunktet gjer sitt eige oppslag i SML/SMP.

Finkorna adressering hos avsendaren og mottakaren er eit eige tema. Sjå [kap. 5](05-meldingsdefinisjon.md#Finkorna%20%28utvida%29%20adressering) og [ADR 0006](adr/0006-plassering-av-finkorna-adressering.md).

Oppslaget trengst av to grunnar. Leveringsvegen er ikkje alltid det eigne organisasjonsnummeret til mottakaren. Og SMP-en inneheld uansett ikkje krypteringsnøkkelen til mottakaren ([kap. 4a](04a-kryptering.md)). Kva SR-light svarar, varierer per teneste:

* **DPO** — mottakarverksemda er registrert i SMP med rett aksesspunkt. SR-light returnerer den eigne deltakar-ID-en og den eigne krypteringsnøkkelen til mottakaren.
* **DPF** — kommunen er registrert i SMP bak aksesspunktet til KS. SR-light returnerer deltakar-ID-en til kommunen, men plattformsertifikatet til KS, sidan krypteringa blir terminert hos KS ([kap. 4a](04a-kryptering.md#DPF%20til%20plattformsertifikatet%20til%20KS)).
* **DPV** — blir brukt som **fallback** når mottakaren *ikkje* er registrert i ein SMP for prosessen. SR-light returnerer då deltakar-ID-en og plattformsertifikatet til Altinn. For meldingar til innbyggjarar er Altinn ein av leveringsvegane i DPI. Då kan SR-light returnere både utskriftstenesta og Altinn, og avsendaren vel mellom dei ([DPV-fallback](03-maalarkitektur.md#DPV-fallback)).
* **DPH** — avsendaren kjenner ikkje nødvendigvis organisasjonsnummeret til mottakaren. Helsesektoren adresserer på HER-id eller fødselsnummer. SR-light returnerer deltakar-ID-en og plattformsertifikatet til NHN. Sjølve helseoppslaget blir gjort internt hos NHN ([kap. 3e](03e-dph-maalarkitektur.md#Adressering%20til%20Norsk%20helsenett)).

For DPO og DPF er oppslaget strengt teke ikkje nødvendig. Leveringsvegen er det eigne organisasjonsnummeret til mottakaren eller kommunen. Nøkkelen kunne vore henta rett frå nøkkelregisteret: eit oppslag der på organisasjonsnummer og prosess gir den eigne nøkkelen til mottakaren for DPO, og sertifikatet til KS for DPF. Poenget med å gå gjennom SR-light likevel er at avsendaren forheld seg til eitt og same oppslag uansett teneste, og slepp å vite på førehand kva teneste mottakaren kan nåast på.

#### DPV-fallback

Altinn blir brukt som fallback i to samanhengar:

* som DPV, for meldingar til verksemder som ikkje kan nåast via DPO eller DPF
* som leveringsveg i DPI, for meldingar til innbyggjarar ([kap. 6e](06e-migrering-dpi.md#Digital%20DPV))

I begge tilfella er det SR-light som vel leveringsveg ([ADR 0002](adr/0002-sr-light-som-det-eine-oppslaget-til-avsendaren.md), [ADR 0014](adr/0014-meldingar-til-innbyggjarar-altinn-fallback.md), [ADR 0035](adr/0035-prosess-og-dokumenttype-for-digital-dpv.md)).

##### DPO og DPF

Når ein mottakar ikkje kan nåast via DPO eller DPF, fell meldinga tilbake til DPV. Det fungerer fordi alle norske verksemder har ein Altinn-innboks og dermed alltid kan nåast. Ein kommune som brukar KS, er registrert i SMP med sitt eige organisasjonsnummer bak aksesspunktet til KS. Flytskjemaet viser korleis leveringsvegen blir vald:

```mermaid
graph LR
A{"Registrert i SMP for prosessen?"}
B("Til deltakar-ID-en til mottakaren: eige aksesspunkt (DPO) eller aksesspunktet til KS (DPF)")
C("DPV (Altinn)")
A -->|Ja| B
A -->|Nei| C
```

Fallbacken blir løyst i **SR-light**. Altinn er registrert i SMP med sitt eige organisasjonsnummer for mottak av dokumenttypane, og er felles mottak for alle DPV-meldingar (hjørne 4). Den faktiske mottakarverksemda blir oppgitt separat i meldinga.

Avsendaren gjer sitt vanlege oppslag mot SR-light, og SR-light avgjer om meldinga skal adresserast til det eigne aksesspunktet til mottakaren eller til Altinn. Spør avsendaren til dømes «send informasjon til fødselsnummer X» eller «send vedtak til verksemd Y», kan svaret i begge tilfella vere «krypter med dette sertifikatet og send til organisasjonsnummeret til Altinn». Avsendaren brukar svaret slik det er, og treng ingen fallback-logikk sjølv.

Løysinga krev minst mogleg av mottakarane, sidan ingen må registrere seg for å kunne nåast.

Fallbacken gjeld ikkje i tre tilfelle:

* **Når leveringa feilar.** Fallbacken gjeld når mottakaren ikkje er registrert i SMP for prosessen, ikkje når leveringa feilar ([ADR 0008](adr/0008-ingen-altinn-fallback-ved-leveringsfeil.md)).
* **For taushetsbelagt.** Taushetsbelagt skal ikkje sendast til ein mottakar eller ei plattform som ikkje kan ta imot det. Er mottakaren ikkje registrert i SMP for den taushetsbelagde prosessen, returnerer SR-light difor ikkje Altinn som leveringsveg ([ADR 0002](adr/0002-sr-light-som-det-eine-oppslaget-til-avsendaren.md), [ADR 0011](adr/0011-taushetsbelagt-eigen-prosess-i-smp.md)).
* **For mottakarar som framleis brukar Altinn Formidling.** Det gjeld under migreringa. Ei melding til dei frå ein avsendar utan integrasjonspunkt kjem ikkje fram ([kap. 6a](06a-migrering-dpo.md#Flyt%20for%20sending%20og%20mottak), [ADR 0033](adr/0033-val-av-transport-i-migreringsperioden.md)).

SR-light returnerer leveringsveg og krypteringsnøkkel i same svar, så dei to heng saman. Blir Altinn vald som leveringsveg, får avsendaren plattformsertifikatet til Altinn tilbake og krypterer til det ([kap. 4a](04a-kryptering.md#DPV%20kryptert%20til%20plattformsertifikatet%20til%20Altinn)).

Reglane ligg sentralt og blir forvalta på éin stad. Blir vilkåra for fallback justerte, gjeld endringa for alle avsendarar med ein gong, utan at nokon må oppgradere noko hos seg. Prisen er ein sentral komponent som Digdir må drifte, og som må vere tilgjengeleg når avsendaren sender.

[ADR 0002](adr/0002-sr-light-som-det-eine-oppslaget-til-avsendaren.md) viser kva andre alternativ som er vurderte.

##### Vedtak til innbygger

For vedtak til innbygger vel SR-light mellom digital postkasse, utskriftstenesta og Altinn Melding ([kap. 6e](06e-migrering-dpi.md#Digital%20DPV)). Reglane byggjer på opplysningar om reservasjon, varsling og digital postkasse frå Kontakt- og reservasjonsregisteret (KRR):

```mermaid
graph LR
A{"1 · Reservert?"}
B{"2 · Mogleg å varsle?"}
C{"3 · Har aktiv digital postkasse?"}
D("4 · a) Utskriftstenesta i Digital Post til Innbyggere b) Altinn Melding")
E("5 · Digital postkasse")
F("6 · Utskriftstenesta i Digital Post til Innbyggere")
A -->|Ja| F
A -->|Nei| B
B -->|Ja| C
B -->|Nei| F
C -->|Ja| E
C -->|Nei| D
```

Fallbacken ligg i **SR-light**, som for DPO og DPF ([ADR 0014](adr/0014-meldingar-til-innbyggjarar-altinn-fallback.md)). SR-light avgjer leveringsvegen i punkt 1–3. I punkt 4 returnerer SR-light to svar, eitt per fallback-veg. Kvart svar har sin leveringsveg og krypteringsnøkkel, og avsendaren vel mellom dei. Service Registry gjer det same i dag. Sjå [Vedtak til innbygger](https://docs.digdir.no/docs/eFormidling/Funksjonalitet/vedtak_til_innbygger) på docs.digdir.no for ei fullstendig skildring.

##### Informasjon til innbygger

For informasjon til innbygger blir det sett bort frå reservasjon og varsling. Har innbyggjaren aktiv digital postkasse, går meldinga dit. Elles vel avsendaren mellom utskriftstenesta og Altinn Melding. Altinn kontrollerer kven som får sende slike meldingar ([ADR 0015](adr/0015-informasjon-til-innbygger-overstyring-av-reservasjon.md)).

```mermaid
graph LR
A{"Har aktiv digital postkasse?"}
B("Digital postkasse")
C("a) Utskriftstenesta i Digital Post til Innbyggere b) Altinn Melding")
A -->|Ja| B
A -->|Nei| C
```

Sjå [Informasjon til innbygger](https://docs.digdir.no/docs/eFormidling/Funksjonalitet/informasjon_til_innbygger) på docs.digdir.no for ei fullstendig skildring.

### Nøkkeloppslag

Avsendaren treng **krypteringsnøkkelen** til mottakaren, og får han frå SR-light i same svar som leveringsvegen. SR-light held aldri nøklane sjølv, men hentar dei frå nøkkelregisteret. Nøkkelregisteret er CertPub, med Virksert som reserve. [ADR 0003](adr/0003-nokkeldistribusjon-utanfor-peppol.md) viser kva andre alternativ som er vurderte, og kvifor dei ikkje er valde.

## Sentrale endringar

* **Integrasjonspunktet går ut** som lokalt drifta komponent. Verksemda knyter seg til eit Peppol-aksesspunkt.
* **SML/SMP tek over ruting og kapabilitetsoppslag** mellom aksesspunkta. Aksesspunktet til mottakaren registrerer prosessane og dokumenttypane mottakaren støttar, i ELMA.
* **SR-light gir leveringsveg og krypteringsnøkkel.** SMP-modellen dekkjer *ikkje* distribusjon av krypteringsnøkkelen til mottakaren, slik Service Registry gjer i dag. Avsendaren (hjørne 1) gjer difor i tillegg eitt oppslag mot SR-light ([Adresseoppslag](03-maalarkitektur.md#Adresseoppslag), [kap. 4a](04a-kryptering.md)).
* **Finkorna adressering** utover verksemdsnivå blir løyst på meldingsnivå ([kap. 5](05-meldingsdefinisjon.md#Finkorna%20%28utvida%29%20adressering)).
* **Transporten blir standardisert til AS4** mellom aksesspunkta (hjørne 2→3).

## Hjørne 1-2 og 3-4: ikkje standardisert i Peppol (referanse-API)

Peppol standardiserer ikkje kommunikasjonen mellom fagsystem og aksesspunkt (hjørne 1↔2) eller mellom aksesspunkt og mottakar (hjørne 3↔4). Digdir utarbeider spesifikasjonen for eit referanse-API etter same mønster som DPI-API-et, og sørgjer for at minst eitt aksesspunkt tilbyr det til alle som vil bruke det. Andre aksesspunktleverandørar kan velje å tilby det same.

Referanse-API-et skal dekkje heile eGovernment, også DPI. Det eksisterande DPI-API-et blir fasa ut når alle har teke i bruk referanse-API-et ([ADR 0013](adr/0013-referanse-api-hjorne-1-2-og-3-4.md)).

Eit referanse-API gir tre gevinstar:

* Det går raskare å kome i gang.
* Digdir lagar API-et og kan difor hjelpe aksesspunktleverandørane.
* Digdir kan setje opp eit testmiljø med det same API-et som aksesspunkta tilbyr i produksjon.

**Eit slikt API finst frå før.** Digdir har **DPI-API-et** i drift: eit JSON-basert REST-API som er sikra med Maskinporten, og som blir brukt for DPI (Innbyggerpost) i dag. Sjå [DPI transportinfrastruktur](https://docs.digdir.no/dpi_nyinfrastruktur.html).

## Ansvarsdeling når integrasjonspunktet blir fjerna

### Oppgåver integrasjonspunktet handterer i dag

Integrasjonspunktet gjer meir enn å kryptere og transportere. Det er òg ein meldingsbuffer med kø, gjenutsending, deduplisering, låsing og opprydding. Tabellen viser kvar oppgåve integrasjonspunktet handterer i dag, og kvar ansvaret hamnar når det blir fasa ut. I tabellen står IP for integrasjonspunktet.

| Oppgåve | I dag (integrasjonspunkt) | Ansvar i målarkitekturen |
| --- | --- | --- |
| Innhaldskryptering (CMS/ASiC-E) | IP | Avsendar |
| Signering på meldingsnivå (JWT/CAdES) | IP | Avsendar |
| Byggje dokumentpakke + SBD/AdministrativeMessage | IP | Avsendar |
| Slå opp krypteringsnøkkelen til mottakaren | IP (mot Service Registry) | Avsendar mot SR-light |
| Lagre/utlevere krypteringsnøklar | Service Registry / Virksert | Nøkkelregister, utlevert direkte eller gjennom SR-light |
| Adresse-/kapabilitetsoppslag + tenesteval | IP (Service Registry) | SR-light (leveringsveg til avsendar) + SML/SMP (ruting mellom aksesspunkta) |
| Meldingskø | IP (lagrar meldingar lokalt til dei er leverte) | Aksesspunktet held køen og prøver på nytt ved feil |
| Deduplisering / idempotens | IP (unik meldings-ID i database) | Aksesspunktet avviser duplikat. Fagsystemet bør i tillegg tole å få same melding fleire gonger (idempotens) |
| Låsing av meldingar under behandling, så same melding ikkje blir plukka og behandla av fleire samtidig | IP (pessimistisk lås) | Aksesspunktet handterer det internt |
| Levetid og opprydding av meldingar og kvitteringar | IP (planlagd jobb) | Aksesspunktet. Kor lenge dei blir haldne tilgjengelege, blir fastsett i avtaleverk/SLA |
| Transformasjon per teneste (arkivmelding ↔ Altinn/SvarUt) | IP | Mottakarsida. Avsendaren sender ein tenestenøytral konvolutt, og plattforma gjer om til sitt eige format der det trengst, til dømes i Altinn Melding Proxy ([kap. 3c](03c-dpv-maalarkitektur.md#M%C3%A5larkitektur)) |
| Validering (SBD-struktur, XSD, mottakar i register) | IP | Avsendar + hjørne 2 ved innsending |
| Ta imot og buffre innkomande meldingar | IP (spør kjeldene jamleg) | Aksesspunktet tek imot (hjørne 3), og fagsystemet hentar via API |
| Statusvarsling til fagsystem | IP (varslar fagsystemet aktivt) | Kvitteringar og statusar frå mottakaren kjem som eigne Peppol-meldingar, som fagsystemet hentar frå aksesspunktet ([ADR 0022](adr/0022-kvitteringar-og-statusar-fra-mottakaren.md)). Aksesspunktet og kunden avtaler om og korleis aksesspunktet gir transportstatusar vidare ([ADR 0023](adr/0023-transportstatusar.md)) |
| DPV-fallback når mottakaren ikkje er i ELMA | IP (Service Registry-logikk) | **SR-light** — fallback-reglane ligg sentralt og svaret følgjer med adresseoppslaget |
| «På vegner av» | IP | Avsendar/klient. Den faktiske avsendaren blir oppgitt i meldinga, og eit Maskinporten-token viser at sendinga er delegert ([ADR 0020](adr/0020-sending-og-mottak-paa-vegner-av.md)) |

## Transportmodellen: AS4 og store meldingar

Peppol fraktar meldingar mellom aksesspunkta med **AS4** (OASIS ebMS3/AS4 over SOAP, ein del av eDelivery-rammeverket). Det er ein *push*-modell: aksesspunktet til avsendaren sender heile meldinga, med dokumentpakka som vedlegg, synkront til aksesspunktet til mottakaren, som kvitterer. Payloaden blir altså frakta som éi sending gjennom begge aksesspunkta.

Modellen er laga for relativt små forretningsdokument (typisk fakturaer). Når heile dokumentpakka må gjennom begge aksesspunkta i éi synkron overføring, kan store meldingar belaste aksesspunkta og treffe tidsavbrot. AS4 set inga fast grense for storleik, men mange aksesspunkt har i praksis grenser rundt 10 MB. Testar med eit strøymande aksesspunkt viser at meldingar opptil 1 GB går ([ADR 0019](adr/0019-handtering-av-store-meldingar.md)).

| Meldingsteneste | Maks meldingsstorleik i dag |
| --- | --- |
| DPO (eFormidlings meldingsteneste) | 1 GB (når både avsendar og mottakar er på eFormidling 2), elles 75 MB |
| DPV (Altinn Melding) | 250 MB |
| DPF (KS SvarUt/SvarInn) | 1 GB |
| DPI (Digital post innbygger) | 50 MB |
| DPH (Helse) | 18 MB |

Dagens grenser er vesentleg høgare enn det som er vanleg i Peppol.

### Faktiske meldingsstorleikar i DPO

Tal frå Altinn for meldingar sende gjennom DPO dei siste 12 månadene (per juli 2026) viser korleis volumet faktisk fordeler seg:

| Storleik | Tal på meldingar | Del | Total storleik | Snittstorleik |
| --- | --- | --- | --- | --- |
| 0–100 kB | 1 293 660 | 94,41 % | 4 247 MB | 3 442 byte |
| 100 kB–1 MB | 54 861 | 4,00 % | 16 GB | 302 kB |
| 1–10 MB | 15 112 | 1,10 % | 50 GB | 3 452 kB |
| 10–100 MB | 6 277 | 0,46 % | 186 GB | 30 MB |
| 100 MB+ | 403 | 0,03 % | 61 GB | 156 MB |

To observasjonar er relevante for avgjerda:

* **99,5 % av meldingane er under 10 MB** og går fint sjølv med dei strengaste praktiske grensene hos aksesspunktleverandørane (~10 MB).
* **Meldingar over 10 MB er få:** ca. 6 700 meldingar per år (0,49 %) er over 10 MB, og 403 av dei er over 100 MB. Likevel står dei for størsteparten av datavolumet (186 + 61 GB av totalt ~317 GB).

Aksesspunkta må difor støtte meldingar opptil 1 GB. Ekstern henting av dei største meldingane frå eit dokumentlager kan vere ei moglegheit, men vi går ikkje for det i denne omgangen ([ADR 0019](adr/0019-handtering-av-store-meldingar.md), [ADR 0037](adr/0037-eksterne-vedlegg-til-forretningsmeldinga.md)).

### Faktiske meldingsstorleikar i DPV

Tala under er frå Altinn 3 og gjeld dei to DPV-ressursane i eFormidling. Dei dekkjer omtrent åtte månader, frå 4. februar 2026 til slutten av september 2026. Den 4. februar vart integrasjonspunktet versjon 4.0.0 lansert, og med den versjonen gjekk DPV over til Altinn 3.

**Taushetsbelagt** (`eformidling-dpv-taushetsbelagt`)

| Storleik | Tal på meldingar | Del | Total storleik | Snittstorleik |
| --- | --- | --- | --- | --- |
| 0–100 kB | 13 874 | 42,18 % | 907 MB | 67 kB |
| 100 kB–1 MB | 15 486 | 47,08 % | 3 774 MB | 250 kB |
| 1–10 MB | 2 910 | 8,85 % | 7 046 MB | 2 479 kB |
| 10–100 MB | 566 | 1,72 % | 18 GB | 32 MB |
| 100 MB+ | 58 | 0,18 % | 8 160 MB | 141 MB |

**Administrasjon** (`eformidling-dpv-administrasjon`)

| Storleik | Tal på meldingar | Del | Total storleik | Snittstorleik |
| --- | --- | --- | --- | --- |
| 0–100 kB | 114 545 | 48,83 % | 6 900 MB | 62 kB |
| 100 kB–1 MB | 104 810 | 44,68 % | 22 GB | 218 kB |
| 1–10 MB | 11 829 | 5,04 % | 37 GB | 3 252 kB |
| 10–100 MB | 3 307 | 1,41 % | 77 GB | 24 MB |
| 100 MB+ | 95 | 0,04 % | 13 GB | 142 MB |

Også for DPV er storleiken uproblematisk for det store fleirtalet av meldingar. Det er dei aller største som kan krevje tilpassingar ([ADR 0019](adr/0019-handtering-av-store-meldingar.md)).

### Enhanced Peppol som norsk presedens

DFØ (norsk Peppol-myndigheit) og Bits AS har allereie etablert ein norsk, utvida Peppol-profil for ISO 20022-bankmeldingar i Payment-domenet: **«Enhanced Peppol eDelivery»**. Profilen stiller strengare krav til aksesspunkta enn standard Peppol. Tabellen viser eit utval av krava frå [«Requirements to Access Point in financial network»](https://anskaffelser.dev/payment/g1/docs/current/requirements-ap/):

| Område | Krav i Enhanced Peppol |
| --- | --- |
| Meldingsstorleik | Aksesspunkt skal handtere meldingar/payload **opptil 2 GB** |
| Tilgjengelegheit | 99,5 % oppetid, 24/7 |
| Tidsavbrot | Minimum 60 sekund |
| Leveringsforsøk | Minst 3 forsøk innan 2 timar ved feil |
| Teknisk kvittering (MDN) | Skal sendast innan 2 sekund etter mottak |
| Manglande kvittering | Avsendar startar undersøking om ingen kvittering innan 30 minutt |
| Backup/gjenoppretting | Maks 6 timars datatap |
| Handtering av hendingar | Innmelde hendingar skal svarast på innan 4 timar |

---

|  |  |  |
| --- | --- | --- |
| [← Førre: Dagens arkitektur](02-dagens-arkitektur.md) | [Innhald](index.md) | [Neste: Sekvensdiagram for ulike brukstilfelle →](03a-meldingsflyt.md) |
