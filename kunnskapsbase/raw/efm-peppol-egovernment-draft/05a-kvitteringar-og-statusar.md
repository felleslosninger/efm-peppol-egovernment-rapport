---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/05a-kvitteringar-og-statusar.html
ingested: 2026-11-30
sha256: 22a04a8219ffd737f3dfaed34b815a8a031096faa985262c005ad2c540b2e209
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](index.md)

|  |  |  |
| --- | --- | --- |
| [← Førre: Meldingsdefinisjon](05-meldingsdefinisjon.md) | [Innhald](index.md) | [Neste: Migreringsstrategi →](06-migrering.md) |

# 5a. Kvitteringar og statusar

**Kvitteringar og statusar sende frå mottakaren**

Hjørne 4 sender kvitteringar og statusar om sjølve behandlinga av meldinga. Dei er svar på forretningsnivå (business level response, BLR). Dei går som vanlege meldingar i Peppol-nettverket til hjørne 1, og kan seie at meldinga er motteken, lagd i innboksen, lese eller behandla.

Sidan dei blir sende over Peppol, er det eigne dokumenttypar for desse meldingane. Kva dei er, blir definert i [felleslosninger/efm-peppol-meldingsformat](https://github.com/felleslosninger/efm-peppol-meldingsformat). For at avsendaren skal kunne ta imot dei, må han vere registrert i SMP for desse dokumenttypane. Kvar kvittering eller status må dessutan ha ein ID eller referanse som knyter ho til meldinga ho gjeld. Sjå [ADR 0022](adr/0022-kvitteringar-og-statusar-fra-mottakaren.md).

**Transportstatusar realiserte i Peppol**

Transporten over Peppol har sine eigne statusar: den tekniske kvitteringa på at meldinga er overført (MDN), og Message Level Status (MLS). Dei blir sende mellom aksesspunkta (hjørne 2 og hjørne 3).

Aksesspunktet og kundane avtaler seg imellom om aksesspunktet gir statusane vidare til kundane, og korleis, til dømes gjennom eit API. Det er ikkje standardisert i eGovernment, og det er ikkje eit krav til aksesspunkta. Referanse-API-et kan likevel tilby transportstatusar på ein felles måte for dei aksesspunkta som tilbyr API-et ([ADR 0013](adr/0013-referanse-api-hjorne-1-2-og-3-4.md)). Sjå [ADR 0023](adr/0023-transportstatusar.md).

## Innhald

* [Kvitteringar og statusar sende frå mottakaren](05a-kvitteringar-og-statusar.md#Kvitteringar%20og%20statusar%20sende%20fr%C3%A5%20mottakaren)

## Kvitteringar og statusar sende frå mottakaren

Diagrammet viser døme på kvitteringar, statusar og meldingar som ein kan sjå for seg at mottakaren sender tilbake til avsendaren. Alle blir sende over Peppol-transporten som eigne meldingar.

```mermaid
sequenceDiagram
    autonumber
    participant BK as Bergen kommune
    participant DD as Digdir
    BK->>DD: Melding
    DD-->>BK: Levert
    break Noko gjekk gale
        DD-->>BK: Feil
    end
    DD-->>BK: Lese
```

1. **Melding**: Ei melding frå Bergen kommune til Digdir.
2. **Levert**: Ei kvittering eller ein status frå Digdir om at meldinga er levert til mottakaren. Det kan òg vere ei stadfesting på at Digdir har teke imot meldinga frå Bergen kommune.
3. **Feil**: Ei kvittering eller ein status frå Digdir om at noko har gått gale. Det kan til dømes vere at ei validering hos Digdir har feila, eller at meldinga ikkje kan behandlast på grunn av manglar.
4. **Lese**: Meldinga har vorte lese av mottakaren hos Digdir.

Kva meldingar, kvitteringar og statusar som faktisk blir sende fram og tilbake, blir definert i [felleslosninger/efm-peppol-meldingsformat](https://github.com/felleslosninger/efm-peppol-meldingsformat).

---

|  |  |  |
| --- | --- | --- |
| [← Førre: Meldingsdefinisjon](05-meldingsdefinisjon.md) | [Innhald](index.md) | [Neste: Migreringsstrategi →](06-migrering.md) |
