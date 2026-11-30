---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/04-ende-til-ende-sikkerheit.html
ingested: 2026-11-30
sha256: 8fff4c092700c66ce46c331de8e5ee781b4c1eddd8945e0194639e896c6e9ba9
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](index.md)

|  |  |  |
| --- | --- | --- |
| [← Førre: Målarkitektur for DPH](03e-dph-maalarkitektur.md) | [Innhald](index.md) | [Neste: Ende-til-ende-kryptering →](04a-kryptering.md) |

# 4. Ende-til-ende-sikkerheit

**Ende-til-ende-sikkerheit (E2E)** vil seie at innhaldet er integritetsbeskytta frå avsendar til mottakar, og konfidensielt der det blir kryptert. For kvart brukstilfelle seier spesifikasjonen om det er prosessen eller dokumenttypen som avgjer om meldinga blir kryptert ([ADR 0026](adr/0026-kva-som-avgjer-om-ei-melding-blir-kryptert.md)).

Nivået varierer per meldingsteneste:

* **DPO** krypterer og signerer innhaldet heilt fram til mottakarverksemda.
* For **DPF** (KS/FIKS) og **DPH** (NHN) blir krypteringa terminert på plattforma, ikkje hos den endelege mottakaren.
* **DPV** er ukryptert i dag (Altinn ser innhaldet i klartekst). Ved overgangen til Peppol blir meldingar som skal krypterast, krypterte til plattformsertifikatet til Altinn, slik at òg DPV blir terminert på plattforma.

Standard Peppol krypterer transporten mellom aksesspunkta, ikkje innhaldet. Innhaldskryptering ligg utanfor Peppol og må handterast av avsendar og mottakar. Krypteringsnøklane blir distribuerte gjennom CertPub, med Virksert som reserve ([ADR 0003](adr/0003-nokkeldistribusjon-utanfor-peppol.md)). Ende-til-ende-krypteringa blir post-kvantesikker, med ML-KEM i CMS ([ADR 0016](adr/0016-post-kvantesikker-ende-til-ende-kryptering.md)). Dette kapittelet skildrar løysinga, og er delt i to:

[4a. Ende-til-ende-kryptering](04a-kryptering.md) — kryptering av melding frå hjørne 1 til hjørne 4

[4b. Integritet ende-til-ende](04b-integritet.md) — signering på meldingsnivå og vern mot injeksjon frå kompromittert aksesspunkt

---

|  |  |  |
| --- | --- | --- |
| [← Førre: Målarkitektur for DPH](03e-dph-maalarkitektur.md) | [Innhald](index.md) | [Neste: Ende-til-ende-kryptering →](04a-kryptering.md) |
