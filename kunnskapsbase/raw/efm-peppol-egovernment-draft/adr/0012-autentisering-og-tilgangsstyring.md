---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/adr/0012-autentisering-og-tilgangsstyring.html
ingested: 2026-11-30
sha256: 0ede4ef010d39a34fd9db5c5c1b4b1aa0d4d3d7a06bb0437363df73a05aca989
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](../index.md)

# ADR 0012: Autentisering og tilgangsstyring hos mottakaren

* **Status:** Avgjort
* **Dato:** 2026-10-28
* **Erstattar:** ingen
* **Erstatta av:** -
* **Gjeld:** Arkitektur, Sikkerheit

## Kontekst

I løysinga med integrasjonspunkt blir tilgangen til meldingstenestene styrt med Maskinporten-token, slik at ikkje alle kan bruke alle tenestene. For Altinn Melding (DPV) må avsendaren i tillegg stå på ei tilgangsliste på ressursen i Altinn. Tilgangslista seier kva verksemder som har lov til å sende til Altinn Melding. Ho trengst ved sending på vegner av. Sender organisasjon A på vegner av organisasjon B, er det A som har scopet, men B som må stå på lista.

I Peppol kan alle som er med, sende til alle mottakarar som er registrerte for prosessen. Peppol har inga tilgangsstyring per teneste ut over det. Avsendaren signerer meldingshovudet med verksemdssertifikatet sitt (ADR 0005), så mottakaren kan sjå kven som har sendt meldinga. Signaturen seier likevel ikkje om avsendaren har lov til å bruke tenesta.

Spørsmålet er om det trengst tilgangsstyring ut over det Peppol gir, og korleis ho i så fall skal gjerast.

Tilgangen kan avgrensast på to måtar:

* **Teknisk:** avsendaren må ha eit Maskinporten-token som viser at han har fått tilgang til tenesta.
* **Avtaleverk:** partane forpliktar seg i avtalar til å bruke tenestene slik avtalen seier.

Blir tilgangen styrt teknisk, må det avgjerast kven som kontrollerer tokenet. Det kan vere aksesspunktet til avsendaren (hjørne 2), aksesspunktet til mottakaren (hjørne 3), mottakaren (hjørne 4) eller alle. Det kan avhenge av kor alvorleg det er om nokon sender ei melding dei ikkje hadde lov til å sende. Det er til dømes alvorleg dersom ein avsendar utan lov til det sender ei melding til innboksen til alle innbyggjarar i Noreg.

## Vurderte alternativ

* **A — Ingen tilgangsstyring ut over Peppol**: alle som er med i Peppol, kan sende til alle mottakarar som er registrerte for prosessen.
  + **Fordel:** enklast, og i tråd med resten av Peppol.
  + **Ikkje valt:** ingenting hindrar at nokon sender meldingar dei ikkje har lov til å sende, til dømes til alle innbyggjarar.
* **B — Avtaleverk**: tilgangen blir regulert gjennom avtalar, der partane forpliktar seg til å bruke tenestene slik avtalen seier. Det finst ingen teknisk kontroll.
  + **Fordel:** krev inga ny teknologi hos avsendaren eller mottakaren.
  + **Ikkje valt:** avtaleverk hindrar ikkje misbruk, men gir grunnlag for å reagere etterpå.
* **C — Tilgangsliste hos mottakaren**: kvar mottakar eller plattform held ei liste over kven som kan sende, slik Altinn har tilgangsliste på ressursen i dag.
  + **Fordel:** mottakaren styrer sjølv kven som kan sende.
  + **Ikkje valt som generell løysing:**
    - Kvar mottakar og plattform må forvalte si eiga liste.
    - Avsendaren kan ikkje vite på førehand om han står på lista.
* **D — Maskinporten-token**: avsendaren hentar eit Maskinporten-token med scopet tenesta krev (ADR 0018) og legg det i det signerte meldingshovudet (ADR 0007). Tokenet viser at avsendaren har fått tilgang til tenesta.
  + **Fordel:**
    - Same mekanisme som eFormidling og DPI brukar i dag.
    - Tilgangen blir tildelt sentralt gjennom scope, ikkje hos kvar mottakar.
    - Tokenet kan kontrollerast teknisk før meldinga blir levert.
    - Det støttar sending på vegner av med delegering i Maskinporten (ADR 0020).
  + **Ulempe:**
    - Avsendaren må hente eit token før kvar sending.
    - Tokenet ligg lesbart i meldingshovudet og kan misbrukast (ADR 0017).

## Avgjerd

Vi vel **alternativ D — tilgangen blir styrt med Maskinporten-token** der det er behov for tilgangsstyring. For Altinn Melding blir tilgangslista (alternativ C) vidareført i tillegg.

Sidan tokenet dekkjer både autentisering og autorisasjon, kan alle hjørna bruke det:

* Hjørne 2 kan avvise sendinga.
* Hjørne 3 kan nekte å ta imot meldinga.
* Hjørne 4 kan nekte å behandle ho.

## Grunngiving

* **Teknisk kontroll:** tokenet kan kontrollerast før meldinga blir levert, så misbruk kan stoppast før det skjer, ikkje oppdagast etterpå.
* **Kjent mekanisme:** eFormidling og DPI brukar Maskinporten i dag.
* **Sentral tildeling:** tilgangen blir gitt gjennom scope, så mottakarane treng ikkje forvalte eigne lister.
* **Tilgangslista til Altinn blir vidareført:** Altinn har lista frå før og brukar ho til å sjekke den eigentlege avsendaren når nokon sender på vegner av andre.
* **På vegner av:** delegering i Maskinporten viser at ei verksemd sender på vegner av ei anna (ADR 0020).

## Konsekvensar

* **Positivt:**
  + Avsendarar som ikkje har fått tilgang til tenesta, kan ikkje sende.
  + Tilgangen blir forvalta på éin stad.
* **Negativt:**
  + Avsendaren må hente token.
  + Den som kontrollerer tokenet, må støtte Maskinporten. Det er ikkje ein del av standard Peppol.
* **Risiko / føresetnader:**
  + Konsekvensen av at nokon sender utan lov, kan avgjere kor mange av hjørna som faktisk kontrollerer tokenet.
  + Skal aksesspunkta kontrollere tokenet, må det stå i avtalen med aksesspunktleverandørane, sidan det ikkje er eit krav i Peppol.
  + Tokenet må avgrensast slik at det ikkje kan misbrukast mot andre API-ar (ADR 0017).
  + Ved delegering i Maskinporten står både den eigentlege avsendaren og den som sender teknisk på vegner av han, i tokenet. Sidan den tekniske avsendaren kan sende på vegner av mange, sjekkar Altinn den eigentlege avsendaren mot tilgangslista si.

## Praktiske reglar

* **Gjer dette:**
  + Krev tenesta tilgangsstyring, hent eit Maskinporten-token med scopet tenesta krev, og legg det i det signerte meldingshovudet.
  + Kontroller tokenet der det trengst: hjørne 2 før sending, hjørne 3 ved mottak og hjørne 4 før behandling.
  + For Altinn Melding, sjekk den eigentlege avsendaren i tokenet mot tilgangslista.
* **Ikkje gjer dette:** ikkje send meldingar utan gyldig Maskinporten-token når tenesta krev det.
