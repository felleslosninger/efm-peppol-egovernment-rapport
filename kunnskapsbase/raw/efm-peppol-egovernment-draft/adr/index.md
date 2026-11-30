---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/adr/
ingested: 2026-11-30
sha256: 71a413e7e05a5a4d323f4094426a4d5efec8d26b660dd32cfb3fc9b563dd84ef
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](../index.md)

[Innhald](../index.md)

# Arkitekturavgjerder (ADR)

Kvar fil under `adr/` dokumenterer **éi** arkitekturavgjerd (Architecture Decision Record). Ein ADR med status *Avgjort* som ikkje er erstatta, er bindande for kapitla. Som ei mellombels ordning i utkastfasen, og ikkje seinare, kan eksisterande ADR-ar endrast direkte, også når dei er avgjorde. Når utkastet er ferdig, blir ein avgjord ADR ikkje endra — han blir erstatta av ein ny.

**Statusmarkering i lista:** Avgjort i vanleg skrift, *Foreslått* i kursiv, ~~Forkasta~~ og ~~Erstatta~~ med gjennomstreking.

ADR-ane er grupperte etter tema.

## Oppslag og adressering

| Nr. | Tittel | Status |
| --- | --- | --- |
| 0002 | *[SR-light som det eine oppslaget til avsendaren](0002-sr-light-som-det-eine-oppslaget-til-avsendaren.md)* | *Foreslått* |
| 0003 | [Nøkkeldistribusjon utanfor Peppol](0003-nokkeldistribusjon-utanfor-peppol.md) | Avgjort |
| 0001 | [Bruk av kanal hos avsendar](0001-bruk-av-kanal-hos-avsendar.md) | Avgjort |
| 0006 | [Plassering av finkorna adressering](0006-plassering-av-finkorna-adressering.md) | Avgjort |
| 0029 | *[Adressering av meldingar til Norsk helsenett](0029-adressering-til-norsk-helsenett.md)* | *Foreslått* |

## Meldingsformat

| Nr. | Tittel | Status |
| --- | --- | --- |
| 0005 | [AdministrativeMessage som payload i Peppol-transporten](0005-administrativemessage-som-payload-i-peppol.md) | Avgjort |
| 0007 | *[Innhaldet i det signerte meldingshovudet (JWT)](0007-innhaldet-i-det-signerte-meldingshovudet.md)* | *Foreslått* |
| 0032 | *[Utviding av metadata i meldingshovudet](0032-utviding-av-metadata-i-meldingshovudet.md)* | *Foreslått* |
| 0027 | [ASiC-E som format for dokumentpakka](0027-asic-e-som-dokumentpakke.md) | Avgjort |
| 0009 | [Forretningsmeldinga ligg alltid i ASiC-E-containeren](0009-forretningsmeldinga-ligg-i-asic-containeren.md) | Avgjort |
| 0036 | [Dagens meldingsformat over Peppol](0036-dagens-meldingsformat-over-peppol.md) | Avgjort |
| 0019 | [Handtering av store meldingar](0019-handtering-av-store-meldingar.md) | Avgjort |
| 0037 | *[Eksterne vedlegg til forretningsmeldinga](0037-eksterne-vedlegg-til-forretningsmeldinga.md)* | *Foreslått* |

## Kryptering og signatur

| Nr. | Tittel | Status |
| --- | --- | --- |
| 0028 | [CMS som format for ende-til-ende-kryptering](0028-cms-for-ende-til-ende-kryptering.md) | Avgjort |
| 0004 | [Kryptering til sertifikatet til plattforma når mottakaren tek imot gjennom ei plattform](0004-kryptering-til-sertifikatet-til-plattforma.md) | Avgjort |
| 0016 | [Post-kvantesikker ende-til-ende-kryptering med CMS](0016-post-kvantesikker-ende-til-ende-kryptering.md) | Avgjort |
| 0024 | [Post-kvantesikre signaturar](0024-post-kvantesikre-signaturar.md) | Avgjort |
| 0026 | [Kva som avgjer om ei melding blir kryptert](0026-kva-som-avgjer-om-ei-melding-blir-kryptert.md) | Avgjort |

## Tilgang og autorisasjon

| Nr. | Tittel | Status |
| --- | --- | --- |
| 0012 | [Autentisering og tilgangsstyring hos mottakaren](0012-autentisering-og-tilgangsstyring.md) | Avgjort |
| 0017 | [Avgrense misbruk av Maskinporten-tokenet i meldingshovudet](0017-avgrense-misbruk-av-maskinporten-token-i-meldingshovudet.md) | Avgjort |
| 0018 | [Scope per meldingsteneste i Maskinporten](0018-scope-per-meldingsteneste.md) | Avgjort |
| 0020 | [Sending og mottak på vegner av](0020-sending-og-mottak-paa-vegner-av.md) | Avgjort |

## Altinn-fallback og innbyggjar

| Nr. | Tittel | Status |
| --- | --- | --- |
| 0008 | [Ingen Altinn-fallback når leveringa feilar](0008-ingen-altinn-fallback-ved-leveringsfeil.md) | Avgjort |
| 0014 | [Meldingar til innbyggjarar: Altinn-fallback](0014-meldingar-til-innbyggjarar-altinn-fallback.md) | Avgjort |
| 0015 | [Informasjon til innbygger: Overstyring av reservasjon](0015-informasjon-til-innbygger-overstyring-av-reservasjon.md) | Avgjort |
| 0021 | [Sikkerheitsnivå 4 kan rutast til Altinn](0021-sikkerheitsniva-4-til-altinn.md) | Avgjort |
| 0035 | *[Prosess og dokumenttype for Digital DPV](0035-prosess-og-dokumenttype-for-digital-dpv.md)* | *Foreslått* |

## Taushetsbelagt

| Nr. | Tittel | Status |
| --- | --- | --- |
| 0010 | [Krav om varslingsevne for å ta imot taushetsbelagt](0010-varslingskrav-for-taushetsbelagt.md) | Avgjort |
| 0011 | [Taushetsbelagt skal vere ein eigen, identifiserbar prosess i SMP](0011-taushetsbelagt-eigen-prosess-i-smp.md) | Avgjort |

## Kvitteringar og statusar

| Nr. | Tittel | Status |
| --- | --- | --- |
| 0022 | [Kvitteringar og statusar frå mottakaren som eigne Peppol-meldingar](0022-kvitteringar-og-statusar-fra-mottakaren.md) | Avgjort |
| 0023 | [Transportstatusar](0023-transportstatusar.md) | Avgjort |

## Migrering

| Nr. | Tittel | Status |
| --- | --- | --- |
| 0030 | [Bru i integrasjonspunktet under migreringa](0030-bru-i-integrasjonspunktet-under-migreringa.md) | Avgjort |
| 0031 | [Parallelle løp hos Altinn Melding og KS under migreringa](0031-parallelle-lop-hos-altinn-melding-og-ks.md) | Avgjort |
| 0033 | [Val av transport i migreringsperioden](0033-val-av-transport-i-migreringsperioden.md) | Avgjort |
| 0034 | [Meldingar til mottakarar utan integrasjonspunkt](0034-meldingar-til-mottakarar-utan-integrasjonspunkt.md) | Avgjort |

## Implementasjon

| Nr. | Tittel | Status |
| --- | --- | --- |
| 0013 | [Referanse-API for hjørne 1↔2 og 3↔4](0013-referanse-api-hjorne-1-2-og-3-4.md) | Avgjort |
| 0025 | [Felles bibliotek for ASiC-E og CMS](0025-felles-bibliotek-for-asic-e-og-cms.md) | Avgjort |

Ny ADR blir skriven med utgangspunkt i malen [ADR 0000: Mal for nye ADR-ar](0000-mal-for-ny-adr.md).

[Innhald](../index.md)
