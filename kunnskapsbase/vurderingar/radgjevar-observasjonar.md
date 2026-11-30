---
title: Rådgjevarobservasjonar — strategiske tema for Digdir
created: 2026-10-05
updated: 2026-10-20
type: vurdering
tags: [analyse, governance, autorisasjon, personvern, kryptering, migrering, peppol]
sources:
  - "raw/efm-peppol-egovernment-draft/"
  - "raw/efm-peppol-meldingsformat/"
  - "raw/digdir-docs/"
provenance: advisory
confidence: medium
---

# Rådgjevarobservasjonar

Tema der rådgjevinga kan tilføre noko utover det Digdir-teamet allereie har skrive. Samla retning står i [[kunnskapsbase/omgrep/trelagsmodellen]]: O2, O3, O6, O9 og O10 konkretiserer lag 2 og 3 der; O4, O5, O7 og O8 gjeld migrering og forvaltning; O13 og O14 gjeld nøkkeloppslag og plattformkryptering; O15 og O16 gjeld adressering og forhandling; O17 gjeld taushetsbelagt; O18 gjeld API-et mellom fagsystem og AP; O19 er ein tverrgåande bodskap om prisen for ekte ende-til-ende. **Vurderingar frå Rune/Hermes — ikkje Digdir- eller OpenPeppol-posisjon.** Kvar observasjon er knytt til kjelde og har eit konkret neste steg. Rekkjefølgje = antatt verdi for Digdir.

## O1 — Generaliser DPI-modellen for autorisasjon og «på vegne av»
DPI løyser allereie sendeløyve (Maskinporten-scope eigd av Digdir), databehandlar-delegering (Altinn Autorisasjon) og validering i hj.4 — i produksjon på Peppol. ADR 0012 og opent #5 stiller dei same spørsmåla utan å vise til DPI-løysinga. **Neste steg:** be teamet grunngje eventuelle avvik frå DPI-modellen, ikkje designe på nytt. → [[kunnskapsbase/omgrep/dpi-som-presedens]]

## O2 — Maskinporten-token i klartekst er ein ny eksponering
Tokenet ligg i JWT-payloaden, lesbart for kommersielle AP-ar. Det er eit bearer-token. Med fleire tenester og fleire AP-ar aukar verdien av eit lekt token. I tillegg kolliderer kort tokenlevetid med asynkron levering og gjensending. **Neste steg:** krev smalt `aud`/scope per prosess og eit eksplisitt valideringsprinsipp i hj.4 («gyldig ved `creationDateAndTime`»), eller erstatt med ei ikkje-gjenbrukbar signert autorisasjonspåstand. → [[kunnskapsbase/omgrep/signert-meldingshovud]]

## O3 — Minimal disclosure for personidentifikatorar (DPH)
Fnr i `internalAddress` er synleg for avsendaren sitt AP. Sidan NHN er både hj.3 og hj.4, treng ingen kommersiell aktør sjå fnr. **Framlegg:** krypter personidentifikatorar i meldingshovudet til plattformnøkkelen (JWE-claim inne i signert JWT). Same mønster kan nyttast for tenesteeigar-ID bak Altinn. → [[kunnskapsbase/omgrep/finkorna-adressering]]

## O4 — Overgangsgateway i staden for bru i kvart integrasjonspunkt (hypotese)
DPO-innhaldet er kryptert til mottakaren i begge verder, så ein Digdir-drifta gateway kan formidle Peppol ↔ Altinn Formidling **utan å dekryptere**. Fjernar ❌-cellene i nåbarheitsmatrisa, gir veg for opent #10, og reduserer avhengnaden av at *alle* oppgraderer IP. Forkasta «bru i AP» la byrda på kommersielle AP-ar; dette gjer ikkje det. **Neste steg:** test mot signatur-/statusflyt og SMP-flytting ved migrering. → [[kunnskapsbase/omgrep/migrering]]

## O5 — SR-light: kritisk sentralkomponent og metadataregister
Køyretidsavhengnad i sendevegen (SLA, kapasitet, cache-regel), og ser kven som sender til kven på kva prosess. **Neste steg:** eigen ROS/DPIA for SR-light + Virksert; vurder om ADR 0002 alt. C (obligatorisk SMP-registrering frå Einingsregisteret) kan vere ein langsiktig sluttilstand som gjer SR-light tynnare. → [[kunnskapsbase/omgrep/sr-light-og-dpv-fallback]]

## O6 — Virksert blir det nye tillitsankeret
Med orgnr + prosess-oppslag avgjer Virksert kven som kan dekryptere. Nøkkelsubstitusjon (t.d. ein falsk «plattform»-nøkkel for ein kommune) er den nye angrepsflata. **Neste steg:** krav til registreringsautoritet (kven kan registrere nøkkel for kva orgnr + prosess, korleis vert plattform-«overtaking» verifisert), logging og varsling til mottakar ved endring. Same spørsmål som *registreringsautoritet* i D4.1. → [[kunnskapsbase/omgrep/kryptering-og-nokkeldistribusjon]]

## O7 — Plattform-mottakarar og Peppol-rapportering/-styring
Når Altinn, KS og NHN står som SBDH-mottakar for tusenvis av reelle mottakarar, vil Peppol-rapporteringa (end-user-statistikk) telje plattformene, ikkje sluttmottakarane, og Peppol MLS går til plattforma. Altinn som «universelt DPV-mottak» er òg eit SMP-styringsspørsmål (ADR 0002). Domenet er lokalt og Digdir-styrt, så Noreg kan vedta dette, men det bør vere ei medviten avgjerd med DFØ (PA). **Neste steg:** avklar med DFØ og noter i domene-dokumentasjonen. *(confidence: medium)*

## O8 — AP-marknaden er flaskehalsen
Domenet har i dag 3–4 AP-aktørar, alle DPI-orienterte. DPO (~1,4 mill. meldingar/år) og DPV krev fleire. Enhanced-krav (2 GB) vil snevre marknaden inn ytterlegare for å tene 0,5 % av meldingane. **Framlegg:** «stor melding» som tilleggskapabilitet eller ekstern lagring med digest i signert hovud; referanse-API + sjølvdeklarering + Digdir-testmiljø som marknadsopnar. → [[kunnskapsbase/omgrep/transport-og-store-meldingar]]

## O9 — Bevis, ikkje berre statusar
AS4-kvittering og Peppol MLS er ikkje ERDS-bevis, og Peppol MLS har inga kryptografisk kopling til meldinga. For forvaltningsmeldingar med rettsverknad (vedtak, fristar, forkynning) kan bevisbehovet vere sterkare. Det nye `message-status`-formatet (signert JWT) er ein god stad å byggje inn bevisobjekt (innsending, overlevering) etter EN 319 522. Kopling til Rune sitt QERDS-arbeid: `Peppol - Generelt/Architecture Governance/Knowledge Base/17 - QERDS Gap Analysis (Detail).md`. → [[kunnskapsbase/omgrep/kvitteringar-og-status]]

## O10 — Krypto-smidigheit og PQC
> [!note] 08.10: Digdir har føreslått ADR 0016 (ML-KEM i CMS). Det gir PQC for lag 3, men ikkje forward secrecy. Lag 1 og 2 (AS4, H2↔H3) må Peppol løyse som heilskap, sidan dagens AS4-stack ikkje støttar dei rette algoritmane (Rune, 12.10). Sjå [[kunnskapsbase/samanlikningar/endringar-utkast-2026-09-24-mot-2026-10-08]].

AES-256-CBC er ikkje autentisert; integriteten kviler på signaturane. Lengre sikt: IETF MLS for samtalar (forward secrecy, post-compromise security, ciphersuite-smidigheit) — sjå [[kunnskapsbase/omgrep/trelagsmodellen]]. Ved revisjon av v1: CMS `AuthEnvelopedData` (AES-GCM) som minimum, og ein PQC-veg via KEM i CMS (RFC 9629) med hybride nøklar — som krev at Virksert kan halde nye nøkkeltypar. Algoritme-ID i signert hovud (`metadata.encryption`) er allereie påbyrja. → [[kunnskapsbase/omgrep/kryptering-og-nokkeldistribusjon]]

## O11 — Nasjonal profil vs grensekryssande ambisjon
Drivaren «utveksling over landegrenser» står mot ei løysing som er sterkt nasjonal: `0192`-mønster i skjemaet, Maskinporten, Virksert, SR-light, norske plattformer. Ikkje feil — men det bør skrivast eksplisitt kva som er **norsk profil** og kva som er **gjenbrukbart eGovernment-mønster**, slik at grensekryssande bruk (t.d. OOTS, andre lands eGovernment-domene) ikkje må byggjast om. Relevant for Peppol-arkitekturstyringa Rune arbeider med.

## O12 — *(ikkje med i den delte versjonen: gjaldt kopling til Rune sitt arbeid i OpenPeppol)*

## O13 — CertPub som felles nøkkeloppslag *(oppdatert 2026-10-06)*
**Utgangspunkt:** ADR 0003 forkastar CertPub på eit premiss som Bits-brevet 10.09.2026 viser er feil. CertPub gir det ADR 0003 sjølv krev: oppslag på deltakar + prosess (+ rolle), mange individuelle sertifikat der det trengst, og same sertifikat på mange deltakarar der ein plattform tek imot. Sjå [[kunnskapsbase/einingar/certpub]].

**Arkitekturpoenget (Rune):** avsendaren får **same bruksmønster uansett korleis mottakaren er organisert**: éin verksemd med fleire fagsystem, ein kommune bak KS eller ei verksemd utan integrasjon bak Altinn. Kompleksiteten ligg i kva mottakaren publiserer, ikkje i korleis avsendaren slår opp. CertPub held i tillegg døra open for B2B, G2B og B2G, og Digdir er allereie med i DSOP.

**Vegval for Digdir (balansert):**
| Alternativ | For | Mot |
|---|---|---|
| Virksert som i ADR 0003 | Digdir har full kontroll; ingen ny avhengnad | Eit eige norsk register for eGovernment; avsendarar som òg er i Payment eller DSOP må støtte to oppslag |
| CertPub, med Virksert som (Digdir-drifta) Publisher | Éin oppslagsmekanisme for eGovernment, Payment og DSOP; same Difi-opphav og datamodell; SR-light kan forenklast til rutingoppslag | Avhengnad til Bits sin Locator; Locator-spesifikasjonen er ikkje skriven; prosess-ID-ar må registrerast |
| CertPub med Bits CertPub Publisher (frå våren 2027) | Digdir driftar ingenting | Tidsplanen er Bits sin; plattformene må registrere via Bits |

**Opne punkt:** korleis Altinn sitt sertifikat skal publiserast for alle verksemder utan integrasjon (fallback), og om SR-light framleis trengst for leveringsveg når nøkkelen kjem frå CertPub.

**Kopling til trelagsmodellen:** CertPub er ein naturleg kandidat for nøkkelfordelinga i lag 3 v1. Signeringsutvidinga (kva sertifikat var aktivt då meldinga vart signert) støttar bevis i lag 2. På sikt må datamodellen kunne halde IETF MLS-nøkkelpakkar.

**Neste steg:** ta det opp med Digdir-teamet som eit framlegg til ny ADR, og avklar med Bits korleis Locator er styrt og når Bits Publisher kjem.

## O14 — Hentemelding og mellombels mottakarnøkkel som alternativ i ADR 0004 *(ny 2026-10-06)*
**Utgangspunkt (Rune):** ADR 0004 vurderer fire alternativ (A ukryptert, B ekte E2E, C lagdelt, D plattformsertifikat) og vel D. Eit femte mønster er ikkje vurdert: **hentemelding**. Avsendaren sender eit varsel om at det ligg ei melding til mottakaren, og varselet får mottakaren til å registrere ein eigen nøkkel slik at innhaldet kan sendast ende-til-ende-kryptert. Altinn kan gjere dette som hjørne 4, og kan opprette ein **mellombels nøkkel** for mottakaren slik at innhaldet forblir kryptert i tenesta til mottakaren har sin eigen. Rune er usikker på om dette endrar utfallet, men meiner det bør vurderast. ^[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/0004-kryptering-til-sertifikatet-til-plattforma.md]

**To variantar:**
| | E — Hentemelding (varsel → registrering → E2E) | F — Altinn som hj.4 med mellombels mottakarnøkkel |
|---|---|---|
| Flyt | Avsendaren sender eit varsel utan innhald. Mottakaren registrerer nøkkel. Deretter blir meldinga send (eller henta) kryptert til mottakaren sin nøkkel | Altinn lagar eit nøkkelpar per mottakar og publiserer den offentlege nøkkelen på vegner av mottakaren. Avsendaren krypterer til han. Innhaldet ligg kryptert i Altinn, og mottakaren tek over nøkkelen (eller får innhaldet omkryptert) når hen registrerer seg |
| Kven ser klartekst | Berre partane | Ingen i drift; Altinn kan teknisk dekryptere så lenge Altinn held nøkkelen |
| Ventetid | Levering ventar på at mottakaren registrerer seg | Ingen; meldinga ligg klar i innboksen |
| Fallback | Treng ein (F eller D) for mottakarar som aldri registrerer seg | Er sjølv fallbacken |

**Kvifor det er interessant:**
- **Same oppslag for avsendaren.** Med CertPub (O13) blir det einaste som endrar seg *kva* sertifikat som ligg publisert på deltakar × prosess: først Altinn sitt (D) eller den mellombelse nøkkelen (F), så mottakaren sin eigen. Avsendaren merkar ingenting. Dette er det same arkitekturpoenget som i O13.
- **Ein glidande veg mot ekte E2E** i staden for eit endeleg val. Det passar trelagsmodellen ([[kunnskapsbase/omgrep/trelagsmodellen]]): lag 3 kan modnast mottakar for mottakar.
- **Smalare tillit til Altinn.** I D må Altinn dekryptere for å vise innhaldet. I F kan nøkkelen haldast åtskilt (t.d. i HSM), og innhaldet ligg kryptert i ro.
- **Gjenkjenneleg mønster.** IETF MLS byggjer på at ein ikkje kan sende til nokon som ikkje har publisert ein nøkkelpakke, og lommebøker (EUBW) har sine eigne mottakarnøklar. Varselet blir ein invitasjon til å publisere.

**Det som må avklarast:**
- **Kor langt ADR 0004 sitt hovudargument rekk.** Plattforma «må lese innholdet for å levere det». For KS (SvarUt) og NHN (ruting og berikning mot EPJ) held det. For Altinn-innboksen er det mindre opplagt, fordi visinga kan skje hos mottakaren når hen har nøkkelen. **E og F er difor mest aktuelle for DPV.** For DPF og DPH står D sterkare.
- **Rettsverknad og fristar.** Når er ei melding «levert» dersom innhaldet først kan opnast etter at mottakaren har registrert seg? Bør sjåast saman med reglane om varsling i eForvaltningsforskrifta og med lag 2 (bevis for overlevering). *Ikkje sjekka mot lovteksten.*
- **Kven held den mellombelse nøkkelen, og korleis han blir overført.** Overlevering av privatnøkkel, omkryptering eller berre ny nøkkel for nye meldingar har ulik risiko og ulik kompleksitet.
- **Tilgangsstyring i Altinn.** Roller og taushetsbelagt post må framleis fungere. Kven i verksemda får nøkkelen?
- **Søk, arkiv og innsyn** i innhald som ligg kryptert i Altinn.
- **Registreringsterskel.** Kva krev det av ei lita verksemd å registrere ein nøkkel? Virksomheitssertifikat via Buypass/Commfides, eller ein enklare nøkkel utferda av Altinn?

**Konsekvens for ADR 0004:** Ikkje nødvendigvis eit anna val. D kan stå som standard, med E/F som ein *seinare* utviding for DPV. Men den praktiske regelen i ADR-en, «ikke fremstill ekte ende-til-ende-kryptering til kommunen, fastlegen eller virksomheten i Altinn som et mål for DPV/DPF/DPH», stengjer døra for denne vegen. Framlegg: mjuk regelen opp for DPV, og legg til E/F som vurdert alternativ med grunngjeving.

**Merk:** WMP sin invitation-profil er ein standardisert variant av hentemeldinga ([[kunnskapsbase/samanlikningar/forhandling-wmp-og-smp]]).

**Neste steg:** ta det opp med Digdir-teamet som eit spørsmål, ikkje som eit krav. Avklar med Altinn om mellombels mottakarnøkkel er realistisk i Altinn 3 Melding (Correspondence).

### Oppfølging 13.10: diskusjon med Randi Eggum (Digdir)
**Randi sine motspørsmål:**
- Kva skjer med ein mottakar som *ikkje kan* registrere kapabiliteten — får hen ikkje meldinga?
- Med Altinn som mellommann har Altinn alt innsyn. Kva er då poenget med å kryptere vidare frå plattforma til innboksen, når Altinn allereie styrer kven som får lese taushetsbelagt post?
- I utkastet er det plattforma (KS, Altinn, NHN) avsendaren stolar på, og ho har ansvaret for at rette personar opnar meldinga. Slik er det i dagens løysing òg.
- Bryt det med at mottakaren sjølv vel kvar meldingane skal, viss avsendaren «masar» om eigen kapabilitet?

**Det diskusjonen landa på:**
1. **Presisering av omgrepet:** Alternativ D bryt med ende-til-ende dersom ein tenkjer heilt til sluttbrukaren. Utkastet definerer i praksis plattforma som hjørne 4 og ende-til-ende som kryptering hj.1–hj.4, der plattforma representerer mottakaren. Same mønster som DPI (e-Boks, Digipost). Randi: «man bør formulere bedre at det ikkje er ende til ende til sluttbrukar». Jf. [[kunnskapsbase/omgrep/prisen-for-ende-til-ende]].
2. **Kva er godt nok til å bli stolt på som plattform?** Det må definerast. Rune: «Det er ingen automatikk i at ein kan stole meir på ei offentleg plattform enn ei privat ei». Avsendaren må vere klar over at hen stolar på plattforma. Kravet kan uttrykkjast som vilkår for å publisere ende-til-ende-støtte i SMP, eller for å bli godkjend som plattform. ERDS/QERDS kan fort bli kravet til plattformer vi stolar på — men det er eit juridisk spørsmål.
3. **Aktivt val vs. Altinn som default.** Skilnaden mellom ein mottakar som *aktivt har valt* Altinn, og Altinn som standard når ingen val er gjort. Hentemelding (aktiv driving) kan informere om korleis, men kan opplevast som mas; Altinn som sovepute er passiv driving. Randi: kjem an på om ein vil at folk ikkje skal bruke Altinn til dette.
4. **EUBW-perspektivet.** Krav om «secure communication channel» (ende-til-ende over QERDS) for offentleg sektor kan kome med EUBW-reguleringa. Då blir endepunktet fort ein lommebokinstans («reinkarnasjonen av integrasjonspunktet»), og lommebokleverandøren blir i praksis plattforma, med kryptering heilt fram til sluttbrukaren. Noreg kan tilby det gjennom Altinn, men må truleg sleppe til godkjende lommebokleverandørar frå heile EU. Mottakaren får fleire alternativ for sikkert mottak. *Advisory, ikkje stadfesta skriftleg — EBW er eit forslag.*
5. **Konklusjon (Rune):** «I den ADRen så hadde eg fort konkludert med at dagens valte alternativ er godt nok for denne gong, og så planta ideen mtp framtidig utrulling av EUBW.» Grunnar: EUBW fungerer i heile EU (Altinn gjer ikkje det i dag), og innsyn basert på roller har utfordringar opp mot ekte ende-til-ende. Det gjer det lettare seinare å argumentere for anten å utvide Altinn til alle EU-baserte verksemder, eller å rulle ut ein EUBW-infrastruktur. Randi: bør få inn andre vurderingar òg.
6. **For avsendaren:** «det viktige for avsendar er at meldinga faktisk kjem fram – ikkje kvar den går via» (Rune). Randi: avsendaren er mest oppteken av at det fungerer.

**Revidert framlegg til ADR 0004:** Behald D. Legg til (a) presis tekst om at ende-til-ende sluttar i plattforma, ikkje hos sluttbrukaren; (b) E/F og EUBW-lommebok som vurderte alternativ, med grunngjeving for kvifor dei ikkje er valde no; (c) eit ope punkt om kriterium for kva plattformer avsendaren kan stole på; (d) skilnaden mellom aktivt val og default. Neste steg: tavleøkt på kontoret (Randi, Thore på Teams) — føreslått av Randi.

## O15 — Adressering: laus kopling via kapabilitet og roller *(ny 2026-10-06)*
**Utgangspunkt (Rune):** ADR 0006 er forenkla. Mellom «Peppol-ID på verksemdsnivå» og «interne verdiar i meldinga» ligg fleire mekanismar: kapabilitet (Peppol sin eigen modell), styrte roller (DG CNECT, KS FIKS-postkassar), underenheit i Einingsregisteret og tredje ledd i ISO 6523 (Finland `0216`, Tyskland `0204`, Frankrike `0225`). Målet er laus kopling, slik at avsendaren ikkje treng kjenne den indre organiseringa til mottakaren. Full gjennomgang: [[kunnskapsbase/omgrep/finkorna-adressering]].

**Kvifor det betyr noko:** Med ADR 0006 slik ho står må avsendaren kjenne verdiane til mottakaren, og det finst ikkje noko oppslag. Det er den koplinga eFormidling bør bli kvitt.

**Avveging:** Ein rollekatalog krev styring (eigar, versjonering, fallback), men gir stabile adresser og ein nøkkel per rolle via CertPub. Underenheit krev inga ny styring, men følgjer geografi. Tredje ledd krev nytt norsk identifikatorskjema eller endra politikk og er eit langsiktig spørsmål.

**Neste steg:** Kartlegg kva interne destinasjonar dagens DPO-, DPF- og DPV-trafikk faktisk brukar, og om dei kan reduserast til eit lite rollesett. Avklar med KS korleis FIKS-postkassane er organiserte.

## O16 — Forhandling (WMP) som moderne alternativ til oppslag *(ny 2026-10-06)*
**Utgangspunkt (Rune):** Forhandling, slik Wallet Messaging Protocol legg opp til etter MCP, er ein meir moderne måte å løyse adressering og kapabilitetar på. Endepunktet kan kanskje publiserast i SMP, på lik linje med ein ERDS-kapabilitet.

**Funn:** WMP sin eDelivery-profil har allereie spesifisert WMP-transportprofilar og prosessidentifikatorar per kapabilitet i SMP, side om side med AS4. Invitation-profilen er i praksis ein hentemelding (O14), og evidence-profilen dekkjer ERDS (lag 2). Peppol-kodelista har berre AS4 som aktiv transportprofil, så publisering i Peppol-SMP krev endring på nettverksnivå. Full gjennomgang: [[kunnskapsbase/samanlikningar/forhandling-wmp-og-smp]].

**Avveging:** Lausaste mogleg kopling og naturleg kontrollplan for IETF MLS, mot eit umodent utkast (v0.1), krav om at partane er tilgjengelege, og ei Peppol-dør som Rune som arkitekt helst held lukka.

**Neste steg:** Ta forhandling med som vurdert alternativ i ADR om adressering. Pilotér ein hybrid (forhandling utanfor Peppol, levering over AS4) saman med IETF MLS-piloten.

## O17 — Taushetsbelagt som eigen kapabilitet, inkludert varsling *(ny 2026-10-06)*
**Utgangspunkt (Rune):** Det å kunne handtere taushetsbelagde meldingar bør vere ein eigen kapabilitet, og kapabiliteten inkluderer støtte for varsling (ADR 0010).

**Framlegg:** ADR 0011 blir avgjort som B, i form av ein *kapabilitet*: prosessen `administration-confidential` med dei same dokumenttypane som vanleg administrasjon, utan `-confidential`-tvillingar. Kapabiliteten er ei pakke med plikter (tilgangsstyring, varsling, eigen nøkkel via CertPub, inga nedgradering), og registreringa i SMP er erklæringa. Det tettar verifikasjonsgapet i ADR 0010, særleg om ho blir kopla til sjølvdeklareringa i eFormidling. Altinn kan registrere kapabiliteten, slik at DPV-fallback for taushetsbelagt berre går til kategoriar med tilgangsstyring. Full gjennomgang: [[kunnskapsbase/omgrep/taushetsbelagt-som-kapabilitet]].

**Avveging:** Ein kapabilitet med plikter krev eit samsvarsregime og ei avklaring av kven som held oppsyn. Eit flagg (alternativ A) er enklare, men avsendaren får ingen garanti.

**Neste steg:** Ta framlegget inn i ADR 0011. Avklar med Altinn at kategoriane for taushetsbelagt post og varsling kan dekkje kapabiliteten, og med DFØ om eit krav via PASR er aktuelt.

## O18 — Flytt eFormidling 2-API-et til hj.2 i staden for eit nytt referanse-API *(ny 2026-10-06)*
**Utgangspunkt (Rune):** Integrasjonspunktet var i utgangspunktet tenkt som eit standardisert API. ADR 0013 bør vurdere å flytte API-et frå hj.1 til hj.2 i staden for å etablere eit nytt. Dette ligg utanfor Peppol sitt ansvarsområde, kostar fridom i integrasjonen, og behovet bør sjekkast.

**Funn:** eFormidling 2-API-et (kapabilitetar, meldingar ut og inn, statusar, webhookar) er dokumentert og sjølvdeklarert av fleire fagsystem. Leverandørdrifta integrasjonspunkt finst allereie. Payment fjerna sitt SREST-API frå rulebooken i 2021. Det største spørsmålet er kvar krypteringa skjer: eit uendra API på ein kommersiell AP gir klartekst hos AP-en (i strid med ADR 0004), med mindre krypteringa blir verande hos hj.1 eller AP-en er databehandlar. Full gjennomgang: [[kunnskapsbase/samanlikningar/adr-0013-eksisterande-api-mot-nytt]].

**Avveging:** Sektoren sparer reintegrering og får lettare AP-byte, mot avgrensa fridom for AP-ane og ei ny forvaltningsoppgåve for Digdir.

**Neste steg:** Behovskartlegging (bruk av API-et i dag, AP-leverandørane sin vilje, erfaring med DPI-API-et) før spesifikasjonsarbeidet. Ta flytting med som vurdert alternativ i ADR 0013.

## O19 — Kommuniser prisen for ekte ende-til-ende *(ny 2026-10-06)*
**Utgangspunkt (Rune):** Det må kommuniserast klarare at prisen for ekte ende-til-ende er at kapabiliteten må etablerast hos både mottakaren og avsendaren, i deira eigne system. Det er den reelle splitten.

**Funn:** I dag gjer integrasjonspunktet kryptokapabiliteten for begge partar, så ende-til-ende i dagens eFormidling er frå integrasjonspunkt til integrasjonspunkt. I målarkitekturen flyttar dette til fagsystema (klientbibliotek), medan ADR 0004 lèt plattformene ta mottakarsida for DPV, DPF og DPH. Utkastet brukar «ende-til-ende» utan å seie kvar krypteringa sluttar, eller kven som må byggje kapabiliteten. Full gjennomgang med tabell over endepunkt: [[kunnskapsbase/omgrep/prisen-for-ende-til-ende]].

**Framlegg:** Bruk presise nemningar (E2E til fagsystem, verksemd eller plattform), gjer splitten eksplisitt i kapittel 4 per teneste, pris kapabiliteten i migreringsplanen, og la ekte E2E vere eit val per prosess.

**Kopling:** O13 (nøkkelpublisering), O14 (hentemelding som veg til kapabilitet hos mottakaren), O17 (eigen nøkkel for taushetsbelagt), O18 (kvar API-et ligg, avgjer kvar kapabiliteten ligg).

## O20 — Ansvar per hjørne og kva informasjon som ligg kvar *(ny 2026-10-20)*
Ver medviten om kva informasjon som blir lagd i ytre konvolutt, indre konvolutt og nyttelast, og for kven. H3 skal aldri gjere oppgåver for C1/H2. Kryptering stoppar transformasjon, signering gjer det ikkje. Sjå [[kunnskapsbase/omgrep/hjorne-ansvar]].

## O21 — Strukturerte data og innebygde attestasjonar *(ny 2026-10-20)*
Mål om å bli kvitt PDF-ar; verifiserbare fakta (VC) inne i nyttelasta. Sjå [[kunnskapsbase/omgrep/strukturerte-data-og-innebygde-attestasjonar]].

## Relatert
[[kunnskapsbase/vurderingar/inkonsistensar-i-utkastet]] · [[kunnskapsbase/vurderingar/opne-sporsmal]] · [[kunnskapsbase/omgrep/malarkitektur]]
