---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/06b-migrering-dpv.html
ingested: 2026-11-30
sha256: bab8c877423d847208325f4c5407788b0467572d7846eee9d9cc7102d815aa8f
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](index.md)

|  |  |  |
| --- | --- | --- |
| [← Førre: Migrering av DPO](06a-migrering-dpo.md) | [Innhald](index.md) | [Neste: Migrering av DPF →](06c-migrering-dpf.md) |

# 6b. Migrering av DPV

## Innhald

* [Migreringsløysing](06b-migrering-dpv.md#Migreringsl%C3%B8ysing)
* [Fasar](06b-migrering-dpv.md#Fasar)

## Migreringsløysing

* **Gammalt løp (uendra):** Integrasjonspunkt → DPV Proxy → Altinn Melding, som i dag.
* **Nytt løp:** Avsendar → eige aksesspunkt → aksesspunktet til Altinn → Altinn Melding Proxy → Altinn Melding (hjørne 4).

Migreringa går ut på at brukarane går over til det nye løpet i staden for det gamle. Kvifor det er to parallelle løp og ikkje ei bru, står i [ADR 0031](adr/0031-parallelle-lop-hos-altinn-melding-og-ks.md). Digital DPV blir brukt for vedtak og informasjon til innbygger. Digital DPV blir ikkje migrert gjennom desse løpa, men som ein del av DPI ([kap. 6e](06e-migrering-dpi.md#Digital%20DPV)).

```mermaid
graph LR
    subgraph Gammelt["Gammalt løp (uendra)"]
        IP[Integrasjonspunkt] --> PX[DPV Proxy autentiser · autoriser · påfør token]
        PX --> AM1[Altinn Melding]
    end
    subgraph Nytt["Nytt løp"]
        FA[Avsendar] -->|"REST + Maskinporten"| AP[Aksesspunkt]
        AP -->|AS4| ALTAP[Aksesspunktet til Altinn]
        ALTAP --> PX2[Altinn Melding Proxy dekrypter · autentiser · autoriser]
        PX2 --> AM2[Altinn Melding hjørne 4]
    end
    AM1 -.->|Varsling| MOT[Mottakar]
    AM2 -.->|Varsling| MOT
```

## Fasar

| Fase | Innhald |
| --- | --- |
| 1 | Altinn etablerer aksesspunkt, Altinn Melding Proxy og hjørne 4-mottak |
| 2 | Nye brukarar brukar Peppol. Gammalt løp (via DPV Proxy) held fram uendra |
| 3 | Gammalt Altinn Melding-løp og DPV Proxy blir skrudde av |

---

|  |  |  |
| --- | --- | --- |
| [← Førre: Migrering av DPO](06a-migrering-dpo.md) | [Innhald](index.md) | [Neste: Migrering av DPF →](06c-migrering-dpf.md) |
