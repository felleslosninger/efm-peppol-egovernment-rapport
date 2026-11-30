---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/
ingested: 2026-11-30
sha256: cab18e6eee3274b8daabe48b97ea772e1590df79376506b2e671ca441831ace9
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](index.md)

> **Status:** Utkast
> **Sist oppdatert:** 2026-11-30 10:00:06 UTC

Forslag til korleis meldingstenestene DPO, DPV, DPF og DPH i eFormidling kan flyttast frå løysinga med integrasjonspunkt til Peppol-infrastrukturen (Peppol eGovernment).

## Innhald

1. [Bakgrunn og mål](01-bakgrunn.md)
2. [Dagens arkitektur](02-dagens-arkitektur.md)
3. [Målarkitektur: Peppol firehjørnemodell](03-maalarkitektur.md)
   * [3a. Sekvensdiagram for ulike brukstilfelle](03a-meldingsflyt.md)
   * [3b. Målarkitektur for DPO](03b-dpo-maalarkitektur.md)
   * [3c. Målarkitektur for DPV](03c-dpv-maalarkitektur.md)
   * [3d. Målarkitektur for DPF](03d-dpf-maalarkitektur.md)
   * [3e. Målarkitektur for DPH](03e-dph-maalarkitektur.md)
4. [Ende-til-ende-sikkerheit](04-ende-til-ende-sikkerheit.md)
   * [4a. Ende-til-ende-kryptering](04a-kryptering.md)
   * [4b. Integritet ende-til-ende](04b-integritet.md)
5. [Meldingsdefinisjon](05-meldingsdefinisjon.md)
   * [5a. Kvitteringar og statusar](05a-kvitteringar-og-statusar.md)
6. [Migreringsstrategi](06-migrering.md)
   * [6a. Migrering av DPO](06a-migrering-dpo.md)
   * [6b. Migrering av DPV](06b-migrering-dpv.md)
   * [6c. Migrering av DPF](06c-migrering-dpf.md)
   * [6d. Migrering av DPH](06d-migrering-dph.md)
   * [6e. DPI — samordning med resten av eGovernment](06e-migrering-dpi.md)
7. [Opne spørsmål](07-opne-sporsmaal.md)

Vedlegg:

* [Arkitekturavgjerder (ADR)](adr/index.md) — éi side per avgjerd, med status.
* [Artefact register](artefact-register.md) — éi rad per komponent, med eigar og avhengigheiter.
* [Ordliste](ordliste.md) — forkortingar og omgrep som går att i utkastet.

## Samandrag

Integrasjonspunktet blir erstatta av Peppol-aksesspunkt, og SML/SMP (ELMA) tek over ruting og kapabilitetsoppslag mellom aksesspunkta. Transporten blir standardisert til AS4 mellom aksesspunkta.

SMP-modellen dekkjer ikkje krypteringsnøkkelen til mottakaren. Hjørne 1 gjer difor i tillegg eitt oppslag mot **SR-light**, ei slanka vidareføring av dagens Service Registry (jf. [kapittel 3](03-maalarkitektur.md#Adresseoppslag) og [kapittel 4](04-ende-til-ende-sikkerheit.md)). SR-light returnerer to ting:

* leveringsvegen, inkludert DPV-fallback og, for vedtak og informasjon til innbygger, Altinn som leveringsveg i DPI
* krypteringsnøkkelen til mottakaren

Finkorna adressering utover verksemdsnivå blir løyst på meldingsnivå (jf. [kapittel 5](05-meldingsdefinisjon.md#Finkorna%20%28utvida%29%20adressering)).

**Ende-til-ende-kryptering** ligg utanfor ansvarsområdet til Peppol. SMP-en inneheld AS4-sertifikatet til aksesspunktet, ikkje krypteringsnøkkelen til sluttmottakaren. Nøkkelen blir difor slått opp gjennom SR-light. SR-light hentar nøkkelen frå nøkkelregisteret, som er CertPub, med Virksert som reserve ([ADR 0003](adr/0003-nokkeldistribusjon-utanfor-peppol.md)). Kapittel 4 skildrar krypteringsnivået per teneste og alternativa som vart vurderte for nøkkeldistribusjon.

Meldinga blir pakka etter DPI-mønsteret i ein XML-konvolutt, **«AdministrativeMessage»** ([kapittel 5](05-meldingsdefinisjon.md#AdministrativeMessage)). Konvolutten omsluttar eit signert meldingshovud (JWT) og dokumentpakka, og ikkje noko anna.

All metadata om sendinga ligg i det signerte meldingshovudet:

* adressering, inkludert eventuell finkorna adressering hos avsendar og mottakar
* autentisering og autorisasjon
* referansar

Aksesspunkt og mottaksplattform kan lese og verifisere meldingshovudet utan tilgang til innhaldet. Sensitivt innhald ligg i den krypterte dokumentpakka. Finkorna adressering som ikkje skal vere synleg for mellomledd, kan i staden liggje kryptert i dokumentpakka ([ADR 0006](adr/0006-plassering-av-finkorna-adressering.md)).

**Digital post til innbyggjar via Altinn.** I løysinga med integrasjonspunkt kan vedtak og informasjon til innbygger leverast til innboksen til innbyggjaren i Altinn, med dokumenttypen Digital DPV. Det er eit alternativ når meldinga ikkje kan leverast til ein digital postkasse. I Peppol-modellen blir Digital DPV migrert inn i DPI (jf. [kapittel 6e](06e-migrering-dpi.md#Digital%20DPV)).

Fallback-logikken for både vedtak og informasjon til innbygger ligg i SR-light ([ADR 0014](adr/0014-meldingar-til-innbyggjarar-altinn-fallback.md)). Informasjon til innbygger overstyrer reservasjonen til innbyggjaren. Difor er det Altinn som kontrollerer kven som får sende slike meldingar ([ADR 0015](adr/0015-informasjon-til-innbygger-overstyring-av-reservasjon.md)).

## Nyttige lenkjer

### Digdir / eFormidling

* [Peppol eGovernment-spesifikasjonen (efm-peppol-egovernment-draft)](index.md)
* [Meldingsformat-spesifikasjon (efm-peppol-meldingsformat)](https://github.com/felleslosninger/efm-peppol-meldingsformat) — detaljerte prosess-, dokumenttype- og feltdefinisjonar
* [Meldingstenesta i eFormidling (DPO)](https://docs.digdir.no/docs/eFormidling/Utvikling/Meldingstjenester/eformidlings_meldingstjeneste)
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

* [DFØ som norsk Peppol-myndigheit](https://www.dfo.no)
* [Peppol Payment G1 — eDelivery provider](https://anskaffelser.dev/payment/g1/docs/edelivery/)
* [Peppol Payment — Rulebook (Bits AS)](https://anskaffelser.dev/payment/g1/docs/current/rulebook/)
* [Peppol Payment — Sikkerheitskrav for filoverføring (Bits AS)](https://anskaffelser.dev/payment/g1/docs/current/security/)
* [anskaffelser.dev](https://anskaffelser.dev)

### Peppol

* [Peppol AS4 Profile](https://docs.peppol.eu/edelivery/as4/specification/)
