---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/05a-kvitteringer-og-statuser.html
ingested: 2026-10-05
sha256: d5084ff74dfe3781752e9cbef60d486cd0bfa3e237f9441f1d2cadc4b8911428
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](index.md)

|  |  |  |
| --- | --- | --- |
| [← Forrige: Meldingsdefinisjon](05-meldingsdefinisjon.md) | [Innhold](index.md) | [Neste: Migreringsstrategi →](06-migrering.md) |

# 5a. Kvitteringer og statuser

**Statuser og kvitteringer sendt fra mottaker**

Hjørne 4 sender statuser og kvitteringer om selve behandlingen av meldingen. De går som vanlige meldinger i Peppol-nettverket til hjørne 1, og kan si at meldingen er mottatt, lagt i innboksen, lest eller behandlet. Siden de sendes over Peppol, er det egne dokumenttyper for disse meldingene. Hvilke de er, defineres i: [felleslosninger/efm-peppol-meldingsformat](https://github.com/felleslosninger/efm-peppol-meldingsformat).

**Transportstatuser realisert i Peppol**

I Peppol blir det sendt statuser om selve transporten mellom hjørne 2 og hjørne 3. Når meldingen sendes over AS4 fra ett aksesspunkt til det neste, kvitterer det mottakende aksesspunktet for at meldingen er tatt imot, eller svarer med et feilsignal hvis den ikke kunne tas imot. I tillegg finnes Message Level Status (MLS), en egen statusmelding som hjørne 3 sender til hjørne 2 etter at meldingen er forsøkt levert videre. Den sier om meldingen ble levert med bekreftelse (AP), levert uten bekreftelse (AB), eller avvist (RE) med en begrunnelseskode. Disse statusene ender hos hjørne 2, som kan gi dem videre til hjørne 1, for eksempel gjennom et endepunkt hjørne 1 poller på.

## Innhold

* [Statuser og kvitteringer sendt fra mottaker](05a-kvitteringer-og-statuser.md#Statuser%20og%20kvitteringer%20sendt%20fra%20mottaker)
* [Statuser for transporten i Peppol](05a-kvitteringer-og-statuser.md#Statuser%20for%20transporten%20i%20Peppol)

## Statuser og kvitteringer sendt fra mottaker

Eksempel på hvilke statuser, kvitteringer og meldinger man kan se for seg at mottaker sender tilbake til avsender. Alle sendes over Peppol-transporten som egne meldinger.

```mermaid
sequenceDiagram
    autonumber
    participant BK as Bergen kommune
    participant DD as Digdir
    BK->>DD: Melding
    DD-->>BK: Levert
    break Noe gikk galt
        DD-->>BK: Feil
    end
    DD-->>BK: Lest
```

1. **Melding**: En melding fra Bergen kommune til Digdir.
2. **Levert**: En kvittering eller status fra Digdir om at meldingen er levert til mottaker, eller en bekreftelse på at Digdir har mottatt meldingen fra Bergen kommune.
3. **Feil**: En kvittering eller status fra Digdir om at noe har gått galt, for eksempel at en validering hos Digdir har feilet, eller at meldingen ikke kan behandles på grunn av mangler.
4. **Lest**: Meldingen har blitt lest av mottaker hos Digdir.

Hvilke meldinger, statuser og kvitteringer som faktisk sendes fram og tilbake, defineres i [felleslosninger/efm-peppol-meldingsformat](https://github.com/felleslosninger/efm-peppol-meldingsformat).

## Statuser for transporten i Peppol

Eksemplene under er statuser man kan se for seg at hjørne 2 sender til hjørne 1, ut fra hva som skjer i Peppol-transporten.

| Status | Kommentar |
| --- | --- |
| `RECEIVED_FOR_SENDING` | Hjørne 2 har tatt imot meldingen fra hjørne 1 |
| `REJECTED_BEFORE_SENDING` | Validering feilet hos hjørne 2 |
| `LOOKUP_FAILED` | Mottaker er ikke registrert i SMP/SML for dokumenttypen |
| `DELIVERED_TO_AP` | Hjørne 3 har kvittert for at AS4-meldingen er mottatt |
| `TRANSPORT_FAILED` | AS4-sendingen feiler |
| `DELIVERED_CONFIRMED` | Hjørne 3 melder at meldingen er levert til hjørne 4, med bekreftelse (MLS `AP`) |
| `DELIVERED_UNCONFIRMED` | Hjørne 3 melder at meldingen er levert mot hjørne 4, uten bekreftelse (MLS `AB`) |
| `REJECTED_IN_NETWORK` | Hjørne 3 avviser meldingen, eller levering mot hjørne 4 feiler (MLS `RE`) |

```mermaid
sequenceDiagram
    autonumber
    participant BK as Hj1 Bergen kommune
    participant BAP as Hj2 Aksesspunkt Bergen
    participant DAP as Hj3 Aksesspunkt Digdir
    participant DD as Hj4 Digdir

    Note over BK,DD: Melding fra Bergen kommune til DigdirF.eks. et saksdokument, dialogmelding, status/kvittering

    BK->>BAP: Melding sendes til hj2
    BAP-->>BK: Status: RECEIVED_FOR_SENDING

    BAP->>BAP: Validering før sending
    break Validering feiler hos hj2
        BAP-->>BK: Status: REJECTED_BEFORE_SENDING
    end

    BAP->>BAP: SMP/SML-lookup på Digdir
    break Digdir ikke registrert for dokumenttypen
        BAP-->>BK: Status: LOOKUP_FAILED
    end

    BAP->>DAP: Melding sendes til hj 3 (SBDH: MLS = ALWAYS_SEND)
    break AS4 feiler
        DAP-->>BAP: AS4 Error signal
        BAP-->>BK: Status: TRANSPORT_FAILED
    end

    DAP-->>BAP: AS4 Receipt
    BAP-->>BK: Status: DELIVERED_TO_AP

    DAP->>DAP: Validerer meldingen

    alt MLS RE - avvist, eller levering til Digdir umulig
        DAP->>BAP: MLS RE (StatusReasonCode SV, BV eller FD)
        BAP-->>BK: Status: REJECTED_IN_NETWORK
    else MLS AP - levert til Digdir og bekreftet
        DAP->>DD: Melding sendes til hj4
        DAP->>BAP: MLS AP
        BAP-->>BK: Status: DELIVERED_CONFIRMED
    else MLS AB - levert til Digdir uten bekreftelse
        DAP->>DD: Melding sendes til hj4
        DAP->>BAP: MLS AB
        BAP-->>BK: Status: DELIVERED_UNCONFIRMED
    end
```

---

|  |  |  |
| --- | --- | --- |
| [← Forrige: Meldingsdefinisjon](05-meldingsdefinisjon.md) | [Innhold](index.md) | [Neste: Migreringsstrategi →](06-migrering.md) |
