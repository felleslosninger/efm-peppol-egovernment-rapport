---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/01-bakgrunn.html
ingested: 2026-11-30
sha256: 1ebad17e47542409404f79b04132c09d8a9d6eb176927f45135bcae4155504b8
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](index.md)

|  |  |
| --- | --- |
| [← Innhald](index.md) | [Neste: Dagens arkitektur →](02-dagens-arkitektur.md) |

# 1. Bakgrunn og mål

## Innhald

* [Bakgrunn](01-bakgrunn.md#Bakgrunn)
* [Omfang](01-bakgrunn.md#Omfang)
* [Drivarar for migrering](01-bakgrunn.md#Drivarar%20for%20migrering)
* [Mål](01-bakgrunn.md#M%C3%A5l)

## Bakgrunn

eFormidling tilbyr i dag meldingstenestene:

| Kode | Teneste | Transport i dag |
| --- | --- | --- |
| DPO | eFormidlings meldingsteneste (digital post til offentleg verksemd) | Altinn Formidling |
| DPV | Altinn digital post til verksemd | Altinn Melding |
| DPF | KS SvarUt/SvarInn | KS FIKS |
| DPI | Digital post til innbyggere | Peppol eGovernment |
| DPH | Helsemeldingar til fastlegar/helsepersonell | NHN EDI 2.0 |

**Integrasjonspunktet** er ein programvarekomponent kvar verksemd driftar sjølv, konfigurert med verksemdssertifikat. Det slår opp mottakaren i Service Registry og rutar meldinga til rett transport. DPO, DPV og DPF går gjennom integrasjonspunktet i dag. DPH er i beta på integrasjonspunktet. DPI kan gå gjennom integrasjonspunktet, men treng det ikkje. Ho ligg allereie på Peppol og kan nåast direkte via eit aksesspunkt.

## Omfang

Utkastet handlar om å flytte DPO, DPV og DPF frå integrasjonspunktet til Peppol. DPH er med som ny teneste. DPI er allereie på Peppol og er med for samordning ([kap. 6e](06e-migrering-dpi.md)). Vedtak til innbygger og informasjon til innbygger er òg med. I dag kan dei leverast til innboksen i Altinn med Digital DPV. I Peppol-modellen blir Digital DPV migrert inn i DPI, med Altinn Melding som ein av leveringsvegane ([kap. 6e](06e-migrering-dpi.md#Digital%20DPV), [ADR 0014](adr/0014-meldingar-til-innbyggjarar-altinn-fallback.md), [ADR 0015](adr/0015-informasjon-til-innbygger-overstyring-av-reservasjon.md)).

## Drivarar for migrering

* Gir meir standardisert meldingsutveksling på tvers av sektorar og forvaltningsnivå
* Betre støtte for å sende meldingane til det fagsystemet dei skal behandlast i
* Legg til rette for å byggje samanhengande tenester
* Private verksemder kan ta imot meldingar direkte i fagsystema sine (ikkje mogleg med eFormidling)
* Arkitekturen er i samsvar med føringar frå EU og nasjonalt, og legg til rette for meldingsutveksling på tvers av landegrensene
* Harmonisering med DPI, som allereie er på Peppol eGovernment

## Mål

* Erstatte lokalt drifta integrasjonspunkt med standardisert eDelivery-meldingsutveksling via Peppol-aksesspunkt.
* Bruke SML/SMP (ELMA) for ruting og kapabilitetsoppslag mellom aksesspunkta.
* Dekkje ende-til-ende-behova Peppol ikkje løyser. Krypteringsnøkkel og fallback-logikk kjem frå **SR-light**, det eine oppslaget avsendaren gjer før sending (jf. [kap. 3](03-maalarkitektur.md#Adresseoppslag)). Finkorna adressering ligg i meldinga ([ADR 0006](adr/0006-plassering-av-finkorna-adressering.md)).
* Ta vare på dagens sikkerheitseigenskapar, inkludert ende-til-ende-konfidensialitet og -integritet.
* Gjere ende-til-ende-krypteringa post-kvantesikker ([ADR 0016](adr/0016-post-kvantesikker-ende-til-ende-kryptering.md)).
* Gjenbruke etablerte mønster frå DPI-migreringa der det er mogleg.

---

|  |  |
| --- | --- |
| [← Innhald](index.md) | [Neste: Dagens arkitektur →](02-dagens-arkitektur.md) |
