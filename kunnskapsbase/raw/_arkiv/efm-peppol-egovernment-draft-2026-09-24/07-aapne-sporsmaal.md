---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/07-aapne-sporsmaal.html
ingested: 2026-10-05
sha256: a31fbed69f19401e9b764a3c5c9d453dfec8e70187b9e47fad4dc7501d1cc64e
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](index.md)

|  |  |
| --- | --- |
| [← Forrige: DPI-alignment](06e-migrering-dpi.md) | [Innhold](index.md) |

# 7. Åpne spørsmål

| # | Spørsmål | Berører | Status |
| --- | --- | --- | --- |
| 2 | Prioritet i det signerte meldingshodet (jf. [kap. 5](05-meldingsdefinisjon.md#AdministrativeMessage) og [ADR 0007](adr/0007-innholdet-i-det-signerte-meldingshodet.md)): trengs den i målmodellen, og hvis den beholdes, hvem sin kø styrer den — aksesspunktets inn-/utboks (hjørne 2/3) eller mottaksplattformens/fagsystemets behandlingskø (hjørne 4)? Rutingen mellom aksesspunktene skjer uansett på SBDH, så prioriteten påvirker ikke den. | Kap. 4b, 5 | Åpen |
| 3 | Skal det tilbys felles klientbibliotek for ASiC-E-bygging og CMS-kryptering, slik at fagsystemleverandørene slipper å implementere dette selv (jf. [komponentene i kap. 3](03-maalarkitektur.md#M%C3%A5larkitektur))? | Kap. 3, 4 | Åpen |
| 4 | Hvilken krypteringsalgoritme skal benyttes? I dag brukes AES-256-CBC (CMS). Bør man vurdere post-kvantesikre (PQC) algoritmer? | Kap. 4, 5 | Åpen |
| 5 | «På vegne av»-adressering: hvordan håndteres databehandler/avsendervirksomhet-skillet i SBDH og Maskinporten-token (consumer/supplier)? | Kap. 5 | Åpen |
| 7 | Tilfredsstiller Peppol AS4 sine grenser for meldingsstørrelse (spesifikasjon vs. praksis hos aksesspunktleverandører, jf. [kap. 3](03-maalarkitektur.md#Transportmodellen%20AS4%20og%20store%20meldinger)) dagens volum og filstørrelser i meldingstjenestene — og hvilke avbøtende tiltak (chunking, ekstern lagring, avtalekrav) er eventuelt nødvendig? | Kap. 3 | Åpen |
| 8 | Dokumentpakke-fingeravtrykket ligger kun i det signerte meldingshodet (JWT, jf. [kap. 4b](04b-integritet.md#Signert%20meldingshode%20%28JWT%29)). Uavklart: korrekt feilhåndtering hos hjørne 4 når fingeravtrykket ikke stemmer med mottatt dokumentpakke (ASiC-E), og om/hvordan replay-angrep håndteres i praksis. | Kap. 4b, 5 | Åpen |
| 10 | DPO brukt direkte uten integrasjonspunkt (jf. [kap. 6a](06a-migrering-dpo.md#DPO-ressursen%20brukt%20direkte%2C%20uten%20integrasjonspunkt)): noen aktører integrerer direkte mot DPO-ressursen i Altinn Formidling i dag, uten et integrasjonspunkt. Migreringsløsningen (bro i integrasjonspunktet) forutsetter at brukeren har et integrasjonspunkt å oppgradere. Hvordan skal denne gruppen migreres — ta i bruk et integrasjonspunkt (med bro) midlertidig, gå rett på aksesspunkt (kun Peppol), eller fortsette mot DPO-ressursen i Altinn inntil videre? | Kap. 6a | Åpen |

---

|  |  |
| --- | --- |
| [← Forrige: DPI-alignment](06e-migrering-dpi.md) | [Innhold](index.md) |
