---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/03-maalarkitektur.html
ingested: 2026-10-12
sha256: c62e9f622b25651e250bc9f63af98ce44f2205180982a4857de203796d6870fd
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](index.md)

|  |  |  |
| --- | --- | --- |
| [← Forrige: Dagens arkitektur](02-dagens-arkitektur.md) | [Innhold](index.md) | [Neste: Sekvensdiagram for ulike use cases →](03a-meldingsflyt.md) |

# 3. Målarkitektur: Peppol firehjørnersmodell

## Innhold

* [Firehjørnersmodellen](03-maalarkitektur.md#Firehj%C3%B8rnersmodellen)
* [Målarkitekturen](03-maalarkitektur.md#M%C3%A5larkitektur)
* [Sentrale endringer](03-maalarkitektur.md#Sentrale%20endringer)
* [Hjørne 1-2 og 3-4: ikke standardisert i Peppol (referanse-API)](03-maalarkitektur.md#Hj%C3%B8rne%201-2%20og%203-4%20ikke%20standardisert%20i%20Peppol%20%28referanse-API%29)
* [Ansvarsdeling når integrasjonspunktet fjernes](03-maalarkitektur.md#Ansvarsdeling%20n%C3%A5r%20integrasjonspunktet%20fjernes)
* [Transportmodellen: AS4 og store meldinger](03-maalarkitektur.md#Transportmodellen%20AS4%20og%20store%20meldinger)

## Firehjørnersmodellen

Peppol bygger på **firehjørnersmodellen**: avsenderens fagsystem (hjørne 1) leverer meldingen til sitt aksesspunkt (hjørne 2), som sender den til mottakerens aksesspunkt (hjørne 3), som leverer til mottakeren (hjørne 4). Aksesspunktene finner hverandre ved å slå opp mottakeren i SML/SMP.

Peppol standardiserer bare transporten mellom aksesspunktene (hjørne 2↔3, med AS4) og oppslaget i SML/SMP. Kommunikasjonen mellom fagsystem og aksesspunkt (hjørne 1↔2 og hjørne 3↔4) er ikke standardisert av Peppol.

```mermaid
graph LR
    subgraph "Hjørne 1: Avsender"
        FA[Fagsystem]
    end
    subgraph "Hjørne 2"
        APA[Avsenders aksesspunkt]
    end
    subgraph "Hjørne 3"
        APM[Mottakers aksesspunkt]
    end
    subgraph "Hjørne 4: Mottaker"
        FM[Fagsystem / mottaksplattform]
    end
    FA -->|"sender"| APA
    APA -->|AS4 / eDelivery| APM
    APM -->|"sender"| FM
    APA <-.->|SML-oppslag| SML[SML]
    APA <-.->|Endepunkt- og kapabilitetsoppslag| SMP[SMP]
```

## Målarkitektur

Diagrammet viser komponentene i målarkitekturen og hvordan de henger sammen. Tabellen under oppsummerer ansvarsområde, hvem som drifter hver komponent, og hvem som hadde ansvaret i dagens integrasjonspunkt-løsning.

```mermaid
graph LR
    AV["Avsender"]
    LIBA["ASiC-E bibliotek"]
    LIBC["Kryptering (CMS) bibliotek"]
    SRL["SR-light (adresse- og nøkkeloppslag)"]
    NK["Nøkkelregister"]
    SMLSMP["SML / SMP"]
    APA["Avsenders aksesspunkt"]
    APM["Mottakers aksesspunkt"]
    KSAP["KS' aksesspunkt"]
    KSPLATT["KS-plattform (FIKS)"]
    ALTAP["Altinns aksesspunkt"]
    NHNAP["NHN sitt aksesspunkt"]
    ALT["Altinn Melding (DPV)"]
    MV["Virksomhet (DPO)"]
    KOM["Kommune (DPF)"]
    NHNEPJ["Fastlege / EPJ (DPH)"]
    AV -->|bruker| LIBA
    AV -->|bruker| LIBC
    AV <-.->|"leveringsvei og krypteringsnøkkel"| SRL
    SRL <-.->|nøkkeloppslag| NK
    SRL <-.->|"er mottaker registrert?"| SMLSMP
    AV -->|melding| APA
    APA <-.->|rutingoppslag| SMLSMP
    APA <-->|AS4| APM
    APA <-->|AS4| KSAP
    APA <-->|AS4| ALTAP
    APA <-->|AS4| NHNAP
    APM <--> MV
    KSAP <-->|internt| KSPLATT
    KSPLATT <-->|SvarInn| KOM
    ALTAP <--> ALT
    NHNAP <-->|internt| NHNEPJ
```

Hver organisasjon har sitt eget aksesspunkt. Aksesspunktene snakker med hverandre over Peppol (AS4). Et aksesspunkt kan være både avsender og mottaker.

| Komponent | Ansvarsområde | Drift | Før (dagens løsning) |
| --- | --- | --- | --- |
| **Avsendere** | Produserer forretningsdokumentet og bygger, krypterer og signerer meldingen; slår opp adresse og mottakers krypteringsnøkkel før sending | Den enkelte avsendervirksomhet | Avsenderen leverte dokumentet til sitt integrasjonspunkt, som gjorde pakking, kryptering, signering og oppslag |
| **ASiC-E-bibliotek** | Gjenbrukbart bibliotek avsenderen kan ta i bruk for å bygge dokumentpakken (ASiC-E) | Digdir (felles klientbibliotek, jf. [åpent spm. #3](07-aapne-sporsmaal.md)) | Innebygd i integrasjonspunktet |
| **Krypteringsbibliotek (CMS)** | Gjenbrukbart bibliotek avsenderen kan ta i bruk for å kryptere dokumentpakken til mottakers krypteringsnøkkel (CMS) | Digdir (felles klientbibliotek, jf. [åpent spm. #3](07-aapne-sporsmaal.md)) | Innebygd i integrasjonspunktet |
| **Mottakere** | Tar imot, dekrypterer og validerer meldingen | Den enkelte mottakervirksomhet (eller plattform i hjørne 4) | Mottakerens integrasjonspunkt dekrypterte, validerte og leverte til fagsystemet |
| **Aksesspunktene** | AS4-transport mellom hjørne 2 og 3; slår opp ruting i SML/SMP. | Aksesspunktleverandører (kommersielle; ev. statlig/kommunal fellesavtale) | N/A |
| **SML og SMP** | Ruting og kapabilitetsoppslag mellom aksesspunktene | SML sentralt i Peppol (OpenPeppol); SMP/ELMA hos Digdir | Service Registry (Adressetjenesten) |
| **SR-light** | Avsenderens ene oppslag før sending: tar mottaker og prosess inn, og returnerer leveringsveien (hvilken deltaker-ID meldingen skal adresseres til, inkludert [DPV-fallback](03-maalarkitektur.md#DPV-fallback)) sammen med krypteringsnøkkelen innholdet skal krypteres til. Slanket videreføring av dagens Service Registry | Digdir | Service Registry (Adressetjenesten) |
| **Nøkkelregister** | Holder mottakerens krypteringsnøkkel, som SR-light henter og utleverer videre til avsenderen. SR-light holder aldri nøklene selv. Registeret er Virksert (jf. [ADR 0003](adr/0003-nokkeldistribusjon-utenfor-peppol.md)), samme mekanisme som i dag. | Virksert | Service Registry / Virksert (leverte mottakers sertifikat) |
| **KS med sitt aksesspunkt** | Hjørne 3/4 for kommunal sektor (DPF): mottak via FIKS og ruting på kommunens utgående meldinger | KS | KS SvarUt/SvarInn (FIKS) |
| **Altinns aksesspunkt** | Aksesspunkt foran Altinn Melding for DPV — AS4-transport inn til Altinn-plattformen | Digdir / Altinn | N/A |
| **Altinn Melding** | Mottaksplattform i hjørne 4 for DPV (digital post til virksomhetens Altinn-innboks) | Digdir / Altinn | Altinn Melding, nådd via integrasjonspunktet |
| **NHN med sitt aksesspunkt** | Hjørne 3/4 for helsesektoren: AS4 inn til NHN, videre via EDI 2.0 til fastlegens/helsepersonellets MSH/EPJ-system (jf. [kap. 3e](03e-dph-maalarkitektur.md)) | NHN / Digdir | NHN EDI 2.0, nådd via integrasjonspunktet |

### Adresseoppslag

Før en melding kan sendes, må avsenderen vite to ting: hvilken deltaker-ID meldingen skal adresseres til (leveringsveien), og hvilken krypteringsnøkkel innholdet skal krypteres til. Begge deler kommer fra **ett oppslag mot SR-light**, som tar mottakeren og prosessen inn og svarer med leveringsvei og nøkkel. Deretter skjer selve rutingen mellom aksesspunktene på vanlig Peppol-vis, med aksesspunktets eget SML/SMP-oppslag. (Finkornet adressering *inne hos* mottaker — avdeling/enhet — er et eget tema, jf. [kap. 5](05-meldingsdefinisjon.md#Finkornet%20%28utvidet%29%20adressering).)

Oppslaget trengs fordi leveringsveien ikke alltid er mottakerens eget organisasjonsnummer, og fordi SMP-en uansett ikke inneholder mottakerens krypteringsnøkkel (jf. [kap. 4a](04a-kryptering.md)). Hva SR-light svarer, varierer per tjeneste:

* **DPO** — mottakervirksomheten er registrert i SMP med riktig aksesspunkt. SR-light returnerer mottakerens egen deltaker-ID og mottakerens eget virksomhetssertifikat. Strengt tatt trenger ikke DPO oppslaget: leveringsveien er mottakerens eget organisasjonsnummer, og nøkkelen kunne vært hentet rett fra nøkkelregisteret. Poenget med å gå gjennom SR-light også her er at avsenderen forholder seg til ett og samme oppslag uansett tjeneste, og slipper å vite på forhånd hvilken tjeneste mottakeren nås på.
* **DPF** — kommunen er registrert i SMP bak KS’ aksesspunkt. SR-light returnerer kommunens deltaker-ID, men KS’ plattformsertifikat, siden krypteringen termineres hos KS (jf. [kap. 4a](04a-kryptering.md#DPF%20til%20KS%E2%80%99%20plattformsertifikat)). Som for DPO er ikke oppslaget strengt nødvendig: leveringsveien er kommunens eget organisasjonsnummer, og et oppslag på orgnr og prosess rett i nøkkelregisteret ville uansett gitt KS’ sertifikat.
* **DPV** — brukes som **fallback** når mottakeren *ikke* er registrert i en SMP for prosessen. SR-light returnerer da Altinns deltaker-ID og Altinns plattformsertifikat. DPV er også fallback for vedtak til innbygger, der SR-light returnerer både utskriftstjenesten og DPV, og avsenderen velger mellom dem (jf. [DPV-fallback](03-maalarkitektur.md#DPV-fallback)).
* **DPH** — avsenderen kjenner ikke nødvendigvis mottakerens organisasjonsnummer; helsesektoren adresserer på HER-id/fødselsnummer. SR-light returnerer NHNs deltaker-ID og NHNs plattformsertifikat, mens selve helseoppslaget gjøres internt hos NHN (jf. [kap. 3e](03e-dph-maalarkitektur.md#Adressering%20til%20Norsk%20Helsenett)).

#### DPV-fallback

DPV brukes som fallback i to sammenhenger: for meldinger til virksomheter som ikke kan nås via DPO eller DPF, og for vedtak til innbygger (DPI).

##### DPO og DPF

Når en mottaker ikke kan nås via DPO eller DPF, faller meldingen tilbake til DPV. Det fungerer fordi alle norske virksomheter har en Altinn-innboks og dermed alltid er nåbare. DPV blir fallback bare når sikkerhetsnivået ikke er 4:

```mermaid
graph LR
A{"Registrert i ELMA?"}
B{"Har mottaker SvarUt-adressering?"}
C{"Krever meldingen sikkerhetsnivå 4?"}
D{"Er denne prosessen blant registreringene?"}
E{"Krever meldingen sikkerhetsnivå 4?"}
F("DPF")
G("Feil: mottaker kan ikke ta imot på nivå 4")
H("DPV")
I("DPO")
J("Ingen service record")
K("DPV")
A -->|Nei| B
A -->|Ja| D
B -->|Ja| F
B -->|Nei| C
C -->|Ja| G
C -->|Nei| H
D -->|Ja| I
D -->|Nei| E
E -->|Ja| J
E -->|Nei| K
```

Fallbacken løses i **SR-light**: Altinn registreres i SMP som et universelt DPV-mottaksendepunkt (hjørne 4), mens den faktiske mottakervirksomheten angis separat i meldingen. Avsenderen gjør sitt vanlige oppslag mot SR-light, og SR-light avgjør om meldingen skal adresseres til mottakerens eget aksesspunkt eller til Altinn. Avsenderen forholder seg bare til svaret og trenger ingen fallback-logikk selv. Løsningen krever samtidig minst onboarding av mottakerne, siden ingen må registrere seg for å være nåbar.

Siden SR-light returnerer leveringsvei og krypteringsnøkkel i samme svar, henger de to tingene sammen: velges Altinn som leveringsvei, får avsenderen Altinns plattformsertifikat tilbake og krypterer til det (jf. [kap. 4a](04a-kryptering.md#DPV%20kryptert%20til%20Altinns%20plattformsertifikat)).

At reglene ligger sentralt gjør at de forvaltes ett sted. Justeres vilkårene for fallback, slår det igjennom for alle avsendere umiddelbart, uten at noen må oppgradere noe hos seg. Prisen er en sentral komponent Digdir må drifte, og som må være tilgjengelig når avsenderen sender.

**Andre vurderte alternativer**

* **Avsenderstyrt fallback med referansebibliotek.** Avsenderen gjør selv reachability-oppslaget i SML/SMP og adresserer til mottakeren hvis den er registrert, ellers til Altinn. For at ikke hver fagsystemleverandør skal implementere logikken på nytt, tilbys et referansebibliotek på linje med de øvrige klientbibliotekene. *Fordel:* ingen sentral komponent i sendeveien. *Svakhet:* fallback-reglene blir spredt ut i like mange installasjoner som det finnes avsendere, og biblioteket må holdes oppdatert hos hver enkelt. Endres reglene, må alle oppgradere, og i praksis er det lett å glemme. Det er enklere å ha logikken ett sted.
* **Aksesspunktstyrt fallback.** Altinn er registrert som universelt DPV-endepunkt, men rutevalget gjøres i aksesspunktet (hjørne 2): fagsystemet sender én melding, og aksesspunktet slår opp i SMP og ruter til mottakeren hvis registrert, ellers til Altinn. *Fordel:* fagsystemet slipper fallback-logikk. *Svakhet:* siden DPV krypteres til Altinns plattformsertifikat, må avsenderen kryptere til Altinns nøkkel før aksesspunktet ruter, og da kan ikke fallback-valget ligge i aksesspunktet. Fungerer heller ikke for sikkerhetsnivå 4, som ikke skal degraderes til DPV.
* **Obligatorisk registrering i SMP, ingen fallback.** Alle virksomheter må være registrert i SMP med minst én basis-mottakskapabilitet, holdt løpende à jour via automatisk registrering (f.eks. mot Enhetsregisteret). *Fordel:* renest Peppol, vanlig oppslag treffer alltid. *Svakhet:* tyngst å innføre og forvalte; nivå-4-innhold krever prosess-spesifikk registrering, ikke den generiske basis-registreringen.

**Sikkerhetsnivå må bevares.** Dagens regel om at nivå 4 ikke degraderes til DPV må videreføres: innhold som krever sterk autentisering skal ikke falle tilbake til en kanal som ikke kan garantere det. DPV krypteres til Altinns plattformsertifikat i Peppol-modellen (jf. [kap. 4a](04a-kryptering.md#DPV%20kryptert%20til%20Altinns%20plattformsertifikat)), men autentiseringsnivå-kravet må uansett respekteres før DPV-fallback velges.

##### DPI: Vedtak til innbygger

Vedtak til innbygger har Altinn Digital Post (DPV) som fallback. Reglene bygger på opplysninger om reservasjon, varsling og digital postkasse fra Kontakt- og reservasjonsregisteret (KRR):

```mermaid
graph LR
A{"1 · Reservert?"}
B{"2 · Mulig å varsle?"}
C{"3 · Har valgt digital postkasse?"}
D("4 · a) Utskriftstjenesten i Digital Post til Innbyggere b) Altinn Digital Post")
E("5 · Digital Postkasse")
F("6 · Utskriftstjenesten i Digital Post til Innbyggere")
A -->|Ja| F
A -->|Nei| B
B -->|Ja| C
B -->|Nei| F
C -->|Ja| E
C -->|Nei| D
```

Fallbacken ligger i **SR-light**, som for DPO og DPF ([ADR 0014](adr/0014-vedtak-til-innbygger-altinn-fallback.md)). SR-light avgjør leveringsveien i punkt 1–3. I punkt 4 returnerer SR-light to svar, ett per fallback-vei, hver med sin leveringsvei og krypteringsnøkkel, og avsenderen velger mellom dem. Dette er en videreføring av dagens oppførsel i Service Registry. Se [Vedtak til innbygger](https://docs.digdir.no/docs/eFormidling/Funksjonalitet/vedtak_til_innbygger) på docs.digdir.no for en fullstendig beskrivelse.

### Nøkkeloppslag

Avsenderen trenger mottakerens **krypteringsnøkkel**, og får den fra SR-light i samme svar som leveringsveien. SR-light holder aldri nøklene selv, men henter dem fra Virksert, nøkkelregisteret ([ADR 0003](adr/0003-nokkeldistribusjon-utenfor-peppol.md)). Alternativene som ble vurdert før valget, er beskrevet i [kap. 4a](04a-kryptering.md).

## Sentrale endringer

* **Integrasjonspunktet utgår** som lokalt driftet komponent. Virksomheten knytter seg til et Peppol-aksesspunkt.
* **SML/SMP overtar ruting og kapabilitetsoppslag** mellom aksesspunktene. Mottakers støttede prosesser og dokumenttyper registreres i ELMA av mottakers aksesspunkt. Merk: SMP-modellen dekker *ikke* distribusjon av mottakers krypteringsnøkkel slik Service Registry gjør i dag, så hjørne 1 gjør i tillegg ett oppslag mot **SR-light**, som returnerer både leveringsvei og krypteringsnøkkel (se [Adresseoppslag](03-maalarkitektur.md#Adresseoppslag) og [kapittel 4a](04a-kryptering.md)). Finkornet adressering utover virksomhetsnivå løses på meldingsnivå (se [kapittel 5](05-meldingsdefinisjon.md#Finkornet%20%28utvidet%29%20adressering)).
* **Transporten standardiseres til AS4** mellom aksesspunktene (hjørne 2→3).

## Hjørne 1-2 og 3-4: ikke standardisert i Peppol (referanse-API)

Peppol-spesifikasjonene standardiserer kun transporten mellom aksesspunktene (hjørne 2↔3, AS4/eDelivery). Kommunikasjonen mellom fagsystem og aksesspunkt (hjørne 1↔2) og mellom aksesspunkt og mottaker (hjørne 3↔4) er ikke standardisert i Peppol. Digdir lager et referanse-API aksesspunktleverandørene kan implementere, etter samme mønster som DPI-API-et (jf. [ADR 0013](adr/0013-referanse-api-hjorne-1-2-og-3-4.md)).

Gevinsten ved et referanse-API er at det gir raskere onboarding, at Digdir — som lager API-et — kan bistå aksesspunktleverandørene, og at Digdir setter opp et testmiljø der API-et er identisk med det som brukes mellom aksesspunktene som har tatt det i bruk.

**Eksisterende presedens:** Digdir har allerede et slikt REST-grensesnitt i drift — **DPI-API-et**: et JSON-basert REST-API sikret med Maskinporten, som brukes for DPI (Innbyggerpost) i dag. Se [DPI transportinfrastruktur](https://docs.digdir.no/dpi_nyinfrastruktur.html).

## Ansvarsdeling når integrasjonspunktet fjernes

### Oppgaver integrasjonspunktet håndterer i dag

Integrasjonspunktet er mer enn kryptering og transport — det er også en meldingsbuffer med kø, gjenutsending, deduplisering, låsing og opprydding. Tabellen viser hver oppgave det håndterer i dag, og hvor ansvaret havner når integrasjonspunktet fases ut.

| Oppgave | I dag (integrasjonspunkt) | Ansvar i målmodellen |
| --- | --- | --- |
| Innholdskryptering (CMS/ASiC-E) | IP | Avsender (klientbibliotek) |
| Signering på meldingsnivå (JWT/CAdES) | IP | Avsender |
| Bygge dokumentpakke + SBD/AdministrativeMessage | IP | Avsender |
| Slå opp mottakers krypteringsnøkkel | IP (mot Service Registry) | Avsender mot SR-light |
| Lagre/utlevere krypteringsnøkler | Service Registry / Virksert | Nøkkelregister, utlevert direkte eller gjennom SR-light |
| Adresse-/kapabilitetsoppslag + tjenestevalg | IP (Service Registry) | SR-light (leveringsvei til avsender) + SML/SMP (ruting mellom aksesspunktene) |
| Meldingskø | IP (lagrer meldinger lokalt til de er levert) | Aksesspunktet holder køen og prøver på nytt ved feil; fagsystemet spør om status (jf. [#9](07-aapne-sporsmaal.md)) |
| Deduplisering / idempotens | IP (unik meldings-ID i database) | Aksesspunktet avviser duplikater; fagsystemet bør i tillegg være idempotent |
| Låsing av meldinger under behandling (så samme melding ikke plukkes og behandles av flere samtidig) | IP (pessimistisk lås) | Aksesspunktet håndterer det internt |
| Levetid og opprydding av meldinger og kvitteringer | IP (schedulert jobb) | Aksesspunktet; hvor lenge de holdes tilgjengelig fastsettes i avtaleverk/SLA |
| Transformasjon per tjeneste (arkivmelding ↔ Altinn/SvarUt) | IP | Utgår (tjenestenøytral wrapper) |
| Validering (SBD-struktur, XSD, mottaker i register) | IP | Avsender + hjørne 2 ved innsending |
| Motta og buffre innkommende meldinger | IP (poller kilder) | Aksesspunkt mottar (hjørne 3); fagsystem henter via API |
| Statusvarsling til fagsystem | IP (varsler fagsystemet aktivt) | Fagsystemet henter status selv (poll); noen aksesspunkt kan i tillegg tilby aktiv varsling |
| DPV-fallback når mottaker ikke er i ELMA | IP (Service Registry-logikk) | **SR-light** — fallback-reglene ligger sentralt og svaret følger med adresseoppslaget |
| «På vegne av» | IP | Avsender/klient; den faktiske avsenderen angis i det signerte meldingshodet (jf. [#5](07-aapne-sporsmaal.md)) |

## Transportmodellen: AS4 og store meldinger

Peppol frakter meldinger mellom aksesspunktene med **AS4** (OASIS ebMS3/AS4 over SOAP, en del av eDelivery-rammeverket). Det er en *push*-modell: avsenders aksesspunkt sender hele meldingen, med dokumentpakken som vedlegg, synkront til mottakers aksesspunkt som kvitterer. Nyttelasten fraktes altså som én forsendelse gjennom begge aksesspunktene.

Modellen er laget for relativt små forretningsdokumenter (typisk fakturaer). Når hele dokumentpakken må gjennom begge aksesspunktene i én synkron overføring, blir store meldinger en svakhet. De belaster minne og båndbredde hos aksesspunktene og treffer lett tidsavbrudd og størrelsesgrenser. AS4 har ingen innebygd mekanisme for strømming eller oppstykking av store filer, så størrelsen begrenses i praksis av hva aksesspunktene tåler.

| Meldingstjeneste | Maks meldingsstørrelse i dag |
| --- | --- |
| DPO (eFormidlings meldingstjeneste) | 1 GB (når både avsender og mottaker er på eFormidling 2), ellers 75 MB |
| DPV (Altinn Digital Post) | 250 MB |
| DPF (KS SvarUt/SvarInn) | 1 GB |
| DPI (Digital post innbygger) | 50 MB |
| DPH (Helse) | 18 MB |

Dagens grenser er vesentlig høyere enn det som er vanlig i Peppol.

### Faktiske meldingsstørrelser i DPO

Tall fra Altinn for meldinger sendt gjennom DPO de siste 12 månedene (per juli 2026) viser hvordan volumet faktisk fordeler seg:

| Størrelse | Antall meldinger | Andel | Total størrelse | Snittstørrelse |
| --- | --- | --- | --- | --- |
| 0–100 kB | 1 293 660 | 94,41 % | 4 247 MB | 3 442 byte |
| 100 kB–1 MB | 54 861 | 4,00 % | 16 GB | 302 kB |
| 1–10 MB | 15 112 | 1,10 % | 50 GB | 3 452 kB |
| 10–100 MB | 6 277 | 0,46 % | 186 GB | 30 MB |
| 100 MB+ | 403 | 0,03 % | 61 GB | 156 MB |

To observasjoner er relevante for veivalget (jf. [åpent spørsmål #7](07-aapne-sporsmaal.md)):

* **99,5 % av meldingene er under 10 MB** og går fint selv med de strengeste praktiske grensene hos aksesspunktleverandørene (~10 MB).
* **Halen finnes, men er liten:** ca. 6 700 meldinger per år (0,49 %) er over 10 MB, og 403 av dem er over 100 MB. Halen står samtidig for brorparten av datavolumet (186 + 61 GB av totalt ~317 GB). Disse meldingene krever Enhanced Peppol-krav i avtaleverket, chunking eller ekstern dokumentlagring.

### Faktiske meldingsstørrelser i DPV

Tallene under er fra Altinn 3 og gjelder de to DPV-ressursene i eFormidling. De dekker perioden fra integrasjonspunktet versjon 4.0.0, som tok DPV over på Altinn 3, ble lansert 4. februar 2026, til slutten av september 2026, altså omtrent åtte måneder:

**Taushetsbelagt** (`eformidling-dpv-taushetsbelagt`)

| Størrelse | Antall meldinger | Andel | Total størrelse | Snittstørrelse |
| --- | --- | --- | --- | --- |
| 0–100 kB | 13 874 | 42,18 % | 907 MB | 67 kB |
| 100 kB–1 MB | 15 486 | 47,08 % | 3 774 MB | 250 kB |
| 1–10 MB | 2 910 | 8,85 % | 7 046 MB | 2 479 kB |
| 10–100 MB | 566 | 1,72 % | 18 GB | 32 MB |
| 100 MB+ | 58 | 0,18 % | 8 160 MB | 141 MB |

**Administrasjon** (`eformidling-dpv-administrasjon`)

| Størrelse | Antall meldinger | Andel | Total størrelse | Snittstørrelse |
| --- | --- | --- | --- | --- |
| 0–100 kB | 114 545 | 48,83 % | 6 900 MB | 62 kB |
| 100 kB–1 MB | 104 810 | 44,68 % | 22 GB | 218 kB |
| 1–10 MB | 11 829 | 5,04 % | 37 GB | 3 252 kB |
| 10–100 MB | 3 307 | 1,41 % | 77 GB | 24 MB |
| 100 MB+ | 95 | 0,04 % | 13 GB | 142 MB |

Også for DPV er størrelsen uproblematisk for det store flertallet av meldinger; kun de aller største kan kreve tilpasninger (jf. åpent spørsmål #7).

### Enhanced Peppol som norsk presedens

DFØ (norsk Peppol-myndighet) og Bits AS har allerede etablert en **norsk, utvidet Peppol-profil — «Enhanced Peppol eDelivery»** — for ISO 20022-bankmeldinger i Payment-domenet. Den stiller strengere krav til aksesspunktene enn standard Peppol. Et utvalg av kravene fra [«Requirements to Access Point in financial network»](https://anskaffelser.dev/payment/g1/docs/current/requirements-ap/):

| Område | Krav i Enhanced Peppol |
| --- | --- |
| Meldingsstørrelse | Aksesspunkt skal håndtere meldinger/payload **opptil 2 GB** |
| Tilgjengelighet | 99,5 % oppetid, 24/7 |
| Timeout | Minimum 60 sekunder |
| Leveringsforsøk | Minst 3 forsøk innen 2 timer ved feil |
| Teknisk kvittering (MDN) | Skal sendes innen 2 sekunder etter mottak |
| Manglende kvittering | Avsender starter undersøkelse om ingen kvittering innen 30 minutter |
| Backup/gjenoppretting | Maks 6 timers datatap |
| Hendelseshåndtering | Innmeldte hendelser skal besvares innen 4 timer |

For eGovernment kan tilsvarende krav til aksesspunktene om meldingsstørrelse være aktuelle, men dette er ikke avklart (jf. [åpent spørsmål #7](07-aapne-sporsmaal.md)).

---

|  |  |  |
| --- | --- | --- |
| [← Forrige: Dagens arkitektur](02-dagens-arkitektur.md) | [Innhold](index.md) | [Neste: Sekvensdiagram for ulike use cases →](03a-meldingsflyt.md) |
