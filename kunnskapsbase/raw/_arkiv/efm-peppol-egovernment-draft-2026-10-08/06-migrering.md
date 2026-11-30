---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/06-migrering.html
ingested: 2026-10-12
sha256: 43d8199be6a8c0cde1581dc3f1c652c431e6edf721bba44b380c36cafd07979f
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](index.md)

|  |  |  |
| --- | --- | --- |
| [← Forrige: Kvitteringer og statuser](05a-kvitteringer-og-statuser.md) | [Innhold](index.md) | [Neste: Migrering av DPO →](06a-migrering-dpo.md) |

# 6. Migreringsstrategi

DPO migreres først, etterfulgt av DPV, DPF og DPH (rekkefølge ikke avklart).

## Innhold

* [Delsider per tjeneste](06-migrering.md#Delsider%20per%20tjeneste)
* [Forutsetninger](06-migrering.md#Forutsetninger)

## Delsider per tjeneste

| Tjeneste | Delside |
| --- | --- |
| DPO | [6a. Migrering av DPO](06a-migrering-dpo.md) |
| DPV | [6b. Migrering av DPV](06b-migrering-dpv.md) |
| DPF | [6c. Migrering av DPF](06c-migrering-dpf.md) |
| DPH | [6d. Migrering av DPH](06d-migrering-dph.md) |
| DPI | [6e. DPI — alignment med øvrig eGovernment](06e-migrering-dpi.md) |

## Forutsetninger

* **DPO-prosesser og dokumenttyper er registrert i ELMA**, slik at mottakere kan annonsere kapabiliteter og avsendere slå opp rute.
* **Ny integrasjonspunkt-versjon med ELMA-bro er utviklet og tilgjengelig** for virksomhetene å oppgradere til.
* **Adressering og kapabiliteter via SML/SMP (ELMA)** erstatter Service Registry for ruting mellom aksesspunktene.
* **SR-light er operativt**, slik at avsenderen får leveringsvei (inkludert DPV-fallback) og mottakers krypteringsnøkkel i ett oppslag (jf. [kap. 3](03-maalarkitektur.md#Adresseoppslag)).

---

|  |  |  |
| --- | --- | --- |
| [← Forrige: Kvitteringer og statuser](05a-kvitteringer-og-statuser.md) | [Innhold](index.md) | [Neste: Migrering av DPO →](06a-migrering-dpo.md) |
