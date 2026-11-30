---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/ordliste.html
ingested: 2026-11-30
sha256: 8ff8e5e74ecfaa42273628012369dbf95dfc0c6a3cf654b39d37b531c7c6bfb5
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](index.md)

[← Innhald](index.md)

# Ordliste

Ordlista forklarer forkortingane og omgrepa som går att i utkastet. Forklaringane er korte. Kapitla og ADR-ane det er vist til, har detaljane.

## Innhald

* [Forkortingar](ordliste.md#Forkortingar)
* [Omgrep](ordliste.md#Omgrep)
  + [Peppol](ordliste.md#Peppol)
  + [Tenester og plattformer](ordliste.md#Tenester%20og%20plattformer)
  + [Oppslag og adressering](ordliste.md#Oppslag%20og%20adressering)
  + [Melding og format](ordliste.md#Melding%20og%20format)
  + [Sikkerheit](ordliste.md#Sikkerheit)
  + [Migrering](ordliste.md#Migrering)

## Forkortingar

| Forkorting | Forklaring | Les meir |
| --- | --- | --- |
| **ADR** | Architecture Decision Record. Ei arkitekturavgjerd på éi side, med alternativa som vart vurderte, og grunngivinga. | [ADR-oversikta](adr/index.md) |
| **AP** | Aksesspunkt. Forkortinga står i tabellar og figurar. | [Kap. 3](03-maalarkitektur.md#Firehj%C3%B8rnemodellen) |
| **AR** | Adresseregisteret. Registeret til Norsk helsenett over dei som kan ta imot helsemeldingar. HER-id-ar blir slått opp her. | [Kap. 3e](03e-dph-maalarkitektur.md#Adressering%20til%20Norsk%20helsenett) |
| **AS4** | Protokollen aksesspunkta brukar seg imellom i Peppol (hjørne 2 og 3). | [Kap. 3](03-maalarkitektur.md#Transportmodellen%20AS4%20og%20store%20meldingar) |
| **ASiC-E** | Associated Signature Containers, Extended. Formatet på dokumentpakka: ein container med forretningsmeldinga, vedlegga og signaturane. | [ADR 0027](adr/0027-asic-e-som-dokumentpakke.md) |
| **BLR** | Business level response. Kvittering eller status på forretningsnivå, som mottakaren i hjørne 4 sender tilbake til avsendaren som ei eiga Peppol-melding. | [ADR 0022](adr/0022-kvitteringar-og-statusar-fra-mottakaren.md), [kap. 5a](05a-kvitteringar-og-statusar.md) |
| **CAdES** | CMS Advanced Electronic Signatures. Signaturformat. Forretningsmeldinga og vedlegga i ASiC-E-containeren er signerte med CAdES i dag. | [ADR 0027](adr/0027-asic-e-som-dokumentpakke.md) |
| **CMS** | Cryptographic Message Syntax. Formatet for ende-til-ende-kryptering. ASiC-E-containeren blir lagd i ein CMS-konvolutt når meldinga blir kryptert. | [ADR 0028](adr/0028-cms-for-ende-til-ende-kryptering.md) |
| **DFØ** | Direktoratet for forvaltning og økonomistyring. Norsk Peppol-myndigheit. |  |
| **Digdir** | Digitaliseringsdirektoratet. Driftar mellom anna eFormidling, Altinn og Maskinporten. |  |
| **DPF** | Meldingar til kommunar gjennom KS SvarUt og SvarInn (FIKS). | [Kap. 1](01-bakgrunn.md#Bakgrunn), [kap. 6c](06c-migrering-dpf.md) |
| **DPH** | Helsemeldingar til fastlegar og helsepersonell gjennom Norsk helsenett. Ny teneste i beta. | [Kap. 3e](03e-dph-maalarkitektur.md), [kap. 6d](06d-migrering-dph.md) |
| **DPI** | Digital post til innbyggere. Meldinga blir levert til ein digital postkasse eller send som brev. DPI er på Peppol frå før. | [Kap. 6e](06e-migrering-dpi.md) |
| **DPO** | Meldingstenesta i eFormidling for digital post til offentlege verksemder. Går over Altinn Formidling i dag. | [Kap. 1](01-bakgrunn.md#Bakgrunn), [kap. 6a](06a-migrering-dpo.md) |
| **DPoP** | Demonstrating Proof of Possession. Bind eit token til nøkkelen til avsendaren, slik at andre ikkje kan bruke tokenet. | [ADR 0017](adr/0017-avgrense-misbruk-av-maskinporten-token-i-meldingshovudet.md) |
| **DPV** | Digital post til verksemder, levert til innboksen i Altinn med Altinn Melding. | [Kap. 3c](03c-dpv-maalarkitektur.md), [kap. 6b](06b-migrering-dpv.md) |
| **EDI 2.0** | NHN EDI 2.0 er meldingsutvekslinga i helsenettet som DPH brukar i dag. | [Kap. 6d](06d-migrering-dph.md#Dagens%20transport) |
| **ELMA** | Elektronisk mottakeradresseregister. SMP-en Digdir driftar for norske mottakarar i Peppol. | [Kap. 6](06-migrering.md#F%C3%B8resetnader) |
| **EPJ** | Elektronisk pasientjournal. Fagsystemet hos fastlegen eller helsepersonellet som tek imot helsemeldinga. | [Kap. 6d](06d-migrering-dph.md) |
| **FIKS** | Plattforma til KS. Tenestene SvarUt og SvarInn sender og tek imot meldingar for kommunane. | [Kap. 6c](06c-migrering-dpf.md) |
| **FLR** | Fastlegeregisteret. Viser kven som er fastlegen til ein innbyggjar. | [Kap. 3e](03e-dph-maalarkitektur.md#Adressering%20til%20Norsk%20helsenett) |
| **FREG** | Folkeregisteret. Namnet til pasienten blir henta herfrå. | [Kap. 3e](03e-dph-maalarkitektur.md#Transport%20inn%20i%20helsenettet) |
| **HER-id** | Identifikatoren til ein mottakar i Adresseregisteret, til dømes ein fastlege eller eit legekontor. | [Kap. 3e](03e-dph-maalarkitektur.md#Adressering%20til%20Norsk%20helsenett) |
| **IP** | Integrasjonspunkt. Forkortinga står i tabellar og figurar. | [Kap. 2](02-dagens-arkitektur.md) |
| **JWT** | JSON Web Token. Formatet på det signerte meldingshovudet. | [Kap. 4b](04b-integritet.md#Signert%20meldingshovud%20%28JWT%29) |
| **KRR** | Kontakt- og reservasjonsregisteret. Viser om ein innbyggjar har reservert seg mot digital post, kan varslast og har ein aktiv digital postkasse. | [Kap. 3](03-maalarkitektur.md#Vedtak%20til%20innbygger) |
| **KS** | Organisasjonen til kommunesektoren. Driftar FIKS. | [Kap. 6c](06c-migrering-dpf.md) |
| **MDN** | Message Disposition Notification. Teknisk kvittering på protokollnivå, som aksesspunktet til mottakaren sender når meldinga er overført. Ein transportstatus mellom aksesspunkta. MDN høyrer strengt teke til AS2. I praksis blir ordet likevel brukt av og til, uformelt eller i integrasjonsplattformer, om kvitteringar i AS2- og AS4-flytar, til dømes i Peppol. | [ADR 0023](adr/0023-transportstatusar.md), [kap. 3](03-maalarkitektur.md#Enhanced%20Peppol%20som%20norsk%20presedens) |
| **ML-KEM** | Module-Lattice-Based Key-Encapsulation Mechanism. Post-kvantesikker algoritme som vernar eingongsnøkkelen i CMS. | [ADR 0016](adr/0016-post-kvantesikker-ende-til-ende-kryptering.md) |
| **MLS** | Message Level Status. Transportstatus mellom aksesspunkta i Peppol. I ADR 0026 og ADR 0028 står MLS for noko anna: Messaging Layer Security, som er ein krypteringsprotokoll. | [Kap. 5a](05a-kvitteringar-og-statusar.md), [ADR 0023](adr/0023-transportstatusar.md) |
| **MSH** | Message Service Handler. Meldingstenesta hos mottakaren i helsenettet, som leverer helsemeldinga til EPJ-systemet. | [Kap. 3e](03e-dph-maalarkitektur.md#Transport%20inn%20i%20helsenettet) |
| **NHN** | Norsk helsenett. Driftar helsenettet og er plattforma i hjørne 4 for DPH. | [Kap. 3e](03e-dph-maalarkitektur.md) |
| **PQC** | Post-kvantesikker kryptering. Kryptering som toler åtak frå kvantedatamaskiner. | [Kap. 4a](04a-kryptering.md#Post-kvantesikker%20kryptering%20%28PQC%29) |
| **RSA-OAEP** | Algoritmen som vernar eingongsnøkkelen i dag. ML-KEM tek over. | [ADR 0016](adr/0016-post-kvantesikker-ende-til-ende-kryptering.md) |
| **SBD** og **SBDH** | Standard Business Document og Standard Business Document Header. Peppol fraktar meldinga som eit SBD: eit rutingshovud (SBDH) med avsendar, mottakar, dokumenttype og prosess, og éin payload. | [Kap. 5](05-meldingsdefinisjon.md#F%C3%B8resl%C3%A5tt%20meldingsstruktur) |
| **SML** | Service Metadata Locator. Viser kva SMP ein mottakar er registrert i. | [Kap. 3](03-maalarkitektur.md#Firehj%C3%B8rnemodellen) |
| **SMP** | Service Metadata Publisher. Registeret der mottakaren står med aksesspunkt, prosessar og dokumenttypar. | [Kap. 3](03-maalarkitektur.md#Firehj%C3%B8rnemodellen) |

## Omgrep

### Peppol

| Omgrep | Forklaring | Les meir |
| --- | --- | --- |
| **Peppol** | Internasjonalt nettverk for utveksling av elektroniske dokument mellom verksemder. Verksemdene er knytte til nettverket gjennom aksesspunkt. | [Kap. 3](03-maalarkitektur.md) |
| **eGovernment** | Peppol eGovernment er domenet i Peppol for meldingar i offentleg sektor. DPI er der frå før. Utkastet skildrar korleis dei andre meldingstenestene kan flyttast dit. | [Kap. 1](01-bakgrunn.md) |
| **Firehjørnemodellen** | Modellen Peppol byggjer på. Hjørne 1 er fagsystemet til avsendaren. Hjørne 2 er aksesspunktet til avsendaren. Hjørne 3 er aksesspunktet til mottakaren. Hjørne 4 er mottakaren. | [Kap. 3](03-maalarkitektur.md#Firehj%C3%B8rnemodellen) |
| **Aksesspunkt** | Tenesta som sender og tek imot meldingar over Peppol for ei verksemd. Kvar verksemd er knytt til eit aksesspunkt. | [Kap. 3](03-maalarkitektur.md#Firehj%C3%B8rnemodellen) |
| **Deltakar-ID** | Adressa til ein avsendar eller mottakar i Peppol. For norske verksemder er det organisasjonsnummeret. | [Kap. 5](05-meldingsdefinisjon.md#Finkorna%20%28utvida%29%20adressering) |
| **Prosess** | Ei meldingsutveksling mottakaren kan ta del i, til dømes saksbehandling. Mottakaren registrerer prosessane sine i SMP. | [Kap. 5](05-meldingsdefinisjon.md#Prosess-%20og%20dokumenttypeidentifikatorar) |
| **Dokumenttype** | Kva slags melding som blir send innanfor ein prosess. | [Kap. 5](05-meldingsdefinisjon.md#Prosess-%20og%20dokumenttypeidentifikatorar) |
| **Kapabilitet** | Det ein mottakar har registrert at han kan ta imot: prosessar og dokumenttypar. | [Kap. 3](03-maalarkitektur.md#Firehj%C3%B8rnemodellen) |
| **Transportstatus** | Seier kvar meldinga er på vegen frå avsendaren til mottakaren. Transportstatusane blir verande mellom aksesspunkta. | [Kap. 5a](05a-kvitteringar-og-statusar.md), [ADR 0023](adr/0023-transportstatusar.md) |
| **Payment-domenet** | Domenet i Peppol for betalingsmeldingar. CertPub kjem derfrå. | [ADR 0003](adr/0003-nokkeldistribusjon-utanfor-peppol.md) |
| **Enhanced Peppol** | Norsk, utvida Peppol-profil frå Payment-domenet. Krev mellom anna at aksesspunkta handterer meldingar opptil 2 GB. | [Kap. 3](03-maalarkitektur.md#Transportmodellen%20AS4%20og%20store%20meldingar) |

### Tenester og plattformer

| Omgrep | Forklaring | Les meir |
| --- | --- | --- |
| **eFormidling** | Løysinga til Digdir for meldingsutveksling i offentleg sektor. Verksemdene brukar ho gjennom integrasjonspunktet i dag. | [Kap. 2](02-dagens-arkitektur.md) |
| **Meldingstenestene** | Samlenamnet på tenestene i eFormidling: DPO, DPV, DPF, DPI og DPH. | [Kap. 1](01-bakgrunn.md#Bakgrunn) |
| **Integrasjonspunktet** | Programvare kvar verksemd driftar sjølv i dag. Integrasjonspunktet slår opp mottakaren i Service Registry og rutar meldinga til rett transport. Aksesspunkt tek over. | [Kap. 2](02-dagens-arkitektur.md) |
| **Løysinga med integrasjonspunkt** | Dagens løysing, der meldingane går gjennom integrasjonspunktet og ikkje over Peppol. | [Kap. 2](02-dagens-arkitektur.md) |
| **Målarkitekturen** | Løysinga utkastet føreslår, der meldingane går over Peppol. | [Kap. 3](03-maalarkitektur.md#M%C3%A5larkitektur) |
| **Service Registry** | Oppslagstenesta i løysinga med integrasjonspunkt. Service Registry avgjer kva meldingsteneste meldinga blir ruta til, og utleverer krypteringsnøkkelen til mottakaren. | [Kap. 2](02-dagens-arkitektur.md) |
| **Fagsystem** | Systemet hos avsendaren eller mottakaren som lagar eller behandlar meldinga, til dømes eit sak- og arkivsystem. | [Kap. 3](03-maalarkitektur.md#Firehj%C3%B8rnemodellen) |
| **Plattform** | Ein mottakar i hjørne 4 som tek imot for andre og leverer vidare i sin eigen kanal. Plattformene er Altinn, KS og Norsk helsenett. Vi skriv òg «mottaksplattform». | [ADR 0004](adr/0004-kryptering-til-sertifikatet-til-plattforma.md) |
| **Altinn Formidling** | Tenesta i Altinn som fraktar DPO-meldingar i dag. | [Kap. 6a](06a-migrering-dpo.md) |
| **Altinn Melding** | Tenesta i Altinn som leverer meldingar til innboksen. Blir brukt for DPV. | [Kap. 3c](03c-dpv-maalarkitektur.md) |
| **DPV Proxy** | Tenesta mellom integrasjonspunktet og Altinn Melding i dag. DPV Proxy autoriserer verksemda og sender førespurnaden vidare. | [Kap. 3c](03c-dpv-maalarkitektur.md#L%C3%B8ysing%20med%20integrasjonspunkt) |
| **Altinn Melding Proxy** | Komponenten etter aksesspunktet til Altinn i målarkitekturen. Proxyen dekrypterer, kontrollerer tilgangen, gjer om meldinga og leverer ho til Altinn Melding. | [Kap. 3c](03c-dpv-maalarkitektur.md#M%C3%A5larkitektur) |
| **Digital DPV** | Digital post til innbyggjarar som blir levert til innboksen i Altinn, og ikkje til ein digital postkasse. Digital DPV blir migrert inn i DPI. | [Kap. 6e](06e-migrering-dpi.md#Digital%20DPV) |
| **Vedtak til innbygger** | Måte å sende til innbyggjarar på i eFormidling. Reservasjonen mot digital post blir respektert. | [Kap. 3](03-maalarkitektur.md#Vedtak%20til%20innbygger), [ADR 0014](adr/0014-meldingar-til-innbyggjarar-altinn-fallback.md) |
| **Informasjon til innbygger** | Måte å sende til innbyggjarar på i eFormidling. Meldinga overstyrer reservasjonen mot digital post, så avsendaren må ha eit eige scope. | [Kap. 3](03-maalarkitektur.md#Informasjon%20til%20innbygger), [ADR 0015](adr/0015-informasjon-til-innbygger-overstyring-av-reservasjon.md) |
| **Digital postkasse** | Postkassa innbyggjaren har valt hos ein postkasseleverandør for digital post frå det offentlege. | [Kap. 6e](06e-migrering-dpi.md) |
| **Utskriftstenesta** | Tenesta i DPI som skriv ut meldinga og sender ho som brev. | [Kap. 6e](06e-migrering-dpi.md) |
| **Helsenettet** | Nettet Norsk helsenett driftar for meldingsutveksling i helsesektoren. | [Kap. 3e](03e-dph-maalarkitektur.md) |
| **Adapteren** | Komponenten etter aksesspunktet til NHN i målarkitekturen, eigd av NHN. Adapteren verifiserer og dekrypterer meldinga, slår opp i helseregistera og sender meldinga vidare i helsenettet. | [Kap. 3e](03e-dph-maalarkitektur.md#Transport%20inn%20i%20helsenettet) |
| **NHN-Adapter** | Komponenten hos Digdir som koplar integrasjonspunktet til helsenettet i dag. | [Kap. 6d](06d-migrering-dph.md#Dagens%20transport) |
| **Referanse-API** | API mellom fagsystem og aksesspunkt, altså mellom hjørne 1 og 2 og mellom hjørne 3 og 4. Digdir lagar spesifikasjonen, og minst eitt aksesspunkt tilbyr API-et. | [Kap. 3](03-maalarkitektur.md#Hj%C3%B8rne%201-2%20og%203-4%20ikkje%20standardisert%20i%20Peppol%20%28referanse-API%29), [ADR 0013](adr/0013-referanse-api-hjorne-1-2-og-3-4.md) |
| **DPI-API-et** | Dagens API mot aksesspunkt for DPI. Blir fasa ut når alle har teke i bruk referanse-API-et. | [Kap. 6e](06e-migrering-dpi.md) |
| **Spesifikasjonsrepoet** | Repoet `efm-peppol-meldingsformat`, der felt, prosessar, dokumenttypar og statusar blir definerte. | [Nyttige lenkjer](index.md#Nyttige%20lenkjer) |

### Oppslag og adressering

| Omgrep | Forklaring | Les meir |
| --- | --- | --- |
| **SR-light** | Slanka vidareføring av Service Registry, drifta av Digdir. Avsendaren gjer eitt oppslag og får leveringsvegen og krypteringsnøkkelen til mottakaren. SR-light lagrar ikkje nøklar sjølv, men hentar dei frå nøkkelregisteret. | [Kap. 3](03-maalarkitektur.md#Adresseoppslag), [ADR 0002](adr/0002-sr-light-som-det-eine-oppslaget-til-avsendaren.md) |
| **Leveringsveg** | Kva deltakar-ID meldinga skal adresserast til. | [Kap. 3](03-maalarkitektur.md#Adresseoppslag) |
| **Fallback** | Er mottakaren ikkje registrert i SMP for prosessen, returnerer SR-light Altinn som leveringsveg. Fallback gjeld ikkje taushetsbelagt, og ikkje når leveringa til ein registrert mottakar feilar. | [Kap. 3](03-maalarkitektur.md#DPV-fallback), [ADR 0008](adr/0008-ingen-altinn-fallback-ved-leveringsfeil.md) |
| **Nøkkelregister** | Registeret der krypteringsnøkkelen til mottakaren ligg. Nøkkelregisteret er CertPub, med Virksert som reserve. | [Kap. 4a](04a-kryptering.md#N%C3%B8kkeldistribusjon), [ADR 0003](adr/0003-nokkeldistribusjon-utanfor-peppol.md) |
| **CertPub** | Løysinga for krypteringssertifikat i Payment-domenet. CertPub Locator finn kva CertPub Publisher mottakaren brukar, og CertPub Publisher leverer sertifikatet. | [ADR 0003](adr/0003-nokkeldistribusjon-utanfor-peppol.md) |
| **Virksert** | Registeret Digdir driftar for krypteringsnøklane til verksemdene i dag. Virksert er reserve dersom CertPub ikkje blir eit reelt og ope tilgjengeleg alternativ. | [ADR 0003](adr/0003-nokkeldistribusjon-utanfor-peppol.md) |
| **Krypteringsnøkkel** | Den offentlege nøkkelen avsendaren krypterer innhaldet til. Mottakaren eller plattforma har den private nøkkelen. | [Kap. 4a](04a-kryptering.md) |
| **Plattformsertifikat** | Krypteringssertifikatet til ei plattform. Tek mottakaren imot gjennom ei plattform, blir meldinga kryptert til plattformsertifikatet. | [ADR 0004](adr/0004-kryptering-til-sertifikatet-til-plattforma.md) |
| **Verksemdssertifikat** | Sertifikatet ei verksemd signerer med. Avsendaren signerer meldingshovudet med verksemdssertifikatet sitt. | [Kap. 4b](04b-integritet.md) |
| **Finkorna adressering** | Adressering som er finare enn verksemda, til dømes ei avdeling, ei sak, ein HER-id eller eit fødselsnummer. Ho ligg i meldinga, ikkje i Peppol-adressa. | [Kap. 5](05-meldingsdefinisjon.md#Finkorna%20%28utvida%29%20adressering), [ADR 0006](adr/0006-plassering-av-finkorna-adressering.md) |
| **Sending og mottak på vegner av** | Ei verksemd kan la ei anna verksemd sende og ta imot for seg. Verksemda står då i Peppol med sitt eige organisasjonsnummer. | [ADR 0020](adr/0020-sending-og-mottak-paa-vegner-av.md) |

### Melding og format

| Omgrep | Forklaring | Les meir |
| --- | --- | --- |
| **AdministrativeMessage** | Meldingstypen som er payload i Peppol for alle meldingstenestene. AdministrativeMessage er ein konvolutt med to delar: det signerte meldingshovudet og dokumentpakka. Konvolutten har ingen eigne felt. | [Kap. 5](05-meldingsdefinisjon.md#AdministrativeMessage), [ADR 0005](adr/0005-administrativemessage-som-payload-i-peppol.md) |
| **Signert meldingshovud** | Den delen av meldinga som har metadata om sendinga: adressering, autentisering og autorisasjon, instruksjonar til mottaksplattforma og referansar. Avsendaren signerer meldingshovudet, og hjørne 2, 3 og 4 kan lese det. Sensitivt innhald ligg ikkje her. | [Kap. 4b](04b-integritet.md#Signert%20meldingshovud%20%28JWT%29), [ADR 0007](adr/0007-innhaldet-i-det-signerte-meldingshovudet.md) |
| **Dokumentpakke** | Den delen av meldinga som har innhaldet. Dokumentpakka er ein ASiC-E-container. Når meldinga blir kryptert, ligg containeren i ein CMS-konvolutt. | [Kap. 5](05-meldingsdefinisjon.md#F%C3%B8resl%C3%A5tt%20meldingsstruktur), [ADR 0009](adr/0009-forretningsmeldinga-ligg-i-asic-containeren.md) |
| **Forretningsmelding** | Sjølve innhaldet avsendaren vil formidle, til dømes arkivmeldinga. Forretningsmeldinga ligg alltid i ASiC-E-containeren. | [ADR 0009](adr/0009-forretningsmeldinga-ligg-i-asic-containeren.md) |
| **Arkivmelding** | Dokumenttypen eFormidling brukar for saksbehandling i dag. Arkivmeldinga blir støtta over Peppol frå starten. | [Kap. 5](05-meldingsdefinisjon.md#Fr%C3%A5%20dagens%20situasjon%20til%20meir%20standardiserte%20prosessar), [ADR 0036](adr/0036-dagens-meldingsformat-over-peppol.md) |
| **Payload** | Innhaldet eit SBD fraktar. For meldingstenestene er det alltid ein AdministrativeMessage. | [Kap. 5](05-meldingsdefinisjon.md#F%C3%B8resl%C3%A5tt%20meldingsstruktur) |
| **Konvolutt** | Noko som omsluttar noko anna. Utkastet har to konvoluttar. AdministrativeMessage omsluttar meldingshovudet og dokumentpakka. CMS-konvolutten krypterer ASiC-E-containeren. | [Kap. 5](05-meldingsdefinisjon.md#Prinsipp%20konvolutt%20og%20forretningsmelding) |
| **Fingeravtrykk** | Ein kort verdi som er rekna ut frå innhaldet, òg kalla digest. Meldingshovudet har fingeravtrykket av dokumentpakka, så mottakaren kan sjå at pakka ikkje er bytt ut. | [Kap. 4b](04b-integritet.md) |
| **Kvittering og status** | Meldingar mottakaren sender tilbake til avsendaren, til dømes at meldinga er motteken eller lesen. Dei er eigne Peppol-meldingar. | [Kap. 5a](05a-kvitteringar-og-statusar.md), [ADR 0022](adr/0022-kvitteringar-og-statusar-fra-mottakaren.md) |

### Sikkerheit

| Omgrep | Forklaring | Les meir |
| --- | --- | --- |
| **Ende-til-ende-kryptering** | Avsendaren krypterer innhaldet til mottakaren eller plattforma, slik at aksesspunkta ikkje kan lese det. | [Kap. 4a](04a-kryptering.md) |
| **Terminert kryptering** | Krypteringa er terminert der innhaldet blir dekryptert. Tek mottakaren imot gjennom ei plattform, er det plattforma som dekrypterer, og ikkje den endelege mottakaren. | [Kap. 4a](04a-kryptering.md), [ADR 0004](adr/0004-kryptering-til-sertifikatet-til-plattforma.md) |
| **Eingongsnøkkel** | Nøkkelen innhaldet i éi melding blir kryptert med. Eingongsnøkkelen blir sjølv kryptert til krypteringsnøkkelen til mottakaren. | [Kap. 4a](04a-kryptering.md#Sikkerheitsmodell%20i%20dag) |
| **Taushetsbelagt** | Meldingar med innhald under teieplikt. Taushetsbelagt er ein eigen prosess i SMP, med plikter for mottakaren: tilgangsstyring, varsling og inga nedgradering. | [ADR 0011](adr/0011-taushetsbelagt-eigen-prosess-i-smp.md), [ADR 0010](adr/0010-varslingskrav-for-taushetsbelagt.md) |
| **Maskinporten** | Tenesta hos Digdir som gir verksemder tilgangstoken til bruk mellom system. Avsendaren legg eit Maskinporten-token i det signerte meldingshovudet. | [ADR 0012](adr/0012-autentisering-og-tilgangsstyring.md) |
| **Scope** | Tilgangen eit Maskinporten-token gir. Tokenet i meldingshovudet har det scopet tenesta krev. | [ADR 0017](adr/0017-avgrense-misbruk-av-maskinporten-token-i-meldingshovudet.md), [ADR 0018](adr/0018-scope-per-meldingsteneste.md) |
| **Consumer og supplier** | To opplysningar (claims) i Maskinporten-tokenet. `consumer` er den eigentlege avsendaren. `supplier` er verksemda som sender teknisk på vegner av den eigentlege avsendaren, når tilgangen er delegert. | [Kap. 4b](04b-integritet.md), [ADR 0020](adr/0020-sending-og-mottak-paa-vegner-av.md) |
| **Tilgangsliste** | Lista i Altinn over kven som får sende til Altinn Melding. | [Kap. 3c](03c-dpv-maalarkitektur.md), [ADR 0012](adr/0012-autentisering-og-tilgangsstyring.md) |
| **Sikkerheitsnivå** | Kor sterk innlogging som krevst for å opne meldinga hos mottakaren, til dømes nivå 4. | [ADR 0021](adr/0021-sikkerheitsniva-4-til-altinn.md) |
| **HelseID** | Tenesta for autentisering og tilgang i helsesektoren. | [Kap. 6d](06d-migrering-dph.md#Dagens%20transport) |

### Migrering

| Omgrep | Forklaring | Les meir |
| --- | --- | --- |
| **Migreringsperioden** | Tida fram til sluttdatoen. I denne tida går meldingane både over Peppol og over dagens transport. | [Kap. 6](06-migrering.md) |
| **Sluttdatoen** | Datoen då Altinn Formidling og Service Registry blir skrudde av for eFormidling. | [Kap. 6a](06a-migrering-dpo.md#Fasar%20og%20kva%20verksemdene%20m%C3%A5%20gjere) |
| **Brua** | Funksjon i eit oppgradert integrasjonspunkt. Med brua kan verksemda sende og ta imot både over Peppol og over Altinn Formidling i migreringsperioden. | [Kap. 6a](06a-migrering-dpo.md#Migreringsl%C3%B8ysing), [ADR 0030](adr/0030-bru-i-integrasjonspunktet-under-migreringa.md) |
| **Gammalt løp og nytt løp** | Dei to vegane ei melding kan gå til Altinn Melding og KS i migreringsperioden. Det gamle løpet går gjennom integrasjonspunktet som i dag. Det nye løpet går over Peppol. | [Kap. 6b](06b-migrering-dpv.md), [kap. 6c](06c-migrering-dpf.md), [ADR 0031](adr/0031-parallelle-lop-hos-altinn-melding-og-ks.md) |
| **Oppgradert integrasjonspunkt** | Eit integrasjonspunkt som har fått brua. | [Kap. 6a](06a-migrering-dpo.md#Verksemd%20med%20oppgradert%20integrasjonspunkt) |

---

[← Innhald](index.md)
