---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/05-meldingsdefinisjon.html
ingested: 2026-10-05
sha256: 3a8c15d963c01c647aaca43a62eb0dc0a93f9a9141ec04f0268a94e95f79652c
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](index.md)

|  |  |  |
| --- | --- | --- |
| [← Forrige: Integritet ende-til-ende](04b-integritet.md) | [Innhold](index.md) | [Neste: Kvitteringer og statuser →](05a-kvitteringer-og-statuser.md) |

# 5. Meldingsdefinisjon

Dette kapittelet beskriver de **arkitektoniske prinsippene** for meldingsdefinisjonen. De detaljerte spesifikasjonene (konkrete prosesser og dokumenttyper, feltdefinisjoner, og hva arkivmeldingen eventuelt erstattes med) defineres i et eget spesifikasjonsrepo: [felleslosninger/efm-peppol-meldingsformat](https://github.com/felleslosninger/efm-peppol-meldingsformat).

## Innhold

* [Fra dagens situasjon til mer standardiserte prosesser](05-meldingsdefinisjon.md#Fra%20dagens%20situasjon%20til%20mer%20standardiserte%20prosesser)
* [Prinsipp: konvolutt og nyttelast](05-meldingsdefinisjon.md#Prinsipp%20konvolutt%20og%20nyttelast)
* [Foreslått meldingsstruktur](05-meldingsdefinisjon.md#Foresl%C3%A5tt%20meldingsstruktur)
* [AdministrativeMessage](05-meldingsdefinisjon.md#AdministrativeMessage)
* [Finkornet (utvidet) adressering](05-meldingsdefinisjon.md#Finkornet%20%28utvidet%29%20adressering)
* [Prosess- og dokumenttypeidentifikatorer](05-meldingsdefinisjon.md#Prosess-%20og%20dokumenttypeidentifikatorer)

## Fra dagens situasjon til mer standardiserte prosesser

I dag tilbyr eFormidling et knippe prosesser og dokumenttyper: saksbehandling og taushetsbelagt saksbehandling (begge med `arkivmelding`), digital post til virksomhet (DPV), og avtalt meldingsutveksling, pluss kvitterings-/statusmeldinger. Arkivmeldingen er definert som et NOARK-subsett, mens «avtalt» ikke har en felles, dokumentert definisjon og kan bære vilkårlig bilateralt avtalt innhold.

Ved overgangen til Peppol er målet å standardisere: i stedet for et generisk «avtalt»-alternativ som ikke er nærmere spesifisert, modelleres spesialbehov som egne, veldefinerte prosesser med egne dokumenttyper. Minste felles multiplum er en generell saksbehandlings-prosess.

## Prinsipp: konvolutt og nyttelast

Dagens forretningsmelding `arkivmelding` blander sammen generisk adressering og **meldingstjeneste-spesifikke** instruksjoner: `arkivmelding.sikkerhetsnivaa` og `arkivmelding.dpf.forsendelseType` (kun KS SvarUt), og `arkivmelding.dpv.varselType`/`varselTekst`/… (kun Altinn). Feltene ignoreres avhengig av hvilken meldingstjeneste mottakeren bruker, og integrasjonspunktet må «berike og transformere» meldingen til hver meldingstjeneste (arkivmelding ↔ Altinn / KS SvarUt). Det er tjenestespesifikk kobling som ikke hører hjemme i en generisk Peppol-modell.

Forslaget skiller de to lagene:

* **Konvolutten (AdministrativeMessage)** er lik for alle tjenester og samler det signerte meldingshodet og dokumentpakken i én payload — og ikke noe annet ([ADR 0005](adr/0005-administrativemessage-som-felles-peppol-konvolutt.md)). **Det signerte meldingshodet (JWT)** bærer den **tjenestenøytrale** informasjonen om sendingen: hvem meldingen faktisk er fra og til, inkludert finkornet adressering hos avsender og mottaker (jf. [Finkornet (utvidet) adressering](05-meldingsdefinisjon.md#Finkornet%20%28utvidet%29%20adressering)), autentisering og autorisasjon, prioritet, instruksjoner til mottaksplattformen (sikkerhetsnivå), referanser og statusinformasjon ([ADR 0007](adr/0007-innholdet-i-det-signerte-meldingshodet.md)). Hjørne 4 (Altinn / FIKS / fagsystem) plukker det som er relevant for sin plattform.
* **Nyttelasten** er det faktiske forretningsdokumentet og varierer med dokumenttypen.

## Foreslått meldingsstruktur

Ytterst ligger Peppols **Standard Business Document (SBD)**, selve «konvolutten». Den har to sidestilte deler: et **rutingshode (SBDH)** med `sender`/`receiver`, dokumenttype-ID og prosess-ID som aksesspunktene ruter på, og en **payload**. SBD-en med SBDH-en er Peppol-standard og kan ikke endres.

Payloaden er vår eGovernment-del: **AdministrativeMessage**, som omslutter det signerte meldingshodet (JWT) og den krypterte **dokumentpakken**. Dokumentpakken (ASiC-E) inneholder nyttelasten, dokumentene og ASiC-signaturen. Peppol leser bare rutingshodet (SBDH) og frakter payloaden videre uten å tolke den.

Den konkrete XML-strukturen for AdministrativeMessage og det endelige innholdet og formatet på det signerte meldingshodet ligger i [spesifikasjonsrepoet](https://github.com/felleslosninger/efm-peppol-meldingsformat) — innholdet i meldingshodet er ikke besluttet på feltnivå, bare hvilke typer informasjon det skal bære ([ADR 0007](adr/0007-innholdet-i-det-signerte-meldingshodet.md)).

**JWT-en som autentisering og autorisasjon hos mottaker.** Det signerte meldingshodet er signert med avsenders virksomhetssertifikat og bærer Maskinporten-tokenet (jf. [kap. 4b](04b-integritet.md#Signert%20meldingshode%20%28JWT%29)). Det vil dermed også kunne fungere som **autentisering og autorisasjon overfor systemene som skal motta meldingen**: siden JWT-en beviselig kommer fra den reelle avsenderen, kan mottakersystemet verifisere avsenderens identitet (signaturen) og sendetillatelse (tokenet) direkte fra meldingen.

| Del | Brukes av | Formål |
| --- | --- | --- |
| **Peppol SBDH** | Hjørne 2 og 3 | Ruting mellom aksesspunktene |
| **AdministrativeMessage** | Hjørne 1 til 4 | Konvolutt som samler meldingshode og dokumentpakke i én payload — ingen egne felt |
| **Signert meldingshode (JWT)** | Hjørne 1 til 4 | Signert informasjon om sendingen: hvem den faktisk er fra og til (inkludert finkornet adressering hos avsender og mottaker), autentisering og autorisasjon, prioritet og instruksjoner til mottaksplattformen, referanser og statusinformasjon — lesbart for hjørne 2–4 før dekryptering og verifiserbart mot avsenders signatur |
| **Dokumentpakke (ASiC-E)** | Hjørne 1 og 4 | Selve forretningsinnholdet |

## AdministrativeMessage

**AdministrativeMessage** er en XML som fungerer som **konvolutt/wrapper** rundt den signerte JWT-en og dokumentpakken. Den er **felles for alle tjenestene**. Mønsteret er hentet fra DPI, der signert forretningsmelding og dokumentpakke pakkes i en tilsvarende XML-melding kalt «Innbyggerpost».

**Hvorfor en wrapper?** En SBD bærer bare én payload, men vi må levere to ting sammen: det signerte meldingshodet (JWT) og den krypterte dokumentpakken (ASiC-E). AdministrativeMessage løser dette ved å samle begge i én payload. Det er også alt den gjør: konvolutten har **ingen egne felt** — ingen ruting, adressering, prioritet, referanser eller annen metadata, og ingen klartekstkopi av det som står i meldingshodet ([ADR 0005](adr/0005-administrativemessage-som-felles-peppol-konvolutt.md)).

**Metadata om sendingen ligger i det signerte meldingshodet.** All informasjon som hjørne 2, 3 og 4 skal kunne agere på uten å åpne innholdet — utvidet adressering, autentisering og autorisasjon, prioritet, instruksjoner til mottaksplattformen (sikkerhetsnivå), referanser og statusinformasjon — ligger i JWT-en, der den er integritetsbeskyttet av avsenders signatur (jf. [kap. 4b](04b-integritet.md#Signert%20meldingshode%20%28JWT%29)) og lesbar for mellomleddene før dekryptering ([ADR 0007](adr/0007-innholdet-i-det-signerte-meldingshodet.md)). Informasjonen er **tjenestenøytral** og erstatter dagens meldingstjeneste-spesifikke `dpv.*`/`dpf.*`/`sikkerhetsnivaa`-felt; instruksjoner som sikkerhetsnivå tolkes bare av de mottaksplattformene de er relevante for. Sensitivt innhold hører derimot ikke i meldingshodet — det ligger i den krypterte dokumentpakken. Endelig innhold, feltnavn og format på meldingshodet er ikke besluttet; det defineres i [spesifikasjonsrepoet](https://github.com/felleslosninger/efm-peppol-meldingsformat).

## Finkornet (utvidet) adressering

Peppol adresserer på virksomhetsnivå (`0192:orgnr`) og ruter til mottakerens aksesspunkt. Ofte holder det, men noen ganger skal meldingen helt frem til en bestemt avdeling, enhet eller sak inne hos mottaker — eller til en fastlege (HER-id) eller innbygger (fødselsnummer) bak NHNs deltaker-ID, eller en tjenesteeier bak Altinns eller KS’ deltaker-ID. **Den finkornede adresseringen uttrykkes da på meldingsnivå, som standardiserte felt i det signerte meldingshodet (JWT)**, ved siden av `originalSender`/`finalRecipient`, og tolkes av mottaker eller mottaksplattform ved levering. Peppol-adressen i SBDH-en forblir alltid på virksomhetsnivå. Beslutningen er nedfelt i [ADR 0006](adr/0006-finkornet-adressering-paa-meldingsnivaa.md).

For at et mellomledd (hjørne 3 eller en mottaksplattform) skal kunne rute på feltet, må det kunne lese det før dekryptering. Samtidig kan alt som er lesbart for mellomledd endres underveis, så feltet må være integritetsbeskyttet for at mottaker skal oppdage eventuell manipulering (jf. [kap. 4b](04b-integritet.md)). JWT-en oppfyller begge krav: payloaden er kodet, ikke kryptert, og dermed lesbar for hjørne 2–4, og hele hodet er signert av avsender med virksomhetssertifikatet. Skal feltet tolkes likt på tvers av virksomheter, må selve feltet standardiseres — verdiene eier derimot mottakeren eller mottaksplattformen (avdelingskode, tjenesteeier, HER-id, fødselsnummer). Feltnavn og verdiformat defineres i [spesifikasjonsrepoet](https://github.com/felleslosninger/efm-peppol-meldingsformat). Å legge den finkornede adresseringen på meldingsnivå krever ingen endringer i Peppol-standarden, og gir fleksibilitet ved at mottakeren kan legge til eller endre interne destinasjoner (avdelinger, enheter, saker) uten å registrere dem i SML/SMP eller endre Peppol-adressen.

For eksempel kan en melding adresseres til en kommunes organisasjonsnummer på Peppol-nivå, mens den finkornede adresseringen angir at den skal til byggesaksavdelingen. Peppol ruter til kommunens aksesspunkt, og kommunens eget system fordeler meldingen videre internt basert på feltet.

**Også på avsendersiden.** Finkornet adressering kan angis på samme måte for avsenderen: hvilket avgiversystem eller hvilken enhet bak avsenderens deltaker-ID meldingen kommer fra. Flere avgiversystemer kan dele samme deltaker-ID og aksesspunkt, og trenger å kjenne igjen sine egne meldinger, kvitteringer og svar, mens mottakeren trenger en signert opprinnelsesenhet å svare til. Kvitteringer, statuser og svar må derfor bære feltene tilbake. Dette er også det som gjør at et eget «kanal»-felt ikke trengs i formatet (ADR 0001). Avsendersidens finkornede adressering er *ikke* det samme som «på vegne av»-skillet mellom databehandler og avsendervirksomhet, som fortsatt er åpent (jf. [åpent spørsmål #5](07-aapne-sporsmaal.md)).

**Konsekvenser å være klar over.** Avsenderen må vite hvilke verdier mottakeren forstår — det finnes ikke noe oppslag for dette i Peppol, og en ugyldig verdi oppdages først hos hjørne 4. Feltet er dessuten lesbart for aksesspunktene, og for DPH kan det være et fødselsnummer: personopplysninger utenfor det krypterte innholdet, som må vurderes særskilt.

**Presedens i Peppol (BIS).** BIS-formatene bygger på det samme skillet. I en Peppol-faktura er `cbc:EndpointID` ([BT-49](https://docs.peppol.eu/poacc/billing/3.0/syntax/ubl-invoice/cac-AccountingCustomerParty/cac-Party/cbc-EndpointID/)) leveringsadressen på virksomhetsnivå (med obligatorisk EAS-`schemeID`, f.eks. `0192`), mens intern ruting hos mottaker gjøres av det dokumentinterne feltet `cbc:BuyerReference` ([BT-10](https://docs.peppol.eu/poacc/billing/3.0/syntax/ubl-invoice/cbc-BuyerReference/)). EndpointID svarer omtrent til vår SBDH-`receiver`, og BuyerReference til den finkornede adresseringen i det signerte meldingshodet. Finkornetheten ligger altså i dokumentfeltet, ikke i adressen.

### Alternativer som har vært vurdert

**Utvide selve Peppol-adressen.** Bygge avdeling/enhet inn i Peppol-deltakeridentifikatoren, slik at adressering og ruting skjer i samme lag. En deltaker-ID består av en ISO 6523-kode (ICD) og en verdi; `0192` betyr *norsk organisasjonsnummer*, og en `0192`-verdi må være et gyldig orgnr, så `0192:<orgnr>:<avdeling>` avvises i scheme-valideringen. Det finnes ikke noe passende skjema i dag: GLN (`0088`, GS1) er innrettet mot vareflyt og betalt medlemskap, ikke saksbehandling. Finland har en presedens (OVT-tunnus, opprinnelig `0037`/FI:OVT, nå `0216`), med en valgfri suffiks som kan peke på en enhet i organisasjonen, men noen tilsvarende norsk ordning finnes ikke og måtte standardiseres mot OpenPeppol. Hver finkornet destinasjon måtte dessuten registreres som egen SML/SMP-oppføring, med tilhørende forvaltning, og intern organisasjonsstruktur ville eksponeres i felles register.

Å utvide Peppol-adressen **utelukker ikke meldingsnivå**. De kan kombineres: en grov oppdeling kan ligge i Peppol-adressen (ruting mellom aksesspunkt, f.eks. til riktig etat, eventuelt med eget aksesspunkt per enhet), mens finere adressering fortsatt ligger på meldingsnivå og tolkes internt hos mottaker.

**Benytte Peppol-dokumenttyper og -prosesser.** Uttrykke destinasjonen som en egen prosess/dokumenttype registrert i SMP, slik at den blir en del av kapabilitetsoppslaget i stedet for et eget adressefelt (DPI skiller slik mellom digital post og utskrift). Dette kan brukes der det passer problemet, altså når destinasjonen svarer til en distinkt, gjenbrukbar variant som mottakeren annonserer som kapabilitet, og som avsenderen kan slå opp i SMP før sending. Som generell finkornet adressering skalerer det dårlig: mange identifikatorer blir et forvaltningsproblem i SMP.

**Felt bare i AdministrativeMessage-konvolutten.** Den finkornede adressen legges i klartekst i konvolutten, uten signatur — enkelt å lese for alle mellomledd. Forkastet fordi et kompromittert eller feilende aksesspunkt da kan endre feltet uten at mottaker oppdager det (jf. [kap. 4b](04b-integritet.md)); konvolutten har dessuten ingen egne felt overhodet ([ADR 0005](adr/0005-administrativemessage-som-felles-peppol-konvolutt.md)).

**Felt bare inne i dokumentpakken.** Adressen legges i forretningsmeldingen i ASiC-E-pakken, som i dagens arkivmelding — ende-til-ende-beskyttet sammen med innholdet. Forkastet fordi pakken er kryptert, så verken aksesspunkt eller mottaksplattform kan rute på feltet før dekryptering, og fordi det binder adresseringen til den enkelte forretningsmeldingen i stedet for å være felles for alle tjenestene.

## Prosess- og dokumenttypeidentifikatorer

Eksisterende forretningsmeldinger standardiseres og registreres med Peppol-identifikatorer i Peppol eGovernment-domenet, under samme `egovernment`-profil som DPI allerede bruker (f.eks. `urn:fdc:digdir.no:2020:profile:egovernment:innbyggerpost:digital:ver1.0`). Slik inngår meldingstjenestene i samme identifikatorfamilie som DPI.

De konkrete prosess- og dokumenttype-identifikatorene defineres i [spesifikasjonsrepoet](https://github.com/felleslosninger/efm-peppol-meldingsformat).

---

|  |  |  |
| --- | --- | --- |
| [← Forrige: Integritet ende-til-ende](04b-integritet.md) | [Innhold](index.md) | [Neste: Kvitteringer og statuser →](05a-kvitteringer-og-statuser.md) |
