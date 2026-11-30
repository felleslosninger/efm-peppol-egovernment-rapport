---
title: Taushetsbelagt som eigen kapabilitet (ADR 0010 og 0011)
created: 2026-10-06
updated: 2026-10-06
type: omgrep
tags: [adr, oppslag, kryptering, dpv, governance, adressering]
sources:
  - "[[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/0010-varslingskrav-for-taushetsbelagt]]"
  - "[[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/0011-taushetsbelagt-eigen-prosess-i-smp]]"
  - "[[kunnskapsbase/raw/efm-peppol-meldingsformat/eGoverment/processes/administration-confidential/README]]"
  - "[[kunnskapsbase/raw/efm-peppol-egovernment-draft/03-maalarkitektur]]"
  - "[[kunnskapsbase/raw/articles/samarbeid-dette-er-eformidling]]"
  - "[[kunnskapsbase/raw/certpub-docs/publisher-1.0]]"
provenance: advisory
confidence: medium
---

# Taushetsbelagt som eigen kapabilitet

> [!info] Utgangspunkt
> Rune (2026-10-06): Det å kunne handtere taushetsbelagde meldingar bør vere ein **eigen kapabilitet**, og kapabiliteten inkluderer støtte for varsling (ADR 0010). Fakta om utkastet er *digdir-draft*; vurderingane er *advisory*.

## Kva utkastet seier i dag
- **ADR 0010 (Besluttet 14.09):** Hj.4 må kunne varsle den faktiske mottakaren og kan delegere varslinga til hj.3. Kravet gjeld berre når hj.4 er ein plattform. Det blir handheva «gjennom avtaleverket … ikke gjennom en teknisk sjekk», så «avsenderen har dermed ingen måte å verifisere ved sendetidspunktet at en gitt hjørne 4 faktisk overholder avtalen». ^[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/0010-varslingskrav-for-taushetsbelagt.md]
- **ADR 0011 (Foreslått 22.09, inga avgjerd):** Avsendaren skal kunne sjå i SMP om mottakaren kan ta imot taushetsbelagt. Utkastet har ikkje avklart om det skal vere eigen prosess, eigen dokumenttype eller begge. ^[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/0011-taushetsbelagt-eigen-prosess-i-smp.md]
- **Spesifikasjonsrepoet har alt gjort begge delar:** prosessen `urn:fdc:egovernment.no:2026:egovernment:administration-confidential:1.0` *og* eigne dokumenttypar `case-confidential`, `journal-confidential`, `status-confidential` og `message-confidential`. ^[kunnskapsbase/raw/efm-peppol-meldingsformat/eGoverment/processes/administration-confidential/README.md]
- **Fallback-tabellen** sender «I SMP, men feil prosess, ikke nivå 4» til DPV. Korleis dette verkar saman med taushetsbelagt, er ikkje skildra (funn 14 i [[kunnskapsbase/vurderingar/inkonsistensar-i-utkastet]]). ^[kunnskapsbase/raw/efm-peppol-egovernment-draft/03-maalarkitektur.md]

## Framlegg: kapabilitet = ei pakke med plikter
Taushetsbelagt er ein **handsamingsregel**, ikkje eit dokumentformat. Han høyrer difor heime som ein kapabilitet (prosess i SMP), ikkje som ein kopi av kvar dokumenttype. Å registrere kapabiliteten er ei **erklæring** om at mottakaren oppfyller pliktene:

| Plikt | Innhald | Kopling |
|---|---|---|
| **Tilgangsstyring** | Innhaldet blir berre gjort tilgjengeleg for personar med tenstleg behov | Altinn sine kategoriar for taushetsbelagt post ^[kunnskapsbase/raw/articles/samarbeid-dette-er-eformidling.md] |
| **Varsling** | Den faktiske mottakaren blir varsla; hj.4 kan delegere til hj.3; teksten blir laga av den som varslar | ADR 0010 |
| **Eigen nøkkel** | Eige krypteringssertifikat for kapabiliteten, så berre den taushetsbelagde handsaminga kan dekryptere | CertPub: deltakar × prosess × rolle ([[kunnskapsbase/einingar/certpub]]) |
| **Inga nedgradering** | Inga fallback til ein kanal utan kapabiliteten | Nivå 4-regelen (ADR 0002) |
| **Bevis** (valfritt) | Bevis for at varselet er sendt, og for henting eller opning | Lag 2 ([[kunnskapsbase/omgrep/trelagsmodellen]]) |

### Kvifor kapabilitet og ikkje dokumenttype
- **Skalerer:** Med eigne `-confidential`-dokumenttypar må kvar ny dokumenttype få ein tvilling, og katalogen blir dobbelt så stor. Ein kapabilitet blir lagd *éin gong* over alle dokumenttypar som høyrer til prosessen.
- **Rett semantikk i Peppol:** Prosess = forretningskontekst og plikter; dokumenttype = syntaks. Eit `case`-dokument er det same dokumentet anten saka er taushetsbelagd eller ikkje.
- **Kapabilitetsadressering:** Avsendaren adresserer ei handling («handsam dette som taushetsbelagt»), ikkje mottakaren sin interne struktur ([[kunnskapsbase/omgrep/finkorna-adressering]], O15).

### Kvifor varsling skal vere del av kapabiliteten
- ADR 0010 har eit **verifikasjonsgap**: avsendaren kan ikkje sjå om hj.4 varslar. Når varsling er ei *plikt i kapabiliteten*, blir registreringa i SMP sjølve erklæringa. Ho er offentleg, kan etterprøvast og kan knytast til eit samsvarsregime.
- **Samsvar:** eFormidling har allereie ei ordning med **sjølvdeklarering** for leverandørar av fagsystem, med krav og testskildringar ^[kunnskapsbase/raw/articles/samarbeid-dette-er-eformidling.md]. Ho kan utvidast til å dekkje kapabiliteten «taushetsbelagt», slik at ein registrering i SMP krev ei gyldig sjølvdeklarering. Alternativt kan kravet stillast til AP-ar og plattformer gjennom PA-spesifikke krav via DFØ.
- Kravet i ADR 0010 om at varsling berre gjeld plattformer kan stå. Ein mottakar som sjølv er den faktiske mottakaren (DPO), erklærer kapabiliteten gjennom intern tilgangsstyring, og varsling er då ikkje relevant.

## Konsekvensar for fallback
Med ein kapabilitet blir regelen enkel: **taushetsbelagt går berre til ein mottakar (eller plattform) som har kapabiliteten.**
- Altinn har kategoriar for taushetsbelagt post og varsling. **Altinn kan difor registrere kapabiliteten som hj.4.** DPV blir då ein legitim fallback også for taushetsbelagt, men berre til ein Altinn-kategori med tilgangsstyring, aldri til den vanlege innboksen.
- Har verken mottakaren eller nokon plattform kapabiliteten, er det ein feil, same mønster som nivå 4.
- Dette løyser det uavklara samspelet i funn 14.

## Kopling til andre spor
- **CertPub (O13):** Ein eigen nøkkel per kapabilitet gir kryptografisk tilgangsstyring. Post til den taushetsbelagde handsaminga kan berre dekrypterast der.
- **Roller (O15):** Taushetsbelagt kan kombinerast med roller (t.d. HR eller juridisk), men bør vere ein eigen dimensjon, ikkje ein rolle.
- **Prisen for E2E:** Ein eigen nøkkel krev kapabilitet hos mottakaren for den taushetsbelagde handsaminga ([[kunnskapsbase/omgrep/prisen-for-ende-til-ende]]).
- **Hentemelding (O14):** Varslinga i kapabiliteten er det same grepet. Med ein mellombels nøkkel i Altinn kan innhaldet liggje kryptert til mottakaren hentar det.
- **Forhandling (O16):** I ein WMP-liknande modell blir «taushetsbelagt» ein forhandla kapabilitet med plikter, ikkje berre eit flagg.

## Framlegg til ADR 0011 (og eit tillegg til 0010)
1. **Avgjer B som kapabilitet:** eigen prosess (`administration-confidential`) med *dei same* dokumenttypane som vanleg administrasjon. Fjern `-confidential`-tvillingane frå spesifikasjonsrepoet.
2. **Definer kapabiliteten som ei pakke med plikter:** tilgangsstyring, varsling (ADR 0010), eigen nøkkel og inga nedgradering. Bevis kan vere valfritt.
3. **Knyt registreringa til samsvar:** sjølvdeklarering (eFormidling sitt regime) eller krav via DFØ.
4. **Oppdater fallback-tabellen:** taushetsbelagt berre til mottakar eller plattform med kapabiliteten; elles feil.

## Relatert
[[kunnskapsbase/adr/adr-register]] · [[kunnskapsbase/omgrep/sr-light-og-dpv-fallback]] · [[kunnskapsbase/einingar/certpub]] · [[kunnskapsbase/omgrep/finkorna-adressering]] · [[kunnskapsbase/vurderingar/radgjevar-observasjonar]] (O17)
