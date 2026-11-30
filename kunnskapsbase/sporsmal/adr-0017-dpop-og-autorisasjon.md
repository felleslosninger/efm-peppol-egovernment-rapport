---
title: "Spørsmål: Er DPoP rett tiltak for tokenet i meldingshovudet (ADR 0017)?"
created: 2026-10-19
updated: 2026-10-19
type: sporsmal
tags: [autorisasjon, integritet, adr]
sources:
  - "[[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/0017-avgrense-misbruk-av-maskinporten-token-i-meldingshovudet]]"
  - "[[kunnskapsbase/raw/efm-peppol-egovernment-draft/04b-integritet]]"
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

Relatert: [[kunnskapsbase/omgrep/signert-meldingshovud]] · [[kunnskapsbase/einingar/norsk-helsenett]] · [[kunnskapsbase/einingar/ebw]]
