---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/adr/0006-finkornet-adressering-paa-meldingsnivaa.html
ingested: 2026-10-05
sha256: 3150fd89cb0fca38a11fa0d764e0101beffe3d2841bc22ed67b1345915d4d6e0
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](../index.md)

# ADR 0006: Finkornet adressering på meldingsnivå i det signerte meldingshodet

* **Status:** Besluttet
* **Dato:** 2026-09-18
* **Forfatter:** Teamet
* **Erstatter:** ingen
* **Erstattet av:** -
* **Berører:** Arkitektur, Sikkerhet, Meldingsformat

## Kontekst

Peppol adresserer og ruter på **virksomhetsnivå**: SBDH-ens avsender og mottaker er
deltaker-ID-er (`0192:<orgnr>`), og aksesspunktene ruter dit uten å vite noe om hva som
skjer inne hos partene. Meldingstjenestene trenger ofte å komme lenger enn det:

* **Hos mottaker** skal meldingen ofte til en bestemt avdeling, enhet, sak eller person
  bak deltaker-ID-en — en kommunes byggesaksavdeling, en fastlege (HER-id) eller en
  innbygger (fødselsnummer) bak NHNs deltaker-ID (kap. 3e), en tjenesteeier bak Altinns
  eller KS’ deltaker-ID (ADR 0004).
* **Hos avsender** kan flere avgiversystemer eller enheter stå bak samme deltaker-ID og
  aksesspunkt. De må kunne kjenne igjen sine egne meldinger, kvitteringer og svar, og
  mottakeren må kunne svare til riktig enhet. ADR 0001 forutsetter at dette dekkes av
  finkornet adressering, ikke av et eget «kanal»-felt.

Dette gjelder uansett hvilken løsning som velges: Peppol-standarden (deltaker-ID-skjemaer, SML/SMP)
kan ikke endres av oss; det et mellomledd (hjørne 3 eller mottaksplattformen i hjørne 4)
skal rute på, må være lesbart før dekryptering; alt som er lesbart for mellomledd, kan
endres underveis og må derfor være integritetsbeskyttet av avsender (kap. 4b); og
løsningen må være **lik for alle tjenestene** slik at hjørne 4 tolker samme felt uansett
plattform. I eFormidling med integrasjonspunkt løses dette tjenestespesifikt (`dpv.*`/`dpf.*`-felt i arkivmeldingen,
`fastlege-for:<fnr>`/`HER-id:<id>` for DPH), og uten en felles beslutning ville hver
tjeneste tatt med seg sin egen variant inn i Peppol.

## Vurderte alternativer

* **A — Utvide Peppol-adressen**: bygge avdeling/enhet inn i deltaker-ID-en
  (`0192:<orgnr>:<avdeling>`), slik at adressering og ruting skjer i samme lag. Fordel:
  ett lag, ingen egne felt. Ikke valgt: `0192` krever et gyldig organisasjonsnummer og
  avvises med suffiks, det finnes ikke noe passende norsk skjema (GLN er innrettet mot
  vareflyt, Finlands OVT-suffiks har ingen norsk motpart), hver destinasjon måtte
  registreres i SML/SMP, og intern organisasjonsstruktur ville eksponeres i felles
  register (kap. 5). Utelukker ikke meldingsnivå — en grov oppdeling kan ligge i
  Peppol-adressen og finere adressering på meldingsnivå.
* **B — Egne prosesser/dokumenttyper per destinasjon**: registrere destinasjonen som
  kapabilitet i SMP, slik DPI skiller digital post fra utskrift. Fordel: avsender kan
  slå opp før sending. Ikke valgt som generell løsning: skalerer dårlig, mange
  identifikatorer blir et forvaltningsproblem i SMP. Kan fortsatt brukes der
  destinasjonen er en distinkt, gjenbrukbar variant som mottaker annonserer (kap. 5).
* **C — Felt bare i AdministrativeMessage-konvolutten**: den finkornede adressen ligger i
  klartekst i konvolutten, uten signatur. Fordel: enkelt å lese for alle mellomledd. Ikke
  valgt: et kompromittert eller feilende aksesspunkt kan endre feltet uten at mottaker
  oppdager det, i strid med kap. 4b og ADR 0005 («ikke stol på et klartekstfelt som ikke
  også er dekket av JWT-signaturen»).
* **D — Felt bare inne i dokumentpakken**: adressen legges i forretningsmeldingen i
  ASiC-E-pakken, som i dagens arkivmelding. Fordel: ende-til-ende-beskyttet sammen med
  innholdet. Ikke valgt: pakken er kryptert (ADR 0004), så verken aksesspunkt eller
  mottaksplattform kan rute på feltet før dekryptering; det ville også binde
  adresseringen til den enkelte forretningsmeldingen i stedet for å være felles.
* **E — Felt i det signerte meldingshodet (JWT), både for avsender og mottaker**:
  finkornet adressering uttrykkes som standardiserte felt i JWT-en, ved siden av
  `sender` og `receiver`. JWT-en er lesbar for mellomledd (payloaden er kodet,
  ikke kryptert) og samtidig signert av avsender med virksomhetssertifikatet.

## Beslutning

Vi velger **alternativ E — felt i det signerte meldingshodet (JWT)**: finkornet
adressering uttrykkes på meldingsnivå som standardiserte felt i JWT-en, og kan angis
både på **mottakersiden** (hvor inne hos mottaker meldingen skal) og på **avsendersiden**
(hvilken enhet eller hvilket system hos avsender den kommer fra). Peppol-adressen i
SBDH-en forblir alltid på virksomhetsnivå.

## Begrunnelse

* **Lesbart og signert på én gang:** JWT-en er det ene stedet i meldingen som både kan
  leses av hjørne 3 og mottaksplattformen før dekryptering og er integritetsbeskyttet av
  avsender. Det er nøyaktig egenskapene finkornet adressering krever (kap. 5, 4b).
* **Ingen endring i Peppol:** SBDH, deltaker-ID-er og SML/SMP brukes akkurat som i eFormidling med integrasjonspunkt.
  Mottaker kan legge til eller endre interne destinasjoner uten å registrere noe i
  felles register.
* **Felles for alle tjenestene:** samme felt uansett om hjørne 4 er mottakeren selv
  (DPO), Altinn (DPV), KS (DPF) eller NHN (DPH). Plattformen tolker verdien i sitt eget
  domene — avdelingskode, tjenesteeier, HER-id eller fødselsnummer.
* **Symmetri:** at avsendersiden kan angis på samme måte som mottakersiden, gir
  avgiversystemene det ADR 0001 lovet dem, og gir mottaker en signert opprinnelsesenhet å
  svare til, uten et eget «kanal»-begrep.
* **Presedens:** Peppol BIS skiller på samme måte mellom `EndpointID` (virksomhet) og
  `BuyerReference` (intern ruting i dokumentet); DPH-adresseringen i plattform-modellen
  forutsetter allerede finkornet adressering på meldingsnivå (kap. 3e).

## Konsekvenser

* **Positivt:** én mekanisme erstatter dagens tjenestespesifikke felt; mellomledd kan
  rute på feltet og mottaker kan verifisere at det er uendret; avsendersiden får
  sporbarhet per avgiversystem/enhet uten egne felt; mottaker forvalter sine interne
  destinasjoner selv.
* **Negativt:** feltet er standardisert, men **verdiene** er mottakerens (eller
  plattformens) — avsender må vite hvilke verdier mottaker forstår, og det finnes ikke
  noe oppslag for dette i Peppol; en ugyldig verdi oppdages først hos hjørne 4. Finkornet
  adressering i klartekst er synlig for aksesspunktene, og for DPH kan det være
  fødselsnummer — det er personopplysninger utenfor det krypterte innholdet og må
  vurderes særskilt. Kvitteringer, statuser og svar må bære feltene tilbake for at
  avsendersiden skal ha verdi.
* **Risiko / forutsetninger:** feltnavn, verdiformat og hvilke verdier hver plattform
  godtar (Altinn, KS, NHN) må defineres i spesifikasjonsrepoet; om en kopi også skal
  ligge i klartekst i AdministrativeMessage for hjørne 2/3, er en del av det åpne
  spørsmålet om hvilke konvoluttfelt aksesspunktene bruker (se kap. 7) — kopien er i så
  fall aldri autoritativ. Avsendersidens finkornede adressering er **ikke** det samme som
  det fortsatt åpne «på vegne av»-skillet mellom databehandler og avsendervirksomhet
  (se kap. 7).

## Praktiske regler

* **Gjør dette:** hold Peppol-adressen (SBDH-avsender og -mottaker) på virksomhetsnivå,
  og uttrykk alt finere — avdeling, enhet, sak, HER-id, fødselsnummer, avgiversystem — i
  de standardiserte feltene i JWT-en.
* **Gjør dette:** la mottaker (eller mottaksplattformen) eie verdirommet for
  mottakersidens felt, og avsender for avsendersidens; la spesifikasjonsrepoet definere
  feltnavn og verdiformat.
* **Gjør dette:** gjengi finkornet adressering i kvitteringer, statuser og svar slik at
  avgiversystemet hos avsender finner igjen sine meldinger.
* **Ikke gjør dette:** ikke bygg avdeling eller enhet inn i deltaker-ID-en, og ikke
  registrer interne destinasjoner i SML/SMP som generell løsning.
* **Ikke gjør dette:** ikke legg finkornet adressering *bare* i konvolutten eller *bare*
  i dokumentpakken; en klartekstkopi i konvolutten skal alltid stemme med JWT-en og er
  aldri autoritativ (ADR 0005).
* **Ikke gjør dette:** ikke bruk feltene til vilkårlig, ikke-standardisert metadata
  (ADR 0001) — de bærer adressering, ikke instruksjoner.
