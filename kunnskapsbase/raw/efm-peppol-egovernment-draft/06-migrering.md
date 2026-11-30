---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/06-migrering.html
ingested: 2026-11-30
sha256: b47a552092cadb0a4ffb4609e75d3cd08e99e9db78d829e4319332d3442e261a
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](index.md)

|  |  |  |
| --- | --- | --- |
| [← Førre: Kvitteringar og statusar](05a-kvitteringar-og-statusar.md) | [Innhald](index.md) | [Neste: Migrering av DPO →](06a-migrering-dpo.md) |

# 6. Migreringsstrategi

## Innhald

* [Delsider per teneste](06-migrering.md#Delsider%20per%20teneste)
* [Føresetnader](06-migrering.md#F%C3%B8resetnader)

## Delsider per teneste

| Teneste | Delside |
| --- | --- |
| DPO | [6a. Migrering av DPO](06a-migrering-dpo.md) |
| DPV | [6b. Migrering av DPV](06b-migrering-dpv.md) |
| DPF | [6c. Migrering av DPF](06c-migrering-dpf.md) |
| DPH | [6d. Migrering av DPH](06d-migrering-dph.md) |
| DPI | [6e. DPI — samordning med resten av eGovernment](06e-migrering-dpi.md) |

## Føresetnader

* **Nye prosessar og dokumenttypar for DPO er definerte for Peppol** ([ADR 0033](adr/0033-val-av-transport-i-migreringsperioden.md)). Då kan mottakarar registrere seg for dei i ELMA, og avsendarar kan slå opp rute.
* **Ein ny versjon av integrasjonspunktet, med bru, er utvikla og tilgjengeleg**, slik at verksemdene kan oppgradere ([ADR 0030](adr/0030-bru-i-integrasjonspunktet-under-migreringa.md)).
* **Adressering og kapabilitetar via SML/SMP (ELMA)** erstattar Service Registry for ruting mellom aksesspunkta.
* **SR-light er operativt**, slik at avsendaren får leveringsveg (inkludert DPV-fallback) og krypteringsnøkkelen til mottakaren i eitt oppslag (jf. [kap. 3](03-maalarkitektur.md#Adresseoppslag)).
* **Nøkkelregisteret er i drift**, og mottakarane og plattformene har publisert krypteringsnøklane sine der. Då kan SR-light hente dei ([ADR 0003](adr/0003-nokkeldistribusjon-utanfor-peppol.md)).

---

|  |  |  |
| --- | --- | --- |
| [← Førre: Kvitteringar og statusar](05a-kvitteringar-og-statusar.md) | [Innhald](index.md) | [Neste: Migrering av DPO →](06a-migrering-dpo.md) |
