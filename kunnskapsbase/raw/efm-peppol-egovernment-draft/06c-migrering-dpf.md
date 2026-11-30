---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/06c-migrering-dpf.html
ingested: 2026-11-30
sha256: 47511ad9abb278f0ca171bd7506598c3b9dc2775c83eda68358ca6e147be7dd8
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](index.md)

|  |  |  |
| --- | --- | --- |
| [← Førre: Migrering av DPV](06b-migrering-dpv.md) | [Innhald](index.md) | [Neste: Migrering av DPH →](06d-migrering-dph.md) |

# 6c. Migrering av DPF

## Innhald

* [To uavhengige løp](06c-migrering-dpf.md#To%20uavhengige%20l%C3%B8p)
* [Når kommunen sender](06c-migrering-dpf.md#N%C3%A5r%20kommunen%20sender)
* [Fasar](06c-migrering-dpf.md#Fasar)

## To uavhengige løp

* **Gammalt løp (uendra):** Avsendaren sender via sitt eige **integrasjonspunkt**, som leverer til FIKS over SvarUt/SvarInn.
* **Nytt løp:** Avsendaren sender via eit **aksesspunkt**, som leverer til FIKS (bak aksesspunktet til KS) over Peppol.

```mermaid
graph LR
    AV["Motpart (fagsystem)"]
    IP["Integrasjonspunkt"]
    AP["Aksesspunkt"]
    FK["FIKS / kommune (hjørne 4)"]
    AV <--> IP
    IP <-->|"SvarUt/SvarInn"| FK
    AV <--> AP
    AP <-->|"Peppol"| FK
```

## Når kommunen sender

Når ein kommune sender ei melding, er det KS som avgjer om ho går over Peppol eller på løysinga med integrasjonspunkt. KS slår opp mottakaren i SML/SMP. Tek mottakaren imot over Peppol ([ADR 0033](adr/0033-val-av-transport-i-migreringsperioden.md)), blir meldinga send over Peppol via aksesspunktet til KS. Viss ikkje, går ho på løysinga med integrasjonspunkt. Kvifor det er to parallelle løp, står i [ADR 0031](adr/0031-parallelle-lop-hos-altinn-melding-og-ks.md).

## Fasar

| Fase | Innhald |
| --- | --- |
| 1 | DPF-prosessar/dokumenttypar blir registrerte i Peppol. FIKS blir knytt til som hjørne 4-mottak bak aksesspunktet til KS (eige eller ein leverandørs) |
| 2 | Nye brukarar sender DPF rett mot aksesspunkt. Gammalt løp held fram uendra |
| 3 | Gammalt FIKS-løp blir fasa ut |

---

|  |  |  |
| --- | --- | --- |
| [← Førre: Migrering av DPV](06b-migrering-dpv.md) | [Innhald](index.md) | [Neste: Migrering av DPH →](06d-migrering-dph.md) |
