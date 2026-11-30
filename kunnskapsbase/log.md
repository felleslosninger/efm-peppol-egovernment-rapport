# Logg

> Kronologisk og berre tillegg. Format: `## [YYYY-MM-DD] handling | emne`. Handlingar: ingest, update, query, lint, create, archive, delete.

## [2026-10-05 – 2026-10-16] create | Historikk før repoet (samandrag)
- 05.10: Kunnskapsbase bygd frå Digdir-utkastet *eFormidling til Peppol*, meldingsformat-repoet og docs.digdir.no.
- 06.10: CertPub, Peppol Payment, Peppol-kodelister og WMP lagde til; analysar per ADR 0003–0013 etter innspel frå Rune.
- 08.–12.10: Nytt utkast (ADR 0014–0018); førre versjon arkivert i `raw/_arkiv/`.
- 13.10: Prinsippa P1–P4 frå diskusjon med Randi Eggum (Digdir); DPoP og autorisasjon.
- 16.10: EBW-forslaget henta frå EUR-Lex. Rapportstruktur avtalt.

## [2026-10-19] create | Bygd om til LLM-Wiki i repoet felleslosninger/efm-peppol-egovernment-rapport
- Ny struktur: einingar/, omgrep/, samanlikningar/, sporsmal/, vurderingar/, adr/, kjelder/; ny SCHEMA, index, log.
- Flytta: veg-vidare-trelagsmodell → omgrep/trelagsmodellen; prinsipp-for-vegen-vidare → omgrep/arkitekturprinsipp; prisen-for-ende-til-ende → omgrep/; adr-0005, forhandling, endringar, adr-0013 → samanlikningar/; observasjonar, inkonsistensar, opne spørsmål → vurderingar/; certpub → einingar/.
- Nye sider: einingar/digdir, openpeppol, altinn, ks-fiks, norsk-helsenett, peppol-payment, wmp, ebw; omgrep/meldingsutveksling-som-overlevering; sporsmal/adr-0017-dpop-og-autorisasjon; kjelder/digdir-strategi-og-mulighetsstudie, kjelder/ebw-forslaget.
- Teke ut (ikkje offentleg eller unnateke): mulighetsstudien (PDF sletta også frå den lokale kunnskapsbasen), produktgruppestrategien (PDF), Bits-brevet om CertPub, OpenPeppol SPCM-materialet, leveranseplanen, presentasjonane og deck-skripta, koplingar til interne OpenPeppol-arbeid (CIWG). Fakta frå Bits og SPCM står att med kjeldetilvising.
- `sha256` lagt til på 165 raw-filer som mangla det.

## [2026-10-20] ingest | Slack-diskusjon om ADR 0006 og 0007 (Randi Eggum, Joachim Hagheim, Rune)
- Ikkje lagra i raw/ (ikkje offentleg); sitert som «Slack-diskusjon 20.10.2026 (Randi Eggum, Joachim Hagheim, Rune)».
- Ny kjelde: raw/articles/webuild-adr-edd-identification-discovery-connection.md (WE BUILD wp4-architecture, commit cc4f7ee).
- Nye sider: omgrep/hjorne-ansvar, omgrep/strukturerte-data-og-innebygde-attestasjonar.
- Oppdatert: omgrep/finkorna-adressering (kapabilitet, fraktbrev, identifikasjon/oppdaging/tilkopling), samanlikningar/adr-0005-0007-mot-peppol-payment (JWT+ASiC i arbeidsutkastet, asicEntryPoint), vurderingar/radgjevar-observasjonar (O20, O21), einingar/ebw, ordliste, index.

## [2026-11-30] ingest | Digdir-utkastet 26.11.2026 (ADR 0019–0037)
- Crawla på nytt (62 sider) og konvertert med `_meta/scripts/convert_draft.py`. Førre snapshot arkivert i `raw/_arkiv/efm-peppol-egovernment-draft-2026-10-08/`.
- Utkastet er no på nynorsk; 16 filnamn er endra. Lenkjer i 18 wiki-sider er flytte til dei nye filene. Sida som samanliknar 24.09 og 08.10 peikar no til arkivet.
- Ny side: samanlikningar/endringar-utkast-2026-10-08-mot-2026-11-26.
- Oppdatert: adr/adr-register (alle 37 ADR-ar), kjelder/efm-peppol-egovernment-draft, index.

## [2026-11-30] vurdering | Autorisasjon og scope (ADR 0012/0017/0018)
- Revidert standpunkt (Rune): «fail fast» er eit gyldig argument for kontroll hos hj.2 og hj.3, men kravet må knytast til endepunktet, ikkje gjelde alle meldingar.
- Kommentar til ADR 0018: berre scope per leveringsveg er vurdert; manglar scope per teneste/dokumenttype, krav kunngjort per endepunkt og attestasjonar i lommebøker på sikt (kopling til rapporten 2.2).
- Oppdatert: sporsmal/adr-0017-dpop-og-autorisasjon, omgrep/arkitekturprinsipp (døme 2), vurderingar/opne-sporsmal, adr/adr-register, samanlikningar/endringar-utkast-2026-10-08-mot-2026-11-26. Rapporten 4.1 og vedlegg B.

## [2026-11-30] ingest | Digdir-utkastet 30.11 10:00 UTC (ADR 0037 avgjort)
- ADR 0037 avgjort: A, ingen eksterne vedlegg. Små tilvisingar til 0037 i ADR 0019 og kap. 3. Fem raw-filer oppdaterte på staden (førre versjon i git-historikken).
- Oppdatert: adr/adr-register, samanlikningar/endringar-utkast-2026-10-08-mot-2026-11-26, omgrep/transport-og-store-meldingar, kjelder/efm-peppol-egovernment-draft. Rapporten 1.3 og vedlegg B (0019/0037).

