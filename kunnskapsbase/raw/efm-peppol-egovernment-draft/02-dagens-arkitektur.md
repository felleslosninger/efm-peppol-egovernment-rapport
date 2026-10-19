---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/02-dagens-arkitektur.html
ingested: 2026-10-12
sha256: c198918528d099acf7b46081754a45d1b61bdec718df3cdde4948a96f80615b4
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](index.md)

|  |  |  |
| --- | --- | --- |
| [← Forrige: Bakgrunn](01-bakgrunn.md) | [Innhold](index.md) | [Neste: Målarkitektur →](03-maalarkitektur.md) |

# 2. Dagens arkitektur

## Innhold

* [Oversikt](02-dagens-arkitektur.md#Oversikt)
* [Kjennetegn](02-dagens-arkitektur.md#Kjennetegn)

## Oversikt

```mermaid
graph LR
    subgraph Avsender
        FA[Fagsystem] --> IPA[Integrasjonspunkt]
    end
    IPA -->|DPO| AF[Altinn Formidling]
    IPA -->|DPV| PROXY[DPV Proxy]
    PROXY --> AI[Altinn Melding]
    IPA -->|DPF| FIKS[KS SvarUt/SvarInn]
    IPA -->|"DPH"| NHNAD[NHN Adapter]
    NHNAD --> NHNEDI[NHN EDI 2.0]
    IPA -.->|Kapabilitets- og nøkkeloppslag| SR[Service Registry / Adressetjeneste]
    AF --> IPM[Integrasjonspunkt]
    subgraph Mottaker
        IPM --> FM[Fagsystem]
    end
```

> **DPV Proxy:** DPV går ikke direkte til Altinn Melding. Integrasjonspunktet kaller en mellomliggende tjeneste — **DPV Proxy** — som autoriserer kunden og videreformidler forespørselen til Altinn Melding på vegne av kunden.

## Kjennetegn

* Hver virksomhet drifter eget integrasjonspunkt med eget virksomhetssertifikat.
* Integrasjonspunktet gjør kapabilitetsoppslag i Service Registry, som avgjør hvilken meldingstjeneste meldingen rutes til, og utleverer mottakers krypteringsnøkkel.
* Transporten varierer per tjeneste: Altinn Formidling for DPO, Altinn Melding for DPV, FIKS for DPF, og for DPH — NHN EDI 2.0 via en NHN Adapter.

---

|  |  |  |
| --- | --- | --- |
| [← Forrige: Bakgrunn](01-bakgrunn.md) | [Innhold](index.md) | [Neste: Målarkitektur →](03-maalarkitektur.md) |
