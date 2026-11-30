---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/adr/0008-ingen-altinn-fallback-ved-leveringsfeil.html
ingested: 2026-11-30
sha256: 03863c6bf3dd35639db9bf593a7bab673996e8f038a35bfd249dcdaddc6062e7
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](../index.md)

# ADR 0008: Ingen Altinn-fallback når leveringa feilar

* **Status:** Avgjort
* **Dato:** 2026-09-22
* **Erstattar:** ingen
* **Erstatta av:** -
* **Gjeld:** Arkitektur, Transport

## Kontekst

Registreringa til mottakaren i SMP for ein prosess og dokumenttype seier kvar meldingar skal leverast. Altinn er samtidig registrert som universelt mottak, og er dermed alltid tilgjengeleg. Det gjer det nærliggjande å sende meldinga til Altinn i staden når leveringa feilar, til dømes når aksesspunktet i den andre enden ikkje svarer. Ei melding som hamnar i Altinn hos ein mottakar som ikkje brukar Altinn til dette, kan likevel bli liggjande ubehandla utan at nokon oppdagar det.

Fallback ved *oppslag* er noko anna (ADR 0002). Er mottakaren ikkje registrert for prosessen, returnerer SR-light deltakar-ID-en til Altinn med plattformsertifikatet til Altinn. Meldinga blir då adressert dit frå starten av. Denne ADR-en gjeld tilfella der mottakaren *er* registrert, og leveringa dit feilar.

## Vurderte alternativ

* **A — Fall tilbake til Altinn ved feil**: feilar leveringa til den registrerte mottaksvegen, blir meldinga send til Altinn i staden.
  + **Fordel:** meldinga kjem fram ein stad.
  + **Ikkje valt:**
    - Det overstyrer valet mottakaren sjølv har gjort av mottakssystem.
    - Meldinga kan bli liggjande i ein innboks ingen følgjer med på.
    - Meldinga må krypterast på nytt, til plattformsertifikatet til Altinn.
* **B — Ingen Altinn-fallback ved feil**: leveringa følgjer den vegen mottakaren har registrert. Feilar ho, feilar meldinga.
  + **Fordel:**
    - Mottakaren veit at meldingar kjem dit han har sagt.
    - Enklare sendeløp utan alternative ruter.
  + **Ulempe:**
    - Ei melding stoppar når mottaksvegen er nede.
    - Ansvaret for kva som skjer vidare, blir lagt på avsendaren.

## Avgjerd

Vi vel **alternativ B — ingen Altinn-fallback ved feil**: ei melding som feilar på veg til den leveringsvegen mottakaren har registrert, skal ikkje sendast til Altinn i staden.

## Grunngiving

* **Valet til mottakaren er bindande:** registreringa i SMP seier kvar mottakaren kan ta imot meldinga og behandle henne. Å sende til Altinn fordi den avtalte vegen er nede, er å overstyre det valet.
* **Levert er ikkje det same som framme:** ei melding kan hamne i Altinn hos ein mottakar som ikkje følgjer med der. Ho framstår då som levert for avsendaren, men har i praksis ikkje kome fram.
* **Kryptering av meldinga:** Altinn kan ikkje lese ei melding som er kryptert til nøkkelen til mottakaren. Ho må difor krypterast på nytt, til plattformsertifikatet til Altinn (ADR 0004).

## Konsekvensar

* **Positivt:**
  + Mottakaren veit at meldingar kjem dit han har sagt.
  + Enklare sendeløp utan alternative ruter.
* **Negativt:**
  + Ei melding stoppar når mottaksvegen er nede.
  + Ansvaret for kva som skjer vidare, blir lagt på avsendaren.
* **Risiko / føresetnader:** mottakarane må halde registreringa si i SMP oppdatert.

## Praktiske reglar

* **Gjer dette:** lever meldinga til den vegen mottakaren har registrert.
* **Ikkje gjer dette:** ikkje send meldinga til Altinn fordi leveringa til endepunktet til mottakaren i SMP feila.
