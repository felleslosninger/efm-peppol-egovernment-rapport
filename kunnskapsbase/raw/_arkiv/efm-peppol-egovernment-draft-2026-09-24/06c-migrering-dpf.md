---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/06c-migrering-dpf.html
ingested: 2026-10-05
sha256: 9b249a369950f43204294768e3f68d2d9ab62c7abed93736842e5569fb9ecf5e
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](index.md)

|  |  |  |
| --- | --- | --- |
| [← Forrige: Migrering av DPV](06b-migrering-dpv.md) | [Innhold](index.md) | [Neste: Migrering av DPH →](06d-migrering-dph.md) |

# 6c. Migrering av DPF

## Innhold

* [Forutsetning](06c-migrering-dpf.md#Forutsetning)
* [To uavhengige løp](06c-migrering-dpf.md#To%20uavhengige%20l%C3%B8p)
* [Når kommunen sender](06c-migrering-dpf.md#N%C3%A5r%20kommunen%20sender)
* [Faser](06c-migrering-dpf.md#Faser)

## Forutsetning

Dette kapittelet tar utgangspunkt i at **FIKS forblir den sentrale fellesplattformen for kommunal sektor**. Med den forutsetningen migreres DPF etter plattformmodellen: KS/FIKS er hjørne 4, og kommunene nås *via* FIKS.

## To uavhengige løp

* **Gammelt løp (uendret):** Avsenderen sender via sitt eget **integrasjonspunkt**, som leverer til FIKS over SvarUt/SvarInn.
* **Nytt løp:** Avsenderen sender via et **aksesspunkt**, som leverer til FIKS (bak KS’ aksesspunkt) over Peppol/AS4.

FIKS og kommunen er den ene siden (hjørne 4), motparten den andre. Migreringen går ut på at brukerne går over fra det gamle til det nye løpet:

```mermaid
graph LR
    AV["Motpart (fagsystem)"]
    IP["Integrasjonspunkt"]
    AP["Aksesspunkt"]
    FK["FIKS / kommune (hjørne 4)"]
    AV <--> IP
    IP <-->|"SvarUt/SvarInn"| FK
    AV <--> AP
    AP <-->|"Peppol / AS4"| FK
```

## Når kommunen sender

Når en kommune sender en melding, må det avgjøres hvordan mottakeren skal nås — over Peppol eller via dagens transport. Det er **FIKS som velger vei**: FIKS slår opp mottakeren i SML/SMP, sender over Peppol via KS’ aksesspunkt hvis mottakeren er registrert der, og bruker ellers dagens transport.

## Faser

| Fase | Innhold |
| --- | --- |
| 1 | DPF-prosesser/dokumenttyper registreres i peppol; FIKS knyttes til som hjørne 4-mottak bak KS’ aksesspunkt (eget eller en leverandørs) |
| 2 | Nye brukere sender DPF rett mot aksesspunkt; gammelt løp fortsetter uendret |
| 3 | Gammelt FIKS-løp fases ut når gjenværende virksomheter selv har gått over |

---

|  |  |  |
| --- | --- | --- |
| [← Forrige: Migrering av DPV](06b-migrering-dpv.md) | [Innhold](index.md) | [Neste: Migrering av DPH →](06d-migrering-dph.md) |
