---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/adr/0007-innholdet-i-det-signerte-meldingshodet.html
ingested: 2026-10-05
sha256: 65c119f7bd1ea4be94f1555e951607c2a2b7391a9753f3db776afd172111112c
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](../index.md)

# ADR 0007: Innholdet i det signerte meldingshodet (JWT)

* **Status:** Foreslått
* **Dato:** 2026-09-18
* **Forfatter:** Teamet
* **Erstatter:** ingen
* **Erstattet av:** -
* **Berører:** Arkitektur, Sikkerhet, Meldingsformat

## Kontekst

AdministrativeMessage er en ren konvolutt som bare omslutter det signerte meldingshodet
(JWT) og dokumentpakken (ASiC-E) — den har ingen egne felt (ADR 0005). Dokumentpakken er
kryptert for mellomleddene (ADR 0004). Alt som noen skal kunne lese eller agere på uten å
åpne innholdet, må derfor ligge i meldingshodet. Meldingshodet ble innført for integritet
og autentisering (kap. 4b) og bærer allerede finkornet adressering (ADR 0006); det som må
avgjøres, er hvilken *øvrig* informasjon om sendingen det skal bære.

Dagens arkivmelding blander forretningsinnhold med tjenestespesifikke instruksjoner om
sendingen — prioritet, varsling, sikkerhetsnivå, forsendelsestype — som integrasjonspunktet
transformerer per tjeneste (kap. 5). I Peppol-modellen må slik informasjon uttrykkes
tjenestenøytralt og på ett sted som alle hjørnene kan lese.

Dette gjelder uansett hvilket alternativ som velges:

* mellomledd (hjørne 2/3) og mottaksplattform (hjørne 4) må kunne lese informasjonen
  **før dekryptering**, og den må være **integritetsbeskyttet**, siden aksesspunktene
  ikke er under avsenders eller mottakers kontroll (kap. 4b);
* meldingshodet ligger i **klartekst** for alle aksesspunkt — det som legges der, er
  synlig for kommersielle tredjeparter;
* JWT er laget for kompakte tokens, ikke for store datamengder (ADR 0005);
* løsningen skal være lik for alle meldingstjenestene;
* det konkrete meldingsformatet utvikles i spesifikasjonsrepoet og vil endre seg — denne
  ADR-en kan bare avgjøre *hva slags* informasjon som hører hjemme i meldingshodet, ikke
  feltnavn eller format.

## Vurderte alternativer

* **A — Minimalt meldingshode**: bare det som trengs for integritet og autentisering —
  meldingsidentitet, tidsstempel, autoritative parter, autorisasjonsbevis og binding til
  dokumentpakken. All annen informasjon om sendingen ligger i dokumentpakken. Fordel: lite
  eksponert i klartekst, lite å spesifisere. Ikke valgt: dokumentpakken er kryptert, så
  mellomledd og mottaksplattform kan ikke prioritere, varsle eller rute internt før
  dekryptering — og konvolutten kan ikke ta rollen (ADR 0005).
* **B — Meldingshodet bærer all metadata om sendingen, også sensitiv**: alt som ikke er
  selve dokumentet — også saksopplysninger, titler og beskrivelser — legges i
  meldingshodet, så hjørne 4 slipper å åpne pakken for å sortere. Fordel: rik informasjon
  tidlig i kjeden. Ikke valgt: meldingshodet er klartekst for aksesspunktene; sensitivt
  innhold skal ende-til-ende-krypteres (ADR 0004, ADR 0005).
* **C — Tjenestespesifikt meldingshode**: hver meldingstjeneste definerer sitt eget
  innhold i meldingshodet (egne instruksjoner for Altinn, KS, NHN). Fordel: treffer
  hver plattform presist. Ikke valgt: det er nettopp den tjenestespesifikke koblingen
  Peppol-modellen skal bort fra (kap. 5); avsender og aksesspunkt måtte kjenne hver
  plattforms varianter.
* **D — Tjenestenøytral, ikke-sensitiv metadata om sendingen i meldingshodet**:
  meldingshodet bærer, ved siden av det som trengs for integritet og autentisering, den
  informasjonen om sendingen som hjørne 2, 3 og 4 skal kunne agere på — uttrykt som
  tjenestenøytrale kategorier som hver plattform tolker etter behov. Sensitivt innhold
  ligger i dokumentpakken.

## Beslutning

Vi velger **alternativ D — tjenestenøytral, ikke-sensitiv metadata om sendingen i
meldingshodet**: det signerte meldingshodet bærer all informasjon om sendingen som
mellomledd og mottaker skal kunne agere på uten å åpne innholdet, og ingenting sensitivt.

Informasjonen faller i disse kategoriene:

* **identitet og tid** — entydig identifikasjon av meldingen og når den ble opprettet
  (sporing, kobling av kvitteringer, vern mot gjenbruk);
* **parter og adressering** — de autoritative avsender- og mottakerpartene, og utvidet
  (finkornet) adressering på mottaker- og avsendersiden (ADR 0006);
* **autentisering og autorisasjon** — bevis på hvem som sendte og at de hadde lov
  (signatur med virksomhetssertifikat, Maskinporten-token);
* **binding til dokumentpakken** — det som knytter meldingshodet til akkurat den
  pakken, og det mottaker trenger for å vite hvordan pakken skal behandles;
* **ruting og behandling** — prioritet og andre instruksjoner om hvordan sendingen skal
  håndteres underveis og ved levering, inkludert instruksjoner til mottaksplattformen
  som varsling og sikkerhetsnivå;
* **referanser** — avsenders og mottakers referanser som knytter sendingen til sak eller
  forsendelse hos partene;
* **statusinformasjon** — for kvitteringer og statusmeldinger, der meldingshodet bærer
  hele innholdet, og for å speile avsenders adressering og referanser tilbake.

Endelig innhold, feltnavn og format på meldingshodet er **ikke besluttet**; det
defineres og versjoneres i spesifikasjonsrepoet.

## Begrunnelse

* **Ett sted å lese, alt signert:** når konvolutten ikke har egne felt (ADR 0005), er
  meldingshodet det eneste stedet mellomleddene kan lese noe, og alt de leser er signert
  av avsender (kap. 4b).
* **Skille etter sensitivitet, ikke etter type:** grensen går ikke mellom «metadata» og
  «dokument», men mellom det som kan ligge åpent for aksesspunktene og det som ikke kan.
  Det gir én enkel regel å håndheve.
* **Tjenestenøytralt erstatter tjenestespesifikt:** dagens instruksjoner til Altinn, KS
  og NHN i arkivmeldingen blir generelle kategorier som hver plattform tolker — samme
  melding uansett mottakertjeneste (kap. 5).
* **Kategorier tåler utvikling:** feltnavn og format vil endre seg gjennom
  utviklingsløpet; å beslutte på kategorinivå gir stabil retning uten å låse
  spesifikasjonen.

## Konsekvenser

* **Positivt:** aksesspunkt og mottaksplattform kan rute, prioritere, varsle og
  verifisere avsender uten tilgang til innholdet; dagens tjenestespesifikke instruksjoner
  forsvinner fra forretningsmeldingen; kvitteringer og statuser kan uttrykkes uten
  dokumentpakke.
* **Negativt:** alt i meldingshodet er synlig for kommersielle aksesspunkt — det krever
  disiplin om hva som regnes som ikke-sensitivt, og for DPH kan utvidet adressering være
  et fødselsnummer som må vurderes særskilt (ADR 0006); mellomledd må dekode JWT-en for å
  lese informasjonen; meldingshodet må holdes kompakt, så det som er stort eller
  varierende hører i dokumentpakken; enhver ny kategori er en endring i et signert format
  som alle parter må følge.
* **Risiko / forutsetninger:** grensen mellom sensitiv og ikke-sensitiv informasjon må
  trekkes eksplisitt i spesifikasjonsrepoet, per kategori og ved behov per dokumenttype.
  Om prioritet faktisk brukes av aksesspunktene, og hvem sin kø den styrer, er fortsatt
  åpent (se kap. 7). Om statuser realiseres i meldingshodet, som egne
  forretningsmeldinger eller via Peppol MLS, er også åpent (se kap. 7).

## Praktiske regler

* **Gjør dette:** legg informasjon om sendingen som hjørne 2, 3 eller 4 skal agere på i
  det signerte meldingshodet — parter og utvidet adressering, autentisering og
  autorisasjon, prioritet og behandlingsinstruksjoner, referanser, statusinformasjon.
* **Gjør dette:** hold kategoriene tjenestenøytrale; la hver mottaksplattform tolke det
  som er relevant for den.
* **Gjør dette:** omtal innholdet i kapitlene med generelle termer (utvidet adressering,
  prioritet, autentisering og autorisasjon, referanser, statusinformasjon) og henvis til
  spesifikasjonsrepoet for feltnavn og format.
* **Ikke gjør dette:** ikke legg sensitivt innhold — saksopplysninger, dokumentinnhold,
  personopplysninger utover det adresseringen krever — i meldingshodet; det hører i den
  krypterte dokumentpakken.
* **Ikke gjør dette:** ikke legg store eller variable datamengder i meldingshodet.
* **Ikke gjør dette:** ikke fastsett feltnavn eller format i arkitekturdokumentet —
  det er spesifikasjonsrepoets ansvar og vil endre seg.
