---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/02-dagens-arkitektur.html
ingested: 2026-11-30
sha256: fafda3071c409ffb345f03166a8bdceb4c9b12096cca63a25eae2423657df7f6
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](index.md)

|  |  |  |
| --- | --- | --- |
| [← Førre: Bakgrunn](01-bakgrunn.md) | [Innhald](index.md) | [Neste: Målarkitektur →](03-maalarkitektur.md) |

# 2. Dagens arkitektur

## Innhald

* [Oversikt](02-dagens-arkitektur.md#Oversikt)
* [Kjenneteikn](02-dagens-arkitektur.md#Kjenneteikn)

## Oversikt

```mermaid
graph LR
    subgraph Avsendar
        FA[Fagsystem] --> IPA[Integrasjonspunkt]
    end
    IPA -->|DPO| AF[Altinn Formidling]
    IPA -->|DPV| PROXY[DPV Proxy]
    PROXY --> AI[Altinn Melding]
    IPA -->|DPF| FIKS[KS SvarUt/SvarInn]
    IPA -->|"DPH"| NHNAD[NHN-Adapter]
    NHNAD --> NHNEDI[NHN EDI 2.0]
    IPA -.->|Kapabilitets- og nøkkeloppslag| SR[Service Registry / Adresseteneste]
    AF --> IPM[Integrasjonspunkt]
    subgraph Mottakar
        IPM --> FM[Fagsystem]
    end
```

> **DPV Proxy:** DPV går ikkje direkte til Altinn Melding. Integrasjonspunktet kallar ei mellomliggjande teneste, **DPV Proxy**, som autoriserer verksemda og vidareformidlar førespurnaden til Altinn Melding på vegner av ho.

## Kjenneteikn

* Kvar verksemd driftar eige integrasjonspunkt med eige verksemdssertifikat.
* Integrasjonspunktet gjer kapabilitetsoppslag i Service Registry. Service Registry avgjer kva meldingsteneste meldinga blir ruta til, og utleverer krypteringsnøkkelen til mottakaren.
* Transporten varierer per teneste: Altinn Formidling for DPO, Altinn Melding for DPV, FIKS for DPF og NHN EDI 2.0 via ein NHN-Adapter for DPH.

---

|  |  |  |
| --- | --- | --- |
| [← Førre: Bakgrunn](01-bakgrunn.md) | [Innhald](index.md) | [Neste: Målarkitektur →](03-maalarkitektur.md) |
