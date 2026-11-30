---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/06d-migrering-dph.html
ingested: 2026-11-30
sha256: 107a90fc16408868e60ceb93421542abff07c121d977a1854b5ffa20b546ffbe
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](index.md)

|  |  |  |
| --- | --- | --- |
| [← Førre: Migrering av DPF](06c-migrering-dpf.md) | [Innhald](index.md) | [Neste: DPI-samordning →](06e-migrering-dpi.md) |

# 6d. Migrering av DPH

> **Status: plasshaldar.** DPH er ei **ny teneste under utvikling**. Ho er førebels i **beta, i testmiljø**, og er ikkje klar for produksjon (jf. [Helsemeldingar via NHN](https://docs.digdir.no/docs/eFormidling/Utvikling/Meldingstjenester/meldingsutveksling_for_fastlegar)). Dette kapittelet er ei skisse som blir fylt ut når tenesta modnast.

## Innhald

* [Kva DPH er](06d-migrering-dph.md#Kva%20DPH%20er)
* [Dagens transport](06d-migrering-dph.md#Dagens%20transport)
* [I Peppol](06d-migrering-dph.md#I%20Peppol)
* [Fasar](06d-migrering-dph.md#Fasar)

## Kva DPH er

DPH sender **helsemeldingar** (i dag *dialogmeldingar*) til **fastlegar og anna helsepersonell** via Norsk helsenett (NHN). Meldinga blir levert direkte til **EPJ-systemet** (elektronisk pasientjournal) hos mottakaren. Tenesta skil seg frå DPO/DPV/DPF ved at mottakarane er helseaktørar adresserte i dei eigne registera til helsesektoren.

**Adressering** skjer på to måtar:

* `fastlege-for:<fødselsnummer>` — NHN-Adapter slår opp fastlegen til pasienten i **Fastlegeregisteret (FLR)** og leverer til EPJ-en til fastlegen.
* `HER-id:<HER-id>` — direkte til ein helseaktør registrert i **Adresseregisteret (AR)**.

## Dagens transport

```mermaid
graph LR
    FA[Fagsystem] --> IP[Integrasjonspunktet]
    IP -->|Maskinporten| SR[Service Registry]
    SR --> VS[Virksert]
    SR --> FG[FREG-Gateway]
    FG -->|Maskinporten| FREG[Folkeregisteret]
    subgraph "NHN-Adapter (DPoP)"
        MSG[Messaging] --> LOOKUP[Lookup]
    end
    IP -->|"Maskinporten + signert JSON/JWT JOSE + CMS-kryptert ASiC-E"| MSG
    LOOKUP -->|Fødselsnummer| FLR[Fastlegeregisteret]
    LOOKUP -->|HER-id| AR[Adresseregisteret]
    subgraph "Helsenettet"
        MSH[MSH API]
        HID[HelseID]
    end
    MSG --> MSH
    MSG --> HID
    MSH --> EPJ[EPJ-system fastlege / helsepersonell]
```

## I Peppol

Etter same plattformmodell som DPF vil **NHN vere mottaksplattform i hjørne 4**: fagsystem → eige aksesspunkt → aksesspunktet til NHN → adapteren → MSH → EPJ. Krypteringa blir terminert på NHN-plattforma, på same måte som DPF blir kryptert til KS. Det er ikkje ekte E2E heilt til EPJ-systemet (jf. [kap. 4a](04a-kryptering.md)). Kva adapteren gjer, og korleis meldinga blir adressert, står i [kap. 3e](03e-dph-maalarkitektur.md).

## Fasar

*[blir fylt inn når tenesta er klarare — DPH er i beta og migreringsløpet er ikkje definert]*

---

|  |  |  |
| --- | --- | --- |
| [← Førre: Migrering av DPF](06c-migrering-dpf.md) | [Innhald](index.md) | [Neste: DPI-samordning →](06e-migrering-dpi.md) |
