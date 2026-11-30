---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/03c-dpv-maalarkitektur.html
ingested: 2026-11-30
sha256: 956722492ac66d73a366ab1162759de7cc3a6914562d69052e442d403955c1d7
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](index.md)

|  |  |  |
| --- | --- | --- |
| [← Førre: Målarkitektur for DPO](03b-dpo-maalarkitektur.md) | [Innhald](index.md) | [Neste: Målarkitektur for DPF →](03d-dpf-maalarkitektur.md) |

# 3c. Målarkitektur for DPV

Denne sida samlar det som er **særeige for DPV** i målarkitekturen. Det som er felles for meldingstenestene, og samanlikningane mellom dei, ligg i [kap. 3](03-maalarkitektur.md).

## Innhald

* [Løysing med integrasjonspunkt](03c-dpv-maalarkitektur.md#L%C3%B8ysing%20med%20integrasjonspunkt)
* [Målarkitektur](03c-dpv-maalarkitektur.md#M%C3%A5larkitektur)
* [Altinn som leveringsveg i DPI](03c-dpv-maalarkitektur.md#Altinn%20som%20leveringsveg%20i%20DPI)
* [Sjå også](03c-dpv-maalarkitektur.md#Sj%C3%A5%20ogs%C3%A5)

## Løysing med integrasjonspunkt

### DPV Proxy

I løysinga med integrasjonspunkt er det ein DPV Proxy mellom integrasjonspunkta og Altinn Melding. All kommunikasjon går gjennom proxyen. Oppgåvene til DPV Proxy er:

* **Autentisering.** Verifisere Maskinporten-tokenet til avsendaren.
* **Autorisering.** Tokenet må ha rett scope, og verksemda må stå på tilgangslista til ressursen i Altinn 3. Tilgangslista trengst når nokon sender på vegner av andre. Den som sender, har scopet, men har lov til å sende DPV for dei verksemdene som står på lista, og ikkje for andre. Scopet seier ikkje kven det blir sendt på vegner av, så det må sjekkast mot lista.
* **På vegner av.** Påføre tilgangstokenet til Digdir for å utføre førespurnaden mot Altinn Melding **på vegner av** verksemda.

```mermaid
graph LR
    IP[Integrasjonspunkt] --> PX[DPV Proxy autentiser · autoriser · påfør token]
    PX --> AM[Altinn Melding]
```

Når meldingstenestene går over til Peppol, tek Altinn Melding Proxy over oppgåvene til DPV Proxy og ein del av oppgåvene til integrasjonspunktet. I migreringsperioden er begge i drift ([ADR 0031](adr/0031-parallelle-lop-hos-altinn-melding-og-ks.md)).

## Målarkitektur

Altinn Melding tek ikkje imot meldingar direkte frå Peppol. Difor er det ein eigen komponent, Altinn Melding Proxy, mellom aksesspunktet til Altinn (hjørne 3) og Altinn Melding (hjørne 4). Proxyen tek imot meldinga frå aksesspunktet og gjer henne klar for levering i Altinn.

```mermaid
graph LR
    ALTAP["Altinns aksesspunkt (hjørne 3)"]
    PX["Altinn Melding Proxy"]
    ALTM["Altinn Melding (hjørne 4)"]
    ALTAP --> PX
    PX --> ALTM
```

Tabellen viser oppgåvene til Altinn Melding Proxy, og kven som gjer dei i løysinga med integrasjonspunkt:

| Oppgåve | Skildring | I løysinga med integrasjonspunkt | I målarkitekturen |
| --- | --- | --- | --- |
| **Dekryptering** | Dekryptere meldinga med plattformsertifikatet til Altinn ([ADR 0004](adr/0004-kryptering-til-sertifikatet-til-plattforma.md)). | Ingen, DPV er ukryptert i dag | Altinn Melding Proxy |
| **Autentisering** | Verifisere Maskinporten-tokenet til avsendaren ([ADR 0012](adr/0012-autentisering-og-tilgangsstyring.md)). | DPV Proxy | Altinn Melding Proxy |
| **Autorisering** | Tokenet må ha rett scope, og verksemda må stå på tilgangslista til ressursen i Altinn 3. Kvifor tilgangslista trengst, står under [DPV Proxy](03c-dpv-maalarkitektur.md#DPV%20Proxy). | DPV Proxy | Altinn Melding Proxy. Tilgangslista blir vidareført. Ved delegering i Maskinporten står både den eigentlege avsendaren og den som sender teknisk på vegner av han, i tokenet. Sidan den tekniske avsendaren kan sende på vegner av mange, er det den eigentlege avsendaren som blir sjekka mot tilgangslista ([ADR 0012](adr/0012-autentisering-og-tilgangsstyring.md), [ADR 0020](adr/0020-sending-og-mottak-paa-vegner-av.md)). |
| **Kontroll av informasjon til innbygger** | Kontrollere at avsendaren har lov til å sende informasjon til innbygger, som overstyrer reservasjonen til innbyggjaren ([ADR 0015](adr/0015-informasjon-til-innbygger-overstyring-av-reservasjon.md)). | – | Altinn Melding Proxy |
| **På vegner av** | Påføre tilgangstokenet til Digdir for å utføre førespurnaden mot Altinn Melding **på vegner av** verksemda. | DPV Proxy | Altinn Melding Proxy |
| **Konvertering** | Gjere om meldinga til formatet i Altinn Correspondence. | Integrasjonspunktet | Altinn Melding Proxy |
| **Ruting** | Velje rett ressurs for meldinga i Altinn Melding. | Integrasjonspunktet | Altinn Melding Proxy |
| **Kvitteringar** | Generere kvitteringane som blir sende tilbake til avsendaren. | Integrasjonspunktet | Altinn Melding Proxy |

## Altinn som leveringsveg i DPI

Når Digital DPV blir migrert inn i DPI, blir Altinn ein av leveringsvegane i DPI for meldingar til innbyggjarar. Korleis Digital DPV blir migrert, står i [kap. 6e](06e-migrering-dpi.md#Digital%20DPV). Når Altinn tek imot meldingar som ein del av DPI, må Altinn kunne lage DPI-kvitteringar og kontrollere kven som får sende informasjon til innbygger. Kva Peppol-prosess og Peppol-dokumenttype meldingane får, og korleis dei blir adresserte og krypterte, står i [ADR 0035](adr/0035-prosess-og-dokumenttype-for-digital-dpv.md).

### DPI-kvitteringar

Når Altinn blir ein leveringsveg i DPI, må Altinn generere og sende dei same kvitteringane som dei digitale postkassane gjer. Då får avsendaren same tilbakemelding uansett kvar meldinga vart levert. Kva kvitteringar Altinn må lage, avheng av kva Peppol-prosess og Peppol-dokumenttype meldingane får ([ADR 0035](adr/0035-prosess-og-dokumenttype-for-digital-dpv.md)).

### Kven som kan sende informasjon til innbygger

Informasjon til innbygger overstyrer reservasjonen til innbyggjaren mot digital post. Det må difor kontrollerast kven som får sende slike meldingar. Kontrollen ligg hos Altinn, i Altinn Melding Proxy, slik at han ikkje kan omgåast ved å sende via eit anna aksesspunkt ([ADR 0015](adr/0015-informasjon-til-innbygger-overstyring-av-reservasjon.md)).

## Sjå også

* [Kap. 3 — adresseoppslag](03-maalarkitektur.md#Adresseoppslag): kva SR-light svarar for DPV
* [Kap. 3 — DPV-fallback](03-maalarkitektur.md#DPV-fallback): fallback-mekanismen ligg i kap. 3 fordi han heng tett saman med DPO og DPF
* [Kap. 3 — faktiske meldingsstorleikar i DPV](03-maalarkitektur.md#Faktiske%20meldingsstorleikar%20i%20DPV)
* [Kap. 3a — meldingsflyt](03a-meldingsflyt.md#DPV): sekvensdiagram for DPV
* [Kap. 4a — kryptering](04a-kryptering.md#DPV%20kryptert%20til%20plattformsertifikatet%20til%20Altinn): DPV blir kryptert til plattformsertifikatet til Altinn
* [Kap. 6b — migrering av DPV](06b-migrering-dpv.md)

---

|  |  |  |
| --- | --- | --- |
| [← Førre: Målarkitektur for DPO](03b-dpo-maalarkitektur.md) | [Innhald](index.md) | [Neste: Målarkitektur for DPF →](03d-dpf-maalarkitektur.md) |
