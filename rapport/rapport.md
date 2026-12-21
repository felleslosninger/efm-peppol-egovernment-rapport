---
title: "Meldingsutveksling i endring — arkitekturgrunnlag for felles meldingsutveksling på Peppol"
versjon: 0.9 
dato: 2026-12-03
forfattar: Rune Kjørlaug, Emning AS
status: Gjennomarbeida utkast klar til distribusjon
---

# Meldingsutveksling i endring
*Arkitekturgrunnlag for felles meldingsutveksling — og kvifor Peppol*

## Samandrag
Denne rapporten byggjer på strategien (2023) og mulighetsstudien (2025), men set dei inn i ein overordna arkitekturfagleg samanheng, med mål om å gjere dei meir handfaste og realiserbare. Det viktigaste grepet er ei klar avgrensing: meldingsutveksling handlar om å overlevere ansvaret for neste steg i ein prosess, ikkje berre om å transportere dokument.

Verda har heller ikkje stått stille. Rapporten skildrar tre trendar som særleg påverkar meldingsutveksling: KI, tillitstenester (verksemdslommebok og eIDAS 2) og arbeidet i EU med å fjerne digitale landegrenser i den indre marknaden.

Rapporten byggjer på og utfyller det pågåande arbeidet i Digdir med å detaljere den framtidige løysinga. Teamet bak dette arbeidet har brukt arkitekturavgjerder (Architecture Decision Records, ADR) for å gjere avgjerdene synlege. Denne rapporten vel ut eit sett arkitekturprinsipp og brukar dei til å gi eit breiare grunnlag enn ADR-ane gir åleine.

For å møte desse behova og utviklinga rundt oss føreslår rapporten ein modell med tre lag: eDelivery, ikkje-kvalifisert ERDS og ende-til-ende-sikra kommunikasjon. Laga byggjer på kvarandre. Målet er å skilje det som skal vere felles og enkelt, frå det som er meir spesialisert og særeige for nokre få, og samstundes gjere det mogleg å ta i bruk teknologiar og initiativ som er varsla dei neste åra. Å byggje vidare på Peppol eGovernment som det første laget gir eit trygt utgangspunkt for dei to neste, gitt at ein klarer å halde dørene opne for dei.

Tilrådinga er å byggje vidare på Peppol eGovernment, med eit auge på utviklinga av verksemdslommebøker som visjon og retning for lag 3, og at Digdir over tid går frå å vere løysingsbyggjar til å bli orkestrator for økosystemet for meldingsutveksling.

## Del 1 — Kva er meldingsutveksling?

Digitalisering og digital transformasjon er vanskeleg. Meldingsutveksling byggjer på lange og stolte tradisjonar, der postmannen og postmottaket har stått i sentrum. På den eine sida er det freistande å tenkje heilt nytt når vi har dagens tekniske løysingar tilgjengelege. På den andre sida er det grunn til å reflektere over fordelane ved den gamle tankegangen. Ansvarsdelinga mellom partane var klar: postmannen frakta brevet (innhaldet) frå avsendaren til mottakaren. Konvolutten hadde nok informasjon til at postmannen kunne få brevet fram. Postmottaket opna brevet, journalførte det og la det i innkorga til sakshandsamaren som hadde ansvaret for vidare oppfølging.

Då vi digitaliserte, gjorde vi i første omgang brevet om til ei samling PDF-ar. Sidan vi ikkje lenger betaler porto etter kor mykje brevet veg, er det heller ingen grunn til å avgrense det vi legg ved. Det er like greitt å gi mottakaren ein kopi av alt hen kan tenkjast å trenge. Tanken er god – informasjonen finst av ein grunn. Å levere alt, i staden for å samanfatte det viktigaste i eit eige brev, gjer at sjansen for oppfølgingsspørsmål og ansvarleggjering blir mindre – i alle fall for den som sender. For den som tek imot informasjonen, kan situasjonen vere ein annan.

Det er i dette universet meldingsutveksling høyrer heime: i dragkampen mellom å utnytte kontrollen og kapasiteten som digitaliseringa gir, og å tenkje nytt om korleis vi utvekslar meldingar. Det er òg her vi kan hente inspirasjon frå korleis dette alltid har fungert.

### 1.1 Stafettpinnen: overlevering av ansvar

Ein prosess i forvaltninga går gjennom fleire partar. På eit tidspunkt er ein part ferdig med steget sitt, og ein annan skal ta over. **Meldingsutveksling er handlinga der ansvaret for neste steg blir overlevert.** Tenk på prosessen som ein stafett på 4 × 400 meter. Meldingsutvekslinga svarar til vekslinga: stafettpinnen går frå den som har han, til den som står klar til å springe neste etappe. Det er ikkje nok at kvar løpar spring ein perfekt etappe – vekslinga må òg gå raskt og utan feil om laget skal hevde seg. Det krev at både avsendaren og mottakaren veit korleis dei skal opptre, og at kvar av dei stolar på at den andre gjer som avtalt.

Analogien gir oss tre kjenneteikn for meldingsutveksling:
1. **Det finst ein avsendar som gir frå seg noko, og ein mottakar som tek over.** Etter overleveringa er det mottakaren som har ansvaret for neste steg.
2. **Overleveringa har eit tidspunkt og kan provast.** Spørsmålet «når tok du over?» har juridisk tyding (fristar, vedtak, forkynning).
3. **Mottakaren vel sjølv korleis neste steg blir utført.** Avsendaren skal ikkje trenge å vite korleis mottakaren er organisert internt, berre at mottakaren kan ta imot denne typen ansvar (*kapabilitet*).

### 1.2 Skiljet mot datadeling og informasjonsforvaltning

I røynda er biletet litt meir samansett. Difor er det nyttig å trekkje skiljelinjer mellom meldingsutveksling slik ho er definert her, og datadeling og informasjons- eller dokumentforvaltning. Som innleiinga peikar på, er det freistande å leggje ved all dokumentasjon ein trur mottakaren kan trenge. Innanfor forvaltninga er dette ein arv frå forvaltningslova og arkivlova. Litt forenkla seier forvaltningslova at sakshandsamaren skal hente inn nok informasjon til å setje seg objektivt og sjølvstendig inn i saka før vedtak blir gjort. Arkivlova seier, òg litt forenkla, at dei delane av dokumentasjonen som var avgjerande for utfallet av saka, skal takast vare på. I den analoge tida løyste ein dette med eit vedtaksbrev der relevant grunnlag anten vart vist til (ofte lovverk) eller lagt ved saka.

Den meir moderne varianten er datadeling: den som handsamar saka, hentar relevante data og relevant dokumentasjon frå kjende kjelder etter kvart som behovet melder seg. Det har gjort informasjonsforvaltning til eit viktig fagområde. «Orden i eige hus» gir kontroll over kva informasjon ein sjølv har, og gjer det enklare å publisere metadata om kva ein kan tilby andre gjennom datadeling (i den felles datakatalogen), i staden for å sende det som vedlegg i meldingsutvekslinga.

| | Meldingsutveksling | Datadeling | Informasjonsforvaltning |
|---|---|---|---|
| Kjernen | Ansvar blir overlevert | Data blir gjort tilgjengeleg | Informasjon blir teken vare på over tid |
| Kven handlar | Avsendaren (push) | Den som treng data (pull) | Eigaren |
| Tidspunkt | Eitt bestemt overleveringstidspunkt | Kontinuerleg | Livsløp |
| Typisk spørsmål | «Har du teke over?» | «Kva er gjeldande verdi?» | «Kva hadde vi, og kven såg det?» |
| Døme | Vedtak, søknad, bekymringsmelding | Folkeregisteret, Einingsregisteret | Arkiv, innsyn |

Mulighetsstudien (2025) definerer meldingsutveksling som forsending der «det alltid foreligger en overføring (forsendelse) fra én part til en annen», og held datadeling via API utanfor. Stafettpinnen byggjer vidare på dette: *det som blir overført, er ansvar — dokumentet er berre berar av det.*

> [!info] Kvifor dette er nyttig
> Fleire verksemder seier at «meldingsutveksling er gammeldags» (Politiet) og at ein må «slutte å sende så mange meldinger fram og tilbake» (Statsforvaltaren) (*Meldinger og muligheter*, vedlegg 2). Stafettpinnen gir eit presist svar: meldingar som berre kopierer data, bør bli datadeling. Meldingar som overleverer ansvar, kan ikkje erstattast av datadeling — dei treng tvert om sterkare garantiar.

### 1.3 Ønskte bruksmønster: meldinga ber ansvaret, ikkje nødvendigvis alle dataa
Ein underliggjande teknisk skranke må kommenterast særskilt, sjølv om han ikkje er ønskt, fordi han legg føringar for korleis meldingsutveksling fungerer teknisk: storleiken på meldingane.

Det er to grunnleggjande tekniske løysingsmønster som kan brukast når data skal flyttast mellom to partar:

* **Overføring som dokument.** Dataa blir samla i ei avgrensa mengd, pakka og sikra, og deretter overførte som éin pakke. Dette er den digitale versjonen av eit brev.
* **Overføring som datastraum.** Dataa blir «spelte av» hos avsendaren og «tekne opp» hos mottakaren. Dette er den digitale versjonen av ein telefonsamtale.

Den tekniske skilnaden ligg i kor mykje data som kan overførast. Ved overføring som dokument må mottakaren ha heile «brevet» før det kan handsamast eller tolkast. Her betyr det å sikre at informasjonen er autentisk (ekte), at integriteten er intakt (ingen har tukla med innhaldet undervegs), og at ingen har hatt høve til å lese innhaldet undervegs. Teknisk skjer dette i konvolutten rundt dokumenta som blir formidla. Ved overføring som datastraum skjer sikringa på «telefonlinja», ikkje i sjølve meldinga.

Som analogien tilseier, er datastraumar ein meir moderne variant av dokumentutveksling. Samstundes er den tekniske røynda at dei fleste løysingane i økosystemet for meldingsutveksling byggjer på brevtankegangen.

Den tekniske utfordringa med dokumentutveksling er storleiken. På eit eller anna nivå må det setjast ei grense for kor store breva kan vere, slik at mottakaren kan skalere evna si til å opne og kontrollere brevet ved mottak på ein robust og forsvarleg måte. Di større breva er, di strengare blir krava, både teknisk og kompetansemessig.

Når meldingsutveksling er overlevering av ansvar, følgjer det dermed eit tilrådd mønster for store mengder data: **send ein referanse til data, ikkje data i seg sjølve.** Meldinga ber stafettpinnen: kven som tek over, kva saka gjeld og kvar grunnlaget ligg. Store filer blir henta frå der dei ligg, når mottakaren treng dei.

- **Dei fleste meldingar er små.** 94 % av DPO-meldingane er under 100 kB, og 89–94 % av DPV-meldingane er under 1 MB (Altinn 3, feb.–sep. 2026). Infrastrukturen bør dimensjonerast for det vanlege, ikkje for unntaket.
- **Store filer er i praksis datadeling.** Røntgenbilete, kartdata, byggjesaksteikningar og videoopptak er data som blir gjort tilgjengelege — ikkje sjølve overleveringa. Mulighetsstudien opnar alt for dette: ei melding kan bestå av «kun metadata som refererer til dokument(er) lagret et annet sted».
- **Det er mogleg å sende store filer** — Digdir sin test med strøymande Oxalis-NG klarte opptil 1 GB — men det flyttar kostnad og risiko (diskplass, tidsavbrot, krav til alle aksesspunkt) inn i eit nettverk som er laga for mange små overleveringar. Det grunnleggjande poenget er uansett at det må setjast ei grense, og testinga viser at ho av operasjonelle omsyn ikkje bør vere for høg.
- **Referansen må vere like trygg som meldinga.** Det krev:
  - tilgangsstyring: berre mottakaren (eller den hen delegerer til) kan hente,
  - integritet: ein hash av fila ligg i den signerte meldinga,
  - levetid og arkiv: kor lenge fila er tilgjengeleg, og kven som har arkivansvaret (originalen blir hos avsendaren, jf. arkivlova),
  - lagring i tråd med lag 3 dersom innhaldet er sensitivt (t.d. kryptert til mottakaren).

Mønsteret gjer at stafettpinnen kan gå raskt og sikkert, medan tunge data går den vegen som passar for dei.

Tilrådinga er å innføre ei tilrådd øvre grense for meldingar på til dømes 50 MB, men å dimensjonere dei tekniske løysingane for vesentleg større meldingar, til dømes opp mot 1 GB. Då kan løysinga handtere avvik når dei oppstår. Operasjonelt bør ein følgje opp avsendarar som jamt sender meldingar over den tilrådde grensa. Slik får ein avklart om avsendaren bør vurdere om meldingsutveksling er rett løysing, eller om grensa bør hevast for heile økosystemet.

Digdir har valt å ikkje støtte eksterne vedlegg i overgangen til Peppol (ADR 0037), fordi eFormidling ikkje har det i dag og overgangen ikkje skal vente på nye spesifikasjonar (ADR 0036). Store meldingar blir i staden handterte innanfor Peppol, opptil 1 GB (ADR 0019). Det er eit forsvarleg val for overgangen. Referansemønsteret er likevel retninga på sikt, og ADR 0037 held døra open for det.

### 1.4 Konsekvensar for arkitekturen

Meldingsutveksling skjer i eit mange-til-mange-økosystem der deltakarane har ulike digitale kapabilitetar og ulik modenheit. Når ein skal lage ei fellesløysing for meldingsutveksling, handlar utfordringa like mykje om å stille krav til (eller løfte) den enkelte deltakaren opp på eit nivå der både dei minst og dei mest avanserte verksemdene kan vere med i same økosystemet, som om å finne ut kva teknisk løysing som skal brukast. Det er på dette grunnlaget vi har landa på definisjonen av meldingsutveksling, og vi har identifisert følgjande sentrale element som den valde løysinga må støtte:

- Meldingsutveksling treng **bevis for overlevering** (kven, kva, når) — kjem att i lag 2.
- Meldingsutveksling treng **adressering til ein kapabilitet**, ikkje til ein person eller eit system.
- Meldingsutveksling kan vere ein **dialog** før overleveringa (å finne rett mottakar) — kjem att i lag 3.

---

## Del 2 — Trendar som endrar føresetnadene
Produktgruppestrategien (vedteken 7.12.2023) og mulighetsstudien (januar–juli 2025) peikar begge på EU-initiativ, digitale lommebøker og nye utvekslingsmønster, men tek ikkje stilling til korleis dei påverkar arkitekturen. Studien seier sjølv: «Vi vet i dag for eksempel ikke hvordan innføringen av eIDAS 2.0 forordningen og Digital Lommebok vil kunne påvirke behov og muligheter». Denne rapporten tek difor opp tre trendar som vi no veit meir om, og vurderer korleis dei påverkar meldingsutveksling.

### 2.1 Kunstig intelligens og språkmodellar
> [!note] Scenario, ikkje prognose
> Del 2.1 skildrar moglege effektar. Dei er tekne med fordi dei påverkar kva arkitektur som er robust, ikkje fordi dei er sikre.

Kunstig intelligens (KI) utviklar seg i eit rasande tempo. Endringar som før gjekk i syklusar over fleire år, skjer no i iterasjonar på nokre månader. Dette påverkar samfunnet på mange måtar, men for meldingsutveksling er tre effektar særleg interessante:

**Effekt 1 — fagsystem kan lagast på ein ny måte.** Med agentisk koding kan nye, skreddarsydde fagsystem byggjast og endrast i eit tempo og med ein kvalitet som ikkje var mogleg før – gitt at det er ein kompetent utviklar med domenekunnskap som styrer arbeidet.

- *Scenario:* Det kan utfordre dagens forretningsmodell i sak/arkiv-marknaden: billeg hyllevare per etat/kommune, med inntening på tilpassingar og integrasjonar for kvar enkelt kunde.
- **Konsekvens for meldingsutveksling:** når fleire og meir varierte fagsystem dukkar opp raskare, må grensesnittet mot infrastrukturen vere *dokumentert, stabilt, opent og enkelt*. Det talar for standardar (eDelivery) og mot særnorske integrasjonspunkt eller tilpassingar.
- *Alt i bruk:* Digdir-utkastet tek konsekvensen. Digdir lagar ikkje felles bibliotek for dokumentpakke og kryptering. Leverandørane implementerer etter spesifikasjonen, med den grunngjevinga at KI kan lage implementasjonane når spesifikasjonane er gode (ADR 0025). Spesifikasjonen, ikkje programvara, blir produktet.

**Effekt 2 — agentar kan forhandle.** Før kravde samhandling streng interoperabilitet avtalt på førehand: detaljerte metadata for ruting bak døra, eller streng kapabilitetsregistrering slik at avsendaren sender rett. KI-agentar kan i større grad avklare dette undervegs, inspirert av Model Context Protocol (MCP).

- Føresetnad: agentane forhandlar over sikre liner og **utvekslar ikkje sensitive data**, berre det som trengst for å finne rett mottakar.
- Det flyttar kompleksitet frå førehandsstandardisering til køyretid, og ut av nettverket, nærare partane.

**Effekt 3 — agentar kan utføre.** KI-agentar kan få fullmakt til å utføre aktive handlingar, til dømes delar av sakshandsaminga, på vegner av avsendaren, mottakaren eller begge. Det gir ein heilt annan ytingsprofil enn når menneske er involverte. Meir direkte: ein kan bli sårbar for tilsikta eller utilsikta meldingsmengder som i praksis verkar som tenestenektåtak, og det kan vere vanskeleg å skilje legitime meldingar frå ikkje-legitime.

Det må presiserast at bruk av slik teknologi ikkje fritek partane som kommuniserer, for ansvar. Det trengst nok kontroll til å unngå feilruting, merksemd på sporbarheit, og etterleving av forvaltningslova og arkivlova. Samstundes kan det vere store gevinstar å hente ved å leggje til rette for slik teknologi, både for tryggleik, kvalitet og effektivitet.

**Moglege konsekvensar for meldingsutveksling:**

* Ein kan leggje meir vekt på å leggje til rette for nye og moderne løysingar, og mindre på utfordringane med eldre fagsystem. God dokumentasjon av integrasjon og bruk gjer det lettare å lage lokale adapterar eller utvikle nye fagløysingar.
* Ein treng ein strategi for bruk og handtering av KI-agentar.

### 2.2 Tillitstenester blir allemannseige
eIDAS 2 (forordning (EU) 2024/1183) og forslaget om European Business Wallet (COM(2025) 838) gjer tre ting tilgjengelege for alle på ein ny måte:
- **Digital identitet** for personar og verksemder, gjort enkelt og standardisert tilgjengeleg gjennom digitale lommebøker. For verksemder er dette ei «virtuell» lommebok – tenk på ho som ei skyteneste.
- **Attestasjonar**: verifiserbare fakta om identiteten som kan delast med andre. Attestasjonane kan utferdast av offentlege register (til dømes firmaattest og skatteattest) eller av verksemda sjølv (til dømes ein attest på at ein kontrakt finst). Attestasjonar kan òg brukast til **delegering av mandat** (fullmakt).
- Tillitstenester slik som **tidsstempling, signering og forsegling**.

**EBW og «secure communication channel».** Forslaget til forordning om European Business Wallets (COM(2025) 838) gir kvar lommebok ein eigen sikker kommunikasjonskanal med digital adresse som er tilgjengeleg gjennom ein felles europeisk katalog (European Digital Directory, art. 10). Juridisk er kanalen ei kvalifisert teneste for elektronisk rekommandert levering (QERDS): vedlegget, punkt 11 «Secure Legal Communication Channel», seier at kommisjonen skal «designate one qualified electronic registered delivery service that shall serve as the mandatory secure legal communication channel». Offentlege organ skal etter art. 16 kunne ta imot dokument og sende og motta varsel via lommebøker innan 24 månader etter at forordninga trer i kraft, med overgangsordning for sjølve kanalen til 36 månader.

- **Tidslinja er lang og usikker:** forslaget er ikkje vedteke, finansieringsoversikta reknar med oppstart 2028–2029, og verken eIDAS 2 eller EUBW er tekne inn i EØS-avtalen enno. Den juridiske tidslinja for Noreg er difor uklar.
- **Lag 3 i denne rapporten er tenkt å liggje nær «secure communication channel», men i forkant av reguleringa.** Noreg kan byggje kapabiliteten no og tilpasse han når regelverket er klart (P4).
- **Merk:** i forslaget dekkjer kanalen både bevis med rettsverknad (QERDS) og sikker kommunikasjon mellom lommebøker. Denne rapporten skil bevisst: lag 2 er **ikkje-kvalifisert ERDS**, og kvalifisering blir først aktuelt når regelverket krev det (sjå 4.2).

**Moglege konsekvensar for meldingsutveksling:**

- Autorisasjon kan uttrykkjast som attestasjon («approved supplier», autorisert tenesteleverandør) i staden for token frå ein nasjonal teneste. *(sjå vedlegg B om ADR 0012/0017)*
- Lommebøker kan bli endepunkt for sikker kommunikasjon — ein «reinkarnasjon av integrasjonspunktet».

### 2.3 Internasjonalisering — digitale landegrenser blir bygde ned

Dei mykje omtalte Letta- og Draghi-rapportane om korleis EU kan bli meir konkurransedyktig, set søkjelyset på kor viktig det er at den indre marknaden fungerer smidigare. Fleire tekniske og juridiske barrierar er identifiserte, og EU arbeider no med å fjerne dei. Gjennom EØS-avtalen er Noreg ein del av den indre marknaden og dermed innanfor «problemet». Men når svaret er nye, tverrgåande reguleringar for å etablere og spreie digitale infrastrukturar og løysingar, gir EØS-prosessen oss utfordringar. Døme på konsekvensar:

- EU arbeider aktivt med å **fjerne digitale grenser i den indre marknaden** med regulatoriske verkemiddel, til dømes Interoperable Europe Act (forordning (EU) 2024/903) og eIDAS 2, som har tredd i kraft i EU, og forslaga til forordning om europeiske lommebøker for verksemder (EBW, COM(2025) 838) og ny forordning om offentlege anskaffingar (Public Procurement Act, COM(2026) 590). Anskaffingsforslaget byggjer på eit felles interoperabilitetsnettverk for kommunikasjon i anskaffingsprosessen og krev at plattformene støttar lommebøkene for verksemder. Det er ukjent når desse blir ein del av EØS-avtalen og deretter norsk rett.
- **Europeiske borgarar og verksemder kjem til Noreg med rettar knytte til identiteten og informasjonen sin.** Strategien har allereie «utenlandske personer med tilknytning til Norge» og «nordiske og europeiske virksomheter» som målgrupper, men løysingane er bygde for norske identifikatorar og norske tenester (KRR, Maskinporten, Altinn).
- Norsk digitalisering har hittil vore god på særnorske problem. **Den neste endringsbølgja er å leggje til rette for data- og tillitsdeling på tvers av landegrenser — sikkert og tillitsvekkjande.**
- **EØS-status:** eIDAS 2, EBW og ViDA er ikkje tekne inn i EØS-avtalen enno. Noreg kan likevel førebu seg, og Digdir kan forankre retninga med eigne verkemiddel (digitaliseringsrundskrivet) før regelverket gjeld.

**Moglege konsekvensar for meldingsutveksling:**

* Ein må kunne både ta imot meldingar frå og sende meldingar til europeiske personar og verksemder.
* Ein må følgje med på korleis andre fellesløysingar utviklar seg, for å sikre heilskapleg arkitektur og ansvarsdeling i handteringa av europeiske personar og verksemder.
* Ein må handtere det juridiske gapet mellom norsk og europeisk regulering.

---

## Del 3 — Arkitekturprinsipp
Mulighetsstudien har seks vurderingskriterium for porteføljen (tilgjengelegheit, fleksibilitet, samhandlingseffektivitet, marknadsutnytting, beredskap/tryggleik/tillit, berekraft). Kriteria er gode for å vurdere *porteføljen*. For å velje *arkitektur* trengst prinsipp som seier noko om kopling, ansvar og endring.

### 3.1 Tre sett prinsipp

Rapporten byggjer på desse kjeldene:

| Nivå | Kjelde | Status |
|---|---|---|
| EU | European Interoperability Framework (EIF, 2017) — 12 prinsipp | Referanse for IEA |
| Noreg | Digdir sine overordna arkitekturprinsipp — 7 prinsipp | «obligatoriske for statlig sektor og anbefalte for kommunesektoren» |
| Nettverk | OpenPeppol sine *characteristics* og *principles* | Styrande for Peppol-arkitekturen |

OpenPeppol sine prinsipp er tekne med fordi Peppol-nettverket er eit eksisterande eDelivery- og meldingsutvekslingsnettverk i stor skala, og som har vist at modellen held når nettverket veks.

### 3.2 Dei viktigaste for dette problemområdet

| # | Prinsipp | Kvifor det er viktig her | Forankring |
|---|---|---|---|
| P1 | **Tre lag — stram til per lag** | Meldingsutveksling er ikkje «éin storleik passar alle»: ikkje alle meldingar treng same tryggleik. Krav som gjeld alle, kostar alle. | Peppol: separation of payload and transfer · EIF: proporsjonalitet |
| P2 | **Lausast mogleg kopling mellom avsendar og mottakar** | Avsendaren skal ikkje vere avhengig av å kjenne plattforma, organiseringa eller integrasjonsarkitekturen til mottakaren. «Det viktige for avsendar er at meldinga faktisk kjem fram – ikkje kvar den går via.» | Peppol: loose coupling, dynamic discovery, *connect once – reach all* |
| P3 | **Løys kompleksitet nær kjelda** | Roller, intern ruting og autorisasjonsreglar høyrer til mottakaren. Meldingar går «til døra». | Digdir 2: rett nivå · EIF: subsidiaritet |
| P4 | **Hald dører opne** | Lommebøker, nye protokollar og EU-krav kjem. Vel det som kan endrast utan omkamp. | Peppol: flexible – adaptable · EIF: teknologinøytralitet |
| P5 | **Gjenbruk det som finst** | Nye særløysingar har kosta mykje og fått lita utbreiing (strategien, prioritert område 3). | Digdir 5 · EIF: gjenbruk |
| P6 | **Tillit må vere eksplisitt** | Kven stolar på kven, og kvifor? Offentlege tenester er ikkje automatisk meir til å stole på enn private. | Digdir 7 · Peppol: confidentiality, integrity, authenticity, authorisation |

Prinsippa er ingen fasit, men eit rammeverk for å vurdere og samanlikne alternative løysingar. Dei kan òg brukast til å synleggjere spenningar, til dømes mellom P4 (hald dører opne) og kostnadseffektivitet.

Kvar ADR blir vurdert mot prinsippa i vedlegg B.

---

## Del 4 — Trelagsmodellen

Diskusjonen om meldingsutveksling er samansett. For å gjere han enklare og meir strukturert legg denne rapporten ein modell med tre lag til grunn. Tenk gjerne på han som ei trapp der eigenskapane og kapabilitetane blir strammare for kvart trinn. Laga utelukkar ikkje kvarandre: alle tre vil truleg eksistere side om side over tid.

**Kva kvart lag tilfører.** Alle tre laga er sikre. Skilnaden ligg i kva for tryggleik som er standardisert, og mellom kven. Kvart lag byggjer på laget under og legg til nye eigenskapar. Tabellen brukar dei fire tryggleiksomgrepa i eForvaltningsforskrifta § 4: autentisering, integritet, konfidensialitet og ikkje-benekting.

| | Lag 1 – eDelivery | Lag 2 – ERDS | Lag 3 – ende-til-ende |
|---|---|---|---|
| **Mellom kven** | Tenesteleverandørane (hjørne 2 og 3) | Heile vegen frå avsendar til mottakar, gjennom tenesteleverandørane | Avsendar og mottakar (hjørne 1 og 4) direkte |
| **Autentisering** | Tenesteleverandørane provar kven dei er med Peppol-sertifikat. Avsendar og mottakar er identifiserte med deltakar-ID | I tillegg: avsendar og mottakar er identifiserte i bevisa | I tillegg: avsendaren signerer innhaldet, og mottakaren kontrollerer signaturen |
| **Integritet** | Signert transport mellom hjørne 2 og 3 (AS4) | I tillegg: bevisa dokumenterer kva som vart sendt | I tillegg: innhaldet er signert frå hjørne 1 til hjørne 4 |
| **Konfidensialitet** | Kryptert transport mellom hjørne 2 og 3. Tenesteleverandørane kan sjå innhaldet | Som lag 1 | I tillegg: berre mottakaren kan lese innhaldet |
| **Ikkje-benekting** | Signerte transportkvitteringar mellom hjørne 2 og 3 (AS4) | I tillegg: standardiserte bevis for sending og mottak (ETSI, eIDAS art. 43) | Som lag 2, i tillegg til signaturen på innhaldet |
| **Kva verksemda sjølv må ivareta** | Sikker kopling til eigen tenesteleverandør, og avtale med han | I tillegg: ta vare på og bruke bevisa | I tillegg: nøklar, kryptering og signering i eigne system |

**Eitt felles svar på § 4 i staden for eitt per organ.** Etter eForvaltningsforskrifta § 4 kan kvart forvaltningsorgan stille krav til tryggleikstenester for henvendingar til organet, og organet skal då gjere tilgjengeleg løysingar som oppfyller krava, eller vise til kva for løysingar som kan brukast. I eit felles eDelivery-domene blir mykje av dette standardisert: krava til tenesteleverandørane, ansvarsdelinga mellom dei og kva for tryggleik kvart lag gir, står i Peppol-avtaleverket og i domenekrava til Digdir. Etterlevinga av § 4 blir då eit spørsmål for heile økosystemet, ikkje for kvart organ for seg. Den som er kopla til infrastrukturen, kan i prinsippet ta kontakt med kva offentleg verksemd som helst på ein kjend og sikker måte, utan å setje seg inn i krava til kvar enkelt verksemd. Kvitteringa frå mottakaren (ADR 0022) kan på same måte oppfylle kravet i § 6 om å stadfeste at ei henvending er motteken. Verksemda må framleis avgjere kva for lag ei teneste krev, og ivareta sin del av tryggleiken (siste rad i tabellen). Utviklinga i Europa går same veg: med digitale lommebøker blir tillitstenester allemannseige (2.2), og EBW-forslaget krev at offentlege organ kan ta imot gjennom ein sikker kommunikasjonskanal.

### 4.1 Lag 1 — eDelivery: dør til dør

Grunnmuren i meldingsutveksling er «klassisk» eDelivery: ein postmann som tek imot ein ferdig adressert konvolutt og sørgjer for at han kjem fram til mottakaren han er adressert til. Det gir ein felles infrastruktur for mange-til-mange-kommunikasjon, der avsendar og mottakar ikkje treng å kjenne kvarandre på førehand for å kommunisere digitalt. For å gjere analysen enkel legg vi Peppol-nettverket til grunn (eDelivery er òg ein standard byggjestein i arkitekturen til EU). Poenget er at dette handlar om meir enn teknisk løysing – det handlar like mykje om styrings- og forvaltningsregime.

Den grunnleggjande arkitekturen er den såkalla firehjørnemodellen. Mobiltelefoni er ein god analogi. Alle som har ein mobiltelefon (hjørne 1 og 4), må knyte seg til ein mobiloperatør (hjørne 2 og 3) for å kunne kommunisere med andre. Kvar brukar kan velje eit abonnement som passar eigne behov, både når det gjeld kostnad og funksjonalitet. Samstundes er det nok å kjenne mobilnummeret til den ein vil kontakte, uansett kva operatør mottakaren brukar. I denne analogien er OpenPeppol organet som fastset krava og reglane mobiloperatørane må følgje: teknisk interoperabilitet (AS4), registrering av kven som har ansvaret for kva brukar (SML/SMP), og økonomiske køyrereglar (fri roaming).

eDelivery dør til dør gir altså:

* Dynamisk oppslag av kva tenesteleverandør (hjørne 3) som har ansvaret for ein gitt mottakar (SML/SMP)
* Standardisert kommunikasjon mellom tenesteleverandørar (hjørne 2 og 3) basert på AS4
* PKI som provar at ein er ein godkjend tenesteleverandør («medlemsbevis»)
* Eit standardisert nivå for informasjonstryggleik – i Peppol betyr det ISO 27001-sertifisering innan 1.10.2027

Juridisk blir dette sikra ved at:

* Tenesteleverandøren har kontrakt med kunden sin. Avtalen regulerer ansvarsdelinga og sikringa av kommunikasjonen mellom dei.
* Tenesteleverandøren har kontrakt med OpenPeppol, som bind han til dei felles køyrereglane som er avtalte der.
* Tenesteleverandøren er underlagd lover og reglar som gjeld for tenesta, til dømes eIDAS, GDPR og NIS2.

Moglegheiter for den sentrale forvaltaren av eit domene:

* Godkjenning (akkreditering) av tenesteleverandørar gjennom Peppol-avtaleverket. Her kan ein stille strengare krav enn standardavtalen i Peppol, til dømes eit standardisert API mot brukarane eller bruk av Maskinporten til autentisering.
* Tilrådde standardkontraktar som brukarane kan nytte når dei skal kjøpe inn ein tenesteleverandør, og rettleiing i korleis ein bør forvalte og følgje opp avtalen for å oppnå ønskt kvalitet og tryggleiksnivå.

**Tilgangsstyring: stopp uønskt trafikk tidleg – der tenesta krev det.** I Peppol kan alle deltakarar sende til alle mottakarar som er registrerte for ein prosess. For fleire av dei nasjonale tenestene Digdir forvaltar, er ikkje det godt nok: nokre meldingar skal berre kunne sendast av verksemder med eit bestemt løyve. Digdir har valt at tilgangen i slike tilfelle blir styrt med Maskinporten-token, og at alle ledd kan bruke tokenet: hjørne 2 kan avvise sendinga, hjørne 3 kan nekte å ta imot ho, og hjørne 4 kan nekte å behandle ho (ADR 0012). Det er eit «fail fast»-prinsipp: uønskt trafikk blir stoppa så tidleg som mogleg, ikkje oppdaga etter at meldinga er levert.

Føresetnaden er at kravet heng saman med endepunktet. Det er tenesta – prosessen eller dokumenttypen mottakaren har registrert – som avgjer om det trengst løyve og kva scope som gjeld. Kontrollen skal skje der, ikkje som eit generelt krav om token på alle meldingar i nettverket. Eit blankokrav ville gjere Maskinporten til ein portvaktar for heile lag 1, stengje ute avsendarar som ikkje er knytte til Maskinporten, til dømes utanlandske verksemder (sjå 2.3), og gå imot P1. Hjørne 4 har framleis det siste ordet om kva som blir behandla.

Vurderinga av scope i ADR 0018 er for snever. Dei tre alternativa som er vurderte, delar scopet etter *leveringsveg* (verksemd, Altinn, KS, DPI, helse), og det valde alternativet gir eitt felles eGovernment-scope for alle meldingar til verksemder, Altinn og KS. Dess grovare scopet er, dess nærare kjem ein eit blankokrav, og eit misbrukt token gjeld då alle desse mottakarane. Fleire alternativ burde vore vurderte:

* **Scope per teneste, prosess eller dokumenttype.** Avsendaren veit kva hen sender, slik ADR 0018 sjølv peikar på for DPI og helsemeldingar. Då følgjer kravet tenesta, ikkje leveringsvegen, og argumentet om at tokenet må hentast etter oppslaget fell bort.
* **Kravet kunngjort per endepunkt.** Mottakaren eller tenesta kunngjer i oppslaget (SMP eller SR) om det trengst løyve, og kva scope som gjeld. Prosessar utan slikt krav forblir opne for alle deltakarar.
* **På sikt: attestasjonar i lommebøker.** Eit løyve kan uttrykkjast som ein attestasjon i lommeboka til verksemda, til dømes «godkjend avsendar» eller autorisert tenesteleverandør (sjå 2.2). Han kan utferdast av tenesteeigaren, lever lenger enn eit token, kan trekkjast tilbake og kan brukast over landegrensene. Det er ikkje mogleg i dag, men valet av scope bør ikkje stengje døra for det (P4).

### 4.2 Lag 2 — ERDS: bevis med rettsverknad

Det er éin ting å sende eit brev i posten. Men kva om innhaldet er av ein slik karakter at det kan bli rettstvist om det i etterkant? Eller om du som avsendar må kunne vise at brevet er sendt, for å kunne halde fram med din eigen interne prosess? I postmann-analogien svarar dette til rekommanderte brev med sporing: meldingstenesta kan dokumentere kva som er gjort for å få brevet fram, og at mottakaren har stadfesta at hen har teke imot det.

eIDAS har heimlar som gir ulike grader av rettsverknad når ein brukar slike meldingstenester. Heimlane viser i dag til ETSI-standardane for ERDS (Electronic Registered Delivery Service). Grunntanken er at ein skal ha rettsleg grunnlag for kven som sende, kven som tok imot, kva og når. Det skjer ved at bevis blir lagra når handlingane blir utførte, og gjorde tilgjengelege for sluttbrukarane ved behov.

eIDAS skil mellom to nivå for slike meldingstenester (alt i forordninga frå 2014, som gjeld i Noreg):

* **Kvalifiserte tenester (QERDS)** kan berre leverast av kvalifiserte tilbydarar. Kvalifiseringa skjer etter eIDAS og fører til at tilbydaren blir oppført på tillitslista som kvalifisert tillitstenesteleverandør (QTSP). ETSI EN 319 521 kallar ein slik tilbydar ein QERDSP. Prosessen er kostbar. Meldingar levert gjennom ei QERDS har automatisk rettsverknad både nasjonalt og over landegrensene i EU/EØS. Litt forenkla: ved tvist er det mottakaren som må prove at noko gjekk gale med leveringa.
* **Ikkje-kvalifiserte tenester (ERDS)** kan leverast av alle som følgjer ETSI-arkitekturen for ERDS. Det krevst verken kvalifisering eller løyve på førehand. Tilsynsmyndigheita for eIDAS kan likevel føre etterhandstilsyn med tilbydaren for å kontrollere at tenesta oppfyller lovkrava, og kan gripe inn om ho ikkje gjer det. Meldingar sende gjennom ei ERDS kan ha rettsverknad. Ved tvist er det opp til avsendaren å bruke bevisa i infrastrukturen til å dokumentere at meldinga er levert.

Lag 2 i den føreslegne trelagsmodellen er tenkt å gi:

- **Laget er ikkje-kvalifisert ERDS — ikkje QERDS.** Valet er bevisst:
  - *Kostnad:* kvalifisering krev samsvarsvurdering, tilsyn og oppføring på tillitslista. Det er dyrt for tenesteleverandørane og dermed for brukarane.
  - *Marknad:* det finst, så vidt vi kjenner til, ingen kvalifiserte tilbydarar av ERDS (QERDSP) i Noreg. Til samanlikning har Noreg rundt 60 OpenPeppol-medlemmer, dei fleste tenesteleverandørar.
  - *Effekt:* ERDS kombinert med sterk digital identitet (EUBW-identitet og attestasjonar) gir truleg mykje av den same tilliten som kvalifisering — utan kostnaden.
  - *Regelverk:* eIDAS 2 gjeld ikkje i Noreg enno. eIDAS-forordninga frå 2014 er gjennomført i norsk rett, og ho seier at bevis frå ei ikkje-kvalifisert ERDS ikkje skal avvisast som prov berre fordi det er elektronisk eller ikkje kvalifisert (art. 43 nr. 1). Kvalifisert nivå gir i tillegg presumsjon for integritet, sending og mottak (art. 43 nr. 2).
- **Prinsipp: ikkje gå i retning QERDS før ein må.** Arkitekturen skal gjere det mogleg å løfte lag 2 til kvalifisert nivå seinare (P4), men kvalifisering blir først aktuelt når regelverk (t.d. EBW-kanalen) krev det.
- Svarer direkte på stafettpinnen: *når* og *til kven* ansvaret vart overlevert.
- Peppol har i dag transportkvitteringar (AS4) og Peppol MLS (Message Level Status), men ikkje ERDS-bevis. Det er likevel mogleg å stille krav til tenesteleverandørane gjennom avtaleverket, slik at gapet blir dekt.
- Digdir-utkastet gjer transportstatusane til ansvaret til aksesspunktet, og lèt aksesspunkt og kunde avtale om aksesspunktet skal tilby ERDS-bevis (ADR 0023). Kvitteringar frå mottakaren blir eigne Peppol-meldingar (ADR 0022). Det er ei rett ansvarsdeling: transporten er ansvaret til postmannen, kvitteringa frå mottakaren viser at stafettpinnen er teken over. Å krevje ERDS-bevis gjennom avtaleverket er eit seinare steg (5.6), ikkje eit avvik frå ADR 0023.

**Kva ERDS tilfører utover eDelivery.** eDelivery har alt mekanismar for ikkje-benekting: tenesteleverandørane signerer meldingane og kvitteringane seg imellom (AS4). Men kvitteringane dokumenterer berre transporten mellom hjørne 2 og 3, og dei blir verande hos tenesteleverandørane. ERDS styrkjer det juridiske grunnlaget i den same infrastrukturen. Bevisa dekkjer heile vegen frå avsendaren leverer meldinga til mottakaren har fått ho, dei følgjer ein felles europeisk standard (ETSI), og dei er tilgjengelege for avsendaren og mottakaren. Med ikkje-kvalifisert ERDS er dette ei styrking av den tekniske dokumentasjonen, ikkje kvalifisert bevisverdi (sjå over). Nasjonalt kan mykje av det same sikrast gjennom avtaleverket og norsk rett. Den største meirverdien kjem difor over landegrensene, der eit felles bevisformat og felles reglar i eIDAS gjer at bevisa kan brukast utan nasjonale særavtalar (2.3). Kva for meldingar som treng bevis, står under.

**Treng ein krav i forskrift?** Det er drøfta å ta inn krav om ERDS i eForvaltningsforskrifta. Før det bør ein avklare kva eIDAS alt gir:

- eIDAS (2014) gjeld som norsk lov gjennom lov om elektroniske tillitstenester (2018). Rettsverknaden av ERDS-bevis (art. 43) og krava til tilbydarane følgjer difor alt av eIDAS, og treng ikkje gjentakast i ei forskrift.
- eIDAS seier derimot ikkje *når* forvaltninga skal bruke rekommandert sending. Det er eit nasjonalt spørsmål, og det er her ei forskrift eventuelt kan gjere ein skilnad – til dømes ved å krevje bevis for bestemte meldingstypar.

- Ei forskrift bør ikkje binde nivået (kvalifisert eller ikkje-kvalifisert) tettare enn nødvendig. EBW-forslaget (art. 16) vil krevje at offentlege organ kan ta imot gjennom QERDS-kanalen når det blir teke inn i EØS-avtalen, og nasjonale krav bør kunne leve side om side med det.

**Når trengst bevis med rettsverknad?** Krav om rekommandert levering bør avgrensast til formelle avgjerder som avgjer eller endrar rettsstillinga til mottakaren, eller som set i gang lovbestemte fristar for betaling eller klage – til dømes varsel om bokettersyn, bindande skattefastsetjingar og tvangskraftige krav. Transaksjonelle meldingar med store volum, som strukturert e-faktura og digital rapportering etter ViDA (Digital Reporting Requirements) over firehjørnenettverk som Peppol, er erklærande og informative. Dei høyrer heime på lag 1. Å krevje rekommandert levering for rutinemessig rapportering, reine informasjonsmeldingar eller førebuande meldingar gir unødvendige administrative og tekniske kostnader (P1: stram til per lag).

Eit eventuelt forskriftskrav kan knytast til ein kategori som alt finst i eForvaltningsforskrifta. Reservasjonsretten i § 9 gjeld enkeltvedtak, førehandsvarsel etter forvaltningslova § 16 og «andre meldinger som har betydning for vedkommendes rettsstilling eller for behandlingen av saken». Det er nettopp dei meldingane der bevis for levering har verdi.

### 4.3 Lag 3 — ende-til-ende: hjørne 1 og hjørne 4

Enkelte meldingar inneheld særs sensitiv informasjon, til dømes helseopplysningar, som berre den identifiserte mottakaren skal kunne opne. I postmann-analogien er dette eit brev som ikkje berre blir sendt rekommandert med sporing, men som i tillegg ligg i ei veske med kodelås – og berre den oppgitte mottakaren har koden.

Teknisk blir dette løyst med kryptering. Litt forenkla deler mottakaren ein offentleg nøkkel, som avsendaren brukar til å sikre innhaldet slik at berre den som har den tilhøyrande private nøkkelen, kan opne det. I motsetnad til i lag 1 og 2 må avsendaren i lag 3 difor kjenne tekniske detaljar om mottakaren. Både avsendaren og mottakaren må ha den tekniske kapabiliteten som trengst for å lage, sikre, opne og forstå innhaldet som blir overlevert. Sjølve overleveringa mellom partane kan framleis gå over lag 1 eller 2.

Erfaringa viser at dette laget gir to konkrete utfordringar:

* Utvikling, drift og forvaltning av komponenten som krypterer og dekrypterer, er teknisk komplisert og krevjande.
* Feilsøking er komplisert og involverer fleire partar. Feilen blir ofte opplevd som at meldinga «ikkje kjem fram», men årsaka kan like gjerne vere at meldinga er for stor, at innhaldet ikkje er gyldig, eller at mottakaren ikkje kan dekryptere ho.

Utfordringane kjem av det enkle faktum at kryptering og dekryptering må skje heilt ute hos sluttbrukarane av løysinga om sikringa skal vere ekte ende-til-ende. Det er ein evig balansegang i kva «sikker» eigentleg betyr – tryggleik er meir enn konfidensialitet. Løysinga må vere robust nok til at partane stolar på henne.

Feilsøking av sjølve transporten er uavhengig av kryptering. Men når innhaldet er kryptert, kan ingen mellomledd sjå eller kontrollere det. Feil i innhaldet blir då først oppdaga hos mottakaren, og må meldast tilbake til avsendaren, til dømes gjennom kvitteringar frå mottakaren (ADR 0022). Det er same mønster som i overgangen til strukturerte data (5.5): meir av ansvaret blir skuva ut til nodane i nettverket, og det stiller krav til kompetanse hos avsendar og mottakar.

Lag 3 handlar heller ikkje berre om konfidensialitet. Når avsendaren signerer innhaldet og mottakaren kontrollerer signaturen, gir laget òg integritet og autentisitet frå ende til ende. Mottakaren kan sjølv kontrollere kven innhaldet kjem frå, og at det ikkje er endra undervegs, utan å måtte stole på mellomledda. Digdir-utkastet legg opp til dette med eit signert meldingshovud og ei signert dokumentpakke som mottakaren kontrollerer etter dekryptering (ADR 0005, 0027).

Oppsummert:

- **Prisen for ekte ende-til-ende** er at kapabiliteten må finnast hos både avsendar og mottakar – ikkje berre nøklar, men òg innhald og pakking. Aksesspunktet blir rein transport.
- Ein må alltid seie **kvar ende-til-ende sluttar**: fagsystem, verksemd, plattform (Altinn, KS, NHN, postkasseleverandør) eller lommebok.
- **Kryptering etter tenestetype no, kapabilitet på sikt.** I Digdir-utkastet avgjer prosessen eller dokumenttypen om ei melding blir kryptert. Ein eigen kapabilitet for ende-til-ende i SMP er ikkje valt, fordi behovet ikkje finst i dag, men han må vurderast på nytt om fleire typar ende-til-ende-kryptering blir aktuelle (ADR 0026). Det er døra lag 3 og lommebøker treng (sjå 4.4, der det òg er skildra eit enklare alternativ: ei standardisert utviding av prosess-ID-en for krypterte variantar).
- **Dialog i staden for melding.** Moderne protokollar som IETF MLS (Messaging Layer Security, RFC 9420) og Wallet Messaging Protocol (WMP, uavhengig utkast) gjer det mogleg å føre ein sikker dialog — ikkje berre sende ei melding. WMP har utvidingar for ERDS-bevis og eDelivery/AS4.

### 4.4 Dynamisk oppslag – nøkkelfunksjonen som gir fleksibilitet

SML/SMP-mønsteret gjer avsendar og mottakar uavhengige av kvarandre. Mottakaren kunngjer kva hen støttar, og det er opp til avsendaren å velje kva kapabilitetar hen tek i bruk. Utfordringa med SML/SMP-arkitekturen er todelt:

* Han føreset at éin SMP har heile biletet. Ein organisasjon kan berre vere registrert i éin SMP, men kan bruke fleire aksesspunkt – til dømes knytte til ulike fagsystem – og desse kan høyre til andre tenesteleverandørar enn den som driv SMP-en. Ingen regel krev at SMP-leverandøren tek imot og publiserer kapabilitetar for aksesspunkt hos andre leverandørar.
* Han føreset at avsendaren veit kva identifikator meldinga skal sendast til. Organisasjonar er samansette i seg sjølve, og enkelte offentlege tenester blir leverte gjennom felles organisasjonar som går på tvers, til dømes interkommunale samarbeid.

**Laga kan kunngjerast per prosess.** Fordi mottakaren sjølv kunngjer kva hen støttar, kan same prosess tilbydast på fleire lag. Ein mottakar kan til dømes ta imot ein prosess både med og utan ende-til-ende-kryptering, og ein annan kan velje å berre ta imot den krypterte varianten. Då kan overgangen skje gradvis, éin prosess og éin mottakar om gongen, utan at alle må oppgradere samstundes (P4). Ein enkel måte å gjere dette på er ei standardisert utviding av prosess-ID-en for den krypterte varianten, som kan brukast på alle prosessar der det er relevant. Det gir éin regel som er lett å forstå og implementere, og krev ingen ny funksjon i SMP. Same mønster er alt brukt for taushetsbelagde meldingar (ADR 0011).

**Døme: modellen kan realiserast.** Referanseimplementasjonen [webuild-smp](https://github.com/kjorlaug/webuild-smp), utvikla av rådgjevaren i WE BUILD, viser at oppslaget for alle tre laga kan publiserast i éi og same SMP 2.0- og BDXL-teneste:

- **Lag 1:** endepunkt per dokumenttype og prosess, som i Peppol i dag.
- **Lag 2:** ERDS-metadata per endepunkt (ETSI EN 319 522-3), som ei utviding av SMP 2.0.
- **Lag 3 og lommebok:** OID4VC-endepunkta til ei lommebok for verksemder, publiserte som eigne tenester. Identifikatorane er førebels plasshaldarar.

Tenesta køyrer som pilot, har ingen Peppol-avhengnader og er testa med ein standard SMP-klient. Ho viser at *oppdaging og kunngjering* av kapabilitetar på alle tre laga kan gjerast i praksis. Ho implementerer ikkje sjølve ERDS-bevisa eller krypteringa ende-til-ende.

#### Når hjørne 3 og 4 er éin og same
I fleire tilfelle er hjørne 3 og 4 slått saman i ei plattform som tek imot på vegner av mange: Altinn for verksemder utan eiga løysing for ende-til-ende-kryptering, KS for kommunane og Norsk helsenett for helsesektoren. Plattformene gjer det mogleg for mange mottakarar å vere med utan å byggje noko sjølve, og det er ein styrke. Problemet oppstår når plattforma blir brukt som standard mottak, utan at mottakaren har valt det, og når valet blir teke i eit sentralt oppslag i staden for å vere synleg i SMP:

- **Ende-til-ende sluttar i plattforma** utan at det går fram av oppslaget (sjå 4.3).
- **Ansvaret blir uklart.** Plattforma tek over stafettpinnen for ein mottakar som ikkje har gjort avtale om det.
- **Avsendaren blir avhengig av eit sentralt oppslag** (SR) som kjenner reglane for kven som tek imot på vegner av kven. Det strir mot P2.
- **Mottakarane får lite insentiv** til å byggje eigen kapabilitet, fordi reserven alltid finst.

SR skjuler denne kompleksiteten for avsendaren. Det er ein fordel i overgangen, men det løyser ikkje problemet. Det flyttar det berre. Retninga bør vere å skyve kompleksiteten dit han høyrer heime (P3):

- **Plattforma blir eit synleg og aktivt val.** Ein mottakar som brukar Altinn, KS eller NHN, er registrert i SMP med plattforma som endepunkt, på same måte som med ein annan tenesteleverandør. Då gir eit vanleg oppslag i Peppol rett svar, og det går fram kvar ende-til-ende sluttar.
- **Plattforma handterer den finkorna adresseringa.** Plattforma rutar vidare ut frå det som ligg i den innkomne meldinga. For helse betyr det at NHN finn rett mottakar ut frå HER-id eller fødselsnummer. Utkastet går alt i denne retninga (ADR 0029).
- **SR blir eit overgangsverktøy.** Når valet av plattform er synleg i SMP, trengst det ikkje lenger eit sentralt oppslag for å finne leveringsvegen. ADR 0002 opnar alt for at SR ikkje er eit krav.

#### Ein idé: agentar som finn rett mottakar
*Hypotetisk døme — kan bytast ut.*

**Bekymringsmelding til barnevernet.** Bufdir tilrår «digital bekymringsmelding for sikker innmelding til barnevernstjenesten». I dag må meldaren i praksis sjølv velje mottakar, altså barnevernstenesta i kommunen der barnet bur. Det føreset at meldaren veit kvar barnet bur, og kven som har ansvaret der. Ofte kjenner meldaren berre delar av biletet: kva skule eller barnehage barnet går i, at familien nyleg har flytta, eller kvar barnet pleier å vere. Ansvaret kan liggje hos eit interkommunalt samarbeid eller ein bydel, og organiseringa endrar seg over tid.

Ein mogleg framtidig flyt:
1. Meldaren oppgir det hen veit. Agenten til tenesta stiller oppfølgingsspørsmål ved behov og opprettar ein sikker kanal mot agentar hos aktuelle mottakarar.
2. Agentane forhandlar med **reinska data**, til dømes stad og sakstype, aldri innhaldet i meldinga.
3. Kvar mottakar svarar ut frå eiga organisering. Den som har ansvaret, svarar med eit konkret endepunkt og ein nøkkel.
4. Meldinga blir send ende-til-ende-kryptert direkte til rett mottakar, med bevis for overlevering (lag 2) og kvittering til meldaren.

Dette er P2 og P3 i praksis: kompleksiteten blir løyst hos mottakaren, og kunnskapen om korleis kommunen er organisert, ligg der han høyrer heime. Stafettpinnen kjem fram sjølv om løparen ikkje veit kven som står klar.

Same mønster kan brukast der avsendaren ikkje kjenner organiseringa av offentleg sektor. Ei verksemd i privat sektor kan få hjelp til å finne rett mottakar ut frå teksten i brevet, og ei verksemd som sender ut ei sak, kan få hjelp til å finne høyringsinstansar og aktørar i randsona som i dag ikkje blir varsla.

### 4.5 Kven eig kva lag?

| Lag | Kven eig | Kva Digdir kan gjere no |
|---|---|---|
| 1 | OpenPeppol (globalt), DFØ (nasjonalt), Digdir (eGovernment-domenet) | Bruke dei lovlege dørene: domenekrav, PASR, lokale utvidingar |
| 2 | Peppol (ERDS-profil) og eIDAS — kvalifisert nivå først når det krevst | Definere kva bevis forvaltninga treng; krevje ikkje-kvalifisert ERDS; følgje ERDS-arbeidet |
| 3 | Partane og plattformene | Profil for ende-til-ende, nøkkeldistribusjon, attestasjonar |

Kvantesikring (PQC) er eit døme: lag 3 kan Digdir løyse sjølv (ADR 0016), medan lag 1 og 2 må løysast av Peppol som heilskap.

---

## Del 5 — Frå arkitektur til løysing: tilrådingar

### 5.1 Utgangspunktet: Digdir sitt arbeid

Denne rapporten byggjer vidare på arbeidet Digdir har gjort sidan førre rapport, mulighetsstudien *Meldinger og muligheter* (2025). Den tilrådde seks felles tiltak:

* Revidere og innføre felles avtaleverk og bruksvilkår på tvers av porteføljen
* Implementering av Dialogporten
* Konsolidere Altinn Formidling med Altinn Melding
* Fase ut eFormidling med integrasjonspunkt, og erstatte med aksesspunkter basert på eDelivery-rammeverket (PEPPOL eGovernment)
* Integrere Altinn Melding og Dialogporten med Peppol eDelivery aksesspunkt
* Etablere ett samlet produkt – «Digdir Melding»

Gjennom arbeidsutkastet *eFormidling til Peppol* har Digdir konkretisert ein løysingsarkitektur som følgjer opp tiltaket om å «fase ut eFormidling med integrasjonspunkt» og erstatte det med eDelivery-rammeverket i Peppol (Peppol eGovernment), og om å integrere Altinn Melding med det same rammeverket.

Kort oppsummert har utfordringa med eFormidling vore at kompleksiteten er skjult for sluttbrukaren, men framleis finst i økosystemet: integrasjonspunktet har halde ved like direkte integrasjonar mot dei ulike meldingskanalane hos kvar enkelt deltakar. Arkitekturen var alltid meint som ein overgangsarkitektur. Grepet som blir gjort no, går i retning av ein ønskt overordna arkitektur med lausare kopling. I staden for at kvart integrasjonspunkt skal handtere all kompleksitet, snur ein det på hovudet: kvar aktør koplar seg til sjølv og eksponerer sine eigne mottakskapabilitetar.

Arbeidsutkastet brukar arkitekturavgjerder (Architecture Decision Records, ADR) som metode for å identifisere, greie ut og velje konkrete løysingar på arkitektoniske nøkkelpunkt. Denne rapporten byggjer vidare på arbeidet ved å vurdere ADR-ane mot dei relevante prinsippa (del 3) og trelagsmodellen (del 4). Dei konkrete tilrådingane for kvar ADR står i vedlegg B. Vurderinga byggjer på versjonen av utkastet frå 30.11.2026, med ADR 0001–0037. Fleire av tilrådingane frå rådgjevaren er alt følgde opp i utkastet, mellom anna om nøkkeldistribusjon, finkorna adressering og taushetsbelagde meldingar.

### 5.2 Alternativ som er vurderte
Målarkitekturen med tre lag kan realiserast på fleire måtar. Desse alternativa er vurderte:

A. **Vidareføre eFormidling med integrasjonspunkt.** Dette er dagens modell, og han kan vidareførast. Digdir har utvikla og forvalta integrasjonspunktet, og det finst ein stor installert base. Integrasjonspunktet er «heimen» til verksemdssertifikatet til organisasjonen, og tilbyr eit standardisert API for både å sende og ta imot meldingar. Utfordringa er at integrasjonspunktet blir ei «sovepute»: nødvendige endringar i fagløysingane blir ikkje gjennomførte. Ein held òg fram med å støtte dagens kompleksitet i landskapet, og dermed blir han halden ved like.

B. **Altinn som sentral formidlar.** Altinn er ei nasjonal plattform utvikla av og for forvaltninga. Gjenbruk av Altinn har ei openberr fordel, sidan det alt er investert store ressursar i plattforma. Samstundes gjer dette opphavet det vanskeleg å skalere ut over løysingar der ein offentleg etat er involvert. For privat næringsliv blir det ein hemsko om dei vil gjenbruke meldingsutvekslinga mellom verksemder (B2B). Det er òg uklart om Altinn vil bli utvida til å støtte kommunikasjon til og frå utanlandske verksemder.

C. **Generisk eDelivery/AS4 utan Peppol.** eDelivery er ein standard byggjekloss frå EU-kommisjonen, og ein kunne tenkje seg eit eige økosystem basert på han. Utfordringa er først og fremst at meldingsutveksling treng meir enn teknisk kontakt for å skape verdi. Styringsregime, felles forståing av innhaldet som blir utveksla, og eit tillitsrammeverk er alle viktige for å oppnå den ønskte nettverkseffekten.

D. **Peppol eGovernment.** Peppol eGovernment finst alt i dag og formidlar meldingar til digitale postkassar for innbyggjarar. Som eit lokalt domene under OpenPeppol-paraplyen arvar det styrings- og forvaltningsregimet derifrå. Det er òg ein del av utfordringa. Så lenge eGovernment er eit nasjonalt domene, har ein god kontroll over utviklinga. Skal eGovernment utvidast til internasjonal meldingsutveksling, er prisen at ein må gi frå seg noko kontroll.

E. **Lommebok-/QERDS-kanal (EBW).** EU satsar stort på å byggje ned dei digitale landegrensene, og eitt alternativ er å vente på denne utviklinga og dra direkte nytte av ho. Utfordringa er at Noreg ikkje er EU-medlem, og den regulatoriske sida av alternativet vil, slik EØS-avtalen fungerer, ta tid. Det er òg ein reell risiko for at den norske marknaden får vesentleg konkurranse frå europeiske aktørar som innan den tid har lang røynsle med slike infrastrukturar.

F. **Hybrid D + E.** Dette alternativet kombinerer det ein har, med det ein ventar kjem med den sikre kommunikasjonskanalen i EBW («secure communication channel»), for å få det beste frå begge. Det er ikkje utan risiko, sidan ein del tekniske detaljar er uavklarte. Men med disiplin i bruken av arkitekturprinsippa (del 3) blir konsekvensane av endringar mindre, og risikoen skal då vere handterbar.

| Alternativ | Kort | Styrke | Svakheit | Prinsipp |
|---|---|---|---|---|
| A. Vidareføre eFormidling med integrasjonspunkt | Dagens modell | Kjend, fungerer, støttar ende-til-ende mellom integrasjonspunkt | Særnorsk, Digdir ansvarleg for all programvare | Svak på P1, P2, P3 og P6 |
| B. Altinn som sentral formidlar for alle | Éin hub | Enkel styring, sterk kontroll | Sentral avhengnad (single point of failure), berre nasjonal, statsstøtte/anskaffing for kommunar | Bryt P2 (kopling til éin plattform), svak på P1, P3 og P4 |
| C. Generisk eDelivery/AS4 utan Peppol | Eige nasjonalt nettverk etter EU-standard | Full nasjonal kontroll | Må byggje PKI, avtaleverk og governance sjølv; ingen nettverkseffekt | Bryt P5 |
| D. Peppol eGovernment (tilrådd) | Peppol for lag 1, ikkje-kvalifisert ERDS for lag 2, profil for lag 3 | Finst, skalerer, grensekryssande, marknad med rundt 60 norske aktørar | Avhengnad av OpenPeppol-governance; lag 2 manglar i dag | Støttar P1–P5 |
| E. Lommebok-/QERDS-kanal (EBW) | Vente på EU-kanalen | Rettsverknad, EU-brei | Ikkje vedteke, ikkje i EØS, tidleg 2028+; krev QERDS, som ingen tilbyr i Noreg i dag | P4 og P6 på sikt, ikkje no |
| F. Hybrid D + E | Peppol no, lag 3 i retning EBW | Kombinerer det som finst med det som kjem | Krev disiplin på prinsippa | Støttar P1–P6 |

**Tilråding:** Byggje vidare på arbeidet som er starta, alternativ D, med alternativ F som visjon og retning. Dersom det kjem reelle krav om ende-til-ende-kryptering, kan F framskundast.

### 5.3 Kvifor Peppol eGoverment

**Direkte argument**

- **Lag 1 finst og fungerer i skala:** 1195 verksemder er knytte til Peppol eGovernment, 795 av dei offentlege (2025); DPI går over Peppol og har 1009 offentlege avsendarverksemder (*Meldinger og muligheter*, tabell 2). Noreg er nest største jurisdiksjon i heile Peppol-nettverket (14,6 mill. mottekne dokument i april 2026, OpenPeppol). Til samanlikning hadde 204 verksemder teke i bruk eFormidling per 1.1.2026, og det vart sendt over 10,6 millionar forsendingar i 2025 («Høring – forslag til endringer i eForvaltningsforskriften», Digitaliserings- og forvaltningsdepartementet 2.9.2026, høyringsnotatet pkt. 3.8). Tala gjeld ulike populasjonar og kan ikkje leggjast saman.
- **Open standard (eDelivery/AS4), fleire leverandørar, inga sentral hub** — P2, P4, P5.
- **Grensekryssande frå dag éin** — svarer på del 2.3.
- Noreg har forplikta seg til auka bruk av eDelivery (jf. studien).

**Indirekte argument**

- Peppol krev **kapabilitetsadressering og laus kopling**; det tvingar fram gode val (P2, P3) som òg gjer det lettare å byte teknologi seinare.
- Peppol sitt avtaleverk gir ein **modell for tillit mellom kommersielle aktørar** som eGovernment elles måtte byggje sjølv.
- **Valet kan reverserast — og det gjer det tryggare.** Dersom prinsippa blir følgde (kapabilitetsadressering, laus kopling, ende-til-ende uavhengig av transport), kan transportlaget bytast utan at avsendarar og mottakarar må byggje om. At oppslaget for alle tre laga kan realiserast utan Peppol-avhengnader (sjå døme i 4.4), underbyggjer dette. Det er eit argument *for* Peppol, ikkje mot: risikoen ved å velje Peppol er avgrensa og kjend.

### 5.4 Digdir si rolle: frå løysingsbyggjar til orkestrator

Digdir ber i dag mykje av kompleksiteten i meldingsutvekslinga på vegner av andre. Døme:

- Service Registry (SR) som fasade på SML/SMP, HER-registeret og KRR
- digital postkasse til innbyggjar
- Altinn som reserve når mottakaren ikkje kan ta imot ende-til-ende-kryptert
- adapter mot Norsk helsenett

Det har gjort det enkelt for avsendarane, men Digdir ber kostnaden og risikoen, og koplinga mellom partane blir tett (P2, P3). Det er rom for forenkling, men kvar forenkling flyttar arbeid til nokon andre. Spørsmålet er kven som skal bere kompleksiteten:

| Alternativ | Kva det inneber | For | Mot |
|---|---|---|---|
| Meldingsutveksling tek alt | Digdir held fram med fasadar, reservar og adapterar for alle | Enkelt for avsendarane; ingen krav til andre | Digdir ber kostnad og risiko; tett kopling |
| Forenkle Digdir sine eigne løysingar | Rydde i det Digdir sjølv eig, til dømes SR, KRR-oppslaget og Altinn-reserven | Innanfor Digdir sin kontroll | Brukarane av løysingane må tilpasse seg |
| Krevje endringar hos andre | Plattformer som NHN og KS tilpassar seg Peppol-modellen sjølve | Kompleksiteten blir løyst nær kjelda (P3) | Krev avtalar og tid; avheng av prioriteringane til andre |

**Framlegg: Digdir som orkestrator.** Digdir bør i større grad samordne, motivere og leggje til rette for overgangen i økosystemet, i staden for å eige all kompleksitet og byggje alle komponentane sjølv. Regelverket opnar for dette: forslaget til ny § 36 i eForvaltningsforskrifta skal gjere tydeleg at Digdir har ansvar for å «drifte, forvalte eller på annen måte stille til rådighet» dei digitale fellesløysingane («Høring – forslag til endringer i eForvaltningsforskriften», Digitaliserings- og forvaltningsdepartementet 2.9.2026). Digdir kan altså sørgje for at funksjonen finst, utan sjølv å drifte alt. Det betyr ikkje at Digdir sleppar taket med ein gong:

- **Ber kompleksiteten i ein overgangsperiode – med ein plan for å flytte han.** Svaret kan vere ulikt for kvar komponent. For kvar av dei bør det vere klart kven som tek over, og i kva takt. Plattformer som tek imot på vegner av mottakarar som ikkje har valt det, er eit døme på kompleksitet som bør flyttast (sjå 4.4).
- **Forenklar integrasjonspunktet, utan nødvendigvis å fjerne det.** Skil mellom *rolla* integrasjonspunktet har i dag og *kapabilitetane* det gir. For kvar kapabilitet kan ein spørje om ho skal
  - *flyttast* (til dømes til aksesspunktet, hjørne 2, jf. ADR 0013),
  - *standardiserast* (til dømes i ein profil for lag 3), eller
  - *tilbydast enklare* (til dømes som eksempelkode eller referansemønster).

  Utkastet har alt teke fleire steg i denne retninga: SR blir ikkje eit krav for avsendarar med enkle behov (ADR 0002, foreslått), adapteren mot Norsk helsenett blir eigd av NHN, Digdir lagar spesifikasjonar i staden for felles bibliotek (ADR 0025), og eitt referanse-API blir spesifisert av Digdir og tilbode av aksesspunkta (ADR 0013).
- **Brukar styring for å heve tillit og kvalitet – utan å låse marknaden.** Styringa kan leggjast på fleire nivå, og nivåa kan kombinerast:

| Nivå | Verkemiddel | Kven avgjer |
|---|---|---|
| Grunnmur | Peppol-avtaleverket, ISO 27001 for tenesteleverandørar frå 1.10.2027 | OpenPeppol |
| Nasjonale krav | Krav i avtaleverket for norske tenesteleverandørar (PASR) | DFØ som Peppol-myndigheit |
| Godkjenning | Akkreditering av tenesteleverandørar for eGovernment, til dømes standardisert API og Maskinporten | Digdir |
| Forankring | Krav i eForvaltningsforskrifta eller digitaliseringsrundskrivet (sjå 4.2 om ERDS) | Departementet |
| Eiga drift | Digdir anskaffar eller driftar aksesspunkt sjølv | Digdir |

Framlegget er å liggje i mellomrommet: grunnmuren og nasjonale krav for alle, og godkjenning der tenesta krev det. Eiga drift gjer Digdir til marknadsaktør og bør vere unntaket.

- **Ber mindre sensitive data sjølv.** Høyringsnotatet grunngir at Digdir kan behandle særlege kategoriar personopplysningar (personvernforordninga art. 9), til dømes helseopplysningar, med at fellesløysingane dekkjer «samhandling på tvers av virksomheter», og nemner lagring av meldingar i Altinn-innboksen. *Rådgjevar si vurdering:* når innhaldet er kryptert ende-til-ende (lag 3) og Digdir berre ber konvolutten, behandlar Digdir færre slike opplysningar. Det reduserer både personvernrisikoen og behovet for vide behandlingsgrunnlag.
- **Skaper insentiv der marknaden ikkje gjer det sjølv.** Fleire etablerte aktørar har lita økonomisk motivasjon til å endre dagens modell. Tekniske argument åleine flyttar ikkje forvaltninga. Det trengst samordning, pilotar og ei tydeleg retning, og aktiv deltaking frå nærliggjande sektorar og tunge aktørar.

### 5.5 Migreringsstrategi: to spor

Overgangen til Peppol eGovernment er både ei teknisk migrering og ein del av ein større digital transformasjon. Dei to spora har ulik takt og ulike verkemiddel, og bør haldast frå kvarandre.

**Spor 1 – teknisk migrering: ny transport, same innhald.** Første steg er å flytte dagens meldingar over på Peppol utan å endre innhaldet. Arkivmeldinga blir brukt som meldingsformat frå starten (ADR 0036), slik at fagsystema berre treng å endre transporten. Overgangen kan skje gradvis, med bru i integrasjonspunktet, parallelle løp og ein fast sluttdato (ADR 0030–0034). Dette sporet er avgrensa i tid, og Digdir kan styre det.

**Spor 2 – digital transformasjon: frå dokument til strukturerte data.** Arkivmeldinga er i hovudsak ein digital konvolutt rundt dokument. Målet på sikt er meldingar der innhaldet er strukturert, slik at mottakaren kan behandle det automatisk, og der store datamengder blir delte i staden for sende (1.3). Den overgangen kan ikkje vedtakast sentralt. Han må vekse fram i fellesskap mellom dei som sender og tek imot meldingar innanfor eit fagområde, fordi det er dei som veit kva informasjon som trengst. Digdir si rolle er å vere vertskap og orkestrator for desse fellesskapa (5.4): leggje til rette for at nye dokumenttypar blir utvikla og forvalta i fellesskap, tilby testverktøy, og skape insentiv der marknaden ikkje gjer det sjølv. KI gjer det billegare å byggje om fagsystema (2.1), og kan dermed senke terskelen for å ta steget.

Faktura er eit godt døme. Overgangen frå ein digitalisert papirblankett (PDF) til strukturert e-faktura gir meir korrekte data, gjer automatisk behandling mogleg og aukar gjenbruken av dataa, til dømes til rapportering av meirverdiavgift (sjå ViDA i vedlegg C). Same gevinst kan hentast ut for andre meldingar som i dag blir sende som dokument.

**Kvifor skiljet verkar.** Fordi Peppol skil transport frå innhald, kan innhaldet utviklast utan at transporten må endrast. Ein ny, strukturert dokumenttype kan kunngjerast i SMP ved sida av arkivmeldinga. Mottakaren seier kva hen støttar, og avsendaren vel det beste formatet begge kan bruke. Overgangen kan dermed skje éin dokumenttype og éin mottakar om gongen, på same måte som for krypterte prosessar (4.4). Når eit nytt format er godt nok utbreidd, kan arkivmeldinga fasast ut for det aktuelle området.

| Prinsipp | Korleis det verkar |
|---|---|
| P1 Tre lag | Transport og innhald blir skilde (separation of payload and transfer), så innhaldet kan utviklast uavhengig av transporten |
| P2 Laus kopling | Formata kan leve side om side og blir valde gjennom oppslaget, utan at nokon må byte samstundes |
| P3 Kompleksitet nær kjelda | Fagfellesskapa eig innhaldet, fordi kunnskapen om kva som trengst, ligg der |
| P4 Hald dører opne | Arkivmeldinga stengjer ikkje for nye format |
| P5 Gjenbruk | Spor 1 gjenbruker det som finst, så overgangen ikkje stoppar opp |

### 5.6 Vegkart

Den største kostnaden er ikkje lenger først og fremst teknologien, men sein avgjerdstaking og manglande gjennomføring. Vegkartet legg difor vekt på handlingsrom og modulære val: det som kan startast no, bør ikkje vente på at alt anna er avklart. Trelagsmodellen gjer det mogleg, sidan laga kan eksistere side om side og overgangen kan gå gradvis.

| Fase | Kva | Lag | Føresetnad |
|---|---|---|---|
| **No** (2026–2027) | Avgjere styringsnivået (5.4) og kven som ber kva kompleksitet | – | Avgjerd i Digdir |
| | Migrere frå eFormidling til Peppol eGovernment slik Digdir-utkastet legg opp til: dagens meldingsformat først (ADR 0036), bru i integrasjonspunktet via referanse-API-et (ADR 0030), parallelle løp hos Altinn Melding og KS (ADR 0031), og Altinn Melding som reserve fram til sluttdatoen (ADR 0034) | 1 | ADR-arbeidet; sluttdato |
| | Tenesteleverandørane oppfyller ISO 27001 innan 1.10.2027 | 1 | Følgjer av Peppol |
| **Neste** (2027–2028) | Definere kva bevis forvaltninga treng; krevje ikkje-kvalifisert ERDS gjennom avtaleverket; avklare om det trengst krav i eForvaltningsforskrifta (4.2) | 2 | ERDS-arbeidet i Peppol |
| | Profil for lag 3: ende-til-ende, nøkkeldistribusjon, kvantesikring (ADR 0016) | 3 | Plattformene med |
| | Flytte, standardisere eller forenkle kapabilitetane i integrasjonspunktet (5.4) | 1–3 | Plan per komponent |
| | Etablere fagfellesskap for strukturerte meldingar på utvalde område; første nye dokumenttype kunngjord parallelt med arkivmeldinga (5.5) | 1 | Digdir som vertskap; deltaking frå fagområda |
| **Seinare** (2028 →) | Lommebok som endepunkt; EBW-kanalen (tidlegast 2028–2029) | 2–3 | EBW vedteke og teke inn i EØS |
| | Agentar som finn rett mottakar – pilot (4.4) | 3 | Juridiske avklaringar |
| | Fase ut arkivmeldinga per område når eit nytt format er godt nok utbreidd (5.5) | 1 | Semje i fagfellesskapet |
| | QERDS – berre dersom regelverket krev det (P4) | 2 | Regelverk |

**Parallelt:** Europeisk regelverk – eIDAS 2, EBW, Public Procurement Act og vidareutviklinga av Peppol – vil forme dei norske vala uansett. Noreg bør difor posisjonere seg tidleg i staden for å vente på full avklaring. Digdir kan forankre retninga i digitaliseringsrundskrivet før EU-regelverket er teke inn i EØS-avtalen.

*Fasane og årstala er framlegg og skal drøftast med Digdir.*

---

## Vedlegg A — Metode
**ADR og blueprint.** Digdir dokumenterer løysingsarkitekturen som eit samanhengande utkast (blueprint) med arkitekturavgjerder (ADR) etter ein fast mal: kontekst, vurderte alternativ, avgjerd, grunngjeving, konsekvensar. Det gjer avgjerdene sporbare. Rapporten legg til eit prinsipplag over ADR-ane.

**Kjelder.** Digdir sitt arbeidsutkast (versjon 30.11.2026, ADR 0001–0037), produktgruppestrategien (2023), *Meldinger og muligheter* (2025), Peppol-dokumentasjon og -avtaleverk, EU-regelverk, og rådgjevaren sin erfaring frå OpenPeppol. Rådgjevarvurderingar er merkte.

**Rolleskilje.** Rådgjevaren arbeider òg i OpenPeppol. Rapporten er skriven innanfor rådgjevingsoppdraget. Forhold som krev endringar i Peppol, må takast vidare i OpenPeppol sine prosessar. Referanseimplementasjonen webuild-smp (4.4) er utvikla av rådgjevaren i WE BUILD og er brukt som døme, ikkje som tilråding om ei bestemt løysing.

**Bruk av KI-verktøy.** Arbeidet er støtta av KI-assistenten Hermes (Claude, Anthropic). Arbeidsprosessen, kontrollane og opphavet til nøkkelomgrepa er skildra i vedlegg D.

## Vedlegg B — ADR-ane vurderte mot prinsippa, med tilrådingar
Tabellen samlar tilrådingane for kvar ADR i Digdir-utkastet, med dei prinsippa (del 3) som grunngir dei. Vurderinga er gjort av rådgjevaren og skal gjennomgåast med teamet.

| Tema | ADR | Tilråding (kort) | Prinsipp |
|---|---|---|---|
| Oppslag | 0002 | Støtt at SR ikkje blir eit krav: behald reglane (reserve, reservasjon, taushetsbelagt) éin stad, men la oppslag i SMP vere nok der det held | P2, P3 |
| Nøkkeldistribusjon | 0003 | *Følgt opp:* CertPub, med Virksert som reserve. Avklar kven som eig nøkkelregisteret (uavklart i utkastet) | P2, P5 |
| Plattformsertifikat | 0004 | Behald D, men skriv at ende-til-ende sluttar i plattforma; legg til hentemelding og lommebok som vurderte alternativ | P4, P6 |
| Konvolutt og hovud | 0005/0007 | Minimalt signert hovud i klartekst, resten kryptert til hj.4 (jf. Peppol Payment) | P1, P6 |
| Adressering | 0006 | *Følgt opp:* finkorna adressering både i det signerte hovudet og kryptert til hj.4. På sikt: kapabilitet og styrte roller framfor intern struktur, og forhandling | P2, P3 |
| Taushetsbelagt | 0010/0011 | *Følgt opp:* eigen prosess med plikter, inkl. varsling | P3, P6 |
| Autorisasjon | 0012/0017 | Støtt «fail fast» (alle hjørne kan avvise), men knyt kravet om token til endepunktet – tenesta, prosessen eller dokumenttypen – ikkje til alle meldingar; hj.4 har det siste ordet (sjå 4.1) | P1, P3 |
| Scope | 0018 | For snever vurdering: berre scope per leveringsveg er vurdert. Vurder scope per teneste eller dokumenttype, krav kunngjort per endepunkt, og attestasjonar i lommebøker på sikt (sjå 4.1 og 2.2) | P1, P2, P4 |
| Plattformer som mottak | 0002/0004/0029 | Gjer valet av plattform synleg i SMP i staden for ein sentral regel for reserve. La plattforma handtere finkorna adressering ut frå meldinga. SR som overgangsverktøy (sjå 4.4) | P2, P3, P6 |
| Referanse-API | 0013 | Støtt: éin spesifikasjon frå Digdir, tilbydd av aksesspunkta, gjer det lett å byte leverandør. Vurder framleis om eksisterande API kan flyttast til hj.2 | P2, P5 |
| PQC | 0016/0024 | Rett for lag 3; lag 1–2 til Peppol; kvantesikre signaturar seinare | P1 |
| Kvitteringar og status | 0022/0023 | Støtt ansvarsdelinga. Lag 2: krev ERDS-bevis gjennom avtaleverket på sikt (4.2, 5.6) | P1, P3 |
| Implementering | 0025 | Støtt spesifikasjon framfor bibliotek (2.1). Spesifikasjonane må vere presise nok til at uavhengige implementasjonar verkar saman; tilby testverktøy eller validator | P2, P5 |
| Kryptering | 0026 | Støtt for overgangen. Vurder i tillegg ei standardisert utviding av prosess-ID-en for krypterte variantar (alternativ E): éin regel, inga ny SMP-funksjon, gradvis oppgradering per prosess og mottakar, og mottakarar kan velje å berre støtte den krypterte varianten. Hald døra open for ein eigen kapabilitet for ende-til-ende i SMP på sikt (4.3, 4.4) | P1, P2, P4 |
| Migrering | 0030–0034, 0036 | Støtt gradvis overgang; fastset og kommuniser sluttdatoen for bru og reserve tidleg (5.6) | P4 |
| Store meldingar | 0019/0037 | Støtt 1 GB i overgangen, med tilrådd grense rundt 50 MB og oppfølging av avsendarar som jamt sender store meldingar. Kravet om 1 GB går ut over standard Peppol og er eit nasjonalt domenekrav (sjå 5.4). Referansemønsteret (med hash og tilgangsstyring) er retninga på sikt (sjå 1.3) | P1, P3, P4 |

## Vedlegg C — Ordliste

| Omgrep | Tyding |
|---|---|
| Aksesspunkt (AP) | Den tekniske komponenten ein tenesteleverandør brukar til å utveksle meldingar med andre aktørar i nettverket. |
| Altinn Formidling | Teneste i Altinn for overføring av (store) filer og datamengder mellom system. |
| Altinn Melding | Teneste i Altinn for sikker digital post og dialog med innbyggjarar, verksemder og etatar. |
| AS4 | Applicability Statement 4. Open standard og meldingsprotokoll for sikker utveksling av dokument. Forvalta av OASIS som ein profil av ebMS 3.0, og byggjer på standardar for sikre webtenester (WS-Security). |
| Attestasjon | Digitalt bevis for ei opplysning om ein fysisk eller juridisk person, som mottakaren kan verifisere. Det er «innhaldet» i lommebøkene. |
| BDXL | Business Document Metadata Service Location. OASIS-standard for å kople ein verksemdsidentifikator til oppslag i DNS. Standarden ligg til grunn for SML-tenesta. |
| CertPub | Teneste for enkel distribusjon av den offentlege nøkkelen som skal brukast til sikker kommunikasjon mellom to partar. Brukt i Payment-domenet og valt for nøkkeldistribusjon i Digdir-utkastet (ADR 0003). |
| Datadeling | Ein aktør gjer informasjon tilgjengeleg slik at éin eller fleire andre aktørar kan bruke han. Skil seg frå meldingsutveksling ved at ansvaret ikkje blir overlevert (sjå 1.2). |
| Dialogporten | Fellesløysing som samlar oversikta over pågåande dialogar, status og handlingar på tvers av tenester og plattformer. |
| Digdir Melding | Eitt samla produkt for meldingstenestene til Digdir, tilrådd som felles tiltak i mulighetsstudien *Meldinger og muligheter* (2025). |
| Digitaliseringsrundskrivet | Felles instruks til alle departement og underliggjande verksemder som samlar krav, tilrådingar og føringar for digitalisering av forvaltninga. Bindande for staten, tilrådd for kommunal sektor. |
| Dokumentpakke (ASiC-E) | Associated Signature Containers – Extended. ETSI-standard for å ta vare på integriteten og autentisiteten til ei samling dokument over lang tid, med signaturar. I praksis ei zip-fil som er utforma på ein bestemd måte. |
| Domene (eGovernment-domenet) | Eit domene i OpenPeppol gir høve til å setje særskilde krav til både innhald og aktørar innanfor eit logisk avgrensa bruksområde i økosystemet. eGovernment gjeld meldingar knytte til forvaltningsoppgåver. |
| DPO, DPV, DPF, DPH, DPI | Interne arbeidsnamn på dei ulike meldingskanalane i eFormidling:<br />DPO = digital post til offentlege verksemder, via Altinn Melding<br />DPV = digital post til verksemder, via Altinn postkasse<br />DPF = digital post via FIKS, løysinga til KS for kommunikasjon med kommunal sektor<br />DPH = digital post til helse, via Norsk helsenett<br />DPI = digital post til innbyggjarar, fellesløysinga til Digdir for digital postkasse (e-Boks og Digipost) |
| eFormidling | Satsinga til Digdir på å forenkle meldingsutveksling til, frå og mellom verksemder i forvaltninga. |
| eForvaltningsforskrifta | Forskrift om elektronisk kommunikasjon med og i forvaltninga (2004), heimla i forvaltningslova. Brukt som verkemiddel i digitaliseringsarbeidet i forvaltninga. |
| eIDAS | Electronic IDentification, Authentication and trust Services. EU-forordninga (910/2014) som regulerer elektronisk identifikasjon og tillitstenester på tvers av landegrensene. Gjeld i Noreg gjennom lov om elektroniske tillitstenester (2018). |
| EIF (European Interoperability Framework) | Arkitekturrammeverk og prinsipp for å sikre betre interoperabilitet på tvers av sektorar og landegrenser. Forankra i Interoperable Europe Act (2024). |
| Ende-til-ende (E2E) | Samleomgrep for å sikre konfidensialiteten til ei melding (kryptering) slik at berre avsendaren og mottakaren kan bruke innhaldet. I rapporten blir det alltid sagt kvar ende-til-ende sluttar: fagsystem, verksemd, plattform eller lommebok. |
| Enhanced Peppol | Arbeidsnamn på ein profil av Peppol-nettverket for utveksling av ende-til-ende-krypterte meldingar. Utvikla i samband med EU-prosjektet e-SENS, og brukt i dag i Peppol Payment, eit norsk domene for utveksling av ISO 20022-meldingar mellom staten og avtalebankane til staten. |
| ERDS (Electronic Registered Delivery Service) | Elektronisk rekommandert levering: ei teneste som overfører data mellom partar og gir bevis for sending og mottak. Regulert i eIDAS. Bevis frå ei ikkje-kvalifisert teneste kan ikkje avvisast berre fordi det er elektronisk (art. 43). Lag 2 i trelagsmodellen. |
| ETSI | European Telecommunications Standards Institute. Standardiseringsorgan for kommunikasjons- og digitaliseringsstandardar. |
| EUBW / EBW (European Business Wallet) | Forslag til EU-regulering av ei digital lommebok for verksemder og offentlege organ (juridiske personar). Byggjer vidare på arbeidet med EUDIW, lommeboka for personar. |
| Finkorna adressering | Ofte kalla adressering «bak døra»: detaljert informasjon om kven i verksemda meldinga er meint for. Adressering «til døra» er verksemda som meldinga skal til. |
| Firehjørnemodellen (hjørne 1–4) | Grunnarkitekturen i Peppol-nettverket. Kvar sluttbrukar (hjørne 1 og 4) må knyte seg til ein tenesteleverandør (hjørne 2 og 3). OpenPeppol regulerer pliktene til og samarbeidet mellom tenesteleverandørane. |
| GDPR | General Data Protection Regulation, personvernforordninga. Regulerer behandling av personopplysningar. |
| HER-id | Helseregister-ID: unik identifikator for ein kommunikasjonspart eller ei eining i helsenettet. Tildelt av Norsk helsenett. |
| IETF MLS (Messaging Layer Security) | Standard (RFC 9420) for nøkkelhandtering og ende-til-ende-kryptering mellom to eller fleire partar, også i store grupper. Brukt i mellom anna RCS-meldingar, Webex og Wire. |
| Integrasjonspunktet | Programvare utvikla og forvalta av Digdir for eFormidling. Blir installert lokalt hos kvar offentleg verksemd og handterer integrasjonen mellom interne fagsystem og meldingskanalane. |
| ISO 27001 | Internasjonal standard for å etablere, forvalte og kontinuerleg betre eit styringssystem for informasjonstryggleik (ISMS). Forvalta av ISO. |
| Kapabilitet | Evna til å utføre ei (digital) handling, til dømes å ta imot og behandle meldingar gjennom ein digital infrastruktur. |
| KRR (Kontakt- og reservasjonsregisteret) | Fellesløysing frå Digdir med kontaktinformasjon til innbyggjarane. Inneheld også valet (eller reservasjonen) til kvar innbyggjar når det gjeld digital postkasse. |
| Kryptering | Algoritmar og teknikkar som blir brukte til å sikre konfidensialiteten til eit dokument eller ei dokumentpakke. |
| KS (FIKS-plattforma) | Felles tenesteplattform frå KS Digital for kommunar og fylkeskommunar, med felleskomponentar, integrasjonar og digitale tenester for sikker samhandling mellom kommune og stat. |
| Maskinporten | Fellesløysing frå Digdir for sikker autentisering og tilgangskontroll i kommunikasjon mellom maskiner. |
| Meldingsutveksling (eDelivery) | Overføring av ei avgrensa datamengd (dokument) frå ein aktør til ein annan, der ansvaret blir overlevert. Den digitale utgåva av å sende eit brev. |
| NHN (Norsk helsenett) | Nasjonal IKT-infrastruktur for samhandling mellom aktørane i helse- og omsorgssektoren. Organisert som statsføretak, eigd av Helse- og omsorgsdepartementet. |
| NIS2 | EU-direktiv om cybertryggleik som skal sikre nettverk og informasjonssystem i 18 kritiske og viktige sektorar. |
| OID4VC | OpenID for Verifiable Credentials. Samling av opne standardar frå OpenID Foundation for utferding og presentasjon av attestasjonar. Byggjer på OAuth 2.0 og OpenID Connect. |
| OpenPeppol | OpenPeppol AISBL er den internasjonale ideelle organisasjonen som forvaltar Peppol-økosystemet, etter belgisk rett. |
| Orkestrator | Dirigent: ein som legg til rette for at ei oppgåve blir løyst, utan å delta direkte i utføringa. |
| PASR | Peppol Authority Specific Requirements. Særkrav som presiserer korleis Peppol Interoperability Framework skal brukast i området som ei Peppol-myndigheit har ansvaret for. |
| Peppol | Opphavleg eit stort EU-prosjekt (Pan-European Public Procurement Online). Med utgangspunkt i offentlege anskaffingar har det vakse fram eit globalt økosystem for utveksling av digitale meldingar. |
| Peppol MLS (Message Level Status) | Ny meldingstype i Peppol-nettverket som tenesteleverandørane skal bruke til å dele status for handteringa av ei gitt melding. |
| Peppol-myndigheit (PA) | Peppol Authority: ein offentleg etat som har ansvaret for Peppol i eit bestemt område (land). Ansvaret er regulert i ein eigen avtale med OpenPeppol. I Noreg er det DFØ. |
| PKI | Public Key Infrastructure. Rammeverk for å utferde, forvalte og kontrollere digitale sertifikat som blir brukte til autentisering, kryptering og signering. |
| PQC (post-kvantekryptografi) | Kryptografiske algoritmar som skal stå imot angrep også når kvantedatamaskiner blir allment tilgjengelege. |
| Public Procurement Act | Forslag frå Europakommisjonen til ny regulering av offentlege anskaffingar i EU (COM(2026) 590). |
| QERDS | Qualified Electronic Registered Delivery Service. Kvalifisert tillitsteneste for elektronisk rekommandert levering. Etter eIDAS er det ein presumsjon for at data sende med QERDS er sende og mottekne til oppgitt tid, og ikkje endra undervegs (art. 43 nr. 2). Bevisa er gyldige på tvers av landegrensene. |
| QERDSP | Qualified ERDS Provider: kvalifisert tilbydar av QERDS (omgrep frå ETSI EN 319 521). |
| QTSP | Qualified Trust Service Provider. Kvalifisert leverandør av éi eller fleire tillitstenester etter eIDAS. |
| Referanse-API | Standardisert programmeringsgrensesnitt etter beste praksis, som skal forenkle interoperabiliteten. I Digdir-utkastet (ADR 0013): grensesnittet mellom fagsystem og aksesspunkt, spesifisert av Digdir og tilbode av aksesspunkta. |
| Scope | Tekststreng (parameter) i OAuth 2.0 som fastset kva rettar og tilgangsnivå ein applikasjon får når han kallar ein gitt nettressurs (API). |
| Signert meldingshovud (JWT) | JSON Web Token: open standard for sikker overføring av informasjon mellom to partar som eit lite, kompakt og URL-sikkert JSON-objekt. I Digdir-utkastet ligg det avsendarsignerte meldingshovudet som ein JWT. |
| SML | Service Metadata Locator: den sentrale tenesta som held oversikt over kva SMP som har ansvaret for ein gitt verksemdsidentifikator (til dømes organisasjonsnummer). |
| SMP | Service Metadata Publisher: publiserer mottakskapabilitetane til ein gitt verksemdsidentifikator, i praksis kva prosessar og meldingstypar mottakaren støttar, og gjennom kva tekniske endepunkt. |
| SR (Service Registry) | Oppslagsteneste frå Digdir som gir avsendaren deltakar-ID-en meldinga skal adresserast til, og krypteringsnøkkelen innhaldet skal krypterast til, i eitt oppslag. Ho samlar reglane for reserve (fallback), meldingar til innbyggjarar og taushetsbelagde meldingar éin stad. Ei slanka vidareføring av Service Registry i eFormidling, kalla SR-light i tidlegare versjonar av Digdir-utkastet. Ikkje eit krav for avsendarar med enkle behov (ADR 0002). |
| Tenesteleverandør | Leverandør av tekniske tenester i Peppol-økosystemet. Har signert avtale med ei Peppol-myndigheit om å følgje Peppol Interoperability Framework. |
| Tillitsteneste | Teneste som gir tryggleik og rettsverknad til handlingar som blir utførte digitalt. |
| Token | Sikra tekststreng som ein applikasjon kan bruke for å få tilgang til verna nettressursar (API) på vegner av ein brukar, utan å eksponere passordet eller andre sikringsmekanismar til brukaren. |
| Trelagsmodellen | Modellen i denne rapporten for å dele opp krava til meldingsutveksling i tre lag som kan kombinerast etter behov: lag 1 eDelivery (sikker transport frå dør til dør), lag 2 ERDS (bevis for sending og mottak, med rettsverknad) og lag 3 ende-til-ende (berre avsendaren og mottakaren kan lese innhaldet). Kvart lag byggjer på laget under, og berre meldingar som treng det, betaler for dei øvre laga (sjå del 4). |
| ViDA / DRR (Digital Reporting Requirements) | VAT in the Digital Age: EU-regelverk som moderniserer meirverdiavgiftsrapporteringa for grensekryssande transaksjonar. Legg òg opp til harmonisering av den nasjonale meirverdiavgiftsrapporteringa i medlemslanda. |
| WE BUILD | EU-finansiert storskalapilot som prøver ut sider ved EUBW. |
| WMP (Wallet Messaging Protocol) | Uavhengig utkast til ei samling standardar som skal leggje til rette for sikker ende-til-ende-kommunikasjon slik EUBW-forslaget skildrar han (secure communication channel). |

## Vedlegg D — Bruk av KI
Sjå [vedlegg-d-bruk-av-ki.md](vedlegg-d-bruk-av-ki.md).
