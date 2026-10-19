---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/adr/0005-administrativemessage-som-felles-peppol-konvolutt.html
ingested: 2026-10-05
sha256: 6d6897d8873d9c1e7d886452e2ce19de5d41e6c53617de4b6f3fbf25bafbaf70
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](../index.md)

# ADR 0005: AdministrativeMessage som payload i Peppol-transporten

* **Status:** Besluttet
* **Dato:** 2026-09-18
* **Forfatter:** Teamet
* **Erstatter:** ingen
* **Erstattet av:** -
* **Berører:** Arkitektur, Transport, Sikkerhet, Meldingsformat

## Kontekst

Peppol frakter meldinger som et **Standard Business Document (SBD)**: et rutingshode (SBDH)
med avsender, mottaker, dokumenttype og prosess, og **én payload**. SBDH-en er
Peppol-standard og kan ikke utvides på en måte alle aksesspunkt er forpliktet til å
respektere; aksesspunktene ruter på SBDH-en og frakter payloaden uten å tolke den.

Meldingstjenestene trenger å levere mer enn ett element i denne ene payloaden:

* et **signert meldingshode (JWT)**, signert med avsenders virksomhetssertifikat, som
  bærer informasjonen om sendingen som hjørne 2, 3 og 4 skal kunne agere på uten å
  åpne innholdet: avsender/mottaker, finkornet adressering, autentisering og
  autorisasjon (Maskinporten-token), prioritet, referanser, statuser, tidsstempel og
  annen viktig men **ikke sensitiv** informasjon (kap. 4b);
* en **dokumentpakke (ASiC-E)** med forretningsdokumentene og alt annet **sensitivt**
  innhold, som for forvaltningsmeldinger er ende-til-ende-kryptert til mottakerens eller
  plattformens sertifikat (ADR 0004).

Kravene som gjelder uansett løsning: det som mellomledd (hjørne 2/3, mottaksplattformen i
hjørne 4) skal kunne rute eller prioritere på, må ligge i klartekst og samtidig være
integritetsbeskyttet; forretningsinnholdet må kunne krypteres slik at aksesspunktene ikke
kan lese det; dokumentpakker kan være store (titalls til hundrevis av MB) og må kunne
håndteres uten at hele meldingen må inn i minnet; og ikke alle meldingstyper har et
dokument — kvitteringer og statuser kan uttrykkes fullstendig i det signerte
meldingshodet. Løsningen må være **lik for alle tjenestene** (DPO, DPV, DPF, DPH), slik at
hjørne 4 plukker de feltene som er relevante for sin plattform. DPI løser det samme
problemet allerede med XML-konvolutten **Innbyggerpost**, som omslutter signert
forretningsmelding og kryptert dokumentpakke.

## Vurderte alternativer

* **A — ASiC-E direkte som SBD-payload**: dokumentpakken legges rett i SBD-en, og det
  signerte meldingshodet legges inne i pakken. Fordel: ingen ekstra lag, ren
  Peppol-mekanikk. Ikke valgt: pakken kan være kryptert, så meldingshodet blir ulesbart for
  aksesspunkt og mottaksplattform — akkurat de som trenger det for ruting, prioritering
  og verifisering før dekryptering. Peppol Payment løser betalingsfiler i ASiC-E slik.
* **B — JWT som eneste payload, med dokumentpakken inne i JWT-en**: alt pakkes
  base64-kodet inn i én JWT. Fordel: alt er signert som én enhet. Ikke valgt: JWT er laget
  for små, kompakte tokens, ikke for binære dokumentpakker på hundrevis av MB —
  base64-oppblåsning, ingen strømming, og hele meldingen må i minnet for å verifisere
  signaturen.
* **C — Egen XML-konvolutt med feltene i klartekst, sikret med XML-signatur**: samme
  konvolutt, men uten JWT; feltene signeres med XML-DSig. Fordel: alt i ett format
  (XML). Ikke valgt: XML-DSig er tyngre å implementere riktig og mer sårbar
  (kanonisering, wrapping-angrep); JWT er kompakt, allment støttet i alle plattformer og
  bærer Maskinporten-tokenet naturlig (kap. 4b).
* **D — Metadata i SBDH-utvidelser (`BusinessScope`/`Extension`)**: meldingshodets felt
  legges i SBDH-en, så aksesspunktene ser dem der. Fordel: mellomledd leser bare
  SBDH-en. Ikke valgt: Peppol-SBDH-en er fast, og utvidelser kan ignoreres av
  aksesspunktene (samme innvending som mot SMP-Extension i ADR 0003); feltene ville
  heller ikke være ende-til-ende-signert av avsender.
* **E — AdministrativeMessage som ren konvolutt**: en tjenestenøytral XML-konvolutt som er
  SBD-ens payload og omslutter det signerte meldingshodet (JWT) og, når det trengs,
  dokumentpakken (ASiC-E) — og ingenting annet. Samme mønster som DPI-ens Innbyggerpost.
* **F — AdministrativeMessage med egne klartekstfelt**: som E, men konvolutten har i
  tillegg egne XML-felt for prioritet, varsling, sikkerhetsnivå, referanser eller en
  klartekstkopi av felt fra JWT-en. Fordel: mellomledd kan lese feltene som vanlig XML
  uten å dekode JWT-en. Ikke valgt: feltene er enten usignert (og kan endres av et
  kompromittert aksesspunkt, kap. 4b) eller duplisert fra JWT-en og må holdes i takt —
  to kilder til samme opplysning, uten at det gir noe JWT-en ikke allerede gir.

## Beslutning

Vi velger **alternativ E — AdministrativeMessage som ren konvolutt**: payloaden i
Peppol-SBD-en er alltid en AdministrativeMessage, felles for alle meldingstjenestene. Den
inneholder alltid det signerte meldingshodet (JWT) og kan i tillegg inneholde en
dokumentpakke (ASiC-E) — **og ikke noe annet**: ingen egne felt for ruting, adressering,
prioritet, referanser, varsling eller annen metadata. Alt slikt ligger i det signerte
meldingshodet; alt sensitivt ligger i dokumentpakken. Dokumentpakken er
ende-til-ende-kryptert når den bærer forretningsinnhold (ADR 0004), men konvolutten
tillater også ukryptert dokumentpakke, og for meldingstyper der meldingshodet bærer all
informasjon (kvitteringer, statuser) utelates dokumentpakken helt.

## Begrunnelse

* **Én payload, to deler:** SBD-en bærer bare én payload, og vi må levere signert
  meldingshode og kryptert dokumentpakke sammen. Konvolutten er det som gjør det mulig
  uten å røre Peppol-standarden — og det er det eneste den skal gjøre.
* **Klart skille etter sensitivitet:** meldingshodet bærer det hjørne 2, 3 og 4 trenger
  for å agere på sendingen — finkornet adressering, autentisering/autorisasjon,
  prioritet, statuser og annen viktig men ikke sensitiv informasjon — lesbart og
  verifiserbart før dekryptering. Alt sensitivt ligger i dokumentpakken, lukket for
  mellomleddene.
* **Én kilde til sannhet:** når konvolutten ikke har egne felt, finnes hver opplysning
  om sendingen ett sted, signert av avsender. Ingen duplisering, ingen synk-problem, og
  ingen fristelse til å stole på et usignert klartekstfelt (kap. 4b).
* **Presedens i DPI:** Innbyggerpost er samme konstruksjon og er i produksjon på Peppol;
  avsendere og aksesspunkt som allerede håndterer DPI, kjenner mønsteret.
* **Tjenestenøytral:** de tjenestespesifikke `dpv.*`/`dpf.*`/`sikkerhetsnivaa`-feltene i
  dagens arkivmelding erstattes av generiske felt i det signerte meldingshodet som
  hjørne 4 tolker etter behov (kap. 5).
* **Dokumentpakken er valgfri:** kvitteringer og statuser trenger ikke bære en tom
  ASiC-E; meldingshodet er nok.

## Konsekvenser

* **Positivt:** ett format for alle tjenestene; aksesspunkt og mottaksplattform kan
  rute, prioritere og verifisere avsender uten å kunne lese innholdet; store
  dokumentpakker ligger som eget element og kan strømmes; lettvektsmeldinger uten
  dokument er mulig; konvolutten er triviell å spesifisere og validere, og alle felt om
  sendingen er signert.
* **Negativt:** enda et lag (om enn et tynt) i tillegg til SBDH, JWT og ASiC-E; hjørne
  2/3 og mottaksplattformen må dekode JWT-en (base64url-JSON) for å lese f.eks.
  prioritet — ren XML-parsing er ikke nok; alt som skal leses av mellomledd, ligger
  dermed i klartekst i JWT-en, så det som legges der, må faktisk være ikke-sensitivt
  (for DPH kan finkornet adressering være et fødselsnummer, jf. ADR 0006); ukryptert
  dokumentpakke er et mulig feilbruksområde som må styres av regler per dokumenttype.
* **Risiko / forutsetninger:** hvilke dokumenttyper som krever dokumentpakke, og når den
  kan være ukryptert, må defineres per dokumenttype i spesifikasjonsrepoet — for
  forvaltningsmeldingene gjelder ADR 0004 (alltid kryptert). Om pakken er kryptert, må
  kunne avleses av pakken selv eller av meldingshodet, ikke av konvolutten. Om og
  hvilke felt i meldingshodet hjørne 2/3 faktisk bruker (f.eks. prioritet), er fortsatt
  et åpent spørsmål (se kap. 7).

## Praktiske regler

* **Gjør dette:** legg alltid en AdministrativeMessage som SBD-payload, med det signerte
  meldingshodet (JWT) som obligatorisk del og dokumentpakken (ASiC-E) som valgfri del.
* **Gjør dette:** legg informasjon om sendingen som hjørne 2, 3 eller 4 skal agere på —
  finkornet adressering, autentisering/autorisasjon, prioritet, referanser, statuser —
  i det signerte meldingshodet, med engelske feltnavn definert i spesifikasjonsrepoet,
  ikke i kap. 5.
* **Gjør dette:** legg alt sensitivt innhold i dokumentpakken og krypter den etter
  ADR 0004; la spesifikasjonsrepoet definere per dokumenttype om pakken er påkrevd og om
  den kan være ukryptert.
* **Ikke gjør dette:** ikke legg egne felt i konvolutten — ikke ruting, adressering,
  prioritet, referanser, varsling eller annen metadata, og ingen klartekstkopi av felt
  fra JWT-en.
* **Ikke gjør dette:** ikke legg meldingshodet inne i dokumentpakken, og ikke legg
  dokumentpakken inne i JWT-en.
* **Ikke gjør dette:** ikke legg meldingsmetadata i SBDH-utvidelser eller som
  ikke-standardiserte felt (ADR 0001).
* **Ikke gjør dette:** ikke legg sensitivt innhold i meldingshodet — det ligger i
  klartekst for aksesspunktene.
