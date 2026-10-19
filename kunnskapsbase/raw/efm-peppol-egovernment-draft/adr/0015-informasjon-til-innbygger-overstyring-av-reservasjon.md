---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/adr/0015-informasjon-til-innbygger-overstyring-av-reservasjon.html
ingested: 2026-10-12
sha256: c26e8c88f22fe2f64a76c5330b93d4e20007bca93ee44906019957f45f80e3f3
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](../index.md)

# ADR 0015: Informasjon til innbygger: Overstyring av reservasjon

* **Status:** Besluttet
* **Dato:** 2026-10-05
* **Erstatter:** ingen
* **Erstattet av:** –
* **Berører:** Sikkerhet, Adressering

## Kontekst

Informasjon til innbygger er ment for kvitteringer og annen informasjon som ikke er kritisk. Prosessen overstyrer innbyggerens reservasjon mot digital post: meldingen sendes uansett om innbyggeren er reservert eller kan varsles. Har innbyggeren ikke valgt digital postkasse, velger avsenderen mellom utskriftstjenesten i DPI og Altinn Digital Post (DPV). Krever innholdet at reservasjonen respekteres, må vedtak til innbygger brukes i stedet (ADR 0014).

```mermaid
graph LR
A{"Har valgt digital postkasse?"}
B("Digital Postkasse")
C("a) Utskriftstjenesten i Digital Post til Innbyggere b) Altinn Digital Post")
A -->|Ja| B
A -->|Nei| C
```

Reservasjonen er et vern for innbyggeren. Når den kan overstyres, må det være kontrollert hvem som får gjøre det. I Peppol er Altinn registrert i SMP og kan nås fra alle aksesspunkt. Uten en slik kontroll kan hvem som helst i Peppol sende meldinger til innbyggere som har reservert seg.

Se [Informasjon til innbygger](https://docs.digdir.no/docs/eFormidling/Funksjonalitet/informasjon_til_innbygger) på docs.digdir.no for en fullstendig beskrivelse.

## Vurderte alternativer

* **A — Håndheving hos Altinn**: Altinn kontrollerer at avsenderen er autentisert og har lov til å sende informasjon til innbygger før meldingen leveres til innbyggerens innboks, for eksempel med et Maskinporten-token med et eget scope. *Fordel:* kontrollen ligger hos den som tar imot, og kan ikke omgås ved å sende via et annet aksesspunkt eller ved å adressere Altinn direkte.
* **B — Håndheving et annet sted**: kontrollen gjøres før meldingen når Altinn, for eksempel hos avsenderen, i SR-light eller i avsenderens aksesspunkt (hjørne 2). *Ulempe:* Altinns deltaker-ID er kjent fra SMP, så en avsender kan adressere Altinn direkte og gå utenom kontrollen. Aksesspunktene er dessuten mange kommersielle tredjeparter, og Altinn kan ikke stole på at alle kontrollerer likt.

## Beslutning

Vi velger **alternativ A — håndheving hos Altinn**: Altinn håndhever overstyringen av reservasjon, og tar bare imot informasjon til innbygger fra avsendere som er autentisert og har tilgang, for eksempel med et Maskinporten-token med et eget scope.

## Begrunnelse

* ***Kan ikke omgås:*** Altinn tar imot alle meldingene til innbyggerens innboks, så kontrollen gjelder uansett hvilket aksesspunkt og hvilken leveringsvei avsenderen har brukt.
* ***Reservasjonen er et vern for innbyggeren:*** når den overstyres, må det være sikkert at avsenderen har lov til det.
* ***Scope avgrenser hvem som kan sende:*** med et eget scope i Maskinporten for informasjon til innbygger kan Altinn avvise meldinger fra avsendere som ikke har fått tilgang. Scopet tildeles bare virksomheter som har behov for å sende slik informasjon, og tilgangen kan trekkes tilbake.

## Konsekvenser

* **Positivt:** bare avsendere med tilgang kan sende informasjon som overstyrer reservasjonen.
* **Negativt:** Altinn må kontrollere autentisering og tilgang for hver melding. Avsenderne må skaffe seg et eget scope.
* **Risiko / forutsetninger:** hvordan autentiseringen bæres fram til Altinn gjennom Peppol, er ikke avklart (jf. ADR 0012).

## Praktiske regler

* **Gjør dette:** la Altinn kontrollere autentisering og tilgang før informasjon til innbygger leveres.
* **Ikke gjør dette:** ikke la kontrollen ligge hos avsenderen, i SR-light eller i aksesspunktet alene.
