---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/06d-migrering-dph.html
ingested: 2026-10-05
sha256: 674d51a9d85dfd0f8e7d1a9880fbe897e171e707e9907fe85b89ee409153487c
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](index.md)

|  |  |  |
| --- | --- | --- |
| [← Forrige: Migrering av DPF](06c-migrering-dpf.md) | [Innhold](index.md) | [Neste: DPI-alignment →](06e-migrering-dpi.md) |

# 6d. Migrering av DPH

> **Status: placeholder.** DPH er en **ny tjeneste under utvikling** og foreløpig i **beta, kun i testmiljø** — ikke klar for produksjon (jf. [Helsemeldingar via NHN](https://docs.digdir.no/docs/eFormidling/Utvikling/Meldingstjenester/meldingsutveksling_for_fastlegar)). Dette kapittelet er en skisse som fylles ut når tjenesten modnes.

## Innhold

* [Hva DPH er](06d-migrering-dph.md#Hva%20DPH%20er)
* [Dagens transport](06d-migrering-dph.md#Dagens%20transport)
* [I Peppol](06d-migrering-dph.md#I%20Peppol)
* [Faser](06d-migrering-dph.md#Faser)

## Hva DPH er

DPH sender **helsemeldinger** (i dag *dialogmeldinger*) til **fastleger og annet helsepersonell** via Norsk helsenett (NHN). Meldingen leveres direkte til mottakerens **EPJ-system** (elektronisk pasientjournal). Tjenesten skiller seg fra DPO/DPV/DPF ved at mottakerne er helseaktører adressert i helsesektorens egne registre.

**Adressering** skjer på to måter:

* `fastlege-for:<fødselsnummer>` — integrasjonspunktet slår opp pasientens fastlege i **Fastlegeregisteret (FLR)** og leverer til fastlegens EPJ.
* `HER-id:<HER-id>` — direkte til en helseaktør registrert i **Adresseregisteret (AR)**.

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

Etter samme plattformmodell som DPF vil **NHN være mottaksplattform i hjørne 4**: fagsystem → eget aksesspunkt → NHN sitt aksesspunkt → NHN/MSH → EPJ. Krypteringen termineres på NHN-plattformen på samme måte som DPF krypteres til KS — ikke ekte E2E helt til EPJ-systemet (jf. [kap. 4a](04a-kryptering.md)).

## Faser

*[fylles inn når tjenesten er klarere — DPH er i beta og migreringsløpet er ikke definert]*

---

|  |  |  |
| --- | --- | --- |
| [← Forrige: Migrering av DPF](06c-migrering-dpf.md) | [Innhold](index.md) | [Neste: DPI-alignment →](06e-migrering-dpi.md) |
