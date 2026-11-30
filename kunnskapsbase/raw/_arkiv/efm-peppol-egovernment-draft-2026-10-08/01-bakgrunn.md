---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/01-bakgrunn.html
ingested: 2026-10-12
sha256: 7cc032b56145ee9525f8f94a2aef17784040a66ecbc8f061de836be47fe89f6b
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](index.md)

|  |  |
| --- | --- |
| [← Innhold](index.md) | [Neste: Dagens arkitektur →](02-dagens-arkitektur.md) |

# 1. Bakgrunn og mål

## Innhold

* [Bakgrunn](01-bakgrunn.md#Bakgrunn)
* [Drivere for migrering](01-bakgrunn.md#Drivere%20for%20migrering)
* [Mål](01-bakgrunn.md#M%C3%A5l)

## Bakgrunn

eFormidling tilbyr i dag meldingstjenestene:

| Kode | Tjeneste | Transport i dag |
| --- | --- | --- |
| DPO | eFormidlings meldingstjeneste (digital post til offentlig virksomhet) | Altinn Formidling |
| DPV | Altinn digital post til virksomhet | Altinn Melding |
| DPF | KS SvarUt/SvarInn | KS FIKS |
| DPI | Digital post til innbyggere | Peppol eGovernment |
| DPH | Helsemeldinger til fastleger/helsepersonell | NHN EDI 2.0 |

**Integrasjonspunktet** er en programvarekomponent hver virksomhet drifter selv, konfigurert med virksomhetssertifikat. Det slår opp mottakeren i Service Registry og ruter meldingen til riktig transport. DPO, DPV og DPF går gjennom integrasjonspunktet i dag. DPH kommer på integrasjonspunktet. DPI kan gå gjennom integrasjonspunktet, men trenger det ikke — den ligger allerede på Peppol og kan nås direkte via et aksesspunkt.

## Drivere for migrering

* Gir mer standardisert meldingsutveksling på tvers av sektorer og forvaltningsnivå
* Bedre støtte for å sende meldingene til det fagsystemet de skal behandles i
* Legger til rette for bygging av sammenhengende tjenester
* Private virksomheter kan ta imot meldinger direkte i sine fagsystem (ikke mulig med eFormidling)
* Arkitektur i henhold til føringer fra EU og nasjonalt; legger til rette for meldingsutveksling på tvers av landegrensene
* Harmonisering med DPI, som allerede er på Peppol eGovernment

## Mål

* Erstatte lokalt driftet integrasjonspunkt med standardisert eDelivery-meldingsutveksling via Peppol-aksesspunkt.
* Bruke SML/SMP (ELMA) for ruting og kapabilitetsoppslag mellom aksesspunktene.
* Dekke ende-til-ende-behovene Peppol ikke løser — krypteringsnøkkel, fallback-logikk og eventuelt utvidet adressering — gjennom **SR-light**, avsenderens ene oppslag før sending (jf. [kap. 3](03-maalarkitektur.md#Adresseoppslag)).
* Bevare dagens sikkerhetsegenskaper, inkludert ende-til-ende-konfidensialitet og -integritet.
* Gjenbruke etablerte mønstre fra DPI-migreringen der det er mulig.

---

|  |  |
| --- | --- |
| [← Innhold](index.md) | [Neste: Dagens arkitektur →](02-dagens-arkitektur.md) |
