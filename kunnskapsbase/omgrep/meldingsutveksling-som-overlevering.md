---
title: Meldingsutveksling som overlevering av ansvar («stafettpinnen»)
created: 2026-10-19
updated: 2026-10-19
type: omgrep
tags: [malarkitektur, rapport]
sources:
  - "eigen syntese"
provenance: advisory
confidence: medium
---

# Meldingsutveksling som overlevering av ansvar («stafettpinnen»)

**Definisjon (Rune, 16.10.2026):** meldingsutveksling er handlinga der ansvaret for neste steg i ein prosess blir overlevert til éin eller fleire andre partar — som stafettpinnen.

| | Meldingsutveksling | Datadeling | Informasjonsforvaltning |
|---|---|---|---|
| Kjernen | Ansvar blir overlevert | Data blir gjort tilgjengeleg | Informasjon blir teken vare på |
| Kven handlar | Avsendaren (push) | Den som treng data (pull) | Eigaren |
| Typisk spørsmål | «Har du teke over?» | «Kva er gjeldande verdi?» | «Kva hadde vi?» |

**Konsekvensar:** treng bevis for overlevering (lag 2), adressering til kapabilitet (P2), og kan vere ein dialog før overleveringa (lag 3). **Ønskt bruksmønster:** send referanse til store filer i staden for filene — sjå [[kunnskapsbase/omgrep/transport-og-store-meldingar]].

**Hypotetisk døme:** digital bekymringsmelding til barnevernet. I dag må meldaren sjølv velje mottakar; agentar kunne finne rett kontor med reinska data ([[kunnskapsbase/einingar/ks-fiks]]).

Brukt i rapporten, del 1. Relatert: [[kunnskapsbase/omgrep/trelagsmodellen]] · [[kunnskapsbase/omgrep/arkitekturprinsipp]]
