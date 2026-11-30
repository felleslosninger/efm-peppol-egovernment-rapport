---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/06e-migrering-dpi.html
ingested: 2026-10-12
sha256: 6dcfc19c5ee31794c0e5177a47198e03f0a7a4a4862cbed952ea3143e5c4d9e7
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](index.md)

|  |  |  |
| --- | --- | --- |
| [← Forrige: Migrering av DPH](06d-migrering-dph.md) | [Innhold](index.md) | [Neste: Åpne spørsmål →](07-aapne-sporsmaal.md) |

# 6e. DPI — alignment med øvrig eGovernment

## Innhold

* [Utgangspunkt](06e-migrering-dpi.md#Utgangspunkt)
* [Brukere som bruker DPI via integrasjonspunktet](06e-migrering-dpi.md#Brukere%20som%20bruker%20DPI%20via%20integrasjonspunktet)
* [Alignment med øvrig eGovernment](06e-migrering-dpi.md#Alignment%20med%20%C3%B8vrig%20eGovernment)

## Utgangspunkt

DPI (digital post til innbyggere) er allerede flyttet til Peppol og er en del av eGovernment-konseptet (jf. [kap. 1](01-bakgrunn.md)). Det gjelder ikke Digital DPV, som brukes i de samme prosessene som DPI for å levere vedtak og informasjon til innbyggerens innboks i Altinn (jf. [kap. 3c](03c-dpv-maalarkitektur.md#Digital%20DPV)).

I overgangen til Peppol så må brukere som i dag når DPI via integrasjonspunktet legge om til å nå DPI direkte via et aksesspunkt. I tillegg bør måten DPI brukes på vurderes opp mot resten av eGovernment, slik at tjenestene deler de samme grunnvalgene.

## Brukere som bruker DPI via integrasjonspunktet

DPI kan i dag nås enten direkte via et aksesspunkt eller gjennom integrasjonspunktet (jf. [kap. 1](01-bakgrunn.md)). Når integrasjonspunktet skal avvikles (jf. [kap. 6](06-migrering.md)), må de som i dag bruker integrasjonspunktet for DPI, legge om til å nå DPI direkte via et aksesspunkt. Det er en migreringsjobb for denne brukergruppen, selv om selve DPI-tjenesten ikke flyttes.

## Alignment med øvrig eGovernment

Selv om DPI allerede bruker Peppol, kan arbeidet med en helhetlig eGovernment-løsning for DPO/DPV/DPF/DPH gjøre at DPI bør vurderes på nytt for å sikre at måten DPI brukes på er alignet med resten av eGovernment.

Konkret bør det vurderes om DPI og de øvrige tjenestene deler de samme grunnvalgene, for eksempel:

* **Dokumentpakke:** ASiC-E som container og CMS for innholdskryptering (jf. [kap. 4a](04a-kryptering.md) og [kap. 5](05-meldingsdefinisjon.md#Foresl%C3%A5tt%20meldingsstruktur)).
* **Krypteringsalgoritme:** i dag AES-256-CBC (CMS). Hvilken algoritme som skal benyttes videre, er et åpent veivalg (jf. [åpent spørsmål #4](07-aapne-sporsmaal.md)).
* **Melding og adressering:** SBD/JWT-struktur, identifikatorkonvensjon og AdministrativeMessage-mønsteret (jf. [kap. 5](05-meldingsdefinisjon.md)).

Dersom DPI avviker på noen av disse punktene, er valget enten å la DPI bli liggende som et eget mønster eller å gjøre mindre tilpasninger slik at hele eGovernment-porteføljen henger sammen. Hva som faktisk avviker, og hvor mye det er verdt å harmonisere, er ikke kartlagt her og bør utredes som en del av det videre arbeidet.

---

|  |  |  |
| --- | --- | --- |
| [← Forrige: Migrering av DPH](06d-migrering-dph.md) | [Innhold](index.md) | [Neste: Åpne spørsmål →](07-aapne-sporsmaal.md) |
