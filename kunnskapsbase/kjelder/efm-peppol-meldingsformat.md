---
title: "Kjelde: efm-peppol-meldingsformat (spesifikasjonsrepoet)"
created: 2026-10-05
updated: 2026-10-05
type: kjelde
tags: [kjelde, meldingsformat, status, adressering]
sources:
  - "raw/efm-peppol-meldingsformat/"
provenance: digdir-draft
confidence: high
---

# Kjelde: efm-peppol-meldingsformat

**URL:** https://github.com/felleslosninger/efm-peppol-meldingsformat — snapshot ved commit `6d57aa1` (2026-09-17). Binærfiler (pdf/png) er ikkje kopierte.
**Rolle:** Utkastet ([[kunnskapsbase/kjelder/efm-peppol-egovernment-draft]]) delegerer alle feltnamn, prosess-/dokumenttype-ID-ar og format hit. README: «eit arbeidsrepo for å utarbeide meldingsdefinisjon i eGoverment».

## Innhald
| Mappe | Innhald | Modenheit |
|---|---|---|
| `eGoverment/processes/administration` | Prosess for DPO/DPF/DPV: case, journal, status, message | Utkast |
| `eGoverment/processes/administration-confidential` | Taushetsbelagd variant — eigen prosess slik at mottakar kan registrere i SMP om dei tek imot taushetsbelagt (jf. ADR 0011) | Utkast |
| `eGoverment/processes/helse` | DPH: `health-exchange`, `health-message`, `health-dialogue`, `message-status` | «sterkt work in progress» |
| `eGoverment/processes/innbyggerpost (DPI)` | Gjeldande DPI-ID-ar, til referanse | I produksjon |
| `eGoverment/schema/jsonforjwt.json` | JSON Schema for innhaldet i det signerte meldingshovudet | Første utkast |
| `eGoverment/schema/manifest.xsd` | Manifest for ASiC-E | Utkast |
| `eGoverment/examples/…` | Bergen kommune → Digdir; taushetsbelagt; «på vegne av» (Ape/Hund/Tiger); helse (HER-id) | Illustrasjon |
| `draft/formats/message-status.md` | Forslag til felles JSON-statusformat (C2/C3/C4) | Diskusjonsnotat |
| `DPI - Dagens løysing/` | JSON-skjema og døme for DPI-forretningsmeldingar | Gjeldande |

## Identifikatorar i utkastet
- Prosess: `urn:fdc:egovernment.no:2026:egovernment:administration:1.0` og `…:administration-confidential:1.0`
- Prosess (helse): `urn:fdc:digdir.no:2026:egovernment:health-exchange:1.0`
- Dokumenttypar: `urn:fdc:digdir.no:2026:egovernment::AdministrativeMessage##urn:fdc:digdir.no:2026:egovernment:{case|journal|status|message}[-confidential]:1.0`
- DPI (gjeldande): `urn:fdc:digdir.no:2020:profile:egovernment:innbyggerpost:{digital|utskrift|flyttet}:ver1.0`

> [!note] Rådgjevar
> Namnerommet er ikkje konsistent (`egovernment.no` vs `digdir.no`, `2026` vs `2020:profile`). Sjå [[kunnskapsbase/vurderingar/inkonsistensar-i-utkastet]] pkt. 7.

## JWT-skjemaet (jsonforjwt.json) — kva det faktisk krev
- Påkravde felt: `sender`, `receiver`, `metadata`, `documentPackageFingerprint`; `additionalProperties: false`.
- `sender/receiver.address` med mønster `^0192:[0-9]{9}$` (berre norsk orgnr).
- `internalAddress.type` ∈ {avdeling, seksjon, enhet, HER-id, fødselsnr} — finkorna adressering ([[kunnskapsbase/omgrep/finkorna-adressering]]).
- `metadata.encryption` ∈ {AES256, none}; `metadata.securityLevel` 1–4 (påkravd).
- `maskinportenToken`, `asicEntryPoint`.
- **Manglar** `instanceIdentifier` og `creationDateAndTime`, som kap. 4b byggjer replay-vernet på — og skjemaet forbyr ekstra felt. Sjå [[kunnskapsbase/omgrep/signert-meldingshovud]].

## Payload-døme (StandardBusinessDocument.xml)
SBD-payloaden heiter her `<Egovernment xmlns="urn:fdc:digdir.no:2026:egovernment">` med `<SignedMessageHeader>` og `<DocumentPackage>` — medan kapitla og dokumenttype-ID-en kallar konvolutten `AdministrativeMessage`. Sjå [[kunnskapsbase/omgrep/administrativemessage-og-meldingsstruktur]].
