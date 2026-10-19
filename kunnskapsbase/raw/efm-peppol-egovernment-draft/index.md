---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/
ingested: 2026-10-12
sha256: fccfb1b28ddd43a7a097aab07ef93429f304e19d37dd58d9fc0dbb05fb44e991
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](index.md)

> **Status:** Utkast
> **Sist oppdatert:** 2026-10-08 12:25:52 UTC

Forslag til hvordan eFormidlings meldingstjenester DPO, DPV, DPF og DPH kan flyttes fra dagens integrasjonspunkt-baserte løsning til Peppol-infrastrukturen (Peppol eGovernment).

## Innhold

1. [Bakgrunn og mål](01-bakgrunn.md)
2. [Dagens arkitektur](02-dagens-arkitektur.md)
3. [Målarkitektur: Peppol firehjørnersmodell](03-maalarkitektur.md)
   * [3a. Sekvensdiagram for ulike use cases](03a-meldingsflyt.md)
   * [3b. Målarkitektur for DPO](03b-dpo-maalarkitektur.md)
   * [3c. Målarkitektur for DPV](03c-dpv-maalarkitektur.md)
   * [3d. Målarkitektur for DPF](03d-dpf-maalarkitektur.md)
   * [3e. Målarkitektur for DPH](03e-dph-maalarkitektur.md)
4. [Ende-til-ende-sikkerhet](04-ende-til-ende-sikkerhet.md)
   * [4a. Ende-til-ende-kryptering](04a-kryptering.md)
   * [4b. Integritet ende-til-ende](04b-integritet.md)
5. [Meldingsdefinisjon](05-meldingsdefinisjon.md)
   * [5a. Kvitteringer og statuser](05a-kvitteringer-og-statuser.md)
6. [Migreringsstrategi](06-migrering.md)
   * [6a. Migrering av DPO](06a-migrering-dpo.md)
   * [6b. Migrering av DPV](06b-migrering-dpv.md)
   * [6c. Migrering av DPF](06c-migrering-dpf.md)
   * [6d. Migrering av DPH](06d-migrering-dph.md)
   * [6e. DPI — alignment med øvrig eGovernment](06e-migrering-dpi.md)
7. [Åpne spørsmål](07-aapne-sporsmaal.md)

Vedlegg: [Arkitekturbeslutninger (ADR)](adr/index.md) — én side per beslutning, med status.

## Sammendrag

Integrasjonspunktet erstattes av Peppol-aksesspunkt, og SML/SMP (ELMA) overtar ruting og kapabilitetsoppslag mellom aksesspunktene. SMP-modellen dekker imidlertid ikke mottakers krypteringsnøkkel, så hjørne 1 gjør i tillegg ett oppslag mot **SR-light** — en slanket videreføring av dagens Service Registry — som returnerer både leveringsvei (inkludert DPV-fallback, også for vedtak til innbygger) og mottakers krypteringsnøkkel (jf. [kapittel 3](03-maalarkitektur.md#Adresseoppslag) og [kapittel 4](04-ende-til-ende-sikkerhet.md)). Finkornet adressering utover virksomhetsnivå løses på meldingsnivå (jf. kapittel 5). Transporten standardiseres til AS4 mellom aksesspunktene.

**Ende-til-ende-kryptering** ligger utenfor Peppols ansvarsområde. SMP-en inneholder bare aksesspunktets AS4-sertifikat, ikke sluttmottakers krypteringsnøkkel, så nøkkelen slås opp gjennom SR-light. SR-light henter nøkkelen fra nøkkelregisteret Virksert ([ADR 0003](adr/0003-nokkeldistribusjon-utenfor-peppol.md)). Kapittel 4 beskriver krypteringsnivået per tjeneste og alternativene som ble vurdert for nøkkeldistribusjon.

Meldingen pakkes etter DPI-mønsteret i en XML-wrapper — **«AdministrativeMessage»** ([kapittel 5](05-meldingsdefinisjon.md#AdministrativeMessage)) — som omslutter et signert meldingshode (JWT) og dokumentpakken, og ikke noe annet. All metadata om sendingen — adressering, inkludert eventuell finkornet adressering hos avsender og mottaker, autentisering og autorisasjon, prioritet, referanser og statusinformasjon — ligger i det signerte meldingshodet, som aksesspunkt og mottaksplattform kan lese og verifisere uten tilgang til innholdet. Sensitivt innhold ligger i den krypterte dokumentpakken.

**Digital post til innbygger via Altinn.** På løsningen med integrasjonspunkt kan vedtak og informasjon til innbygger leveres til innbyggerens innboks i Altinn med dokumenttypen Digital DPV, som et alternativ når meldingen ikke kan leveres til en digital postkasse. I Peppol-modellen migreres Digital DPV inn i DPI (jf. [kapittel 3c](03c-dpv-maalarkitektur.md#Digital%20DPV)). Fallback-logikken for vedtak til innbygger ligger i SR-light ([ADR 0014](adr/0014-vedtak-til-innbygger-altinn-fallback.md)), og siden informasjon til innbygger overstyrer innbyggerens reservasjon, er det Altinn som kontrollerer hvem som får sende den ([ADR 0015](adr/0015-informasjon-til-innbygger-overstyring-av-reservasjon.md)).

## Nyttige lenker

### Digdir / eFormidling

* [Peppol eGovernment spesifikasjonen (efm-peppol-egovernment-draft)](index.md)
* [Meldingsformat-spesifikasjon (efm-peppol-meldingsformat)](https://github.com/felleslosninger/efm-peppol-meldingsformat) — detaljerte prosess-, dokumenttype- og feltdefinisjoner
* [eFormidlings meldingstjeneste (DPO)](https://docs.digdir.no/docs/eFormidling/Utvikling/Meldingstjenester/eformidlings_meldingstjeneste)
* [Standard Business Document (SBD)](https://docs.digdir.no/docs/eFormidling/Utvikling/Dokumenttyper/standard_sbd)
* [Dokumentpakke (ASiC-E/CMS)](https://docs.digdir.no/docs/eFormidling/Utvikling/Dokumenttyper/standard_dokumentpakke)
* [Vedtak til innbygger](https://docs.digdir.no/docs/eFormidling/Funksjonalitet/vedtak_til_innbygger)
* [Informasjon til innbygger](https://docs.digdir.no/docs/eFormidling/Funksjonalitet/informasjon_til_innbygger)
* [Dokumenttypen Digital DPV](https://docs.digdir.no/docs/eFormidling/Utvikling/Dokumenttyper/digital_dpv)
* [Dokumenttypen Digital (DPI)](https://docs.digdir.no/docs/eFormidling/Utvikling/Dokumenttyper/digital)
* [Dette er Peppol eGovernment](https://docs.digdir.no/docs/eGovernment/introduksjon)
* [DPI Transportinfrastruktur (Peppol)](https://docs.digdir.no/dpi_nyinfrastruktur.html)
* [DPI-API — transport (REST/Maskinporten)](https://docs.digdir.no/dpi_nyinfrastruktur.html)

### Digdir / Altinn 3

* [Altinn Formidling (DPO) (Broker)](https://docs.altinn.studio/nb/broker/)
* [Altinn Melding (DPV) (Correspondence)](https://docs.altinn.studio/nb/correspondence/)

### DFØ / Peppol Payment

* [DFØ som norsk Peppol-myndighet](https://www.dfo.no)
* [Peppol Payment G1 — eDelivery provider](https://anskaffelser.dev/payment/g1/docs/edelivery/)
* [Peppol Payment — Rulebook (Bits AS)](https://anskaffelser.dev/payment/g1/docs/current/rulebook/)
* [Peppol Payment — Sikkerhetskrav for filoverføring (Bits AS)](https://anskaffelser.dev/payment/g1/docs/current/security/)
* [anskaffelser.dev](https://anskaffelser.dev)

### Peppol

* [Peppol AS4 Profile](https://docs.peppol.eu/edelivery/as4/specification/)
