---
title: Altinn
created: 2026-10-19
updated: 2026-10-19
type: eining
tags: [eining, dpv]
sources:
  - "[[kunnskapsbase/raw/efm-peppol-egovernment-draft/03c-dpv-maalarkitektur]]"
provenance: digdir-draft
confidence: medium
---

# Altinn

Digdir sin plattform for meldingar til verksemder (DPV, Altinn Melding) og filoverføring (Altinn Formidling). I målarkitekturen er Altinn hjørne 4 for DPV, med **Altinn Melding Proxy** mellom aksesspunktet og Altinn Melding (autentisering, omsetjing, ruting, kvitteringar).

- Reserveveg for innbyggarar utan digital postkasse (ADR 0014) og handheving av overstyring av reservasjon (ADR 0015).
- Plattformsertifikat (ADR 0004): ende-til-ende sluttar i Altinn, ikkje hos sluttbrukaren — sjå [[kunnskapsbase/omgrep/prisen-for-ende-til-ende]].
- Mulighetsstudien føreslår å slå saman Altinn Formidling og Altinn Melding; Formidling er kandidat som lager for store filer som det blir referert til ([[kunnskapsbase/omgrep/transport-og-store-meldingar]]).

Relatert: [[kunnskapsbase/omgrep/sr-light-og-dpv-fallback]] · [[kunnskapsbase/omgrep/taushetsbelagt-som-kapabilitet]]
