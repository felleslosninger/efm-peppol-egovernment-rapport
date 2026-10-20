---
title: Finkorna (utvida) adressering
created: 2026-10-05
updated: 2026-10-20
type: omgrep
tags: [adressering, personvern, adr, peppol]
sources:
  - "[[kunnskapsbase/raw/efm-peppol-egovernment-draft/05-meldingsdefinisjon]]"
  - "[[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/0006-finkornet-adressering-paa-meldingsnivaa]]"
  - "[[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/0001-bruk-av-kanal-hos-avsender]]"
  - "[[kunnskapsbase/raw/efm-peppol-meldingsformat/eGoverment/schema/jsonforjwt.json]]"
  - "[[kunnskapsbase/raw/peppol-codelists/participant-identifier-schemes-v9.7-utdrag]]"
provenance: digdir-draft
confidence: high
---

# Finkorna adressering

Peppol adresserer på **verksemdsnivå** (`0192:orgnr`). Ofte skal meldinga lenger: ei avdeling/sak hos mottakar, ein fastlege (HER-id) eller innbyggjar (fnr) bak NHN, ein tenesteeigar bak Altinn/KS. På avsendarsida kan fleire avgjevarsystem dele same deltakar-ID og AP.

## ADR 0006 (besluttet 18.09.2026)
Finkorna adressering vert uttrykt som **standardiserte felt i det signerte meldingshovudet (JWT)** — både på mottakar- og avsendarsida. SBDH-adressa er alltid på verksemdsnivå. JWT-en er det einaste staden som både er **lesbar før dekryptering** og **integritetsverna av avsendar**. Feltet er standardisert; **verdiane eig mottakaren/plattforma**. ^[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/0006-finkornet-adressering-paa-meldingsnivaa.md]

I repo-skjemaet: `receiver.internalAddress{type, value}` med `type` ∈ {avdeling, seksjon, enhet, HER-id, fødselsnr}.

| Forkasta | Kvifor |
|---|---|
| A: Utvide Peppol-ID (`0192:<orgnr>:<avd>`) | `0192` krev gyldig orgnr; ingen norsk ordning (GLN/0088 er vareflyt; Finland OVT2 `0216` med valfritt suffiks på opptil fem teikn har ingen norsk motpart); kvar destinasjon i SML/SMP; eksponerer intern struktur. **Utelukkar ikkje** kombinasjon (grov oppdeling i adressa, fin i meldinga) |
| B: Eigne prosessar/dokumenttypar per destinasjon | Skalerer dårleg; kan brukast der destinasjonen er ein distinkt kapabilitet |
| C: Felt berre i konvolutten | Usignert — kompromittert AP kan endre |
| D: Felt berre i dokumentpakka | Kryptert — ingen kan rute før dekryptering |

**Presedens:** Peppol BIS skil `cbc:EndpointID` (BT-49, verksemd) frå `cbc:BuyerReference` (BT-10, intern ruting i dokumentet).

## ADR 0006 er forenkla: fem måtar å adressere på *(advisory — Rune, 2026-10-06)*

> [!abstract] Prinsippet
> Målet er **tilstrekkeleg laus kopling** mellom avsendar og mottakar: avsendaren skal ikkje trenge å kjenne den indre organiseringa til mottakaren. I Peppol adresserer ein i praksis ein **kapabilitet**, altså eit steg i ein prosess: deltakar × prosess × dokumenttype. Det er ein referanse til ei handling ein ønskjer utført. Meldinga ber nok informasjon til å «dytte i gang» prosessen hos mottakaren; resten er mottakaren si sak.

ADR 0006 vurderer adressering som eit val mellom *Peppol-ID* og *felt i meldinga*. Ho vel felt i JWT-en. Den største svakheita står i ADR-en sjølv: «avsender må vite hvilke verdier mottaker forstår, og det finnes ikke noe oppslag for dette». Det er **tett kopling**, sjølv om transportadressa er grov. ^[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/0006-finkornet-adressering-paa-meldingsnivaa.md]

| # | Mekanisme | Kva avsendaren må vite | Styring | Døme |
|---|---|---|---|---|
| 1 | **Kapabilitet** (prosess/dokumenttype i SMP) | Kva mottakaren *kan gjere*, ikkje korleis hen er organisert | Domene-CMB (Digdir) | Peppol generelt; DPI digital vs. utskrift |
| 2 | **Roller** frå ein styrt katalog (arkiv/post, HR, juridisk, økonomi …) | Kva *funksjon* meldinga gjeld | Eigen katalog med eigar, og eit avgrensa sett roller | DG CNECT / «secure communication channel»; KS FIKS sine fleire «postkassar» |
| 3 | **Underenheit** i Einingsregisteret som deltakar | Kvar (geografisk) eininga er | Brønnøysundregistra; `0192` med orgnr for underenheita | Verksemder med mange kontor |
| 4 | **Tredje ledd i identifikatoren** (ISO 6523 organisation part) | Ein del-ID som mottakaren har tildelt | Nasjonalt identifikatorskjema; eigaren lagar sine eigne suffiks | Finland `0216`, Tyskland `0204`, Frankrike `0225` |
| 5 | **Felt i meldinga** (ADR 0006) | Mottakaren sine interne verdiar | Ingen felles; verdiane eig mottakaren | `internalAddress` i JWT-en |

### 1 · Kapabilitetsadressering
Peppol-modellen er at mottakaren *annonserer* kva hen kan ta imot, og avsendaren vel ein kapabilitet, ikkje ein mottakarstruktur. ADR 0006 forkastar alternativ B (eigne prosessar eller dokumenttypar per destinasjon) fordi det «skalerer dårlig». Det gjeld om destinasjonane er mottakaren sine interne einingar, men ikkje om kapabilitetane er eit avgrensa, styrt sett. Kapabilitetar har dessutan nøkkel per prosess i CertPub ([[kunnskapsbase/einingar/certpub]]).

### 2 · Rolleadressering
- Rune: DG CNECT ser på roller (arkiv, HR, juridisk avdeling osv.) for «secure communication channel». Det krev eiga styring av kva roller som skal støttast.
- Rune: KS FIKS har (så vidt han veit) framleis eit konsept med fleire «postkassar», som i praksis er ei implementering av slike roller. *Ikkje sjekka mot FIKS-dokumentasjonen.*
- Roller er stabile på tvers av verksemder, så avsendaren treng ikkje kjenne mottakaren. Med CertPub kan kvar rolle ha **eigen nøkkel**: post til HR er kryptert berre for HR. Det løyser delar av problemet med taushetsbelagt post utan særlege kategoriar.
- Kostnaden er ein rollekatalog med eigar, versjonering og ein regel for kva mottakaren gjer når ei rolle ikkje er støtta, t.d. fallback til «post/arkiv».

### 3 · Underenheit
- Einingsregisteret er i utgangspunktet bygd for geografisk statistikk. Hovudeininga ligg der hovudkontoret er, og ei underenheit blir registrert for kvar stad med økonomisk aktivitet, i praksis tilsette. *(Rune)*
- Underenheiter har eige organisasjonsnummer. `0192:<orgnr for underenheita>` er difor ein gyldig Peppol-ID **utan suffiks**, så grunngjevinga i ADR-en mot A («`0192` krever et gyldig organisasjonsnummer og avvises med suffiks») gjeld ikkje dette alternativet.
- Avgrensinga er at underenheiter følgjer *geografi*, ikkje *funksjon*. Dei passar der staden betyr noko (eit lokalkontor), men ikkje for HR eller juridisk.

### 4 · Tredje ledd i identifikatoren (ISO 6523)
ISO 6523 opnar for eit tredje ledd, ein organisasjonsdel, i verksemdsidentifikatoren. Fleire land har teke det i bruk i Peppol: ^[kunnskapsbase/raw/peppol-codelists/participant-identifier-schemes-v9.7-utdrag.md]
- **Finland `0216` (FI:OVT2):** `0037` + Business ID + valfritt suffiks på opptil fem teikn, «for example, to refer to a department, profit center or location of an organization unit. The organization can choose the values of the suffix itself».
- **Tyskland `0204` (DE:LWID, Leitweg-ID):** grov del, fin del og kontrollsiffer; «The fine grained part is optional».
- **Frankrike `0225` (FR:CTC):** fritt alfanumerisk på opptil 130 teikn. I praksis SIREN + suffiks, styrt av den nasjonale katalogen (Rune, ikkje stadfesta skriftleg).
- I Noreg har `0192` ikkje noko tredje ledd, og ADR-en avviser `0192:<orgnr>:<avd>`. Eit eige norsk skjema med suffiks ville krevje ein ny ICD-registrering i Peppol. Dette heng saman med det pågåande arbeidet med identifikatorpolitikk i OpenPeppol (rolleskilje: sjå [[kunnskapsbase/omgrep/trelagsmodellen]]).

### 5 · Felt i meldinga (ADR 0006)
Høver godt for informasjon avsendaren **legitimt kjenner**: referanse til ei sak hen svarar på, eller kva avsendarsystem meldinga kjem frå (ADR 0001). Høver dårleg for mottakaren si interne struktur, som krev at avsendaren kjenner han. Personidentifikatorar (fnr, HER-id) er i realiteten forretningsinnhald og bør krypterast til mottakaren si dør (lag 3, jf. Payment `metadata.xml` i [[kunnskapsbase/samanlikningar/adr-0005-0007-mot-peppol-payment]]).

### 6 · Forhandling *(Rune, 2026-10-06)*
I staden for å slå opp eller kjenne verdiar på førehand *forhandlar* partane: avsendaren tilbyr, og mottakaren svarar med kva hen kan ta imot, til dømes roller, einingar og tryggingsmodus for denne saka. Dette er mønsteret i Wallet Messaging Protocol (etter MCP), og det kan publiserast i SMP. Det er den lausaste koplinga. Sjå [[kunnskapsbase/samanlikningar/forhandling-wmp-og-smp]].

> [!note] Taushetsbelagt
> Taushetsbelagt bør vere ein eigen kapabilitet med plikter (tilgangsstyring, varsling, eigen nøkkel), ikkje ei rolle. Sjå [[kunnskapsbase/omgrep/taushetsbelagt-som-kapabilitet]].

### Framlegg til kombinasjon
1. **Kapabilitet** (prosess/dokumenttype) som hovudmekanisme, og eit lite **styrt rollesett** for funksjonell ruting, publisert i SMP og CertPub.
2. **Underenheit** der geografi betyr noko.
3. **Meldingsnivå** berre for svarreferansar og avsendarside (ADR 0001). Personidentifikatorar blir krypterte.
4. **Tredje ledd** som eit spørsmål på lengre sikt, saman med identifikatorpolitikken i Peppol.

Utfallet i ADR 0006 (verksemdsnivå i SBDH, ingen interne destinasjonar i SML/SMP) kan i hovudsak stå. Men ADR-en bør skilje mellom **mottakaren si interne struktur** (bør ikkje eksponerast) og **styrte roller/kapabilitetar** (bør eksponerast), og vurdere alternativ 2 og 3 eksplisitt. Sjå [[kunnskapsbase/vurderingar/radgjevar-observasjonar]] O15.

## Oppfølging 20.10: kva «kapabilitet» betyr i lista *(advisory)*
Randi Eggum spurde korleis kapabilitet i SMP kan gi finkorna adressering. Rune si presisering (Slack-diskusjon 20.10.2026 (Randi Eggum, Joachim Hagheim, Rune)):
- **Kapabilitet** = publisering av prosesstype + dokumenttype i SMP. Det gir grovkorna adressering.
- **Finkorninga** ligg i konvolutten/«fraktbrevet»: data avsendaren har, som mottakaren brukar til intern ruting. Ansvaret blir flytta til mottakaren. Fraktbrevet er berre ein måte å overføre det avsendaren veit — uansett adresseringsmekanisme.
- Publiserer ein fleire prosessar per mottakar, blir det i praksis eit **rollesett**. Rollesettet gjer at begge partar «mappar» til noko felles; undereiningar deler inn på geografi; **tredje ledd i ISO 6523** er berre ein måte å *identifisere* (og dermed adressere) dei to føregåande; **forhandling** er det nyaste.
- Poenget i lista er *breidda i alternativa*.

**Rune si sjølvkritikk:** innspelet i e-posten blanda saman *identifikasjon* og *oppdaging*. WE BUILD-ADR-en om European Digital Directory (Rune er forfattar) skil tre steg: ^[kunnskapsbase/raw/articles/webuild-adr-edd-identification-discovery-connection.md]
| Steg | Spørsmål | Mekanisme (WE BUILD) | eFormidling-motstykke |
|---|---|---|---|
| 1 Identifikasjon | Kven er mottakaren? | EDD: EUID / ISO 6523 | orgnr (0192), ev. undereining eller tredje ledd |
| 2 Oppdaging | Kva nettverk og prosess? | BDXL 2.0: nettverk + prosess | SML/SMP, kapabilitet = prosess + dokumenttype |
| 3 Tilkopling | Kva endepunkt og sertifikat? | Økosystem-SMP | SMP-endepunkt; nøkkel via Virksert/CertPub |

Finkorna adressering *bak døra* (rolle, kontor, saksbehandlar) ligg etter steg 3, i fraktbrevet eller i forhandling. Det gir ein ryddigare måte å plassere dei fem–seks mekanismane over på. Sjå [[kunnskapsbase/einingar/ebw]] og [[kunnskapsbase/samanlikningar/forhandling-wmp-og-smp]].

## ADR 0001 — ingen eigen «kanal» i formatet (besluttet 14.09.2026)
DPI har `kanal`, Payment sitt SREST-API har `channel`, Tieto/Unit4 har kanal i hj.2-API. Valt: **ikkje del av formatet** — avsendarsida si finkorna adressering eller AP-funksjonalitet dekkjer behovet. Ulempe: AP-ar løyser «kanal» ulikt → vanskelegare å byte AP. ^[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/0001-bruk-av-kanal-hos-avsender.md]

## Konsekvensar kjelda sjølv peikar på
- Avsendar må vite kva verdiar mottakar forstår — **ingen oppslag** for dette i Peppol; ugyldig verdi vert oppdaga først i hj.4.
- Feltet er lesbart for AP-ane — for DPH kan det vere **fødselsnummer** (personopplysning utanfor kryptert innhald).
- Kvitteringar/statusar/svar må bere felta tilbake.
- Avsendarsida si finkorna adressering er **ikkje** det same som «på vegne av» (databehandlar vs avsendarverksemd, opent #5).

> [!note] Rådgjevar — personidentifikatorar i klartekst
> Frankrike sin `0225:SIREN_suffiks` er ein levande presedens for suffiks-modellen som ADR 0006 forkastar; Finland sin `0216` er nemnd i utkastet. Digdir sitt val (finkornheit i meldinga, ikkje i ID-en) er forsvarleg, men **bryt med prinsippet om minimal eksponering** når fnr ligg i klartekst-JWT.
> **Framlegg:** sidan hj.3 for DPH *er* NHN, treng ikkje dei kommersielle AP-ane (hj.2) sjå fnr. `internalAddress` for personidentifikatorar kan krypterast til plattformnøkkelen (t.d. JWE-felt inne i den signerte JWT-en) — ruting hos NHN fungerer framleis, og hj.2 ser berre NHN sin deltakar-ID.
> Sjå [[kunnskapsbase/vurderingar/radgjevar-observasjonar]].

## Relatert
[[kunnskapsbase/omgrep/signert-meldingshovud]] · [[kunnskapsbase/omgrep/dph-helsemeldingar]] · [[kunnskapsbase/omgrep/sr-light-og-dpv-fallback]]
