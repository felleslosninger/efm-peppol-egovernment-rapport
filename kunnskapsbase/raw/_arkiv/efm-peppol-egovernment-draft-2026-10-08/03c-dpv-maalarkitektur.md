---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/03c-dpv-maalarkitektur.html
ingested: 2026-10-12
sha256: 2e906c8c3ab8a1e70e9ea5797710605de50633fa0fb528e9e7f66203710462e5
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](index.md)

|  |  |  |
| --- | --- | --- |
| [← Forrige: Målarkitektur for DPO](03b-dpo-maalarkitektur.md) | [Innhold](index.md) | [Neste: Målarkitektur for DPF →](03d-dpf-maalarkitektur.md) |

# 3c. Målarkitektur for DPV

Denne siden samler det som er **særegent for DPV** i målarkitekturen. Det som er felles for meldingstjenestene, og sammenligningene mellom dem, ligger i [kap. 3](03-maalarkitektur.md).

## Innhold

* [Målarkitektur](03c-dpv-maalarkitektur.md#M%C3%A5larkitektur)
* [Digital DPV](03c-dpv-maalarkitektur.md#Digital%20DPV)
* [Se også](03c-dpv-maalarkitektur.md#Se%20ogs%C3%A5)

## Målarkitektur

Altinn Melding tar ikke imot meldinger direkte fra Peppol. Derfor ligger det en egen komponent, Altinn Melding Proxy, mellom Altinns aksesspunkt (hjørne 3) og Altinn Melding (hjørne 4). Proxyen tar imot meldingen fra aksesspunktet og gjør den klar for levering i Altinn.

```mermaid
graph LR
    ALTAP["Altinns aksesspunkt (hjørne 3)"]
    PX["Altinn Melding Proxy"]
    ALTM["Altinn Melding (hjørne 4)"]
    ALTAP --> PX
    PX --> ALTM
```

Altinn Melding Proxy har fire oppgaver:

* **Autentisering:** verifisere avsenderens Maskinporten-token, slik at bare avsendere med tilgang slipper gjennom.
* **Oversetting:** gjøre om meldingen fra Peppol-formatet til formatet i Altinn Correspondence.
* **Ruting:** levere meldingen til riktig ressurs i Altinn Melding.
* **Kvitteringer:** generere kvitteringene som sendes tilbake til avsenderen over Peppol.

## DPV Proxy i dag

I løsningen med integrasjonspunktet er det ein DPV Proxy mellom integrasjonspunkta og Altinn Melding. All kommunikasjon går gjennom denne. DPV Proxy sine oppgaver er:

* **Autentisering.** Den autentiserer forespørslene fra kundenes integrasjonspunkt ved å kreve et gyldig Altinn-token.
* **Autorisering.** Den autoriserer forespørslene ved å verifisere scope på token og sjekke tilgangslisten på ressursen i Altinn 3 — har virksomheten lov til å bruke tjenesten.
* **På vegne av.** Den påfører Digdir sitt access token for å utføre forespørselen mot Altinn Melding **på vegne av** virksomheten.

```mermaid
graph LR
    IP[Integrasjonspunkt] --> PX[DPV Proxy autentiser · autoriser · påfør token]
    PX --> AM[Altinn Melding]
```

## Digital DPV

Digital DPV er en variant av digital post til innbygger. Meldingen leveres til innbyggerens innboks i Altinn (Altinn Digital Post), istedetfor til en digital postkasse eller som brev via utskriftstjenesten. Digital DPV brukes som fallback i DPI: når meldingen ikke kan leveres til en digital postkasse, kan avsenderen i noen tilfeller velge mellom Altinn Digital Post og utskriftstjenesten. Dette gjelder for både vedtak og informasjon til innbygger (for vedtak, se [kap. 3](03-maalarkitektur.md#DPI%20Vedtak%20til%20innbygger)).

På løsningen med integrasjonspunkt har Digital DPV en egen dokumenttype, adressert fra avsenderens organisasjonsnummer til innbyggerens fødselsnummer. Dokumenttypen brukes i to prosesser: vedtak til innbygger og informasjon til innbygger. Integrasjonspunktet gjør om meldingen og beriker den før den sendes videre til Altinn Digital Post.

Når meldingstjenestene går over til Peppol, migreres Digital DPV inn i DPI. Altinn blir da en av leveringsveiene i DPI, ved siden av de digitale postkassene og utskriftstjenesten. Det har konsekvenser for dokumenttypen, for kvitteringene, for innholdet i meldingen og for kontrollen av hvem som får sende.

Les mer om [Digital DPV](https://docs.digdir.no/docs/eFormidling/Utvikling/Dokumenttyper/digital_dpv), [Informasjon til innbygger](https://docs.digdir.no/docs/eFormidling/Funksjonalitet/informasjon_til_innbygger) og [Vedtak til innbygger](https://docs.digdir.no/docs/eFormidling/Funksjonalitet/vedtak_til_innbygger#meldingsinnhold) på docs.digdir.no.

### Dokumenttypen

Dokumenttypen Digital DPV kan erstattes med dokumenttypen Digital, som allerede brukes i DPI. Avsenderen sender da samme dokumenttype uansett om meldingen leveres til en digital postkasse eller til Altinn. Før det bestemmes, må det undersøkes nærmere hvordan Digital DPV brukes, og om det er fornuftig å gå over til Digital, eller om det er best å beholde to dokumenttyper, slik som på løsningen med integrasjonspunkt.

### Hvis Digital DPV erstattes med Digital

Digital DPV og Digital har ulike felt, og det må avklares hva som skjer med det Digital ikke har. Hva som skjer, avhenger av vurderingen av dokumenttypen. Beholdes Digital DPV som egen dokumenttype, kan feltene videreføres slik de er på løsningen med integrasjonspunkt.

**Tittel, sammendrag og innhold.** Forretningsmeldingen `digital_dpv` har feltene `tittel`, `sammendrag` og `innhold`. Dokumenttypen Digital har `tittel`, men ikke `sammendrag` og `innhold`. Erstattes Digital DPV med Digital, må disse to feltene få en erstatning: enten legges de til i Digital, om det er behov for dem, eller så erstattes de av et generisk sammendrag og et generisk innhold.

**Varsling.** De to dokumenttypene styrer varslingen ulikt. I Digital DPV kan avsenderen velge om innbyggeren skal få revarsel, og etter hvor mange dager (`varselType`, `dagerTilSvarfrist`), om varselet skal gå på e-post, SMS eller begge deler (`varselTransportType`), og egen varseltekst (`varselTekst`). Digital har bare egen tekst for varsel på e-post og SMS (`varsler.epostTekst`, `varsler.smsTekst`). Erstattes Digital DPV med Digital, mister avsenderen muligheten til å styre revarsel og kanal, og Altinn må bruke faste standardverdier, eller så må Digital utvides.

Se [Digital DPV](https://docs.digdir.no/docs/eFormidling/Utvikling/Dokumenttyper/digital_dpv) og [Digital](https://docs.digdir.no/docs/eFormidling/Utvikling/Dokumenttyper/digital) på docs.digdir.no for alle feltene.

### DPI-kvitteringer

Altinn må generere og sende DPI-kvitteringer.

### Hvem som kan sende informasjon til innbygger

Informasjon til innbygger overstyrer innbyggerens reservasjon mot digital post. Det må derfor kontrolleres hvem som får sende slike meldinger. Kontrollen ligger hos Altinn, enten i Altinns aksesspunkt (hjørne 3) eller i Altinn (hjørne 4), slik at den ikke kan omgås ved å sende via et annet aksesspunkt ([ADR 0015](adr/0015-informasjon-til-innbygger-overstyring-av-reservasjon.md)).

## Se også

* [Kap. 3 — adresseoppslag](03-maalarkitektur.md#Adresseoppslag): hva SR-light svarer for DPV
* [Kap. 3 — DPV-fallback](03-maalarkitektur.md#DPV-fallback): fallback-mekanismen ligger i kap. 3 fordi den henger tett sammen med DPO og DPF
* [Kap. 3 — faktiske meldingsstørrelser i DPV](03-maalarkitektur.md#Faktiske%20meldingsst%C3%B8rrelser%20i%20DPV)
* [Kap. 3a — meldingsflyt](03a-meldingsflyt.md#DPV): sekvensdiagram for DPV
* [Kap. 4a — kryptering](04a-kryptering.md#DPV%20kryptert%20til%20Altinns%20plattformsertifikat): DPV krypteres til Altinns plattformsertifikat
* [Kap. 6b — migrering av DPV](06b-migrering-dpv.md)

---

|  |  |  |
| --- | --- | --- |
| [← Forrige: Målarkitektur for DPO](03b-dpo-maalarkitektur.md) | [Innhold](index.md) | [Neste: Målarkitektur for DPF →](03d-dpf-maalarkitektur.md) |
