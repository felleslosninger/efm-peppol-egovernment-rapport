## Vedlegg D — Bruk av KI i arbeidet med rapporten

Dette vedlegget handlar om openheit. Det forklarer korleis rapporten er laga, og kva omgrep og idear som kjem frå Rune Kjørlaug, frå Digdir-teamet og andre bidragsytarar, frå eksterne kjelder eller frå KI-assistenten. Vedlegget skildrar rapporten slik han står i **utkast v0.5 (19. oktober 2026)** og blir oppdatert fortløpande. Alle endringar i rapporten og i vedlegget blir sporte i git (sjå D.1).

### D.1 Arbeidsprosess

**Verktøy og modell.** KI-assistenten er Claude, ein stor språkmodell frå Anthropic, brukt gjennom skrivebordsappen Hermes. Rapportutkasta (v0.1–v0.4) er laga og reviderte med Claude Opus 5.5 (modellidentifikator `claude-opus-5-5`). Hermes fører logg over sesjonane. **[Rune: stadfest modellfamilien for heile perioden frå 5.10.2026 mot sesjonsloggen.]**

**Steg 1: Kunnskapsbase (5. oktober 2026).** Rune gav oppdraget og peika på Digdir sitt arbeidsutkast *eFormidling til Peppol* og samarbeid.digdir.no. KI-en henta og konverterte utkastet og dei tilhøyrande repoa, og bygde ein kunnskapsbase på nynorsk i Obsidian (kjelder, omgrep, ADR-register, analysar). Rune styrte fokuset og retta utkast: m.a. at DPE (eInnsyn) er utanfor scope, at oppdraget handlar om ein veg vidare og ikkje om å finne feil, og at det alltid skal stå «IETF MLS» eller «Peppol MLS». Rune la fram **trelagsmodellen** som målbilete.

**Steg 2: Presentasjonar og ADR-kommentarar (6.–13. oktober 2026).** KI-en laga utkast til oppstartsdeck og kunnskapsdeck frå Rune sine eigne presentasjonar (arkitekturstyring, ViDA, BIS-kurs, WE BUILD). Rune kommenterte ADR-ane éin for éin. Kvar kommentar er Rune sin idé; KI-en henta kjelder (Bits-brevet om CertPub, CertPub-spesifikasjonane, Peppol Payment Rulebook, Peppol-kodelister, WMP-spesifikasjonane, EUR-Lex), samanlikna dei med ADR-ane og skreiv analysesider. Kommentarane vart sende til teamet i ein e-post som Rune skreiv om sjølv.

**Steg 3: Nytt utkast frå Digdir (8. oktober 2026).** KI-en henta utkastet på nytt, arkiverte førre versjon og laga ei oversikt over endringane (ADR 0014–0018). Rune supplerte med vurderingar (KRR som kopling til postkasseleverandøren, kvantesikring per lag, store meldingar).

**Steg 4: Sesjonar og diskusjonar (12.–16. oktober 2026).** Oppstartsmøte 12.10 og tre doble sesjonar med Digdir-teamet. Rune delte ein Slack-diskusjon med Randi Eggum (Digdir) om ADR 0004, der han formulerte prinsippa P1–P4. KI-en sette opp prinsippa mot Peppol-, Digdir- og EIF-prinsipp og laga tavleslidar.

**Steg 5: Rapporten (16. oktober 2026).** Rune og Digdir-teamet vart samde om fem delar og vedlegg. Rune gav innhaldet i kvar del (sjå D.2). KI-en las produktgruppestrategien (2023) og mulighetsstudien *Meldinger og muligheter* (2025), henta EBW-forslaget (COM(2025) 838), og skreiv utkast v0.1. Rune las og gav merknader; KI-en innarbeidde dei i v0.2–v0.4. Frå v0.4 går arbeidet føre seg i markdown under versjonskontroll (git). Forfattarnamnet på kvar commit viser kven som står bak endringa:
- **Rune Kjørlaug:** tekst og innhald frå Rune.
- **Hermes (KI-utkast for Rune Kjørlaug):** innhald som KI-en har skrive utkast til.
- **Hermes (språkvask):** språkleg bearbeiding av tekst Rune har skrive. Innhaldet er uendra.

KI-en committar berre etter at Rune har godkjent endringa. Alle commits er signerte av Rune.

**Steg 6: Delt repo og ny kunnskapsbase (19. oktober 2026).** Rune fekk tilgang til eit GitHub-repo hos Digdir og bad om at kunnskapsbasen blir delt der. KI-en bygde kunnskapsbasen om etter LLM-Wiki-mønsteret (Karpathy) med Obsidian som verktøy, og la han som undermappe til rapporten. Etter Rune sine avgjerder vart følgjande halde utanfor: mulighetsstudien (delvis unnateken offentlegheit), produktgruppestrategien, Bits-brevet om CertPub, OpenPeppol-materiale for medlemmer, presentasjonane (ikkje klarerte OpenPeppol-slidar) og koplingar til interne OpenPeppol-arbeid. Fakta frå ikkje-offentlege kjelder står med kjeldetilvising.

**Kvalitetskontroll og avgrensingar.**
- Kunnskapsbasen merkjer opphav med tre verdiar: *anchored* (kjelde), *digdir-draft* (Digdir sitt utkast) og *advisory* (rådgjevarvurdering). Opplysningar frå Rune utan skriftleg kjelde er merkte «ikkje stadfesta skriftleg».
- I rapporten er rådgjevarvurderingar merkte *(advisory)*, og fakta som må sjekkast, er merkte **[stadfest]**.
- Sitat står ordrett og på originalspråket.
- KI-en kan lese kjelder feil eller trekkje for sterke konklusjonar. Døme på feil som vart fanga:
  - KI-en skreiv at Peppol Payment «fjernet sitt API i 2021». Kontroll mot kjelda viste at endringsloggen berre fjerna *omtalen* av SREST frå rulebooken, og at Digdir sitt eige utkast seier at API-et er i bruk. Påstanden vart stroken.
  - KI-en skreiv først at Bits slår saman CertPub Locator og Publisher. Brevet frå Bits (10.09.2026) viste at Locator blir vidareført, og at ein Bits-Publisher kjem *i tillegg*.
  - KI-en kalla ADR 0017 sitt nye alternativ «E», sjølv om ADR-en alt hadde eit alternativ E. Retta til F.
  - KI-en framstilte QERDS som lag 2. Rune retta: lag 2 er bevisst ikkje-kvalifisert ERDS.
  - OpenPeppol-statistikk vart transkribert frå bilete; ein tabell i kjelda var duplisert, og berre den rette vart brukt.
- Ansvaret for innhaldet ligg hos forfattaren.

### D.2 Logg over nøkkelomgrep og opphav

Opphavskodar: **RK** = Rune Kjørlaug; **Digdir** = Digdir-teamet eller ein namngitt person der; **Kjelde** = eksternt dokument; **KI** = føreslått eller utforma av KI-assistenten. Der KI-en har lagt til grunngjeving eller kjelder til ein idé frå andre, står begge. Kvar rad bør stadfestast av eigaren.

| Omgrep eller idé | Opphav | Merknad | Del |
|---|---|---| --- |
| Fem delar + vedlegg som grovstruktur | RK og Digdir | Avtalt i sesjonane, oktober 2026 | Heile |
| Meldingsutveksling som overlevering av ansvar for neste steg («stafettpinnen») | RK | Ordbiletet og koplinga til bevis (lag 2) og adressering til kapabilitet utforma av KI | 1.1, 1.3 |
| Skilje mellom meldingsutveksling, datadeling og informasjonsforvaltning | RK | Tabellen av KI; forankra i definisjonen i *Meldinger og muligheter* | 1.2 |
| Ønskt bruksmønster: referer til store filer i staden for å overføre dei | RK | Krava til referansen (tilgangsstyring, hash i signert melding, levetid/arkiv, kryptering) føreslått av KI; volumtal frå Digdir-utkastet | 1.4, vedlegg B |
| Store meldingar: ta utgangspunkt i reelle bruksmønster; meldingsutveksling eignar seg dårleg for store filer | RK | Testresultatet (Oxalis-NG, 1 GB) frå Digdir-utkastet | 1.4 |
| KI som trend: agentisk koding, domenekunnskap viktigare enn utviklarkompetanse, press på forretningsmodellen i sak/arkiv | RK | Merkt som scenario etter framlegg frå KI | 2.1 |
| KI-agentar som forhandlar over sikre liner med reinska data (MCP-inspirert) i staden for streng metadata og kapabilitetsregistrering | RK | | 2.1, 4.4 |
| Tillitstenester blir allemannseige: identitet, attestasjonar (fakta og mandat), signering/forsegling | RK | | 2.2 |
| EBW «secure communication channel» er juridisk ei QERDS utpeika av kommisjonen; art. 10 og 16; oppstart 2028–2029 | Kjelde (COM(2025) 838) | Funne og sitert av KI | 2.2 |
| Lag 3 ligg nær «secure communication channel», men i forkant av reguleringa | RK | | 2.2, 4.3 |
| Lommebok som «reinkarnasjonen av integrasjonspunktet» | RK | Frå Slack-diskusjonen med Randi Eggum | 2.2 |
| Internasjonalisering som den neste endringsbølgja; europeiske borgarar kjem med rettar | RK | | 2.3 |
| Ingen av eIDAS 2, EBW eller ViDA er tekne inn i EØS | RK | | 2.2, 2.3 |
| Peppol-tal (1029 medlemmer, 47 land, 34 % utanfor Europa, Noreg nest største jurisdiksjon) | Kjelde (OpenPeppol SPCM 9.6.2026) | Transkribert av KI | 2.3, 5.3 |
| Prinsipp i staden for berre løysingsval; prinsipp frå Peppol architecture governance brukte på ADR-ane | RK | | 3 |
| Tre sett prinsipp (EIF, Digdir, Peppol) | KI | Framlegg i kunnskapsdecket; Digdir sine prinsipp henta frå digdir.no | 3.1 |
| Skilje mellom mulighetsstudien sine kriterium (portefølje) og prinsipp (arkitektur) | KI | | 3 |
| P1 Tre lag, stram til per lag · P2 Lausast mogleg kopling · P3 Kompleksitet nær kjelda · P4 Hald dører opne | RK | Frå Slack 13.10; koplinga til Peppol-, Digdir- og EIF-prinsipp av KI | 3.2 |
| P5 Gjenbruk det som finst · P6 Tillit må vere eksplisitt | KI | P6 byggjer på RK: «ingen automatikk i at ein kan stole meir på ei offentleg plattform enn ei privat» | 3.2 |
| Tese: kostnaden stig kraftig for kvart lag fordi laga gir tettare kopling | RK | Merkt som tese | 3.3 |
| Trelagsmodellen: eDelivery, ERDS, ende-til-ende | RK | | 4 |
| Lag 1 er teknisk og juridisk sikkert: tenesteleverandøren under kontrakt; eIDAS, GDPR og NIS2 gjeld alle | RK | | 4.1 |
| Aksesspunktet er ikkje utan ansvar; godkjenning og standardkontraktar som alternativ til teknologi | RK | | 4.1 |
| ISO 27001-kravet frå 1.10.2027 følgjer med valet av Peppol | RK | | 4.1 |
| Lag 2 er ikkje-kvalifisert ERDS; ikkje mot QERDS før ein må; ERDS + EUBW-identitet gir truleg same effekt | RK | | 4.2 |
| Ingen QERDSP i Noreg; rundt 60 Peppol-tenesteleverandørar | RK | Merkt «stadfest» | 4.2 |
| eIDAS (2014) art. 43 gir ikkje-kvalifisert ERDS rettsverknad | KI | Ikkje kontrollert mot norsk gjennomføring | 4.2 |
| Digdir-utkastet har «to og eit halvt lag»; lag 2 manglar | KI | Observasjon i kunnskapsbasen; RK slutta seg til | 4.2 |
| Prisen for ekte ende-til-ende: kapabiliteten må finnast hos både avsendar og mottakar; òg innhald og pakking; aksesspunktet blir rein transport | RK | | 4.3 |
| Sei alltid kvar ende-til-ende sluttar | RK og KI | Presisering frå RK; liste over endepunkt av KI | 4.3 |
| Dialog i staden for melding med IETF MLS og WMP | RK | WMP-utvidingane (ERDS, eDelivery) funne av KI | 4.3 |
| Barnevernsdømet: meldar må i dag velje mottakar; agentar finn rett kontor | RK | Hypotetisk; KS Digital for Bufdir oppgitt av RK; Bufdir-sitat henta av KI | 4.4 |
| Kvantesikring: lag 3 kan Digdir løyse (ADR 0016); lag 1–2 må Peppol løyse | RK | | 4.5 |
| Peppol argumentert både direkte og indirekte | RK | | 5.3 |
| Valet kan reverserast, og det gjer Peppol til eit tryggare val | KI | RK slutta seg til | 5.3 |
| Eige kapittel om alternativ; tabell A–F | KI | RK slutta seg til | 5.2 |
| CertPub blir vidareført av Bits; same oppslag uansett mottakar; ein generasjon nyare enn Virksert | RK | Bits-brevet og spesifikasjonane henta av KI | vedlegg B |
| Hentemelding og mellombels nøkkel i Altinn (ADR 0004) | RK | Variantane E/F utforma av KI | vedlegg B |
| ADR 0004: alternativ D er godt nok no; skriv at ende-til-ende sluttar i plattforma; aktivt val vs. default | RK og Digdir (Randi Eggum) | Slack 13.10 | vedlegg B |
| Lærdom frå Peppol Payment: minimalt signert hovud, resten kryptert til hj. 4 (ADR 0005/0007) | RK (spørsmål), KI (analyse) | Frå Payment Rulebook | vedlegg B |
| Adressering: kapabilitet, styrte roller, underining, tredje ledd i ISO 6523 (ADR 0006) | RK | Kodelista og døma frå FI/DE/FR kontrollerte av KI | vedlegg B |
| Forhandling (WMP) publisert i SMP | RK | Vegane A–D utforma av KI | vedlegg B |
| Taushetsbelagt som eigen kapabilitet med plikter, inkl. varsling (ADR 0010/0011) | RK | | vedlegg B |
| Autorisasjon av avsendaren høyrer til lag 3; same mønster som «approved supplier» i EUBW (ADR 0012/0017) | RK | Vurderinga mot prinsippa og alternativ F av KI | vedlegg B |
| DPoP er kanaltryggleik; signaturen gir «proof of possession» på meldingsnivå | RK (spørsmål), KI (analyse) | NHN som drivar: RK | vedlegg B |
| Flytte eFormidling 2-API-et til hj. 2 i staden for nytt (ADR 0013); sjekk behovet | RK | | vedlegg B |
| KRR som kopling mellom innbyggjar og postkasseleverandør, som er hj. 4 (ADR 0014/0015) | RK | | vedlegg B |
| Kven ber kompleksiteten: SR som fasade, digital postkasse, Altinn-reserven, adapter mot NHN | Digdir (Randi Eggum) | Alternativa i tabellen utforma av KI | 5.4 |
| Digdir som orkestrator, ikkje løysingsbyggjar; svake insentiv i marknaden; integrasjonspunktet forenkla, ikkje nødvendigvis fjerna | Digdir og RK | Frå drøfting med Digdir 11.11.2026; formulert av KI | 5.4 |
| Skilje mellom rolla og kapabilitetane til integrasjonspunktet: flytte, standardisere eller tilby enklare | KI | Byggjer på drøftinga 11.11.2026 og RK sitt framlegg om ADR 0013 | 5.4 |
| Styringsnivå: marknad, PASR, akkreditering, eigne aksesspunkt | RK | Forankring i regelverk frå drøftinga 11.11.2026; tabellen av KI | 5.4 |
| Gjennomføringsevne framfor fleire konsept; vegkart i tre fasar | Digdir og RK | Fasar og årstal føreslått av KI | 5.6 |
| Public Procurement Act (COM(2026) 590) som drivar for internasjonalisering | Digdir og RK | Frå drøfting med Digdir 11.11.2026; artiklane kontrollerte av KI | 2.3, 5.5 |
| Krav om ERDS i eForvaltningsforskrifta: avklar kva eIDAS alt gir | RK | Drøfta med Digdir 11.11.2026; skiljet mellom rettsverknad (eIDAS) og plikt til bruk (nasjonalt) av KI | 4.2 |
| Forslaget til § 36 i eForvaltningsforskrifta («eller på annen måte stille til rådighet») som forankring for orkestratorrolla | KI | Funne i høyringsnotatet etter spørsmål frå RK | 5.4 |
| eFormidling-tal frå høyringsnotatet (204 verksemder, 10,6 mill. forsendingar) | Kjelde | Henta av KI | 5.3 |
| Lag 3 reduserer kor mykje sensitive opplysningar Digdir behandlar | KI | Merkt som rådgjevar si vurdering; RK slutta seg til | 5.4 |
| Bevis med rettsverknad berre for formelle avgjerder som endrar rettsstilling eller utløyser fristar; e-faktura og ViDA-rapportering høyrer til lag 1 | RK | Omsett og innarbeidd av KI; koplinga til § 9 i eForvaltningsforskrifta av KI | 4.2 |
| webuild-smp som døme på at oppslaget for alle tre laga kan realiserast | RK | Avgrensinga (oppdaging, ikkje bevis eller kryptering) og rolleskiljet formulert av KI | 4.4, 5.3, vedlegg A |
| Effekt 3: agentar som utfører, og risikoen for tenestenekt | RK | | 2.1 |
| eFormidling skjuler kompleksitet for sluttbrukaren, men held han ved like i økosystemet; snu arkitekturen | RK | | 5.1 |
| Tilgangsstyring: «fail fast» i alle hjørne, men kravet knytt til endepunktet, ikkje alle meldingar; scope-vurderinga i ADR 0018 er for snever, med attestasjonar i lommebøker på sikt | RK | Formulert av KI etter instruks frå RK; dei alternative scope-modellane konkretiserte av KI | 4.1, vedlegg B |
| Store meldingar: ADR 0019/0037 forsvarleg for overgangen, referansemønsteret som retning på sikt, 1 GB som nasjonalt domenekrav | KI | Framlegg frå KI, godkjent av RK | 1.3, vedlegg B |
| Rapporten oppdatert mot Digdir-utkastet 30.11.2026 (ADR 0001–0037): 2.1 (ADR 0025), 4.2 (0022/0023), 4.3 (0026), 5.4 (orkestrator i praksis), 5.5 (migrering), nye rader i vedlegg B; tilrådingane om testverktøy/validator og tidleg sluttdato | KI | Framlegg frå KI, godkjent av RK | 2.1, 4.2, 4.3, 5.1, 5.4, 5.5, vedlegg A og B |
| Ordliste: omgrepsutval og dei fleste tydingane | RK | KI: utval av kandidatar, QA, språkvask, alfabetisk samanslåing, tydingane for trelagsmodellen og SR-light | Vedlegg C |
| Kryptering markert med standardisert utviding av prosess-ID-en (alternativ til ADR 0026), med gradvis oppgradering og mottakarar som berre støttar kryptert variant | Erlend Klakegg Bergheim (intern QA i Emning) | KI: kopling mot alternativa i ADR 0026 og mønsteret i ADR 0011, formulering; RK: avgrensing til kryptering og kunngjering per prosess i SML/SMP | 4.3, 4.4, vedlegg B |
| Agentdømet i 4.4 nyansert; andre bruksområde: finne rett mottakar ut frå teksten i brevet, og finne høyringsinstansar og aktørar i randsona | Erlend Klakegg Bergheim (intern QA i Emning) | RK: nyansering av casen utan å drøfte regelmotor; KI: omformulering | 4.4 |
| Migreringsstrategi i to spor: dagens arkivmelding først, transformasjon til strukturerte data gjennom fagfellesskap; faktura som døme | RK | KI: struktur, kopling til prinsippa og ADR-ane, formulering og nye rader i vegkartet | 5.5, 5.6 |
| Når hjørne 3 og 4 er éin og same: plattformer som påtvinga standardmottak; skyve kompleksiteten til plattforma i staden for å skjule han i SR-light | RK | KI: formulering, kopling til ADR 0002, 0004 og 0029 | 4.4, 5.4, vedlegg B |
| Kven ber krypteringskomponenten (få implementasjonar, KI-støtta, levetid og forvaltning av integrasjonspunktet); kryptoagilitet | Høyring (NAV); RK | RK: retning (få implementasjonar, agentisk koding, levetid, kryptoagilitet); KI: kopling til ADR 0016, 0024, 0025, 0030, 0034, formulering | 4.3 |
| KI som trugsmål mot dagens kryptografi, og kva det betyr for ADR 0016 og 0024 | RK | RK: temaet og behovet for å skilje signal frå støy; KI: kjeldesøk (NSM, OpenAI/Anthropic), konsekvensar for ADR 0016 (hybrid) og 0024 (vurder på nytt), formulering. Merk: KI-verktøyet er laga av Anthropic, som er ein av partane bak funna | 4.3, vedlegg B |
| Rolleskilje mot OpenPeppol | RK | | Vedlegg A |
| Kunnskapsbasen bygd om etter LLM-Wiki-mønsteret og delt med Digdir saman med rapporten | RK | Struktur og omskriving av KI | Vedlegg D, README |
| Berre offentlege kjelder i det delte repoet; unnatekne delar av mulighetsstudien blir ikkje gjengitt | RK | | Heile |
| Openheit om KI, med logg over opphav som blir halden oppdatert | RK | Mønster frå eit anna dokument av RK; vedlegget utforma av KI | Vedlegg D |

### D.3 Endringslogg for vedlegget

| Dato | Versjon | Endring |
|---|---|---|
| 16.10.2026 | v0.4 | Vedlegget oppretta: arbeidsprosess (D.1) og logg over opphav (D.2), 49 rader. KI-avsnittet i vedlegg A er flytta hit. Rapporten er lagd under git. |
| 19.10.2026 | v0.5 | Steg 6 (delt repo, ny kunnskapsbase, kva som er halde utanfor) lagt til i D.1. To nye rader i D.2. Rapporten: to setningar som viste til alternativa for postkasse i mulighetsstudien, er omskrivne. |
| 20.10.2026 | v0.5 | D.1: forfattarnamna i git forklarte (Rune, KI-utkast, språkvask), og at KI-en berre committar etter godkjenning. |
| 12.11.2026 | v0.5 | Ti nye rader i D.2 for 5.6 (Digdir si rolle), 5.7 (vegkart), 4.2 (forskriftskrav), 2.3 (Public Procurement Act) og 5.2 (eFormidling-tal frå høyringa om eForvaltningsforskrifta). |
| 12.11.2026 | v0.5 | Kapittel 5 omorganisert etter framlegg frå KI, godkjent av RK: alternativa (5.2) før grunngjevinga (5.3, direkte og indirekte argument slått saman); tilrådingane per ADR flytte til vedlegg B. Kapittelvisingane i D.2 er oppdaterte. |
| 20.11.2026 | v0.5 | Fire nye rader i D.2: kriterium for bevis med rettsverknad (4.2), webuild-smp som døme (4.4), effekt 3 (2.1) og kompleksiteten i eFormidling (5.1). |
| 30.11.2026 | v0.5 | Ny rad i D.2: tilgangsstyring og scope (ADR 0012/0018), 4.1 og vedlegg B. |
| 30.11.2026 | v0.5 | Ny rad i D.2: store meldingar etter ADR 0019 og 0037 (1.3, vedlegg B). |
| 30.11.2026 | v0.5 | Ny rad i D.2: rapporten oppdatert mot ADR 0001–0037 (utkastet 30.11.2026). |
| 30.11.2026 | v0.5 | Vedlegg C: ordlista skriven av RK, kvalitetssikra, språkvaska og sortert alfabetisk av KI; ny rad i D.2. |
| 05.12.2026 | v0.9 | Ny rad i D.2: innspel frå Erlend Klakegg Bergheim om utviding av prosess-ID-en for kryptering (4.3, 4.4, vedlegg B). |
| 05.12.2026 | v0.9 | Agentdømet i 4.4 nyansert etter innspel frå Erlend Klakegg Bergheim; ny rad i D.2. Intern merknad om kjelde fjerna. |
| 05.12.2026 | v0.9 | Ny 5.5 Migreringsstrategi (vegkartet er no 5.6); ny rad i D.2. |
| 05.12.2026 | v0.9 | Ny underbolk i 4.4 om plattformer der hjørne 3 og 4 er slått saman; ny rad i vedlegg B og D.2. |
| 21.12.2026 | v0.9 | Høyringsinnspel om ende-til-ende for små og mellomstore verksemder og kryptoagilitet (4.3). |
| 24.12.2026 | v0.9 | Kryptoagilitet i 4.3 utvida med KI-utviklinga og råda frå NSM; ADR 0016/0024 i vedlegg B endra. |
