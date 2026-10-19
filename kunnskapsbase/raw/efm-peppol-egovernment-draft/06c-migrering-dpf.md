---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/06c-migrering-dpf.html
ingested: 2026-10-12
sha256: 1acaefbfc43bbc5fa4c17d23fe9293cd73b8094634c60c8fb2177a0507ae74ec
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](index.md)

|  |  |  |
| --- | --- | --- |
| [← Forrige: Migrering av DPV](06b-migrering-dpv.md) | [Innhold](index.md) | [Neste: Migrering av DPH →](06d-migrering-dph.md) |

# 6c. Migrering av DPF

## Innhold

* [To uavhengige løp](06c-migrering-dpf.md#To%20uavhengige%20l%C3%B8p)
* [Når kommunen sender](06c-migrering-dpf.md#N%C3%A5r%20kommunen%20sender)
* [Faser](06c-migrering-dpf.md#Faser)

## To uavhengige løp

* **Gammelt løp (uendret):** Avsenderen sender via sitt eget **integrasjonspunkt**, som leverer til FIKS over SvarUt/SvarInn.
* **Nytt løp:** Avsenderen sender via et **aksesspunkt**, som leverer til FIKS (bak KS’ aksesspunkt) over Peppol.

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

Når en kommune sender en melding, er det KS som bestemmer om den går over Peppol eller på løsningen med integrasjonspunkt. KS slår opp mottakeren i SML/SMP. Er mottakeren registrert der, sendes meldingen over Peppol via KS’ aksesspunkt. Hvis ikke, går den på løsningen med integrasjonspunkt.

## Faser

| Fase | Innhold |
| --- | --- |
| 1 | DPF-prosesser/dokumenttyper registreres i peppol; FIKS knyttes til som hjørne 4-mottak bak KS’ aksesspunkt (eget eller en leverandørs) |
| 2 | Nye brukere sender DPF rett mot aksesspunkt; gammelt løp fortsetter uendret |
| 3 | Gammelt FIKS-løp fases ut |

---

|  |  |  |
| --- | --- | --- |
| [← Forrige: Migrering av DPV](06b-migrering-dpv.md) | [Innhold](index.md) | [Neste: Migrering av DPH →](06d-migrering-dph.md) |
