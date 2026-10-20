# Meldingsutveksling og Peppol — rapport og kunnskapsbase

Arbeidsrepo for rapporten som forklarar og grunngir valet av infrastruktur for felles meldingsutveksling, utarbeidd av Rune Kjørlaug (Emning AS) i tett samarbeid med eFormidlingsteamnet i Digdir.

| Mappe | Innhald |
|---|---|
| `rapport/` | `rapport.md` (hovuddokumentet) og `vedlegg-d-bruk-av-ki.md` (openheit om KI-bruk) |
| `kunnskapsbase/` | Kunnskapsbasen rapporten byggjer på, etter [LLM-Wiki-mønsteret](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f). Start i `kunnskapsbase/index.md`; konvensjonar i `kunnskapsbase/SCHEMA.md` |

## Opne i Obsidian
[Obsidian](https://obsidian.md/) er eit gratis verkty for å organisere, navigere og lese innhald i kunnskapsbasar. Kunnskapsbasen er bygd opp og automatisk vedlikehelde av agentrammeverket Hermes. Sjå [vedlegg bruk av KI](rapport/vedlegg-d-bruk-av-ki.md) for meir informasjon.

Opne **rota av repoet** som vault. Lenkjene er absolutte frå rota (`[[kunnskapsbase/omgrep/trelagsmodellen]]`). Graf-fargar og ei Base-vising (`kunnskapsbase/Kunnskapsbase.base`) følgjer med.

## Arbeidsform
- Tekst blir skriven i markdown og versjonskontollert ved hjelp av git. Versjonar blir merkte med tag (`v0.4`, `v0.5` …).
- Endringar frå KI-assistenten blir committa med forfattarnamnet «Hermes (KI-utkast for Rune Kjørlaug)», slik at dei er skilde frå menneskelege endringar.
- Vedlegg D blir oppdatert automatisk av KI agenten ved kvar endring i rapporten.
- `kunnskapsbase/raw/` er urørte kjelder. Berre offentlege kjelder ligg her.

## Status
Arbeidsutkast. Innhaldet med `provenance: advisory` er rådgjevarvurderingar, ikkje Digdir- eller OpenPeppol-posisjonar.
