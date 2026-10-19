---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/
ingested: 2026-10-05
sha256: af1a93e7a7400c9c91a28d343011c7a8cd6b320ace5dc3e1f43c7d6143454bbb
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](index.md)

> **Status:** Utkast
> **Sist oppdatert:** 2026-09-24 13:11:05 UTC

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

Integrasjonspunktet erstattes av Peppol-aksesspunkt, og SML/SMP (ELMA) overtar ruting og kapabilitetsoppslag mellom aksesspunktene. SMP-modellen dekker imidlertid ikke mottakers krypteringsnøkkel, så hjørne 1 gjør i tillegg ett oppslag mot **SR-light** — en slanket videreføring av dagens Service Registry — som returnerer både leveringsvei (inkludert DPV-fallback) og mottakers krypteringsnøkkel (jf. [kapittel 3](03-maalarkitektur.md#Adresseoppslag) og [kapittel 4](04-ende-til-ende-sikkerhet.md)). Finkornet adressering utover virksomhetsnivå løses på meldingsnivå (jf. kapittel 5). Transporten standardiseres til AS4 mellom aksesspunktene.

**Ende-til-ende-kryptering** ligger utenfor Peppols ansvarsområde. SMP-en inneholder bare aksesspunktets AS4-sertifikat, ikke sluttmottakers krypteringsnøkkel, så nøkkelen slås opp gjennom SR-light. Kapittel 4 beskriver krypteringsnivået per tjeneste og hvor nøkkelen kan hentes fra, med alternativer som fortsatt er åpne (#1).

Meldingen pakkes etter DPI-mønsteret i en XML-wrapper — **«AdministrativeMessage»** ([kapittel 5](05-meldingsdefinisjon.md#AdministrativeMessage)) — som omslutter et signert meldingshode (JWT) og dokumentpakken, og ikke noe annet. All metadata om sendingen — adressering, inkludert eventuell finkornet adressering hos avsender og mottaker, autentisering og autorisasjon, prioritet, referanser og statusinformasjon — ligger i det signerte meldingshodet, som aksesspunkt og mottaksplattform kan lese og verifisere uten tilgang til innholdet. Sensitivt innhold ligger i den krypterte dokumentpakken.

## Nyttige lenker

### Digdir / eFormidling

* [Peppol eGovernment spesifikasjonen (efm-peppol-egovernment-draft)](index.md)
* [Meldingsformat-spesifikasjon (efm-peppol-meldingsformat)](https://github.com/felleslosninger/efm-peppol-meldingsformat) — detaljerte prosess-, dokumenttype- og feltdefinisjoner
* [eFormidlings meldingstjeneste (DPO)](https://docs.digdir.no/docs/eFormidling/Utvikling/Meldingstjenester/eformidlings_meldingstjeneste)
* [Standard Business Document (SBD)](https://docs.digdir.no/docs/eFormidling/Utvikling/Dokumenttyper/standard_sbd)
* [Dokumentpakke (ASiC-E/CMS)](https://docs.digdir.no/docs/eFormidling/Utvikling/Dokumenttyper/standard_dokumentpakke)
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
