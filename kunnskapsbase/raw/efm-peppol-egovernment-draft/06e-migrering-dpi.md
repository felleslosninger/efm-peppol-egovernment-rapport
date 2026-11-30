---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/06e-migrering-dpi.html
ingested: 2026-11-30
sha256: 73575a646bcb4d7f3800849be38a012daaff8c48d86839e6f151feb99d35c43b
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](index.md)

|  |  |  |
| --- | --- | --- |
| [← Førre: Migrering av DPH](06d-migrering-dph.md) | [Innhald](index.md) | [Neste: Opne spørsmål →](07-opne-sporsmaal.md) |

# 6e. DPI — samordning med resten av eGovernment

## Innhald

* [Utgangspunkt](06e-migrering-dpi.md#Utgangspunkt)
* [Digital DPV](06e-migrering-dpi.md#Digital%20DPV)
* [Brukarar som brukar DPI via integrasjonspunktet](06e-migrering-dpi.md#Brukarar%20som%20brukar%20DPI%20via%20integrasjonspunktet)
* [Samordning med resten av eGovernment](06e-migrering-dpi.md#Samordning%20med%20resten%20av%20eGovernment)

## Utgangspunkt

DPI (digital post til innbyggjarar) er allereie på Peppol og er ein del av eGovernment (jf. [kap. 1](01-bakgrunn.md)). Fleire brukarar brukar DPI gjennom integrasjonspunktet. Når integrasjonspunktet blir avvikla, må dei leggje om til å bruke DPI direkte via eit aksesspunkt.

Digital DPV er digital post til innbyggjarar som blir levert til innboksen til innbyggjaren i Altinn, i staden for til ein digital postkasse. I dag finst Digital DPV i løysinga med integrasjonspunkt. Integrasjonspunktet gjer om meldinga og sender ho direkte til Altinn Melding, og meldinga går ikkje over Peppol. I Peppol-modellen blir Digital DPV migrert inn i DPI, med Altinn som ein av leveringsvegane (sjå [Digital DPV](06e-migrering-dpi.md#Digital%20DPV)).

Referanse-API-et mot aksesspunktet skal dekkje heile eGovernment, også DPI. Det eksisterande DPI-API-et blir fasa ut når alle har teke i bruk referanse-API-et ([ADR 0013](adr/0013-referanse-api-hjorne-1-2-og-3-4.md)).

Det bør òg vurderast om meldingane i DPI skal byggjast opp på same måte som i resten av eGovernment. Det vil seie med AdministrativeMessage, signert meldingshovud og dokumentpakke ([kap. 5](05-meldingsdefinisjon.md)).

## Digital DPV

Digital DPV er ein variant av digital post til innbyggjar. Meldinga blir levert til innboksen til innbyggjaren i Altinn (Altinn Melding), i staden for til ein digital postkasse eller som brev via utskriftstenesta.

I løysinga med integrasjonspunkt har Digital DPV ein eigen eFormidling-dokumenttype, adressert frå organisasjonsnummeret til avsendaren til fødselsnummeret til innbyggjaren. Han blir brukt med eFormidling-prosessane vedtak til innbygger og informasjon til innbygger. Dette er ikkje Peppol-prosessar eller Peppol-dokumenttypar. Integrasjonspunktet gjer om meldinga og berikar henne før ho blir send vidare til Altinn Melding.

Digital DPV blir brukt som fallback. Når meldinga ikkje kan leverast til ein digital postkasse, kan avsendaren i nokre tilfelle velje mellom Altinn Melding og utskriftstenesta. Dette gjeld for begge eFormidling-prosessane (sjå kap. 3, [Vedtak til innbygger](03-maalarkitektur.md#Vedtak%20til%20innbygger) og [Informasjon til innbygger](03-maalarkitektur.md#Informasjon%20til%20innbygger)).

Når meldingstenestene går over til Peppol, blir Digital DPV migrert inn i DPI. Altinn blir då ein av leveringsvegane i DPI, ved sida av dei digitale postkassane og utskriftstenesta. Altinn har ansvaret for kvitteringane og for kontrollen av kven som får sende (sjå [kap. 3c](03c-dpv-maalarkitektur.md#Altinn%20som%20leveringsveg%20i%20DPI)).

Les meir om [Digital DPV](https://docs.digdir.no/docs/eFormidling/Utvikling/Dokumenttyper/digital_dpv), [Informasjon til innbygger](https://docs.digdir.no/docs/eFormidling/Funksjonalitet/informasjon_til_innbygger) og [Vedtak til innbygger](https://docs.digdir.no/docs/eFormidling/Funksjonalitet/vedtak_til_innbygger#meldingsinnhold) på docs.digdir.no.

### Prosess og dokumenttype på Peppol

Kva Peppol-prosess og Peppol-dokumenttype meldingane til Altinn skal ha, er ikkje avgjort ([ADR 0035](adr/0035-prosess-og-dokumenttype-for-digital-dpv.md)). Valet har konsekvensar for kvitteringane, for innhaldet i meldinga og for kontrollen av kven som får sende. Det avgjer kor mykje avsendarar som brukar Digital DPV i dag, må endre i sjølve meldinga. Det avgjer òg korleis Altinn veit om reservasjonen kan overstyrast ([ADR 0015](adr/0015-informasjon-til-innbygger-overstyring-av-reservasjon.md)).

## Brukarar som brukar DPI via integrasjonspunktet

DPI kan i dag nåast anten direkte via eit aksesspunkt eller gjennom integrasjonspunktet (jf. [kap. 1](01-bakgrunn.md)). Integrasjonspunktet skal avviklast (jf. [kap. 6](06-migrering.md)). Dei som i dag brukar integrasjonspunktet for DPI, må då leggje om til å nå DPI direkte via eit aksesspunkt. Det er ein migreringsjobb for denne brukargruppa, sjølv om sjølve DPI-tenesta ikkje blir flytta.

Dei bør ta i bruk referanse-API-et og ikkje DPI-API-et, sidan DPI-API-et skal fasast ut ([ADR 0013](adr/0013-referanse-api-hjorne-1-2-og-3-4.md)).

## Samordning med resten av eGovernment

DPI brukar allereie Peppol. Arbeidet med ei heilskapleg eGovernment-løysing for DPO, DPV, DPF og DPH kan likevel gjere at DPI bør vurderast på nytt. Målet er at måten DPI blir brukt på, er samordna med resten av eGovernment.

API-et mot aksesspunktet er avgjort: referanse-API-et dekkjer òg DPI, og DPI-API-et blir fasa ut ([ADR 0013](adr/0013-referanse-api-hjorne-1-2-og-3-4.md)). For resten bør det vurderast om DPI og dei andre tenestene deler dei same grunnvala, til dømes:

* **Dokumentpakke:** ASiC-E som container og CMS for innhaldskryptering (jf. [kap. 4a](04a-kryptering.md), [kap. 5](05-meldingsdefinisjon.md#F%C3%B8resl%C3%A5tt%20meldingsstruktur), [ADR 0027](adr/0027-asic-e-som-dokumentpakke.md) og [ADR 0028](adr/0028-cms-for-ende-til-ende-kryptering.md)).
* **Krypteringsalgoritme:** i dag AES-256-CBC (CMS). DPI bør samordnast med [ADR 0016](adr/0016-post-kvantesikker-ende-til-ende-kryptering.md), der eingongsnøkkelen blir innkapsla med den post-kvantesikre algoritmen ML-KEM i staden for RSA-OAEP.
* **Melding og adressering:** SBD/JWT-struktur, identifikatorkonvensjon og AdministrativeMessage-mønsteret (jf. [kap. 5](05-meldingsdefinisjon.md)).

Avvik DPI på nokre av desse punkta, er det to val:

* la DPI bli liggjande som eit eige mønster
* gjere mindre tilpassingar, slik at heile eGovernment-porteføljen heng saman

Kva som faktisk avvik, og kor mykje det er verdt å harmonisere, er ikkje kartlagt her. Det bør greiast ut som ein del av det vidare arbeidet.

---

|  |  |  |
| --- | --- | --- |
| [← Førre: Migrering av DPH](06d-migrering-dph.md) | [Innhald](index.md) | [Neste: Opne spørsmål →](07-opne-sporsmaal.md) |
