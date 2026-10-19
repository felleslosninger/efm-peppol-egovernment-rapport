---
title: Migreringsstrategi
created: 2026-10-05
updated: 2026-10-06
type: omgrep
tags: [migrering, dpo, dpv, dpf, dph, dpi]
sources:
  - "[[kunnskapsbase/raw/efm-peppol-egovernment-draft/06-migrering]]"
  - "[[kunnskapsbase/raw/efm-peppol-egovernment-draft/06a-migrering-dpo]]"
  - "[[kunnskapsbase/raw/efm-peppol-egovernment-draft/06b-migrering-dpv]]"
  - "[[kunnskapsbase/raw/efm-peppol-egovernment-draft/06c-migrering-dpf]]"
  - "[[kunnskapsbase/raw/efm-peppol-egovernment-draft/06d-migrering-dph]]"
  - "[[kunnskapsbase/raw/efm-peppol-egovernment-draft/06e-migrering-dpi]]"
provenance: digdir-draft
confidence: high
---

# Migreringsstrategi

**Rekkjefølgje:** DPO først, så DPV, DPF og DPH (innbyrdes rekkjefølgje ikkje avklart). DPI vert «aligna». **Føresetnader:** DPO-prosessar registrerte i SMP; ny IP-versjon med SML/SMP-bru; SML/SMP erstattar Service Registry for AP-ruting; SR-light i drift. ^[kunnskapsbase/raw/efm-peppol-egovernment-draft/06-migrering.md]

## DPO — bru i integrasjonspunktet
Ny IP-versjon slår sjølv opp i SML/SMP **per melding**: mottakar i Peppol → SR-light + AP; elles → dagens Service Registry + Altinn Formidling. IP hentar innkomande frå både AP og Altinn Formidling. Begge registera lever side om side; Service Registry tek slutt når alle mottakarar er i SML/SMP. ^[kunnskapsbase/raw/efm-peppol-egovernment-draft/06a-migrering-dpo.md]

**Kven når kven i overgangen**
| Avsendar ↓ / Mottakar → | Ikkje oppgradert (A) | Oppgradert IP (P+A) | IP + direkte AP (P+A) | Berre AP (P) |
|---|---|---|---|---|
| Ikkje oppgradert IP (A) | ✓ | ✓ | ✓ | ❌ |
| Oppgradert IP (P+A) | ✓ | ✓ P | ✓ P | ✓ P |
| IP + direkte AP (P+A) | ✓ | ✓ P | ✓ P | ✓ P |
| Berre AP (P) | ❌ | ✓ P | ✓ P | ✓ P |

**Fasar:** 1 Pilot (utvalde oppgraderer IP, registrerer i SMP) → 2 Brei utrulling (i eige tempo) → 3 Avvikling (fjern Altinn-fallback, skru av Altinn Formidling-løpet og Service Registry; IP kan fasast ut).

**Forkasta:** hard overgang på fast dato (for høg risiko); bru sentralt i aksesspunktet (tung, varig byrde på AP-leverandørane).

**Kjend svakheit:** nye «berre AP»-verksemder når ikkje motpartar som ikkje har oppgradert. Vurdert som låg risiko. **Opent #10:** aktørar som brukar DPO-ressursen i Altinn Formidling **direkte utan IP** — mellombels IP, rett på AP, eller eiga bru.

**Kven gjer kva:** Digdir (SMP-registrering, SR-light, AP-grensesnitt, ny IP) · AP-leverandør (tilby eGovernment) · verksemder (oppgradere IP, registrere) · fagsystemleverandør (direkte AP-støtte).

## DPV — nytt løp ved sida av DPV Proxy
Gamalt: IP → **DPV Proxy** → Altinn Melding. Nytt: fagsystem → eige AP → **Altinns AP** → Altinn Melding (hj.4). Proxyen sine tre oppgåver må få ny heim: **autentisering** (Maskinporten ved sending), **autorisering** (scope + tilgangsliste på Altinn-ressursen — naturleg i Altinns AP), **«på vegne av»**. Fordelinga er eit **ope vegval** før DPV kan migrerast (jf. ADR 0012). Krypterast til Altinn sitt plattformsertifikat. Fasar: registrering + Altinn-AP → nye brukarar på nytt løp → proxy fasast ut. ^[kunnskapsbase/raw/efm-peppol-egovernment-draft/06b-migrering-dpv.md]

## DPF — FIKS forblir plattform
Føresetnad: **FIKS forblir sentral fellesplattform** for kommunal sektor. KS/FIKS er hj.4 bak KS-AP. Gamalt løp (IP → SvarUt/SvarInn) og nytt (AP → KS-AP) parallelt. Når kommunen sender, **vel FIKS veg** (SML/SMP-oppslag). ^[kunnskapsbase/raw/efm-peppol-egovernment-draft/06c-migrering-dpf.md]

## DPH — placeholder
DPH er i beta, berre i test. Plattformmodell: NHN er hj.4; kryptering terminerer hos NHN. Fasar ikkje definerte. Sjå [[kunnskapsbase/omgrep/dph-helsemeldingar]].

## DPI — alignment
Tenesta flyttar ikkje, men (1) brukarar som når DPI via IP må leggje om til AP, og (2) DPI bør vurderast mot felles grunnval: dokumentpakke (ASiC-E/CMS), algoritme (#4), SBD/JWT/AdministrativeMessage. Avvik er **ikkje kartlagde**. Sjå [[kunnskapsbase/omgrep/dpi-som-presedens]].

> [!note] Rådgjevar — hypotese: sentral overgangsgateway hos Digdir
> Dei to ❌-cellene kjem av at brua ligg *i* kvart integrasjonspunkt. Sidan DPO-innhaldet er kryptert til **mottakaren sitt** sertifikat i begge verder (same ASiC-E/CMS), kan ein Digdir-drifta **overgangsgateway** formidle mellom Peppol og Altinn Formidling **utan å dekryptere**: registrert i SMP for ikkje-migrerte mottakarar, og lyttande på Altinn Formidling på vegner av «berre AP»-mottakarar. Det fjernar avhengnaden av at *alle* oppgraderer IP, og gir ein veg for opent #10. Forkasta alternativ «bru i aksesspunktet» la byrda på kommersielle AP-ar — ein *Digdir*-gateway gjer ikkje det. Bør testast med Digdir (SMP-flytting ved migrering, signaturar, status-oversetjing). Sjå [[kunnskapsbase/vurderingar/radgjevar-observasjonar]].

> [!important] Den eigentlege kostnaden
> Utfasing av integrasjonspunktet flyttar kryptokapabiliteten (nøklar, kryptering, signering) til fagsystema hos *både* avsendar og mottakar. Det må prisast i migreringsplanen. Sjå [[kunnskapsbase/omgrep/prisen-for-ende-til-ende]].

## Relatert
[[kunnskapsbase/omgrep/malarkitektur]] · [[kunnskapsbase/omgrep/sr-light-og-dpv-fallback]] · [[kunnskapsbase/vurderingar/opne-sporsmal]]
