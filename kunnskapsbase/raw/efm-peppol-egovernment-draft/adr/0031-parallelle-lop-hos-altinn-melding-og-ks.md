---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/adr/0031-parallelle-lop-hos-altinn-melding-og-ks.html
ingested: 2026-11-30
sha256: f62b47a9c4010d84b736b360318a10f968a353ae77079fa55dfcc0e58eeb5186
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](../index.md)

# ADR 0031: Parallelle løp hos Altinn Melding og KS under migreringa

* **Status:** Avgjort
* **Dato:** 2026-10-27
* **Erstattar:** ingen
* **Erstatta av:** -
* **Gjeld:** Migrering, Arkitektur

## Kontekst

Altinn Melding og KS er plattformer som er hjørne 4 og leverer vidare i sin eigen kanal (ADR 0004). I løysinga med integrasjonspunkt tek dei imot meldingar på kvar sin måte. Altinn Melding (DPV) tek imot gjennom DPV Proxy. KS tek imot gjennom SvarUt og SvarInn (DPF). I målarkitekturen tek dei imot over Peppol, gjennom kvart sitt aksesspunkt.

For verksemder som tek imot sjølve, trengst ei bru (ADR 0030). Avsendaren og mottakaren kan vere på kvar sin transport, og når då ikkje kvarandre. For plattformene er situasjonen ein annan. Plattforma er éin mottakar for mange, og kan ta imot på begge transportane samtidig. KS sender òg meldingar på vegner av kommunane, og mottakarane kan då vere anten på Peppol eller på løysinga med integrasjonspunkt.

Spørsmålet er korleis plattformene skal gå over til Peppol.

## Vurderte alternativ

* **A — Hard overgang på fast dato**: plattforma byter frå løysinga med integrasjonspunkt til Peppol på ein fast dato, for alle avsendarar samtidig.
  + **Fordel:** plattforma slepp å drifte to transportar samtidig.
  + **Ikkje valt:** alle avsendarar må vere klare på same dag, og dei som ikkje er det, når ikkje plattforma.
* **B — Bru hos avsendaren, som for verksemder (ADR 0030)**: integrasjonspunktet til avsendaren vel transport òg for meldingar til plattformene.
  + **Fordel:** same modell for alle mottakarar.
  + **Ikkje valt:** plattforma tek imot på begge transportane, så avsendaren når fram uansett kva transport han brukar. Ei bru hos avsendaren gir difor ingenting ekstra.
* **C — Parallelle løp hos plattforma**: plattforma tek imot både på løysinga med integrasjonspunkt og over Peppol gjennom heile migreringsperioden. Avsendarane går over til Peppol i eige tempo. Når KS sender på vegner av ein kommune, slår KS opp mottakaren i SR-light eller i SML/SMP. Tek mottakaren imot over Peppol (ADR 0033), sender KS over Peppol, og elles på løysinga med integrasjonspunkt.
  + **Fordel:**
    - Avsendarane går over i eige tempo og når plattforma heile tida.
    - Avsendarane treng inga bru.
    - KS når alle mottakarar, anten dei er på Peppol eller ikkje.
  + **Ulempe:**
    - Plattformene må ha to inngangar i drift samtidig gjennom migreringsperioden. For Altinn Melding er det DPV Proxy og Altinn Melding Proxy. For KS er det SvarUt og SvarInn og aksesspunktet til KS.
    - KS må slå opp i SML/SMP og kunne sende på begge transportane.

## Avgjerd

Vi vel **alternativ C — Altinn Melding og KS tek imot på både løysinga med integrasjonspunkt og Peppol gjennom migreringsperioden, og KS vel transport når kommunen sender**.

I migreringsperioden slår avsendaren opp i SR-light (ADR 0002). SR-light returnerer anten ein leveringsveg over Peppol, eller at meldinga må gå på løysinga med integrasjonspunkt.

## Grunngiving

* **Plattforma kan ta imot på begge transportane:** avsendaren når fram uansett kva transport han brukar.
* **Gradvis overgang:** avsendarane går over i eige tempo, utan ein felles dato.
* **Inga bru hos avsendaren:** det er nok at plattforma tek imot på begge transportane.
* **KS når alle:** når KS vel transport, kjem meldingar frå kommunen fram til mottakarar som framleis brukar integrasjonspunkt.

## Konsekvensar

* **Positivt:**
  + Overgangen kan gjerast gradvis.
  + Ingen avsendarar mistar kontakten med plattformene.
* **Negativt:**
  + Altinn Melding og KS må ha to inngangar i drift samtidig gjennom migreringsperioden.
  + KS må ha logikk for å velje transport når kommunen sender.
* **Risiko / føresetnader:**
  + Dagens løp kan først skruast av når alle avsendarar har gått over til Peppol.
  + KS må kunne sende på løysinga med integrasjonspunkt så lenge det finst mottakarar som ikkje tek imot over Peppol.

## Praktiske reglar

* **Gjer dette:**
  + Ta imot på både løysinga med integrasjonspunkt og Peppol gjennom migreringsperioden.
  + Når KS sender på vegner av ein kommune, send over Peppol dersom mottakaren tek imot over Peppol (ADR 0033), og elles på løysinga med integrasjonspunkt.
* **Ikkje gjer dette:** ikkje skru av dagens løp før alle avsendarar har gått over til Peppol.
