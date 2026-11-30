---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/03d-dpf-maalarkitektur.html
ingested: 2026-11-30
sha256: 73660737424deae9434b5e2cc1f7d4757ed61e4c0cee99037f15dfe885985ca7
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](index.md)

|  |  |  |
| --- | --- | --- |
| [← Førre: Målarkitektur for DPV](03c-dpv-maalarkitektur.md) | [Innhald](index.md) | [Neste: Målarkitektur for DPH →](03e-dph-maalarkitektur.md) |

# 3d. Målarkitektur for DPF

Denne sida samlar det som er **særeige for DPF** i målarkitekturen. Det som er felles for meldingstenestene, og samanlikningane mellom dei, ligg i [kap. 3](03-maalarkitektur.md).

## Innhald

* [Adressering til rett mottakarsystem](03d-dpf-maalarkitektur.md#Adressering%20til%20rett%20mottakarsystem)
* [Sjå også](03d-dpf-maalarkitektur.md#Sj%C3%A5%20ogs%C3%A5)

## Adressering til rett mottakarsystem

Ein mottakarorganisasjon, til dømes ein kommune, kan ha fleire mottakarsystem og fagsystem. For å adressere meldinga til rett mottakarsystem oppgir avsendaren forsendelsestypen i arkivmeldinga (jf. [kap. 5](05-meldingsdefinisjon.md#Fr%C3%A5%20dagens%20situasjon%20til%20meir%20standardiserte%20prosessar)).

Så lenge arkivmeldinga blir brukt, er det nok å adressere meldinga til organisasjonsnummeret til kommunen. Når meldinga kjem fram til KS-plattforma, rutar KS ho til rett mottakarsystem ut frå forsendelsestypen.

Seinare kan finkorna adressering brukast til det same (jf. [kap. 5](05-meldingsdefinisjon.md#Finkorna%20%28utvida%29%20adressering) og [ADR 0006](adr/0006-plassering-av-finkorna-adressering.md)). Då kan til dømes både organisasjonsnummeret og forsendelsestypen bli oppgitt i det signerte meldingshovudet (JWT).

## Sjå også

* [Kap. 3 — adresseoppslag](03-maalarkitektur.md#Adresseoppslag): kva SR-light svarar for DPF
* [Kap. 3a — meldingsflyt](03a-meldingsflyt.md#DPF): sekvensdiagram for DPF
* [Kap. 4a — kryptering](04a-kryptering.md#DPF%20til%20plattformsertifikatet%20til%20KS): krypteringa blir terminert på plattforma til KS
* [Kap. 6c — migrering av DPF](06c-migrering-dpf.md)

---

|  |  |  |
| --- | --- | --- |
| [← Førre: Målarkitektur for DPV](03c-dpv-maalarkitektur.md) | [Innhald](index.md) | [Neste: Målarkitektur for DPH →](03e-dph-maalarkitektur.md) |
