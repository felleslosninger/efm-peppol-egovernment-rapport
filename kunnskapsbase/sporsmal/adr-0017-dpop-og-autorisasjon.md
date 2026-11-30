---
title: "Spørsmål: Er DPoP rett tiltak for tokenet i meldingshovudet (ADR 0017)?"
created: 2026-10-19
updated: 2026-11-30
type: sporsmal
tags: [autorisasjon, integritet, adr, scope, lommebok]
sources:
  - "[[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/0017-avgrense-misbruk-av-maskinporten-token-i-meldingshovudet]]"
  - "[[kunnskapsbase/raw/efm-peppol-egovernment-draft/04b-integritet]]"
  - "[[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/0012-autentisering-og-tilgangsstyring]]"
  - "[[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/0018-scope-per-meldingsteneste]]"
provenance: advisory
confidence: medium
---

# Spørsmål: Er DPoP rett tiltak for tokenet i meldingshovudet (ADR 0017)?

**Spørsmål (Rune, 13.10):** NHN krev DPoP. Er det feil fokus når ei ende-til-ende-kryptert melding vernar seg sjølv?

**Svar (samandrag):**
1. **DPoP er kanaltryggleik** for HTTP-kall (metode, URL, tid). Hj. 4 tek imot ei melding, ikkje eit kall frå avsendaren — ADR 0017 seier det sjølv.
2. **Signaturen er «proof of possession» på meldingsnivå.** Kryptering åleine er ikkje nok (alle kan kryptere til ein offentleg nøkkel); signatur + meldings-ID + tidspunkt + duplikatkontroll gjer jobben.
3. **Framlegg til ADR 0017:** nytt alternativ **F** — tokenet i den krypterte delen til hj. 4 (ADR-en har alt A–E). Avgjerd B + F, med C (DPoP) på API-ledda (hj.1↔2, hj.3↔4, plattform↔EPJ). Premisset om at hj. 2 og 3 skal verifisere tokenet bør utfordrast.
4. **Djupare (Rune):** at aksesspunkta verifiserer forretningsautorisasjon i nyttelasta endrar strengt teke Peppol. Løyvet er same mønster som «approved supplier»-attestasjonen i EUBW, og høyrer til lag 3. Spørsmålet høyrer heime i ADR 0012 — sjå [[kunnskapsbase/omgrep/arkitekturprinsipp]] (døme 2).

## Oppdatering 30.11.2026: utkastet 26.11 og revidert standpunkt
**Kva Digdir har avgjort:**
- **ADR 0017 → B**, med DPoP *berre* på HTTP-ledda til referanse-API-et. Hj.3 og hj.4 får ei melding, ikkje eit HTTP-kall. Det er i tråd med punkt 1 og 3 over. ^[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/0017-avgrense-misbruk-av-maskinporten-token-i-meldingshovudet.md]
- **ADR 0012 → D**: Maskinporten-token «der det er behov for tilgangsstyring», og alle hjørne kan bruke det (hj.2 avvise, hj.3 nekte å ta imot, hj.4 nekte å behandle). Grunngiving: tokenet kan kontrollerast før levering, så misbruk blir stoppa, ikkje oppdaga etterpå. ^[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/0012-autentisering-og-tilgangsstyring.md]
- **ADR 0018 → C**: eitt felles eGovernment-scope for meldingar til verksemder, Altinn og KS; eigne scope for DPI og helsemeldingar. ^[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/0018-scope-per-meldingsteneste.md]

**Revidert standpunkt (Rune, 30.11):** Punkt 4 over («løyvet høyrer til lag 3») er for strengt. «Fail fast» er eit gyldig argument for kontroll hos hj.2 og hj.3, og scopet er nasjonale Digdir-tenester, ikkje alle typar aktørar. Krava er at:
1. kravet om token **heng saman med endepunktet** (teneste, prosess eller dokumenttype), ikkje er eit blankokrav på alle meldingar i nettverket. Eit blankokrav ville gjere Maskinporten til portvaktar for heile lag 1 og stengje ute utanlandske avsendarar (P1, P2);
2. hj.4 har det siste ordet om kva som blir behandla.

**Kommentar til ADR 0018 (advisory, godkjent av Rune 30.11):** Vurderinga er for snever. Alle tre alternativa delar scopet etter *leveringsveg*. Det valde alternativet gir eitt grovt scope der eit misbrukt token gjeld verksemder, Altinn og KS samla. Alternativ som burde vore vurderte:
- **Scope per teneste, prosess eller dokumenttype.** Avsendaren veit kva hen sender (ADR 0018 brukar sjølv dette argumentet for DPI og helse), så argumentet om at tokenet må hentast etter oppslaget fell bort.
- **Kravet kunngjort per endepunkt** i oppslaget (SMP eller SR-light). Prosessar utan krav forblir opne.
- **På sikt: attestasjonar i lommebøker** («godkjend avsendar», autorisert tenesteleverandør), utferda av tenesteeigaren. Lever lenger enn eit token, kan trekkjast tilbake og fungerer over landegrensene (rapporten 2.2, P4).

Innarbeidd i rapporten 4.1 og vedlegg B (radene «Autorisasjon» og «Scope»).

Relatert: [[kunnskapsbase/omgrep/signert-meldingshovud]] · [[kunnskapsbase/einingar/norsk-helsenett]] · [[kunnskapsbase/einingar/ebw]]
