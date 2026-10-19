---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/adr/0004-kryptering-til-plattformens-sertifikat.html
ingested: 2026-10-05
sha256: bfee68eba2a5c28431c5630247b2d2cea8952e0d08d68c3f3da3d2079dbe307d
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](../index.md)

# ADR 0004: Kryptering til plattformens sertifikat når mottakeren ikke selv er i Peppol

* **Status:** Besluttet
* **Dato:** 2026-09-18
* **Forfatter:** Teamet
* **Erstatter:** ingen
* **Erstattet av:** -
* **Berører:** Arkitektur, Sikkerhet

## Kontekst

Innholdet i en melding krypteres hos avsenderen før det leveres til aksesspunktet (hjørne 2),
og nøkkelen hentes fra et nøkkelregister utenfor Peppol med oppslag på organisasjonsnummer +
prosess (ADR 0003). Peppol sikrer bare transporten mellom aksesspunktene (AS4), og
aksesspunktene er kommersielle tredjeparter — innhold som ikke er kryptert på innholdsnivå,
er lesbart for dem.

Den endelige mottakeren er ikke alltid selv registrert i Peppol. For **DPO** er mottakeren en
virksomhet med egen deltaker-ID og egen krypteringsnøkkel. For **DPV**, **DPF** og **DPH** er
det derimot en *plattform* som er hjørne 4 og som leverer videre i sin egen kanal: Altinn
(innboksen til virksomheten), KS/FIKS (SvarUt til kommunen) og NHN (Helsenettet til
fastlegen/EPJ-systemet). Mottakeren bak plattformen — kommunen, fastlegen, virksomheten som
leser i Altinn — har ingen deltaker-ID i Peppol for prosessen, og i mange tilfeller heller
ingen egen krypteringsnøkkel. **DPI** har samme struktur: innbyggeren er ikke i Peppol,
postkasseleverandøren er hjørne 4, og KRR-oppslaget returnerer postkasseleverandørens nøkkel.

Uansett hvilket alternativ som velges, gjelder: avsenderen må kjenne nøkkelen *før*
kryptering; plattformen må kunne lese innholdet for å gjøre jobben sin (vise i innboks,
levere via SvarUt, rute til riktig EPJ); og DPF og DPH fungerer allerede slik i eFormidling med integrasjonspunkt —
krypteringen termineres på KS’ og NHNs plattform. DPV er ukryptert på innholdsnivå i eFormidling med integrasjonspunkt og
må uansett endres når meldingen skal gå via kommersielle aksesspunkt.

## Vurderte alternativer

* **A — Ukryptert innhold, transportsikring alene**: innholdet sendes ukryptert på
  innholdsnivå og beskyttes bare av AS4/TLS mellom aksesspunktene (slik DPV fungerer i eFormidling
  med integrasjonspunkt, gjennom Digdir-eid infrastruktur). Fordel: ingen kryptering å forvalte, plattformen får
  klartekst direkte. Ikke valgt: i Peppol er aksesspunktene kommersielle tredjeparter som
  da ville sett klarteksten. Uakseptabelt for forvaltningsmeldinger.
* **B — Ekte ende-til-ende til den endelige mottakeren**: avsenderen krypterer til
  kommunens, fastlegens eller virksomhetens egen nøkkel, og plattformen sender chiffertekst
  videre. Fordel: sterkest konfidensialitet, ingen betrodd mellomledd. Ikke valgt:
  plattformen må lese innholdet for å levere det (Altinn viser det i innboksen, KS
  leverer via SvarUt, NHN ruter og beriker mot EPJ); mange sluttmottakere har ingen egen
  nøkkel (fastleger, innbyggere); nøkkelregisteret måtte holdt nøkler for alle kommuner og
  alle fastleger; og det bryter med hvordan DPF og DPH faktisk fungerer. Plattformenes egne
  kanaler (FIKS, Helsenettet) har dessuten sin egen sikring.
* **C — Lagdelt kryptering**: innerste lag til sluttmottakerens nøkkel, ytterste lag til
  plattformens. Fordel: plattformen kan rute uten å lese innholdet. Ikke valgt: samme
  problem som B for det innerste laget (sluttmottaker uten nøkkel, plattformen trenger
  innholdet), dobbel kompleksitet i klientbiblioteket, ingen presedens i norske
  Peppol-domener.
* **D — Plattformens sertifikat**: avsenderen krypterer innholdet til sertifikatet til
  plattformen som er hjørne 4; krypteringen termineres der, og plattformen leverer videre i
  sin egen kanal med egen sikring.

## Beslutning

Vi velger **alternativ D — plattformens sertifikat**: der den endelige mottakeren ikke selv
er registrert i Peppol for prosessen, krypteres innholdet til sertifikatet til plattformen
som er hjørne 4 — Altinn for DPV, KS/FIKS for DPF, NHN for DPH — og krypteringen termineres
på plattformen. Er mottakeren selv registrert med egen nøkkel (DPO), krypteres det til
mottakerens eget sertifikat.

## Begrunnelse

* **Slik fungerer tjenestene:** DPF og DPH terminerer krypteringen på plattformen i eFormidling med integrasjonspunkt;
  beslutningen viderefører faktisk situasjon i stedet for å innføre en ny modell.
* **Presedens i DPI:** KRR returnerer postkasseleverandørens nøkkel, ikke innbyggerens
  egen — samme mønster, allerede i produksjon på Peppol.
* **Plattformen må lese innholdet:** den er ikke et transportledd, men den som leverer
  meldingen videre i sin egen kanal (innboks, SvarUt, EPJ). Kryptering forbi plattformen
  er ikke mulig uten å endre tjenestene.
* **Ingen klartekst hos aksesspunktene:** all trafikk over Peppol er kryptert på
  innholdsnivå, også DPV, som dermed skifter fra ukryptert til kryptert.
* **Ett oppslagsmønster:** organisasjonsnummer + prosess gir riktig sertifikat uansett
  (ADR 0003), og SR-light returnerer deltaker-ID og nøkkel i samme svar (ADR 0002), så
  plattformens deltaker-ID og plattformens sertifikat kan ikke komme i utakt.

## Konsekvenser

* **Positivt:** ingen ukryptert melding i Peppol-modellen; sluttmottakeren bak plattformen
  trenger ingen egen nøkkel eller Peppol-registrering; avsenderen bruker samme klient og
  samme oppslag for alle tjenestene. Plattformens sertifikat hentes dynamisk gjennom
  SR-light ved hver sending (ADR 0002), så rotasjon av et plattformsertifikat krever ingen
  endring eller utrulling hos avsenderne — nytt sertifikat i nøkkelregisteret slår
  igjennom ved neste oppslag.
* **Negativt:** plattformen ser klartekst — det er ikke ekte ende-til-ende til kommunen,
  fastlegen eller virksomheten i Altinn, og tilliten til plattformen (Altinn, KS, NHN) blir
  en forutsetning for konfidensialiteten. Altinn får en ny oppgave: dekryptere CMS/ASiC-E
  for DPV, som i eFormidling med integrasjonspunkt kommer i klartekst.
* **Risiko / forutsetninger:** plattformsertifikatene må registreres i nøkkelregisteret per
  prosess (hvilket register det blir, er fortsatt åpent); ved rotasjon må plattformen kunne dekryptere med
  både gammelt og nytt sertifikat i en overgangsperiode (meldinger kryptert rett før
  byttet kan være underveis), og avsendere som cacher svaret fra SR-light må begrense
  levetiden; sikkerhetsnivå 4 skal fortsatt ikke degraderes til DPV (ADR 0002).
  Krypteringsalgoritme og -format er fortsatt et åpent veivalg (se kap. 7).

## Praktiske regler

* **Gjør dette:** krypter DPV, DPF og DPH til henholdsvis Altinns, KS’ og NHNs
  plattformsertifikat; hent det dynamisk gjennom SR-light ved hver sending, med oppslag på
  organisasjonsnummer + prosess (ADR 0002/0003) — ikke konfigurer plattformsertifikatet
  fast hos avsenderen.
* **Gjør dette:** beskriv termineringen på plattformen som faktisk situasjon for DPF og
  DPH, og som besluttet endring for DPV.
* **Ikke gjør dette:** ikke fremstill ekte ende-til-ende-kryptering til kommunen, fastlegen
  eller virksomheten i Altinn som et mål for DPV/DPF/DPH.
* **Ikke gjør dette:** ikke send DPV ukryptert på innholdsnivå i Peppol-modellen.
* **Ikke gjør dette:** ikke slå opp sluttmottakerens eget sertifikat (f.eks. kommunens
  virksomhetssertifikat) for en plattform-terminert tjeneste — det gir feil sertifikat.
