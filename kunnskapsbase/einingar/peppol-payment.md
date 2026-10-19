---
title: Peppol Payment (Enhanced Peppol)
created: 2026-10-19
updated: 2026-10-19
type: eining
tags: [eining, presedens, kryptering]
sources:
  - "[[kunnskapsbase/raw/payment-rulebook/rulebook-1.1.0]]"
provenance: anchored
confidence: high
---

# Peppol Payment (Enhanced Peppol)

Norsk bruk av Peppol eDelivery for finansielle meldingar (ISO 20022) mellom bedrifter og bankar, styrt av Bits. Eit norsk døme på alle tre laga: transport, REM-bevis (RC4/RC4b) og to ASiC-E-pakkar med CMS-kryptering til nøkkel frå CertPub.

- Ytre, signert ASiC (kopi av SBDH) rundt indre, kryptert ASiC med metadata og dokument.
- Lærdomar for ADR 0005 og 0007: [[kunnskapsbase/samanlikningar/adr-0005-0007-mot-peppol-payment]]

Relatert: [[kunnskapsbase/einingar/certpub]] · [[kunnskapsbase/omgrep/signert-meldingshovud]]
