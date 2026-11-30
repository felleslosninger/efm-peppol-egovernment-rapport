---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/06b-migrering-dpv.html
ingested: 2026-10-12
sha256: b12f7cc22a499022df5074cda383b66c59a6724c4f3e59866a775c9fb2aee87d
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](index.md)

|  |  |  |
| --- | --- | --- |
| [← Forrige: Migrering av DPO](06a-migrering-dpo.md) | [Innhold](index.md) | [Neste: Migrering av DPF →](06c-migrering-dpf.md) |

# 6b. Migrering av DPV

## Innhold

* [Migreringsløsning](06b-migrering-dpv.md#Migreringsl%C3%B8sning)
* [Faser](06b-migrering-dpv.md#Faser)

## Migreringsløsning

* **Gammelt løp (uendret):** Integrasjonspunkt → DPV Proxy → Altinn Melding, som i dag.
* **Nytt løp:** Avsender → eget aksesspunkt → Altinns aksesspunkt → Altinn Melding (hjørne 4).

Migreringen går ut på at brukerne går over til det nye løpet i stedet for det opprinnelige.

```mermaid
graph LR
    subgraph Gammelt["Gammelt løp (uendret)"]
        IP[Integrasjonspunkt] --> PX[DPV Proxy autentiser · autoriser · påfør token]
        PX --> AM1[Altinn Melding]
    end
    subgraph Nytt["Nytt løp"]
        FA[Avsender] -->|"REST + Maskinporten"| AP[Aksesspunkt]
        AP -->|AS4| ALTAP[Altinns aksesspunkt tilgangssjekk?]
        ALTAP --> AM2[Altinn Melding hjørne 4]
    end
    AM1 -.->|Varsling| MOT[Mottaker]
    AM2 -.->|Varsling| MOT
```

## Faser

| Fase | Innhold |
| --- | --- |
| 1 | Altinn etablerer aksesspunkt og altinn melding proxy og hjørne 4-mottak |
| 2 | Nye brukere bruker peppol. Gammelt løp (via DPV Proxy) fortsetter uendret |
| 3 | Gammelt Altinn Melding-løp og DPV Proxy skrus av |

---

|  |  |  |
| --- | --- | --- |
| [← Forrige: Migrering av DPO](06a-migrering-dpo.md) | [Innhold](index.md) | [Neste: Migrering av DPF →](06c-migrering-dpf.md) |
