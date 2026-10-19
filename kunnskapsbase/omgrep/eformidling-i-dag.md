---
title: eFormidling i dag
created: 2026-10-05
updated: 2026-10-05
type: omgrep
tags: [dpo, dpv, dpf, dpi, dph, dpe, oppslag]
sources:
  - "[[kunnskapsbase/raw/articles/samarbeid-dette-er-eformidling]]"
  - "raw/digdir-docs/eFormidling/"
  - "[[kunnskapsbase/raw/efm-peppol-egovernment-draft/01-bakgrunn]]"
  - "[[kunnskapsbase/raw/efm-peppol-egovernment-draft/02-dagens-arkitektur]]"
provenance: anchored
confidence: high
---

# eFormidling i dag (utgangspunktet for overgangen)

eFormidling lèt ei verksemd sende frå sak-/arkiv- eller fagsystem utan å bry seg om mottakaren er offentleg, privat eller innbyggjar. Kjernen er **integrasjonspunktet** — programvare kvar verksemd driftar sjølv, med eige virksomhetssertifikat — som slår opp mottakaren i **Service Registry (Adressetenesta)** og vel kanal. ^[kunnskapsbase/raw/articles/samarbeid-dette-er-eformidling.md]

## Meldingstenestene
| Kode | Teneste | Transport i dag | Kryptering i dag | Maks storleik |
|---|---|---|---|---|
| DPO | eFormidlings meldingsteneste (offentleg ↔ offentleg) | Altinn Formidling (Broker) | E2E til mottakar sitt virksomhetssertifikat (CMS) | 1 GB (begge på eFormidling 2), elles 75 MB |
| DPV | Altinn digital post til verksemd | Altinn Melding (Correspondence) via **DPV Proxy** | **Ingen** innhaldskryptering (TLS, Altinn ser klartekst) | 250 MB |
| DPF | KS SvarUt/SvarInn | KS FIKS | Til KS sitt plattformsertifikat | 1 GB |
| DPI | Digital post til innbyggjar | **Peppol eGovernment** (sidan 2022) | Til postkasseleverandøren sin nøkkel (frå KRR) | 50 MB |
| DPH | Helsemeldingar til fastlege/helsepersonell | NHN EDI 2.0 via NHN-adapter (beta, berre test) | Til NHN-plattforma | 18 MB |
| DPE | eInnsyns meldingsteneste (innsynskrav, publisering av journalpost/møte) | Azure Service Bus → **direkte eInnsyn-API** (ikkje Peppol) | — | — |
^[kunnskapsbase/raw/efm-peppol-egovernment-draft/01-bakgrunn.md] ^[kunnskapsbase/raw/efm-peppol-egovernment-draft/03-maalarkitektur.md] ^[kunnskapsbase/raw/digdir-docs/eFormidling/Utvikling/Meldingstjenester/einnsyns_meldingstjeneste.md]

> [!info] DPE er medvite halden utanfor Peppol-overgangen
> eInnsyn vert flytta til eit **direkte API hos eInnsyn-tenesta**, og difor er DPE teken ut av utkastet. (Stadfesta av Rune 2026-10-05; står ikkje i utkastet.) Konsekvens: fagsystem som i dag publiserer journalpost/møte og tek imot innsynskrav via integrasjonspunktet, må integrere direkte mot eInnsyn-API-et før IP fasast ut. Utkastet bør gjerne seie dette eksplisitt i kap. 1.

## Arkitekturen i dag
```mermaid
graph LR
    FA[Fagsystem] --> IPA[Integrasjonspunkt]
    IPA -->|DPO| AF[Altinn Formidling]
    IPA -->|DPV| PROXY[DPV Proxy] --> AI[Altinn Melding]
    IPA -->|DPF| FIKS[KS SvarUt/SvarInn]
    IPA -->|DPH| NHNAD[NHN-adapter] --> NHNEDI[NHN EDI 2.0]
    IPA -->|DPE| ASB[Azure Service Bus]
    IPA -.->|kapabilitet + nøkkel| SR[Service Registry]
    SR -.-> SMP[SML/SMP] & KRR[KRR] & ER[Einingsregisteret] & VS[Virksert] & FIKSAD[FIKS adresseteneste]
```

**Service Registry** er ein fasade mot SML/SMP, FIKS-adressetenesta, KRR, Einingsregisteret, Folkeregisteret og sertifikatkatalogen **Virksert**, og inneheld forretningsreglane for kva kanal mottakaren føretrekkjer. Tilgang via Maskinporten med scope `move/dpo.read`, `move/dpe.read`, `move/dpi.read`, `move/dpf.read`, `move/dpv.read`. ^[kunnskapsbase/raw/digdir-docs/eFormidling/Utvikling/serviceregistry_api.md]

## Kva integrasjonspunktet faktisk gjer
Meir enn kryptering og transport: innhaldskryptering, signering, bygging av SBD + dokumentpakke, nøkkeloppslag, kanalval, **meldingskø, gjensending, deduplisering, låsing, levetid/opprydding**, transformasjon (arkivmelding ↔ Altinn/SvarUt), validering, polling av innkomande, statusvarsling og «på vegne av». Kvar oppgåve får ny heim i målmodellen — sjå tabellen i [[kunnskapsbase/omgrep/malarkitektur]].

## Andre eigenskapar som må takast vare på
- **Kanal** — fleire integrasjonspunkt per verksemd; utan kanal «stel» installasjonane kvitteringar frå kvarandre. Bakgrunn for [[kunnskapsbase/adr/adr-register|ADR 0001]]. ^[kunnskapsbase/raw/digdir-docs/eFormidling/Utvikling/kanal.md]
- **«På vegne av»** — støtta for Altinn digital post, DPI, SvarUt/SvarInn, DPO og DPE. Ope i målmodellen (opent spørsmål #5).
- **Sjølvdeklarering** — leverandørar verifiserer mot krav og testskildringar og publiserer at dei støttar eFormidling 2.0; verksemder kan krevje det ved innkjøp. Eit tilsvarande regime for Peppol-referanse-API-et er ikkje omtalt i utkastet.
- **Prosessar i DPO:** saksbehandling, taushetsbelagd saksbehandling (begge `arkivmelding`), avtalt meldingsutveksling (`avtalt`, utan felles definisjon).
- **Volum DPO** (12 mnd. til juli 2026): ~1,37 mill. meldingar, 94 % under 100 kB. Sjå [[kunnskapsbase/omgrep/transport-og-store-meldingar]].

## Relatert
[[kunnskapsbase/omgrep/peppol-egovernment-domenet]] · [[kunnskapsbase/omgrep/migrering]] · [[kunnskapsbase/omgrep/dpi-som-presedens]]
