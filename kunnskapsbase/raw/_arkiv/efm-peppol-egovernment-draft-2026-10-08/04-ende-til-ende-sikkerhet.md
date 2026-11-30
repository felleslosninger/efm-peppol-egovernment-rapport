---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/04-ende-til-ende-sikkerhet.html
ingested: 2026-10-12
sha256: f7d318d8108dbd6120001d124cd1c3ec4f19e81d45a77af5399df6a11c34d77c
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](index.md)

|  |  |  |
| --- | --- | --- |
| [← Forrige: Målarkitektur for DPH](03e-dph-maalarkitektur.md) | [Innhold](index.md) | [Neste: Ende-til-ende-kryptering →](04a-kryptering.md) |

# 4. Ende-til-ende-sikkerhet

**Ende-til-ende-sikkerhet (E2E)** vil si at innholdet er integritetsbeskyttet fra avsender til mottaker, og konfidensielt der det krypteres. Nivået varierer per meldingstjeneste: **DPO** krypterer og signerer innholdet helt fram til mottakervirksomheten. For **DPF** (KS/FIKS) og **DPH** (NHN) termineres krypteringen på plattformen, ikke hos den endelige mottakeren. **DPV** er ukryptert i dag (Altinn ser innholdet i klartekst), men krypteres til Altinns plattformsertifikat ved overgang til Peppol, slik at også DPV termineres på plattformen.

Standard Peppol gir bare kryptering mellom aksesspunktene; innholdskryptering ligger utenfor Peppol og må håndteres av avsender og mottaker. Det gjenstår uavklarte veivalg (jf. [åpne spørsmål](07-aapne-sporsmaal.md)) — særlig distribusjon av krypteringsnøkler (#1). Dette kapittelet **beskriver og problematiserer** alternativene, og er delt i to:

[4a. Ende-til-ende-kryptering](04a-kryptering.md) — kryptering av melding fra hjørne 1 til hjørne 4

[4b. Integritet ende-til-ende](04b-integritet.md) — signering på meldingsnivå og vern mot injeksjon fra kompromittert aksesspunkt

---

|  |  |  |
| --- | --- | --- |
| [← Forrige: Målarkitektur for DPH](03e-dph-maalarkitektur.md) | [Innhold](index.md) | [Neste: Ende-til-ende-kryptering →](04a-kryptering.md) |
