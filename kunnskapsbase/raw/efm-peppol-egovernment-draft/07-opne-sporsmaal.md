---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/07-opne-sporsmaal.html
ingested: 2026-11-30
sha256: f3fd487d0d1238e07c1c701a9d37ce2dee1a102432e3b51bd1f1d478b7bd2954
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](index.md)

|  |  |
| --- | --- |
| [← Førre: DPI-samordning](06e-migrering-dpi.md) | [Innhald](index.md) |

# 7. Opne spørsmål

| # | Spørsmål | Gjeld | Status |
| --- | --- | --- | --- |
| 8 | Fingeravtrykket av dokumentpakka ligg i det signerte meldingshovudet (JWT) og ingen andre stader (jf. [kap. 4b](04b-integritet.md#Signert%20meldingshovud%20%28JWT%29)). To ting er uavklarte. Det eine er korleis hjørne 4 skal handtere at fingeravtrykket ikkje stemmer med den mottekne dokumentpakka (ASiC-E). Det andre er om og korleis replay-angrep blir handterte i praksis. | Kap. 4b, 5 | Open |
| 10 | DPO brukt direkte utan integrasjonspunkt (jf. [kap. 6a](06a-migrering-dpo.md#DPO-ressursen%20brukt%20direkte%2C%20utan%20integrasjonspunkt)): nokre aktørar integrerer direkte mot DPO-ressursen i Altinn Formidling i dag, utan eit integrasjonspunkt. Migreringsløysinga (bru i integrasjonspunktet) føreset at brukaren har eit integrasjonspunkt å oppgradere. Korleis skal denne gruppa migrerast? Ho kan bruke ei bru mellom Peppol og Altinn Formidling, anten integrasjonspunktet mellombels eller ei eiga bru. Ho kan gå rett på aksesspunkt, altså Peppol utan Altinn. Eller ho kan halde fram mot DPO-ressursen i Altinn inntil vidare. | Kap. 6a | Open |
| 13 | DPoP mot referanse-API-et (jf. [ADR 0017](adr/0017-avgrense-misbruk-av-maskinporten-token-i-meldingshovudet.md) og [ADR 0013](adr/0013-referanse-api-hjorne-1-2-og-3-4.md)): DPoP blir brukt der det er eit HTTP-kall, det vil seie når kunden brukar referanse-API-et mot aksesspunktet sitt. Hjørne 3 og 4 får ei melding og ikkje eit HTTP-kall, så tokenet i meldingshovudet blir ikkje bunde med DPoP der. Det er ikkje avklart om Maskinporten kan utstede DPoP-token, og korleis DPoP skal brukast i referanse-API-et. | Kap. 4b, ADR 0013, ADR 0017 | Open |
| 15 | Sending frå helsenettet (jf. [kap. 3e](03e-dph-maalarkitektur.md#Sending%20fr%C3%A5%20helsenettet)): når NHN sender ei helsemelding ut over Peppol, er NHN-sida avsendar i hjørne 1 og 2. Adapteren må finne organisasjonsnummeret til mottakaren ut frå HER-id-en. Korleis skal adapteren starte sendinga? Alternativ A er at NHN pushar meldinga til adapteren. Alternativ B er at adapteren pollar på HER-id-ane. | Kap. 3e | Open |

---

|  |  |
| --- | --- |
| [← Førre: DPI-samordning](06e-migrering-dpi.md) | [Innhald](index.md) |
