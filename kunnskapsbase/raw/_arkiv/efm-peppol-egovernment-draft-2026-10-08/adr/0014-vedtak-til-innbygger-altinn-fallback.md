---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/adr/0014-vedtak-til-innbygger-altinn-fallback.html
ingested: 2026-10-12
sha256: bb60866de380907d6f2982256d5257c82632bf1f8d0c872916aed290d4847e6a
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](../index.md)

# ADR 0014: Vedtak til innbygger: Altinn fallback

* **Status:** Besluttet
* **Dato:** 2026-10-05
* **Erstatter:** ingen
* **Erstattet av:** –
* **Berører:** Adressering

## Kontekst

Adressering for Vedtak til innbygger:

```mermaid
graph LR
A{"1 · Reservert?"}
B{"2 · Mulig å varsle?"}
C{"3 · Har valgt digital postkasse?"}
D("4 · a) Utskriftstjenesten i Digital Post til Innbyggere b) Altinn Digital Post")
E("5 · Digital Postkasse")
F("6 · Utskriftstjenesten i Digital Post til Innbyggere")
A -->|Ja| F
A -->|Nei| B
B -->|Ja| C
B -->|Nei| F
C -->|Ja| E
C -->|Nei| D
```

I punkt 4 er Altinn Digital Post (DPV) en av to fallback-veier, sammen med utskriftstjenesten. Det er avsenderen som velger mellom dem. I dag ligger denne logikken i Service Registry. Service Registry henter opplysningene om reservasjon, varsling og digital postkasse fra Kontakt- og reservasjonsregisteret (KRR).

Når Service Registry erstattes av SR-light i Peppol-modellen, må det avgjøres hvor denne logikken skal ligge.

Se [Vedtak til innbygger](https://docs.digdir.no/docs/eFormidling/Funksjonalitet/vedtak_til_innbygger) på docs.digdir.no for en fullstendig beskrivelse.

## Vurderte alternativer

* **A — Fallback-logikken i SR-light**: avsenderen gjør sitt vanlige oppslag mot SR-light, som slår opp i KRR og avgjør leveringsveien etter punkt 1–3. I punkt 4 returnerer SR-light begge fallback-veiene, utskriftstjenesten og Altinn Digital Post (DPV), og avsenderen velger mellom dem. Svaret inneholder leveringsvei og krypteringsnøkkel, som for DPV-fallback til virksomheter (ADR 0002). I punkt 4 returnerer SR-light to svar, ett per fallback-vei, hver med sin leveringsvei og krypteringsnøkkel, slik Service Registry gjør i dag. *Fordel:* samme mønster og samme oppslag som de andre tjenestene, og avsenderen trenger verken å slå opp i KRR eller kjenne reglene selv. DPV-fallback håndteres også likt for virksomheter (ADR 0002) og for vedtak til innbygger: logikken ligger i SR-light i begge tilfellene.
* **B — Fallback registrert i KRR**: fallbacken uttrykkes i KRR, for eksempel ved at Altinn står som innbyggerens postkasse når innbyggeren ikke har valgt noen postkasse. KRR-oppslaget gir da leveringsveien direkte. *Fordel:* ingen ekstra logikk i SR-light. *Ulemper:* krever endringer i KRR. Avsenderen mister også valget i punkt 4: med Altinn registrert som postkasse blir Altinn Digital Post (DPV) eneste vei, og utskriftstjenesten er ikke lenger et alternativ. Skulle KRR-oppslaget gi tilbake begge fallback-veiene, slik SR-light gjør i punkt 4, måtte KRR også utvides til å returnere to svar.

## Beslutning

Vi velger **alternativ A — fallback-logikken i SR-light**: SR-light avgjør leveringsveien for et vedtak til innbygger etter punkt 1–3, og returnerer i punkt 4 begge fallback-veiene, utskriftstjenesten og Altinn Digital Post (DPV), slik at avsenderen kan velge. Dette er en videreføring av dagens oppførsel i Service Registry.

## Begrunnelse

* ***Lik DPV-fallback:*** DPV-fallback håndteres likt for virksomheter (ADR 0002) og for vedtak til innbygger, med logikken i SR-light i begge tilfellene.
* ***Ingen endring i KRR:*** KRR trenger verken å endres eller å utvides til å returnere to svar.
* ***Avsenderen kan velge:*** avsenderen kan fortsatt velge mellom utskriftstjenesten og Altinn Digital Post (DPV) i punkt 4.
* ***Videreføring:*** logikken ligger i Service Registry i dag.

## Konsekvenser

* **Positivt:** avsenderen gjør samme oppslag mot SR-light som for de andre tjenestene. Reglene ligger på ett sted, så endres de, skjer endringen i SR-light og ikke hos hver avsender.
* **Negativt:** SR-light blir mer enn et enkelt oppslag og må kjenne reglene for vedtak til innbygger.
* **Risiko / forutsetninger:**

## Praktiske regler

* **Gjør dette:** ha Altinn Digital Post (DPV) som fallback for vedtak til innbygger i SR-light.
* **Ikke gjør dette:**
