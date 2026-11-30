---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/adr/0015-informasjon-til-innbygger-overstyring-av-reservasjon.html
ingested: 2026-11-30
sha256: 019a378a906b1d574ff241e9cdc5f6fb79480e719b4250fb5df3a49767a6d179
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](../index.md)

# ADR 0015: Informasjon til innbygger: Overstyring av reservasjon

* **Status:** Avgjort
* **Dato:** 2026-10-05
* **Erstattar:** ingen
* **Erstatta av:** –
* **Gjeld:** Sikkerheit, Adressering

## Kontekst

Innbyggjaren er ikkje sjølv deltakar i Peppol. KRR fungerer som ei kopling mellom innbyggjaren og postkasseleverandøren vedkommande har valt. Det er postkassen som er hjørne 4. Meldingar til innbyggjarar kan difor sendast over Peppol på same måte som meldingar mellom organisasjonar. Avsendaren kommuniserer med ein organisasjon som representerer innbyggjaren. Det same gjeld utskriftstenesta og Altinn Melding når innbyggjaren ikkje har valt digital postkasse (jf. ADR 0004).

Informasjon til innbygger er meint for meldingar som ikkje inneheld viktig informasjon til innbyggjaren. Slike meldingar overstyrer reservasjonen til innbyggjaren mot digital post. Meldinga blir send uansett om innbyggjaren er reservert eller kan varslast. Har innbyggjaren ikkje aktiv digital postkasse, vel avsendaren mellom utskriftstenesta i DPI og Altinn Melding (DPV). Krev innhaldet at reservasjonen blir respektert, må vedtak til innbygger brukast i staden. Kvar fallback-logikken for leveringsvegen ligg, står i ADR 0014.

```mermaid
graph LR
A{"Har aktiv digital postkasse?"}
B("Digital postkasse")
C("a) Utskriftstenesta i Digital Post til Innbyggere b) Altinn Melding")
A -->|Ja| B
A -->|Nei| C
```

Reservasjonen er eit vern for innbyggjaren. Når han kan overstyrast, bør det vere kontrollert kven som får gjere det. I Peppol er Altinn registrert i SMP og kan nåast frå alle aksesspunkt. Utan ein slik kontroll kan kven som helst i Peppol sende meldingar til innbyggjarar som har reservert seg.

Skiljet mellom vedtak til innbygger og informasjon til innbygger finst i eFormidling. Avsendaren vel det i integrasjonspunktet, og Service Registry brukar det til å velje leveringsveg. På Peppol er prosessen i DPI anten digital post eller utskrift. Altinn kan difor ikkje sjå ut frå prosessen om reservasjonen skal overstyrast.

Sjå [Informasjon til innbygger](https://docs.digdir.no/docs/eFormidling/Funksjonalitet/informasjon_til_innbygger) på docs.digdir.no for ei fullstendig skildring.

## Vurderte alternativ

* **A — Handheving hos Altinn**: Altinn kontrollerer at avsendaren er autentisert og har lov til å sende informasjon til innbygger før meldinga blir levert til innboksen til innbyggjaren. Kontrollen blir gjord med Maskinporten-tokenet i meldingshovudet (ADR 0012), som må ha det eigne scopet for informasjon til innbygger (ADR 0018).
  + **Fordel:**
    - Kontrollen ligg hos den som tek imot.
    - Kontrollen kan ikkje omgåast ved å sende via eit anna aksesspunkt eller ved å adressere Altinn direkte.
  + **Ulempe:**
    - Altinn må kontrollere autentisering og tilgang for kvar melding.
    - Avsendarane må skaffe seg eit eige scope.
* **B — Handheving ein annan stad**: kontrollen blir gjord før meldinga når Altinn, til dømes hos avsendaren, i SR-light eller i aksesspunktet til avsendaren (hjørne 2).
  + **Ikkje valt:**
    - Deltakar-ID-en til Altinn er kjend frå SMP, så ein avsendar kan adressere Altinn direkte og gå utanom kontrollen.
    - Aksesspunkta er mange kommersielle tredjepartar, og Altinn kan ikkje stole på at alle kontrollerer likt.

## Avgjerd

Vi vel **alternativ A — handheving hos Altinn**: Altinn kontrollerer kven som får overstyre reservasjonen.

* Altinn tek imot informasjon til innbygger frå avsendarar som er autentiserte og har tilgang, og ikkje frå andre.
* Kontrollen blir gjord med Maskinporten-tokenet i meldingshovudet (ADR 0012), som må ha det eigne scopet for informasjon til innbygger (ADR 0018).

## Grunngiving

* **Kan ikkje omgåast:** Altinn tek imot alle meldingane til innboksen til innbyggjaren, så kontrollen gjeld uansett kva aksesspunkt og kva leveringsveg avsendaren har brukt.
* **Reservasjonen er eit vern for innbyggjaren:** når han blir overstyrt, må det vere sikkert at avsendaren har lov til det.
* **Scope avgrensar kven som kan sende:** med eit eige scope i Maskinporten for informasjon til innbygger kan Altinn avvise meldingar frå avsendarar som ikkje har fått tilgang. Scopet blir tildelt verksemder som har behov for å sende slik informasjon, og ikkje andre. Tilgangen kan trekkjast tilbake.

## Konsekvensar

* **Positivt:** ingen andre enn avsendarar med tilgang kan sende informasjon som overstyrer reservasjonen.
* **Negativt:**
  + Altinn må kontrollere autentisering og tilgang for kvar melding.
  + Avsendarane må skaffe seg eit eige scope.
* **Risiko / føresetnader:**
  + Autentiseringa blir boren fram til Altinn med Maskinporten-tokenet i meldingshovudet (ADR 0012).
  + Altinn må kunne sjå om reservasjonen skal overstyrast. Det må anten stå i meldinga eller gå fram av prosessen i DPI. Korleis Altinn får vite det, avheng av kva prosess og dokumenttype Digital DPV får på Peppol (ADR 0035).

## Praktiske reglar

* **Gjer dette:** la Altinn kontrollere autentisering og tilgang før informasjon til innbygger blir levert.
* **Ikkje gjer dette:** ikkje la kontrollen liggje hos avsendaren, i SR-light eller i aksesspunktet åleine.
