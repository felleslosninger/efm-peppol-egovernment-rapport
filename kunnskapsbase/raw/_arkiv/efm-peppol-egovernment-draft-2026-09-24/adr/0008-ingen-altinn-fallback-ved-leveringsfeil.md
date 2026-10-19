---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/adr/0008-ingen-altinn-fallback-ved-leveringsfeil.html
ingested: 2026-10-05
sha256: b5bc533a95743cc4361325b2d94b8e7904e292e0ab12aad348cdfdf7caeb88ff
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](../index.md)

# ADR 0008: Ingen Altinn-fallback når leveringen feiler

* **Status:** Besluttet
* **Dato:** 2026-09-14
* **Forfatter:** Teamet
* **Erstatter:** ingen
* **Erstattet av:** -
* **Berører:** Arkitektur, Transport

## Kontekst

Mottakerens registrering i SMP for en prosess og dokumenttype sier hvor meldinger skal leveres. Altinn er samtidig registrert som universelt mottak, og er dermed alltid tilgjengelig. Det gjør det nærliggende å sende meldingen til Altinn i stedet når leveringen feiler, f.eks. når aksesspunktet i den andre enden ikke svarer. En melding som havner i Altinn hos en mottaker som ikke bruker Altinn til dette, kan imidlertid bli liggende ubehandlet uten at noen oppdager det.

Fallback ved *oppslag* er noe annet og er allerede besluttet (ADR 0002): er mottakeren ikke registrert for prosessen, returnerer SR-light Altinns deltaker-ID med Altinns plattformsertifikat, og meldingen adresseres dit fra starten av. Denne ADR-en gjelder tilfellene der mottakeren *er* registrert, og leveringen dit feiler.

## Vurderte alternativer

* **A — Fall tilbake til Altinn ved feil**: feiler leveringen til den registrerte mottaksveien, sendes meldingen til Altinn i stedet. Fordel: meldingen kommer fram et sted. Ulempe: det overstyrer mottakerens eget valg av mottakssystem, og meldingen kan bli liggende i en innboks ingen følger med på. Meldingen må dessuten krypteres på nytt, til Altinns plattformsertifikat.
* **B — Ingen Altinn-fallback ved feil**: leveringen følger den veien mottakeren har registrert. Feiler den, feiler meldingen.

## Beslutning

Vi velger **alternativ B — ingen Altinn-fallback ved feil**: en melding som feiler på vei til den leveringsveien mottakeren har registrert, skal ikke sendes til Altinn i stedet.

## Begrunnelse

* **Mottakerens valg er bindende:** registreringen i SMP sier hvor mottakeren kan ta imot meldingen og behandle den. Å sende til Altinn fordi den avtalte veien er nede, er å overstyre det valget.
* **Levert er ikke det samme som framme:** en melding som havner i Altinn hos en mottaker som ikke følger med der, framstår som levert for avsenderen, men er i praksis ikke kommet fram.
* **Kryptering av meldingen:** Altinn kan ikke lese en melding som er kryptert til mottakerens nøkkel, så den må krypteres på nytt til Altinns plattformsertifikat (ADR 0004).

## Konsekvenser

* **Positivt:** forutsigbart for mottakeren, som vet at meldinger kommer dit den har sagt. Enklere sendeløp uten alternative ruter.
* **Negativt:** en melding stopper når mottaksveien er nede. Ansvaret for hva som skjer videre legges på avsenderen.
* **Risiko / forutsetninger:** forutsetter at mottakere holder registreringen sin i SMP oppdatert.

## Praktiske regler

* **Gjør dette:** lever meldingen til den veien mottakeren har registrert.
* **Ikke gjør dette:** ikke send meldingen til Altinn fordi leveringen til mottakerens endepunkt i SMP feilet.
