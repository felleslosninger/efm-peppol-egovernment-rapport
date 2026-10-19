# Skjema for kunnskapsbasen

## Domene
Kunnskapsgrunnlag for rapporten om overgangen frå eFormidling (integrasjonspunktet, Service Registry, DPO/DPV/DPF/DPH/DPI) til Peppol eGovernment, og kvifor Peppol er rett infrastruktur. Laga for Digdir av Rune Kjørlaug (Emning AS), med KI-assistenten Hermes (sjå `rapport/vedlegg-d-bruk-av-ki.md`). **Hovudspråk: nynorsk.** Sitat står på originalspråket.

## Oppbygging (LLM-Wiki)
Repoet er éin Obsidian-vault (opne rota). Kunnskapsbasen ligg i `kunnskapsbase/`:
```
kunnskapsbase/
├── SCHEMA.md · index.md · log.md · ordliste.md
├── raw/             # Lag 1: urørte kjelder — aldri endre innhaldet
├── einingar/        # organisasjonar, tenester, spesifikasjonar, regelverk
├── omgrep/          # omgrep og tema
├── samanlikningar/  # side-ved-side-analysar
├── sporsmal/        # svar som er verdt å ta vare på
├── vurderingar/     # rådgjevaren sine samla vurderingar og arbeidslister
├── adr/             # ADR-register
└── kjelder/         # éi side per kjelde: kva, versjon, korleis oppfriske
```
**Arbeidsdeling:** Rune vel kjelder og styrer analysen. KI-assistenten oppsummerer, kryssrefererer, arkiverer og held konsistensen.

## Kva som IKKJE skal inn
- Dokument som heilt eller delvis er unnatekne offentlegheit (t.d. mulighetsstudien *Meldinger og muligheter*). Korte sitat frå ikkje-unnatekne delar er lov, med kjeldetilvising.
- Ikkje-offentlege kjelder (brev, medlemsmateriale, interne OpenPeppol-dokument). Fakta frå dei kan stå med kjeldetilvising i tekst, utan at dokumentet ligg i `raw/`.
- Presentasjonar med OpenPeppol-slidar som ikkje er klarerte.
- Kommersielle detaljar om oppdraget (timar, prisar).

## Proveniens
Kvar side har `provenance:`:
- `anchored` — publisert dokumentasjon (docs.digdir.no, docs.peppol.eu, EUR-Lex o.l.).
- `digdir-draft` — Digdir sitt arbeidsutkast. Forslag, ikkje vedteken politikk.
- `advisory` — vurderingar frå Rune/Hermes. Aldri siter som Digdir- eller OpenPeppol-posisjon.
Opplysningar frå Rune utan skriftleg kjelde: «(Rune, ikkje stadfesta skriftleg)».

## Konvensjonar
- Filnamn: små bokstavar, bindestrek, utan æøå.
- Frontmatter på alle sider (sjå under). Minst 2 utgåande wikilenkjer.
- **Lenkjer:** absolutte frå vault-rota: `[[kunnskapsbase/omgrep/trelagsmodellen]]`. Raw-filer i `sources:` som `"[[kunnskapsbase/raw/…]]"`.
- **Kjeldemarkørar:** `^[kunnskapsbase/raw/…/fil.md]` etter avsnitt på sider som syntetiserer 3+ kjelder.
- Ny side → `index.md` (rett seksjon, alfabetisk, éi line samandrag). Kvar handling → `log.md`.
- **MLS er alltid kvalifisert:** «IETF MLS» (Messaging Layer Security, RFC 9420) eller «Peppol MLS» (Message Level Status).
- **Sei kvar ende-til-ende sluttar** (fagsystem, verksemd, aksesspunkt, plattform, lommebok).
- **Lag 2 = ikkje-kvalifisert ERDS.** QERDS berre når regelverket krev det.
- Oppdraget er ein veg vidare, ikkje feilfinning.

## Frontmatter
```yaml
---
title: Sidetittel
created: YYYY-MM-DD
updated: YYYY-MM-DD
type: eining | omgrep | samanlikning | sporsmal | vurdering | adr | kjelde | indeks
tags: [frå taksonomien]
sources:
  - "[[kunnskapsbase/raw/…]]"
provenance: anchored | digdir-draft | advisory
confidence: high | medium | low
contested: true            # valfri
contradictions: [side]     # valfri
---
```
Raw-filer har `source_url`, `ingested` og `sha256` (over innhaldet etter frontmatter).

## Tag-taksonomi
- Tenester: `dpo`, `dpv`, `dpf`, `dph`, `dpi`, `dpe`
- Arkitektur: `malarkitektur`, `trelagsmodell`, `prinsipp`, `adressering`, `oppslag`, `transport`, `meldingsformat`, `status`, `migrering`
- Tryggleik og tillit: `kryptering`, `nokkeldistribusjon`, `integritet`, `autorisasjon`, `personvern`, `tillitstenester`
- Styring og regelverk: `adr`, `governance`, `peppol`, `eu-regelverk`, `apne-sporsmal`
- Meta: `eining`, `kjelde`, `analyse`, `presedens`, `ordliste`, `rapport`

Ny tag → legg han til her først.

## Terskel for sider
- Ny side når eit omgrep eller ei eining er sentral i éi kjelde eller går att i 2+.
- Del sider over ~200 linjer. Utgått innhald → `_arkiv/`, fjern frå indeksen.

## Oppdateringspolicy
1. Digdir-utkastet endrar seg ofte. Samanlikn `sha256` ved re-innhenting; ved drift: oppdater sidene som byggjer på fila, og arkiver førre versjon i `raw/_arkiv/`.
2. Motseiingar: noter begge med dato, set `contested: true`, før opp i [[kunnskapsbase/vurderingar/inkonsistensar-i-utkastet]].
3. ADR endrar status → oppdater [[kunnskapsbase/adr/adr-register]] først.
4. Endringar i rapporten → oppdater `rapport/vedlegg-d-bruk-av-ki.md` (opphavslogg og endringslogg).
