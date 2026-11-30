---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/adr/0014-meldingar-til-innbyggjarar-altinn-fallback.html
ingested: 2026-11-30
sha256: be1e4d10012de9e6c2adea73ab686f541f743e4476b71683728494973b3a4e5c
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](../index.md)

# ADR 0014: Meldingar til innbyggjarar: Altinn-fallback

* **Status:** Avgjort
* **Dato:** 2026-10-05
* **Erstattar:** ingen
* **Erstatta av:** –
* **Gjeld:** Adressering

## Kontekst

Innbyggjaren er ikkje sjølv deltakar i Peppol. KRR fungerer som ei kopling mellom innbyggjaren og postkasseleverandøren vedkommande har valt. Det er postkassen som er hjørne 4. Meldingar til innbyggjarar kan difor sendast over Peppol på same måte som meldingar mellom organisasjonar. Avsendaren kommuniserer med ein organisasjon som representerer innbyggjaren. Det same gjeld utskriftstenesta og Altinn Melding når innbyggjaren ikkje har valt digital postkasse (jf. ADR 0004).

I eFormidling vel avsendaren vedtak til innbygger eller informasjon til innbygger, og reglane for leveringsveg er ulike for dei to.

Adressering for vedtak til innbygger:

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

Adressering for informasjon til innbygger, der reservasjon og varsling ikkje blir sjekka (ADR 0015):

```mermaid
graph LR
A{"Har aktiv digital postkasse?"}
B("Digital postkasse")
C("a) Utskriftstenesta i Digital Post til Innbyggere b) Altinn Melding")
A -->|Ja| B
A -->|Nei| C
```

I begge tilfella er Altinn Melding (DPV) ein av to fallback-vegar, saman med utskriftstenesta, når innbyggjaren ikkje har aktiv digital postkasse. Det er avsendaren som vel mellom dei. I dag ligg denne logikken i Service Registry. Service Registry hentar opplysningane om reservasjon, varsling og digital postkasse frå Kontakt- og reservasjonsregisteret (KRR).

Når Service Registry blir erstatta av SR-light i Peppol-modellen, må det avgjerast kvar denne logikken skal liggje. Avgjerda byggjer på ADR 0002, som gjeld kvar logikken for leveringsveg og krypteringsnøkkel skal liggje for alle tenestene.

Sjå [Vedtak til innbygger](https://docs.digdir.no/docs/eFormidling/Funksjonalitet/vedtak_til_innbygger) og [Informasjon til innbygger](https://docs.digdir.no/docs/eFormidling/Funksjonalitet/informasjon_til_innbygger) på docs.digdir.no for ei fullstendig skildring.

## Vurderte alternativ

* **A — Fallback-logikken i SR-light**: avsendaren gjer det vanlege oppslaget sitt mot SR-light. SR-light slår opp i KRR og avgjer leveringsvegen etter reglane for vedtak eller informasjon til innbygger. Har innbyggjaren ikkje aktiv digital postkasse, returnerer SR-light to svar, eitt for utskriftstenesta og eitt for Altinn Melding (DPV), og avsendaren vel mellom dei. Kvart svar har sin leveringsveg og krypteringsnøkkel, som for Altinn-fallback til verksemder (ADR 0002), og slik Service Registry gjer i dag.
  + **Fordel:**
    - Same mønster og same oppslag som dei andre tenestene.
    - Avsendaren treng verken slå opp i KRR eller kjenne reglane sjølv.
    - Altinn-fallback blir handtert likt for verksemder (ADR 0002) og for meldingar til innbyggjarar: logikken ligg i SR-light i begge tilfella.
  + **Ulempe:** SR-light blir meir enn eit enkelt oppslag og må kjenne reglane for vedtak og informasjon til innbygger.
* **B — Avsendaren slår opp i KRR og følgjer reglane sjølv**: avsendaren slår opp i KRR, avgjer leveringsvegen etter reglane for vedtak eller informasjon til innbygger, og hentar krypteringsnøkkelen sjølv. Det er slik avsendarar som brukar DPI direkte, gjer det i dag.
  + **Fordel:**
    - Ingen ekstra logikk i SR-light.
    - Avsendarar som brukar DPI direkte, slår allereie opp i KRR.
  + **Ikkje valt:**
    - Kvar avsendar må integrere seg mot KRR og implementere reglane, og avsendarane kan tolke dei ulikt.
    - Blir reglane endra, må alle avsendarane endre implementasjonen sin.
    - Når Altinn Melding er leveringsvegen, må avsendaren i tillegg hente plattformsertifikatet til Altinn frå nøkkelregisteret.
    - Logikken for leveringsveg ville liggje hos avsendaren for innbyggjarar og i SR-light for verksemder (ADR 0002).
* **C — Avsendaren følgjer reglane med eit felles bibliotek**: som B, men reglane ligg i eit referansebibliotek som avsendarane tek inn i systema sine.
  + **Fordel:** ingen ekstra logikk i SR-light, og reglane blir tolka likt.
  + **Ikkje valt:**
    - Kvar avsendar må framleis integrere seg mot KRR.
    - Biblioteket må haldast oppdatert hos kvar avsendar, og ei regelendring slår ikkje igjennom før alle har oppdatert.
* **D — Logikken i aksesspunktet til avsendaren, som eit API**: aksesspunktet slår opp i KRR, avgjer leveringsvegen og tilbyr svaret som eit API til hjørne 1. Fagsystemet spør aksesspunktet før kryptering og får tilbake leveringsveg og krypteringsnøkkel.
  + **Fordel:** fagsystemet har eitt grensesnitt, både for oppslag og sending.
  + **Ikkje valt:**
    - Krypteringsnøkkelen kjem frå aksesspunktet. Er aksesspunktet kompromittert, kan avsendaren få ein falsk nøkkel.
    - Kvar aksesspunktleverandør må integrere seg mot KRR og implementere reglane, og leverandørane kan tolke dei ulikt.
    - Det stiller krav til aksesspunkta ut over Peppol.
* **E — Fallback registrert i KRR**: fallbacken blir uttrykt i KRR, til dømes ved at Altinn står som postkassen til innbyggjaren når innbyggjaren ikkje har valt nokon postkasse. KRR-oppslaget gir då leveringsvegen direkte.
  + **Fordel:** ingen ekstra logikk i SR-light.
  + **Ikkje valt:**
    - Det krev endringar i KRR.
    - Avsendaren mistar valet mellom fallback-vegane. Med Altinn registrert som postkasse blir Altinn Melding (DPV) einaste veg, og utskriftstenesta er ikkje lenger eit alternativ.
    - Skulle KRR-oppslaget gi tilbake begge fallback-vegane, slik SR-light gjer, måtte KRR òg utvidast til å returnere to svar.

## Avgjerd

Vi vel **alternativ A — fallback-logikken i SR-light**.

* SR-light avgjer leveringsvegen for vedtak og informasjon til innbygger, etter reglane for kvar av dei.
* Har innbyggjaren ikkje aktiv digital postkasse, returnerer SR-light begge fallback-vegane, utskriftstenesta og Altinn Melding (DPV), slik at avsendaren kan velje.

Dette er ei vidareføring av dagens åtferd i Service Registry.

## Grunngiving

* **Byggjer på ADR 0002:** logikken for leveringsveg ligg i SR-light for alle tenestene, og meldingar til innbyggjarar følgjer det same.
* **Inga endring i KRR:** KRR treng verken endrast eller utvidast til å returnere to svar.
* **Avsendaren kan velje:** avsendaren kan framleis velje mellom utskriftstenesta og Altinn Melding (DPV).
* **Vidareføring:** logikken ligg i Service Registry i dag.

## Konsekvensar

* **Positivt:**
  + Avsendaren gjer same oppslag mot SR-light som for dei andre tenestene.
  + Reglane ligg på éin stad. Blir dei endra, skjer endringa i SR-light og ikkje hos kvar avsendar.
* **Negativt:** SR-light blir meir enn eit enkelt oppslag og må kjenne reglane for vedtak og informasjon til innbygger.
* **Risiko / føresetnader:**
  + I Peppol-modellen blir Digital DPV migrert inn i DPI, og Altinn Melding blir ein leveringsveg i DPI (kap. 6e).
  + Skiljet mellom vedtak til innbygger og informasjon til innbygger finst i eFormidling, ikkje på Peppol. Der er prosessen i DPI anten digital post eller utskrift.
  + Altinn må likevel vite om reservasjonen skal overstyrast (ADR 0015). Det må anten stå i meldinga eller gå fram av prosessen i DPI.
  + Det same gjeld SR-light. Avsendaren slår opp i SR-light med Peppol-prosess og Peppol-dokumenttype. Korleis SR-light då veit om reglane for vedtak eller informasjon til innbygger gjeld, avheng av ADR 0035.

## Praktiske reglar

* **Gjer dette:** ha Altinn Melding (DPV) som fallback for vedtak og informasjon til innbygger i SR-light.
* **Ikkje gjer dette:**
  + Ikkje legg fallback-logikken for meldingar til innbyggjarar hos avsendaren eller i KRR.
  + Ikkje fjern valet avsendaren har mellom utskriftstenesta og Altinn Melding.
