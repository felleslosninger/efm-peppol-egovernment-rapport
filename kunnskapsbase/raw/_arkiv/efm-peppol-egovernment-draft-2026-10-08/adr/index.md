---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/adr/
ingested: 2026-10-12
sha256: f209e33ca8fda2ab899732d28f5b237bc2d511feea15ab263cbd749cb60b858c
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](../index.md)

[Innhold](../index.md)

# Arkitekturbeslutninger (ADR)

Hver fil under `adr/` dokumenterer **én** arkitekturbeslutning (Architecture Decision Record). En ADR med status *Besluttet* som ikke er erstattet, er bindende for kapitlene. En besluttet ADR endres ikke — den erstattes av en ny.

**Statusmarkering i listen:** Besluttet i vanlig skrift, *Foreslått* i kursiv, ~~Forkastet~~ og ~~Erstattet~~ med gjennomstreking.

| Nr. | Tittel | Status | Dato |
| --- | --- | --- | --- |
| 0001 | [Bruk av kanal hos avsender](0001-bruk-av-kanal-hos-avsender.md) | Besluttet | 2026-09-14 |
| 0002 | [SR-light som avsenderens ene oppslag](0002-sr-light-som-avsenderens-ene-oppslag.md) | Besluttet | 2026-09-17 |
| 0003 | [Nøkkeldistribusjon utenfor Peppol](0003-nokkeldistribusjon-utenfor-peppol.md) | Besluttet | 2026-09-17 |
| 0004 | [Kryptering til plattformens sertifikat når mottakeren ikke selv er i Peppol](0004-kryptering-til-plattformens-sertifikat.md) | Besluttet | 2026-09-18 |
| 0005 | [AdministrativeMessage som payload i Peppol-transporten](0005-administrativemessage-som-felles-peppol-konvolutt.md) | Besluttet | 2026-09-18 |
| 0006 | [Finkornet adressering på meldingsnivå i det signerte meldingshodet](0006-finkornet-adressering-paa-meldingsnivaa.md) | Besluttet | 2026-09-18 |
| 0007 | *[Innholdet i det signerte meldingshodet (JWT)](0007-innholdet-i-det-signerte-meldingshodet.md)* | *Foreslått* | 2026-09-18 |
| 0008 | [Ingen Altinn-fallback når leveringen feiler](0008-ingen-altinn-fallback-ved-leveringsfeil.md) | Besluttet | 2026-09-22 |
| 0009 | [Forretningsmeldingen ligger alltid i ASiC-E-containeren](0009-forretningsmeldingen-ligger-i-asic-containeren.md) | Besluttet | 2026-09-22 |
| 0010 | [Krav om varslingsevne for å motta taushetsbelagt](0010-varslingskrav-for-taushetsbelagt.md) | Besluttet | 2026-09-14 |
| 0011 | *[Taushetsbelagt skal være egen, identifiserbar enhet i SMP](0011-taushetsbelagt-egen-prosess-i-smp.md)* | *Foreslått* | 2026-09-22 |
| 0012 | *[Autentisering og tilgangsstyring hos mottakeren](0012-autentisering-og-tilgangsstyring.md)* | *Foreslått* | 2026-09-22 |
| 0013 | [Referanse-API for hjørne 1↔2 og 3↔4](0013-referanse-api-hjorne-1-2-og-3-4.md) | Besluttet | 2026-09-23 |
| 0014 | [Vedtak til innbygger: Altinn fallback](0014-vedtak-til-innbygger-altinn-fallback.md) | Besluttet | 2026-10-05 |
| 0015 | [Informasjon til innbygger: Overstyring av reservasjon](0015-informasjon-til-innbygger-overstyring-av-reservasjon.md) | Besluttet | 2026-10-05 |
| 0016 | *[Post-kvantesikker ende-til-ende-kryptering med CMS](0016-pqc-for-ende-til-ende-kryptering.md)* | *Foreslått* | 2026-10-07 |
| 0017 | *[Begrense misbruk av Maskinporten-tokenet i meldingshodet](0017-begrense-misbruk-av-maskinporten-token-i-meldingshodet.md)* | *Foreslått* | 2026-10-08 |
| 0018 | *[Scope per meldingstjeneste i Maskinporten](0018-scope-per-meldingstjeneste.md)* | *Foreslått* | 2026-10-08 |

Ny ADR skrives med utgangspunkt i malen [ADR 0000: Mal for nye ADR-er](0000-mal-for-ny-adr.md).

[Innhold](../index.md)
