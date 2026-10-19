---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/adr/0018-scope-per-meldingstjeneste.html
ingested: 2026-10-12
sha256: 8f0f31b50185fe3408c50c5be6403e3672753f8bf5f2443cf3919f79a0a694a8
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](../index.md)

# ADR 0018: Scope per meldingstjeneste i Maskinporten

* **Status:** Foreslått
* **Dato:** 2026-10-08
* **Erstatter:** ingen
* **Erstattet av:** –
* **Berører:** Sikkerhet, Arkitektur

## Kontekst

Avsenderen må hente et Maskinporten-token med riktig scope før sending. Tokenet brukes mot aksesspunktet og legges i det signerte meldingshodet (kap. 4b). ADR 0017 sier at tokenet bare skal ha det scopet tjenesten krever.

* **Avsenderen vet ikke alltid hvilken tjeneste meldingen går til:** for DPO, DPV og DPF avgjør oppslaget mot SR-light leveringsveien. Med Altinn-fallback (ADR 0002) kan en melding til en virksomhet gå til Altinn (DPV) i stedet for til mottakerens eget aksesspunkt (DPO), og en melding til en kommune kan gå via KS (DPF).
* **Hvis scopet følger tjenesten:** med ett scope for hver av DPO, DPV og DPF måtte SR-light også returnere hvilket scope avsenderen skal hente. Avsenderen kan først hente tokenet etter oppslaget.
* **DPI og DPH er annerledes:** avsendere av DPI og DPH vet hva de sender. DPI har allerede et eget scope. DPH er helsemeldinger med egne krav og en egen mottaksplattform (NHN).

## Vurderte alternativer

* **A — Ett scope per tjeneste for alle:** egne scope for DPO, DPV, DPF, DPI og DPH. *Fordel:* finest mulig tilgangsstyring, og et misbrukt token gjelder bare én tjeneste. *Forkastet fordi* SR-light da også må returnere scopet, og avsenderen kan ikke hente tokenet før leveringsveien er kjent.
* **B — Ett felles scope for alle tjenestene:** ett eGovernment-scope for DPO, DPV, DPF, DPI og DPH. *Fordel:* enklest for avsenderen. *Forkastet fordi* DPI allerede har sitt eget scope, og et misbrukt token ville gitt tilgang til alle tjenestene, også helsemeldinger (ADR 0017).
* **C — Felles eGovernment-scope for DPO, DPV og DPF, egne scope for DPI og DPH:** de tre tjenestene der SR-light avgjør leveringsveien, deler ett scope. DPI beholder sitt eksisterende scope, og DPH får et eget.

## Beslutning

Vi velger **alternativ C — ett felles eGovernment-scope for DPO, DPV og DPF, og egne scope for DPI og DPH**.

## Begrunnelse

* ***SR-light slipper å returnere scope:*** avsenderen kan hente tokenet uten å vite om meldingen ender i DPO, DPV eller DPF.
* ***Følger leveringsveien:*** de tre tjenestene som deler scope, er nettopp de der SR-light avgjør leveringsveien, også med Altinn-fallback.
* ***DPI og DPH vet hva de sender:*** avsenderen kan hente tokenet med riktig scope uten å slå opp i SR-light.
* ***DPI er allerede etablert:*** det eksisterende DPI-scopet videreføres.
* ***Helsemeldinger holdes adskilt:*** et eget DPH-scope gjør at et token for de andre tjenestene ikke gir tilgang til helsemeldinger.

## Konsekvenser

* **Positivt:** avsenderne forholder seg til tre scope i stedet for fem. SR-light trenger ikke vite noe om scope.
* **Negativt:** scopet skiller ikke mellom DPO, DPV og DPF. Et misbrukt eGovernment-token gjelder alle tre (jf. ADR 0017). Skal det styres hvem som kan sende til en bestemt mottaksplattform, for eksempel Altinn eller KS, må det gjøres på annen måte enn med scope, for eksempel med tilgangslister hos plattformen.
* **Risiko / forutsetninger:**
  + Scopenavnene er ikke bestemt. «eGovernment» er et arbeidsnavn.
  + Hvordan dette passer med et eget scope for informasjon til innbygger, som ADR 0015 nevner som eksempel, må avklares nå som Digital DPV migreres inn i DPI (kap. 3c).
  + Om tilgangsstyring hos mottakeren i det hele tatt skal bruke Maskinporten-token, er ikke avklart (ADR 0012).

## Praktiske regler

* **Gjør dette:** hent token med eGovernment-scopet for DPO, DPV og DPF, med DPI-scopet for DPI og med DPH-scopet for DPH.
* **Ikke gjør dette:** ikke la SR-light returnere scope, og ikke lag egne scope for DPO, DPV og DPF hver for seg.
