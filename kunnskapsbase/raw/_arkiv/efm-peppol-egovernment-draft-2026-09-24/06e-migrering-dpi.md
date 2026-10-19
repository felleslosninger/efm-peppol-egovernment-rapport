---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/06e-migrering-dpi.html
ingested: 2026-10-05
sha256: 89141899fe3df5ca5fc51b3be9cd0adb85de9b74e3a070bf52cd6db8ea431301
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](index.md)

|  |  |  |
| --- | --- | --- |
| [← Forrige: Migrering av DPH](06d-migrering-dph.md) | [Innhold](index.md) | [Neste: Åpne spørsmål →](07-aapne-sporsmaal.md) |

# 6e. DPI — alignment med øvrig eGovernment

## Innhold

* [Utgangspunkt](06e-migrering-dpi.md#Utgangspunkt)
* [Hvorfor DPI likevel berøres](06e-migrering-dpi.md#Hvorfor%20DPI%20likevel%20ber%C3%B8res)

## Utgangspunkt

DPI (digital post til innbyggere) er allerede flyttet til Peppol og er en del av eGovernment-konseptet (jf. [kap. 1](01-bakgrunn.md)).

## Hvorfor DPI likevel berøres

Selve DPI-tjenesten skal ikke flyttes, men DPI berøres likevel på to måter.

### Brukere som når DPI via integrasjonspunktet

DPI kan i dag nås enten direkte via et aksesspunkt eller gjennom integrasjonspunktet (jf. [kap. 1](01-bakgrunn.md)). Når integrasjonspunktet skal avvikles (jf. [kap. 6](06-migrering.md)), må de som i dag bruker integrasjonspunktet for DPI, legge om til å nå DPI direkte via et aksesspunkt. Det er en migreringsjobb for denne brukergruppen, selv om selve DPI-tjenesten ikke flyttes.

### Alignment med øvrig eGovernment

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
