---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/05-meldingsdefinisjon.html
ingested: 2026-11-30
sha256: f41b66e40007d0d6304a86d801902804e7ce9de0717b9c7862ca012944b3be27
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](index.md)

|  |  |  |
| --- | --- | --- |
| [← Førre: Integritet ende-til-ende](04b-integritet.md) | [Innhald](index.md) | [Neste: Kvitteringar og statusar →](05a-kvitteringar-og-statusar.md) |

# 5. Meldingsdefinisjon

Dette kapittelet skildrar prinsippa for korleis meldingane er bygde opp. Dei detaljerte spesifikasjonane, med prosessar og dokumenttypar, feltdefinisjonar og kva som skal erstatte arkivmeldinga, blir definerte i eit eige spesifikasjonsrepo: [felleslosninger/efm-peppol-meldingsformat](https://github.com/felleslosninger/efm-peppol-meldingsformat).

## Innhald

* [Frå dagens situasjon til meir standardiserte prosessar](05-meldingsdefinisjon.md#Fr%C3%A5%20dagens%20situasjon%20til%20meir%20standardiserte%20prosessar)
* [Prinsipp: konvolutt og forretningsmelding](05-meldingsdefinisjon.md#Prinsipp%20konvolutt%20og%20forretningsmelding)
* [Føreslått meldingsstruktur](05-meldingsdefinisjon.md#F%C3%B8resl%C3%A5tt%20meldingsstruktur)
* [AdministrativeMessage](05-meldingsdefinisjon.md#AdministrativeMessage)
* [Finkorna (utvida) adressering](05-meldingsdefinisjon.md#Finkorna%20%28utvida%29%20adressering)
* [Prosess- og dokumenttypeidentifikatorar](05-meldingsdefinisjon.md#Prosess-%20og%20dokumenttypeidentifikatorar)

## Frå dagens situasjon til meir standardiserte prosessar

I dag har eFormidling eFormidling-prosessar og eFormidling-dokumenttypar:

* saksbehandling og taushetsbelagt saksbehandling, som begge brukar `arkivmelding`
* digital post til verksemder (DPV)
* avtalt meldingsutveksling
* kvitteringar og statusmeldingar

Arkivmeldinga er definert som eit utval av Noark. «Avtalt» har derimot ingen felles, dokumentert definisjon og kan bere kva innhald som helst som partane har avtalt seg imellom.

Dagens meldingsformat blir støtta over Peppol frå starten, inkludert arkivmeldinga med felta for bestemte tenester. Overgangen ventar dermed ikkje på at nye prosessar og dokumenttypar er spesifiserte ([ADR 0036](adr/0036-dagens-meldingsformat-over-peppol.md)).

Nye, standardiserte meldingar blir definerte i eit eige arbeid som kan gå parallelt. Målet med dei er at særskilde behov blir eigne, veldefinerte prosessar med eigne dokumenttypar, i staden for eit generelt «avtalt»-alternativ. Det felles grunnlaget er ein generell saksbehandlingsprosess.

## Prinsipp: konvolutt og forretningsmelding

I dag blandar arkivmeldinga saman generell adressering og instruksjonar som gjeld bestemte meldingstenester:

* `arkivmelding.sikkerhetsnivaa`
* `arkivmelding.dpf.forsendelseType`, som KS SvarUt brukar
* `arkivmelding.dpv.*`-felta, som Altinn brukar, til dømes `varselType` og `varselTekst`

Felta blir ignorerte når mottakaren brukar ei anna meldingsteneste. Integrasjonspunktet må berike meldinga og gjere ho om til formatet til Altinn eller KS SvarUt.

Slik kopling til bestemte tenester høyrer ikkje heime i ein generell Peppol-modell. Arkivmeldinga og dei andre meldingsformata frå i dag blir likevel støtta over Peppol til dei nye meldingane er på plass ([ADR 0036](adr/0036-dagens-meldingsformat-over-peppol.md)).

På sikt skil forslaget mellom to lag:

* **Konvolutten** er lik for alle tenestene. Han består av AdministrativeMessage, som samlar det signerte meldingshovudet og dokumentpakka ([ADR 0005](adr/0005-administrativemessage-som-payload-i-peppol.md)). Meldingshovudet ber informasjonen om sendinga, og han er den same uansett teneste ([ADR 0007](adr/0007-innhaldet-i-det-signerte-meldingshovudet.md)). Mottakaren eller plattforma i hjørne 4, til dømes Altinn, KS eller eit fagsystem, brukar det som er relevant for henne.
* **Forretningsmeldinga** er sjølve forretningsdokumentet og varierer med dokumenttypen.

## Føreslått meldingsstruktur

Ytst ligg Standard Business Document (SBD) frå Peppol. Det har to delar: eit rutingshovud (SBDH) med avsendar, mottakar, dokumenttype og prosess, som aksesspunkta rutar på, og ein payload. SBD-en og SBDH-en er Peppol-standard og kan ikkje endrast. Aksesspunkta les rutingshovudet og fraktar payloaden vidare utan å tolke han.

Payloaden er den delen eGovernment definerer. Han er ein AdministrativeMessage, som omsluttar det signerte meldingshovudet (JWT) og dokumentpakka. Dokumentpakka er ein ASiC-E-container ([ADR 0027](adr/0027-asic-e-som-dokumentpakke.md)) med forretningsmeldinga, vedlegga og signaturen, og ho er kryptert når meldinga skal krypterast.

Meldingshovudet er signert med verksemdssertifikatet til avsendaren og ber Maskinporten-tokenet (jf. [kap. 4b](04b-integritet.md#Signert%20meldingshovud%20%28JWT%29)). Mottakaren kan difor bruke det til å autentisere og autorisere avsendaren ([ADR 0012](adr/0012-autentisering-og-tilgangsstyring.md)). Signaturen viser kven avsendaren er, og tokenet viser at avsendaren har lov til å sende.

| Del | Blir brukt av | Føremål |
| --- | --- | --- |
| **Rutingshovud (SBDH)** | Hjørne 2 og 3 | Ruting mellom aksesspunkta |
| **AdministrativeMessage** | Hjørne 1 til 4 | Konvolutt som samlar meldingshovudet og dokumentpakka. Han har ingen eigne felt. |
| **Signert meldingshovud (JWT)** | Hjørne 1 til 4 | Informasjon om sendinga: kven meldinga er frå og til, finkorna adressering, autentisering og autorisasjon, instruksjonar til mottaksplattforma, referansar og statusinformasjon. Hjørne 2, 3 og 4 kan lese han før dekryptering og kontrollere han mot signaturen til avsendaren. |
| **Dokumentpakke (ASiC-E)** | Hjørne 1 og 4 | Forretningsinnhaldet, og finkorna adressering som ikkje skal vere synleg for mellomledd |

## AdministrativeMessage

AdministrativeMessage er ein XML-konvolutt rundt det signerte meldingshovudet og dokumentpakka, og han er felles for alle tenestene. Mønsteret er henta frå DPI, der meldingshovudet og dokumentpakka blir pakka i ei tilsvarande XML-melding som heiter «Innbyggerpost».

Konvolutten trengst fordi eit SBD har plass til éin payload, medan meldinga består av to delar: meldingshovudet og dokumentpakka. Det er òg alt konvolutten gjer. Han har ingen eigne felt, verken for ruting, adressering, referansar eller anna metadata. Han har heller ingen kopi i klartekst av det som står i meldingshovudet ([ADR 0005](adr/0005-administrativemessage-som-payload-i-peppol.md)).

Metadata om sendinga ligg difor i meldingshovudet. Det gjeld alt som hjørne 2, 3 og 4 skal kunne bruke utan å opne innhaldet ([ADR 0007](adr/0007-innhaldet-i-det-signerte-meldingshovudet.md)), til dømes:

* finkorna adressering
* autentisering og autorisasjon
* instruksjonar til mottaksplattforma, som sikkerheitsnivå
* referansar og statusinformasjon

Signaturen til avsendaren vernar informasjonen mot endringar (jf. [kap. 4b](04b-integritet.md#Signert%20meldingshovud%20%28JWT%29)), og mellomledda kan lese han før dekryptering.

Informasjonen i meldingshovudet er den same uansett teneste. På sikt skal han erstatte dagens felt for bestemte tenester, som `dpv.*`, `dpf.*` og `sikkerhetsnivaa`. Så lenge arkivmeldinga blir brukt, ligg desse felta der òg ([ADR 0036](adr/0036-dagens-meldingsformat-over-peppol.md)). Ei mottaksplattform brukar dei instruksjonane som gjeld henne, og ignorerer resten. For Digital DPV avheng det av [ADR 0035](adr/0035-prosess-og-dokumenttype-for-digital-dpv.md) om vala for varsling blir verande i dokumenttypen.

Sensitivt innhald høyrer ikkje heime i meldingshovudet, men i dokumentpakka.

Kva felt meldingshovudet skal ha, og kva format dei skal ha, blir definert i [spesifikasjonsrepoet](https://github.com/felleslosninger/efm-peppol-meldingsformat).

## Finkorna (utvida) adressering

Peppol adresserer på verksemdsnivå (`0192:orgnr`) og rutar til aksesspunktet til mottakaren. Som regel er det nok. Somme tider skal meldinga likevel heilt fram til ei bestemt avdeling, eit system eller ei sak hos mottakaren. Ho kan òg skulle til ein fastlege (HER-id) eller ein innbyggjar (fødselsnummer) bak deltakar-ID-en til NHN.

Då blir den finkorna adresseringa oppgitt på meldingsnivå ([ADR 0006](adr/0006-plassering-av-finkorna-adressering.md)). Ho ligg som standardiserte felt i det signerte meldingshovudet eller kryptert i dokumentpakka, ved sida av avsendar og mottakar. Mottakaren eller mottaksplattforma tolkar ho ved levering. Peppol-adressa i SBDH-en er alltid på verksemdsnivå.

Skal hjørne 3 eller ei mottaksplattform kunne rute på feltet, må dei kunne lese det før dekryptering. Det mellomledd kan lese, kan dei òg endre. Feltet må difor vere integritetsverna, slik at mottakaren oppdagar om det er endra (jf. [kap. 4b](04b-integritet.md)).

Meldingshovudet oppfyller begge krava. Innhaldet er koda, ikkje kryptert, så hjørne 2, 3 og 4 kan lese det. Heile hovudet er signert av avsendaren med verksemdssertifikatet.

Finkorna adressering som ikkje skal vere synleg for mellomledd, til dømes fødselsnummer og HER-id, kan i staden liggje kryptert i dokumentpakka. Då kan ho først lesast og brukast til ruting i hjørne 4, etter dekryptering.

Skal feltet tolkast likt hos alle, må sjølve feltet standardiserast. Verdiane, som avdelingskode, organisasjonsnummer, HER-id eller fødselsnummer, er det mottakaren eller mottaksplattforma som bestemmer. Feltnamn og verdiformat blir definerte i [spesifikasjonsrepoet](https://github.com/felleslosninger/efm-peppol-meldingsformat).

Løysinga krev ingen endringar i Peppol-standarden. Mottakaren kan leggje til eller endre interne adresser, som avdelingar, system og saker, utan å registrere dei i SML/SMP eller endre Peppol-adressa.

Ei melding kan til dømes adresserast til organisasjonsnummeret til ein kommune i Peppol, medan den finkorna adresseringa seier at ho skal til byggjesaksavdelinga. Peppol rutar meldinga til aksesspunktet til kommunen, og systemet til kommunen fordeler ho vidare internt ut frå feltet.

Finkorna adressering kan òg oppgjevast for avsendaren. Ho seier då kva system eller avdeling bak deltakar-ID-en til avsendaren meldinga kjem frå. Fleire system kan sende med same deltakar-ID og må kunne kjenne att sine eigne meldingar. Mottakaren treng ei signert avsendaradresse å svare til. Svar tilbake til avsendaren må difor ha med felta. Det er òg grunnen til at formatet ikkje treng eit eige felt for kanal ([ADR 0001](adr/0001-bruk-av-kanal-hos-avsendar.md)).

Finkorna adressering på avsendarsida er ikkje det same som sending og mottak på vegner av ([ADR 0020](adr/0020-sending-og-mottak-paa-vegner-av.md)).

Avsendaren må vite kva verdiar mottakaren forstår. Peppol har ikkje noko oppslag for det, så ein ugyldig verdi blir først oppdaga i hjørne 4. Finkorna adressering i meldingshovudet kan dessutan lesast av aksesspunkta. Inneheld ho personopplysningar, som fødselsnummer eller HER-id, bør ho liggje kryptert i dokumentpakka.

Peppol BIS byggjer på det same skiljet. I ein Peppol-faktura er `cbc:EndpointID` ([BT-49](https://docs.peppol.eu/poacc/billing/3.0/syntax/ubl-invoice/cac-AccountingCustomerParty/cac-Party/cbc-EndpointID/)) leveringsadressa på verksemdsnivå, med obligatorisk `schemeID`, til dømes `0192`. Den interne rutinga hos mottakaren skjer med feltet `cbc:BuyerReference` ([BT-10](https://docs.peppol.eu/poacc/billing/3.0/syntax/ubl-invoice/cbc-BuyerReference/)) i dokumentet. `EndpointID` svarer om lag til `receiver` i SBDH-en, og `BuyerReference` til den finkorna adresseringa i meldingshovudet. Det finkorna ligg altså i eit felt i dokumentet, ikkje i adressa.

Andre måtar å oppgje finkorna adressering på er vurderte. Kva dei er, og kvifor dei ikkje er valde, står i [ADR 0006](adr/0006-plassering-av-finkorna-adressering.md).

## Prosess- og dokumenttypeidentifikatorar

Dei eksisterande forretningsmeldingane blir standardiserte og registrerte med Peppol-identifikatorar i Peppol eGovernment, under den same `egovernment`-profilen som DPI brukar, til dømes `urn:fdc:digdir.no:2020:profile:egovernment:innbyggerpost:digital:ver1.0`. Meldingstenestene får dermed identifikatorar i same familie som DPI.

Meldingane over Peppol får nye Peppol-prosessar og Peppol-dokumenttypar, sidan eFormidling-prosessane og eFormidling-dokumenttypane i dag ikkje er slik ein vil ha dei i Peppol. Innhaldet kan vere det same som i dag, men identifikatorane er ulike. I migreringsperioden kan ei verksemd difor vere registrert i ELMA for både dei gamle og dei nye. Avsendaren ser av registreringa om mottakaren tek imot over Peppol ([ADR 0033](adr/0033-val-av-transport-i-migreringsperioden.md)).

Spesifikasjonen seier for kvart brukstilfelle om det er prosessen eller dokumenttypen som avgjer om meldinga blir kryptert ([ADR 0026](adr/0026-kva-som-avgjer-om-ei-melding-blir-kryptert.md)). Taushetsbelagt er ein eigen prosess, med dei same dokumenttypane som den tilsvarande prosessen utan teieplikt ([ADR 0011](adr/0011-taushetsbelagt-eigen-prosess-i-smp.md)).

Dei konkrete identifikatorane blir definerte i [spesifikasjonsrepoet](https://github.com/felleslosninger/efm-peppol-meldingsformat).

---

|  |  |  |
| --- | --- | --- |
| [← Førre: Integritet ende-til-ende](04b-integritet.md) | [Innhald](index.md) | [Neste: Kvitteringar og statusar →](05a-kvitteringar-og-statusar.md) |
