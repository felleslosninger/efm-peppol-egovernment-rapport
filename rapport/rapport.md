---
title: "Meldingsutveksling i endring — arkitekturgrunnlag for felles meldingsutveksling på Peppol"
versjon: 0.5 (disposisjon med utkast til tekst)
dato: 2026-10-16
forfattar: Rune Kjørlaug, Emning AS
status: Arbeidsutkast — ikkje til distribusjon
---

# Meldingsutveksling i endring
*Arkitekturgrunnlag for felles meldingsutveksling — og kvifor Peppol*

> [!note] Om utkastet
> Disposisjon etter avtalen med Digdir-teamet (grovstruktur i fem delar + vedlegg). Teksten er eit første utkast for å teste resonnementet. Merknader i hakeparentes **[…]** er arbeidsnotat. Påstandar merkte *(advisory)* er rådgjevarvurderingar utan skriftleg kjelde enno.

## Samandrag *(skrivast sist)*
- Meldingsutveksling er overlevering av ansvar for neste steg i ein prosess — ikkje berre transport av dokument.
- Tre trendar endrar føresetnadene sidan strategien (2023) og mulighetsstudien (2025): KI, tillitstenester (EUBW/eIDAS 2) og eit indre marknad utan digitale landegrenser.
- Ei prinsippbasert vurdering gir eit breiare grunnlag for løysingsvala enn ADR-ane gir åleine.
- Trelagsmodellen (eDelivery — ERDS — ende-til-ende) skil det som skal vere felles og enkelt, frå det som berre nokre treng.
- Peppol er rett val for lag 1 i dag, og eit trygt utgangspunkt for lag 2 og 3 — gitt at dørene blir haldne opne.
- **[3–5 tilrådingar her når del 5 er skriven]**

---

## Del 1 — Kva er meldingsutveksling?

Digitalisering og digital transformasjon er vanskeleg. Meldingsutveksling byggjer på lange og stolte tradisjonar, der postmannen og postmottaket har stått i sentrum. På den eine sida er det freistande å tenkje heilt nytt når vi har dagens tekniske løysingar tilgjengelege. På den andre sida er det grunn til å reflektere over fordelane ved den gamle tankegangen. Ansvarsdelinga mellom partane var klar: postmannen frakta brevet (dataa) frå avsendaren til mottakaren. Konvolutten hadde nok informasjon til at postmannen kunne få brevet fram. Postmottaket opna brevet, journalførte det og la det i innkorga til sakshandsamaren som hadde ansvaret for vidare oppfølging.

Då vi digitaliserte, gjorde vi i første omgang brevet om til ei samling PDF-ar. Sidan vi ikkje lenger betaler porto etter kor mykje brevet veg, er det heller ingen grunn til å avgrense det vi legg ved. Det er like greitt å gi mottakaren ein kopi av alt hen kan tenkjast å trenge. Tanken er god – informasjonen finst av ein grunn. Å levere alt, i staden for å samanfatte det viktigaste i eit eige brev, gjer at sjansen for oppfølgingsspørsmål og ansvarleggjering blir mindre – i alle fall for den som sender. For den som tek imot informasjonen, kan situasjonen vere ein annan.

Det er i dette universet meldingsutveksling høyrer heime: i dragkampen mellom å utnytte kontrollen og kapasiteten som digitaliseringa gir, og å tenkje nytt om korleis vi utvekslar meldingar. Det er og her vi kan finne inspirasjon i korleis dette alltid har fungert.

### 1.1 Stafettpinnen: overlevering av ansvar

Ein prosess i forvaltninga går gjennom fleire partar. På eit tidspunkt er ein part ferdig med sitt steg, og ein annan skal ta over. **Meldingsutveksling er handlinga der ansvaret for neste steg blir overlevert**. Tenk på prosessen som ein 4x400m stafett. Meldingsutvekslinga er det same som å overlevere stafettpinnen frå den som har han no til den som står klar til å springe neste etappe. Det er ikkje nok at ein spring ein perfekt 400m, vekslinga må og skje effektivt og smertefritt for at laget skal levere godt. Dette fordrar og at både avsendar og mottakar veit korleis dei skal oppføre seg, og stolar på at den andre gjer som avtalt. 

Analogien gir oss tre kjenneteikn for meldingsutveksling:
1. **Det finst ein avsendar som gir frå seg noko, og ein mottakar som tek over.** Etter overleveringa er det mottakaren som har ansvaret for neste steg.
2. **Overleveringa har eit tidspunkt og kan provast.** Spørsmålet «når tok du over?» har juridisk tyding (fristar, vedtak, forkynning).
3. **Mottakaren vel sjølv korleis neste steg blir utført.** Avsendaren skal ikkje trenge å vite korleis mottakaren er organisert internt, berre at mottakaren kan ta imot denne typen ansvar (*kapabilitet*).

### 1.2 Skiljet mot datadeling og informasjonsforvaltning

I den verklege verden er bildet litt meir komplisert. Det kan vera føremålsteneleg å finne skillelinjene mellom denne definisjonen av meldingsutveksling og datadeling og informasjonsforvaltning/dokumentforvaltning. Som det står i innleiinga så er det fristande å legge med all den dokumentasjon som ein tenkjer at mottakar skal ha behov for. For meldingsutveksling internt i forvaltninga så er dette arva etter forvaltningslova og arkivlova. Litt forenkla så seier forvaltningslova at sakshandsamar skal samle inn nok informasjon til å kunne sette seg objektivt og uavhengig inn i saka før han gjer eit vedtak. Arkivlova seier, igjen litt forenkla, at dei bitane av denne dokumentasjonen som var utslagsgjevande for utfallet av saka skal takast vare på. Går ein tilbake til i dei analoge dagar så blei dette gjort ved at ein laga til vedtaksbrev der relevant underlag anten blei referert til (ofte til lovverk) eller lagt med som vedlegg i saka.

Den meir moderne varianten av dette er datadeling - der sakshandamande part hentar relevant data/informsjon/dokumentasjon frå kjente kjelder slik som dei ser behov for det. Dette har gjort informasjonsforvaltning til eit viktig område, såkalla "orden i eige hus" gjer at ein har kontroll på kva informasjon ein har sjølv, og enklare å publisere metadata om kva ein har å tilby andre gjennom datadeling (ved å legge ut på den felles datakatalogen), framfor å sende dette som vedlegg gjennom meldingsutveksling.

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

### 1.3 Ynskja bruksmønster: meldinga ber ansvaret, ikkje nødvendigvis alle data
Sjølv om det ikkje er ynskjeleg, så er det ein underliggjande teknisk skranke som det er naudsynet å kommentere på spesielt sidan den legg føringar for korleis meldingsutveksling fungerar grunnleggjande teknisk - storleik på meldingar.

Det er to grunnleggjande tekniske løysingsmønster som kan brukast når data skal flyttast mellom to partar:

* Overføring som dokument. Data blir samla opp i ei avgrensa mengd, pakka og sikra for så å bli overført som ein samla pakke. Dette er den digitale versjonen av eit brev.
* Overføring som datastraum. Data blir "spelt av" frå avsendar og "tatt opp" hjå mottakar. Dette er den digitale versjonen av ein telefonsamtale.

 Forskjellen teknisk er mengda data som det er mogleg å overføre. Når ein overfører som eit dokument, så må mottakar ha heile "brevet" tilgjengeleg før han kan behandle eller tolke det. I denne samanhengen så betyr det å sikre at mottatt informasjon er autentisk (ekte), at integriteten er intakt (ingen har klussa med innhaldet på vegen) og at ingen har hatt anledning til å lese innhaldet på vegen. Teknisk skjer dette i konvolutten som omsluttar dokumenta som blir formidla. Når ein overfører som datastraum så skjer denne sikringa på telefonlinja i stadan for i sjølve meldinga.

Som analogien tilseier så er datastraumar ein meir moderne versjon av dokument utveksling. Samstundes så er den tekniske realiteten at dei fleste løysingar som er tilknytt økosystemet for meldingsutveksling er baserte på brevtankegangen. 

Den tekniske utfordringa ein har med dokumentutveksling er storleik. Ein må på eitt eller anna nivå sette ei grense for kor store breva er, slik at mottakar kan skalere evna si til å opne og sjekke brevet ved mottak på ein robust og forsvarleg måte. Di større breva er, di høgre blir desse krava, både teknisk og kompetansemessig. 

Når meldingsutveksling er overlevering av ansvar, følgjer det dermed med eit tilrådd mønster for store mengder data: **send ein referanse til data, ikkje data sjølve.** Meldinga ber stafettpinnen: kven som tek over, kva saka gjeld og kvar grunnlaget ligg. Store filer blir henta frå der dei ligg, når mottakaren treng dei.

- **Dei fleste meldingar er små.** 94 % av DPO-meldingane er under 100 kB, og 89–94 % av DPV-meldingane er under 1 MB (Altinn 3, feb.–sep. 2026). Infrastrukturen bør dimensjonerast for det vanlege, ikkje for unntaket.
- **Store filer er i praksis datadeling.** Røntgenbilete, kartdata, byggjesaksteikningar og videoopptak er data som blir gjort tilgjengelege — ikkje sjølve overleveringa. Mulighetsstudien opnar alt for dette: ei melding kan bestå av «kun metadata som refererer til dokument(er) lagret et annet sted».
- **Det er mogleg å sende store filer** — Digdir sin test med strøymande Oxalis-NG klarte opptil 1 GB — men det flyttar kostnad og risiko (diskplass, tidsavbrot, krav til alle aksesspunkt) inn i eit nettverk som er laga for mange små overleveringar. Det grunnleggande poenget er uansett at det må settast ei grense, og testing dokumenterer at denne ikkje bør vera for høg av operasjonelle grunnar.
- **Referansen må vere like trygg som meldinga.** Det krev:
  - tilgangsstyring: berre mottakaren (eller den hen delegerer til) kan hente,
  - integritet: ein hash av fila ligg i den signerte meldinga,
  - levetid og arkiv: kor lenge fila er tilgjengeleg, og kven som har arkivansvaret (originalen blir hos avsendaren, jf. arkivlova),
  - lagring i tråd med lag 3 dersom innhaldet er sensitivt (t.d. kryptert til mottakaren).

Mønsteret gjer at stafettpinnen kan gå raskt og sikkert, medan tunge data går den vegen som passar for dei. **[Figur: melding med referanse + hash → mottakar hentar fil frå lager/teneste. Avklar rolla til Altinn Formidling, som mulighetsstudien føreslår å slå saman med Altinn Melding.]**

**[Figur: stafettpinne over fire hjørne — C1 gir frå seg, C4 tek over, AP-ane ber pinnen.]**

### 1.4 Konsekvensar for arkitekturen

Meldingsutveksling føregår i eit mange til mange økosystem der det er varierande grad av digitale kapabilitetar og modenhetsgrad. Utfordringsbildet når ein skal lage fellesløysing for meldingsutveksling handlar like mykje om å sette krav til (eller løfte) den enkelte deltakar opp på eit nivå som gjer at både dei og dei mest avanserte verksemdene kan vera med i same økosystemet, som at det omhandlar å identifisere kva teknisk løysing som skal nyttast. Dette er på dette grunnlaget vi har landa på definisjonen av meldingsutveksling, og har identifisert følgjande som sentrale element som ei valgt løysing må støtte: 

- Meldingsutveksling treng **bevis for overlevering** (kven, kva, når) — kjem att i lag 2.
- Meldingsutveksling treng **adressering til ein kapabilitet**, ikkje til ein person eller eit system.
- Meldingsutveksling kan vere ein **dialog** før overleveringa (å finne rett mottakar) — kjem att i lag 3.

---

## Del 2 — Trendar som endrar føresetnadene
Produktgruppestrategien (vedteken 7.12.2023) og mulighetsstudien (januar–juli 2025) peikar begge på EU-initiativ, digitale lommebøker og nye utvekslingsmønster, men tek ikkje stilling til korleis dei påverkar arkitekturen. Studien seier sjølv: «Vi vet i dag for eksempel ikke hvordan innføringen av eIDAS 2.0 forordningen og Digital Lommebok vil kunne påvirke behov og muligheter». Denne delen tek opp tre trendar.

### 2.1 Kunstig intelligens og språkmodellar
> [!note] Scenario, ikkje prognose
> Del 2.1 skildrar moglege effektar. Dei er tekne med fordi dei påverkar kva arkitektur som er robust, ikkje fordi dei er sikre.

**Effekt 1 — fagsystem kan lagast på ein ny måte.** Med agentisk koding kan nye fagsystem byggjast og endrast i eit tempo som ikkje var mogleg før. Domenekunnskap blir viktigare, utviklarkompetanse relativt mindre viktig. *(advisory)*
- *Scenario:* Det kan utfordre dagens forretningsmodell i sak/arkiv-marknaden: billeg hyllevare per etat/kommune, med inntening på tilpassingar og integrasjonar. *(advisory — scenario, ikkje prognose)*
- **Konsekvens for meldingsutveksling:** når fleire og meir varierte fagsystem dukkar opp raskare, må grensesnittet mot infrastrukturen vere *stabilt, opent og enkelt*. Det talar for standardar (eDelivery) og mot særnorske integrasjonspunkt.

**Effekt 2 — agentar kan forhandle.** Før kravde samhandling streng interoperabilitet avtalt på førehand: detaljerte metadata for ruting bak døra, eller streng kapabilitetsregistrering slik at avsendaren sender rett. KI-agentar kan i større grad avklare dette undervegs, inspirert av Model Context Protocol (MCP). *(advisory)*
- Føresetnad: agentane forhandlar over sikre liner og **utvekslar ikkje sensitive data** — berre det som trengst for å finne rett mottakar.
- Det flyttar kompleksitet frå førehandsstandardisering til køyretid — og ut av nettverket, nærare partane.

**[Risiko å drøfte: ansvar for feilruting, sporbarheit, forvaltningslova og arkivlova; kva er «sanitized» data? Merk at dette er ein idé, ikkje ei tilråding.]**

### 2.2 Tillitstenester blir allemannseige
eIDAS 2 (forordning (EU) 2024/1183) og forslaget om European Business Wallet (COM(2025) 838) gjer tre ting tilgjengelege for alle på ein ny måte:
- **Digital identitet** for personar og verksemder.
- **Attestasjonar** — å verifisere berre dei fakta som trengst, og **delegering av mandat** (fullmakt).
- **Signering og forsegling** som teneste.

Konsekvensar for meldingsutveksling:
- Autorisasjon kan uttrykkjast som attestasjon («approved supplier», autorisert tenesteleverandør) i staden for token frå ein nasjonal teneste. *(sjå 5.5 om ADR 0012/0017)*
- Lommebøker kan bli endepunkt for sikker kommunikasjon — ein «reinkarnasjon av integrasjonspunktet». *(advisory)*

**EBW og «secure communication channel».** Forslaget til forordning om European Business Wallets (COM(2025) 838) gir kvar lommebok ein eigen sikker kommunikasjonskanal med digital adresse og eit felles europeisk katalog (European Digital Directory, art. 10). Juridisk er kanalen ei kvalifisert teneste for elektronisk rekommandert levering (QERDS): vedlegget, punkt 11 «Secure Legal Communication Channel», seier at kommisjonen skal «designate one qualified electronic registered delivery service that shall serve as the mandatory secure legal communication channel». Offentlege organ skal etter art. 16 kunne ta imot dokument og sende og motta varsel via lommebøker innan 24 månader etter at forordninga trer i kraft, med overgangsordning for sjølve kanalen til 36 månader.

- **Tidslinja er lang og usikker:** forslaget er ikkje vedteke, finansieringsoversikta reknar med oppstart 2028–2029, og verken eIDAS 2, EBW eller ViDA er tekne inn i EØS-avtalen enno. Den juridiske tidslinja for Noreg er difor uklar.
- **Lag 3 i denne rapporten er tenkt å liggje nær «secure communication channel», men i forkant av reguleringa.** Noreg kan byggje kapabiliteten no og tilpasse han når regelverket er klart (P4).
- **Merk:** i forslaget dekkjer kanalen både bevis med rettsverknad (QERDS) og sikker kommunikasjon mellom lommebøker. Denne rapporten skil bevisst: lag 2 er **ikkje-kvalifisert ERDS**, og kvalifisering blir først aktuelt når regelverket krev det (sjå 4.2).

### 2.3 Internasjonalisering — digitale landegrenser blir bygde ned
- EU arbeider aktivt med å fjerne digitale grenser i den indre marknaden: Single Digital Gateway (forordning (EU) 2018/1724), Interoperable Europe Act (forordning (EU) 2024/903), eIDAS 2 og EBW.
- **Europeiske borgarar og verksemder kjem til Noreg med rettar knytte til identiteten og informasjonen sin.** Strategien har allereie «utenlandske personer med tilknytning til Norge» og «nordiske og europeiske virksomheter» som målgrupper — men løysingane er bygde for norske identifikatorar og norske tenester (KRR, Maskinporten, Altinn).
- Norsk digitalisering har hittil vore god på særnorske problem. **Den neste endringsbølgja er å leggje til rette for data- og tillitsdeling på tvers av landegrenser — sikkert og tillitsvekkjande.** *(advisory)*
- Peppol er alt eit globalt nettverk: 1029 medlemmer i 47 land, og 34 % av medlemmene utanfor Europa (OpenPeppol, mai 2026).
- **EØS-status:** eIDAS 2, EBW og ViDA er ikkje tekne inn i EØS-avtalen enno. Noreg kan likevel førebu seg, og Digdir kan forankre retninga med eigne verkemiddel (digitaliseringsrundskrivet) før regelverket gjeld.

---

## Del 3 — Arkitekturprinsipp
Mulighetsstudien har seks vurderingskriterium for porteføljen (tilgjengelegheit, fleksibilitet, samhandlingseffektivitet, marknadsutnytting, beredskap/tryggleik/tillit, berekraft). Kriteria er gode for å vurdere *porteføljen*. For å velje *arkitektur* trengst prinsipp som seier noko om kopling, ansvar og endring.

### 3.1 Tre sett prinsipp
| Nivå | Kjelde | Status |
|---|---|---|
| EU | European Interoperability Framework (EIF, 2017) — 12 prinsipp | Referanse for IEA |
| Noreg | Digdir sine overordna arkitekturprinsipp — 7 prinsipp | «obligatoriske for statlig sektor og anbefalte for kommunesektoren» |
| Nettverk | Peppol sine *characteristics* og *principles* | Styrande for Peppol-arkitekturen |

### 3.2 Dei viktigaste for dette problemområdet
| # | Prinsipp | Kvifor det er viktig her | Forankring |
|---|---|---|---|
| P1 | **Tre lag — stram til per lag** | Ikkje alle meldingar treng same tryggleik. Krav som gjeld alle, kostar alle. | Peppol: separation of payload and transfer · EIF: proporsjonalitet |
| P2 | **Lausast mogleg kopling mellom avsendar og mottakar** | Avsendaren skal ikkje kjenne mottakaren sin plattform, organisering eller sertifikat. «Det viktige for avsendar er at meldinga faktisk kjem fram – ikkje kvar den går via.» | Peppol: loose coupling, dynamic discovery, *connect once – reach all* |
| P3 | **Løys kompleksitet nær kjelda** | Roller, intern ruting og autorisasjonsreglar høyrer til mottakaren. | Digdir 2: rett nivå · EIF: subsidiaritet |
| P4 | **Hald dører opne** | Lommebøker, nye protokollar og EU-krav kjem. Vel det som kan endrast utan omkamp. | Peppol: flexible – adaptable · EIF: teknologinøytralitet |
| P5 | **Gjenbruk det som finst** | Nye særløysingar har kosta mykje og fått lita utbreiing (strategien, prioritert område 3). | Digdir 5 · EIF: gjenbruk |
| P6 | **Tillit må vere eksplisitt** | Kven stolar på kven, og kvifor? Offentleg er ikkje automatisk meir til å stole på enn privat. | Digdir 7 · Peppol: confidentiality, integrity, authenticity, authorisation |

**[Avvegingar: P2 mot mottakaren sin rett til å velje kanal; P4 mot kostnadseffektivitet. Vis ein eller to spenningar eksplisitt.]**

### 3.3 Korleis prinsippa blir brukte
Kvar ADR blir vurdert mot prinsippa i ei matrise (vedlegg A). Utfallet treng ikkje endre seg — men grunngjevinga blir breiare og lettare å forsvare. Ein tese som blir prøvd i del 4 og 5: **kostnaden stig kraftig for kvart lag**, fordi kvart lag gir tettare kopling (t.d. må avsendaren kjenne mottakaren sitt sertifikat). *(advisory — tese som skal underbyggjast)*

---

## Del 4 — Trelagsmodellen

**[Figur: tre lag med kva som blir sett/garantert per lag og kven som eig laget.]**

### 4.1 Lag 1 — eDelivery: dør til dør
- Mange-til-mange, oppslag via SML/SMP, PKI og avtaleverk. Peppol er implementasjonen.
- **Teknisk sikkert:** signert og kryptert transport mellom aksesspunkt (AS4), sertifikat utferda under Peppol-PKI.
- **Juridisk sikkert:** tenesteleverandøren er under **kontrakt med kunden sin** og under Peppol-avtaleverket. I tillegg gjeld generell regelverksutvikling for alle: eIDAS, GDPR og NIS2. ISO 27001 blir obligatorisk for Peppol-tenesteleverandørar frå 1.10.2027 — eit krav som følgjer med når ein vel Peppol.
- **Aksesspunktet er ikkje utan ansvar.** Det kan regulerast med godkjenning/akkreditering av tenesteleverandørar og standardkontraktar — ikkje berre med teknologi.

### 4.2 Lag 2 — ERDS: bevis med rettsverknad
- Elektronisk rekommandert levering (ERDS) gir **bevis for sending og mottak**: kven sende, kven tok imot, kva og når.
- **Lag 2 er ikkje-kvalifisert ERDS — ikkje QERDS.** Valet er bevisst:
  - *Kostnad:* kvalifisering krev samsvarsvurdering, tilsyn og oppføring på tillitslista. Det er dyrt for tenesteleverandørane og dermed for brukarane.
  - *Marknad:* det finst, så vidt vi kjenner til, ingen kvalifiserte tilbydarar av ERDS (QERDSP) i Noreg. Til samanlikning har Noreg rundt 60 OpenPeppol-medlemmer, dei fleste tenesteleverandørar. **[stadfest mot tillitslista til Nkom og talet på norske Peppol-tenesteleverandørar]**
  - *Effekt:* ERDS kombinert med sterk digital identitet (EUBW-identitet og attestasjonar) gir truleg mykje av den same tilliten som kvalifisering — utan kostnaden. *(advisory)*
  - *Regelverk:* eIDAS 2 gjeld ikkje i Noreg enno. eIDAS-forordninga frå 2014 er gjennomført i norsk rett, og ho seier at bevis frå ei ikkje-kvalifisert ERDS ikkje skal avvisast som prov berre fordi det er elektronisk eller ikkje kvalifisert (art. 43 nr. 1). Kvalifisert nivå gir i tillegg presumsjon for integritet, sending og mottak (art. 43 nr. 2). **[stadfest norsk gjennomføring og ordlyd]**
- **Prinsipp: ikkje gå i retning QERDS før ein må.** Arkitekturen skal gjere det mogleg å løfte lag 2 til kvalifisert nivå seinare (P4), men kvalifisering blir først aktuelt når regelverk (t.d. EBW-kanalen) krev det.
- Svarer direkte på stafettpinnen: *når* og *til kven* ansvaret vart overlevert.
- Peppol har i dag transportkvitteringar (AS4) og Peppol MLS (Message Level Status), men ikkje ERDS-bevis. **[vis gapanalysen kort, utan intern OpenPeppol-detalj]**
- Utkastet til Digdir har «to og eit halvt lag»: lag 2 manglar som eige lag.

### 4.3 Lag 3 — ende-til-ende: hjørne 1 og hjørne 4
- Lag 3 er annleis fordi det **involverer partane sjølve**: kryptering og signering frå C1 til C4.
- **Prisen for ekte ende-til-ende** er at kapabiliteten må finnast hos både avsendar og mottakar, i deira eigne system — ikkje berre nøklar, men òg innhald og pakking. Ende-til-ende gjer aksesspunktet til rein transport.
- Ein må alltid seie **kvar ende-til-ende sluttar**: fagsystem, verksemd, plattform (Altinn, KS, NHN, postkasseleverandør) eller lommebok.
- **Dialog i staden for melding.** Moderne protokollar som IETF MLS (Messaging Layer Security, RFC 9420) og Wallet Messaging Protocol (WMP, uavhengig utkast) gjer det mogleg å føre ein sikker dialog — ikkje berre sende ei melding. WMP har utvidingar for ERDS-bevis og eDelivery/AS4. *(WMP er eit utkast, ikkje standard.)*

### 4.4 Ein idé: agentar som finn rett mottakar
*Hypotetisk døme — kan bytast ut.*

**Bekymringsmelding til barnevernet.** Bufdir tilrår «digital bekymringsmelding for sikker innmelding til barnevernstjenesten». Løysinga er utvikla av KS Digital på vegne av Bufdir. I dag må meldaren i praksis sjølv velje mottakar, altså barnevernstenesta i kommunen der barnet bur. For ein privatperson kan det vere ein barriere: hen veit ikkje alltid kva kommune, kva interkommunalt samarbeid eller kva kontor som har ansvaret. *(Bufdir.no; KS Digital-rolla og mottakarvalet: Rune, ikkje stadfesta skriftleg)*

Ein mogleg framtidig flyt:
1. Meldaren oppgir det hen veit (t.d. adresse eller skule). Agenten til tenesta opprettar ein sikker kanal mot agentar hos aktuelle mottakarar.
2. Agentane forhandlar med **reinska data** — t.d. kommune og sakstype — aldri innhaldet i meldinga.
3. Mottakaren sin agent svarar med eit konkret endepunkt og ein nøkkel.
4. Meldinga blir send ende-til-ende-kryptert direkte til rett mottakar, med bevis for overlevering (lag 2) og kvittering til meldaren.

Dette er P2 og P3 i praksis: kompleksiteten blir løyst hos mottakaren, og avsendaren treng ikkje kjenne korleis kommunen er organisert. Stafettpinnen kjem fram sjølv om løparen ikkje veit kven som står klar. **[Avgrensing: ein idé til utprøving, ikkje ei tilråding. Krev juridisk vurdering av ansvar ved feilruting, logging og kva som er sensitive opplysningar i forhandlingssteget.]**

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
- Mulighetsstudien tilrår seks felles tiltak, mellom anna å «fase ut eFormidling med integrasjonspunkt, og erstatte med aksesspunkter basert på eDelivery-rammeverket (PEPPOL eGovernment)» og å integrere Altinn Melding med Peppol.
- Arbeidsutkastet *eFormidling til Peppol* med ADR 0001–0018 konkretiserer løysingsarkitekturen.
- **Denne rapporten byggjer på begge og vurderer dei mot prinsippa (del 3) og trelagsmodellen (del 4).**

### 5.2 Kvifor Peppol — direkte argument
- **Lag 1 finst og fungerer i skala:** 1195 verksemder er knytte til Peppol eGovernment, 795 av dei offentlege (2025); DPI går over Peppol og har 1009 offentlege avsendarverksemder (*Meldinger og muligheter*, tabell 2). Noreg er nest største jurisdiksjon i heile Peppol-nettverket (14,6 mill. mottekne dokument i april 2026, OpenPeppol).
- **Open standard (eDelivery/AS4), fleire leverandørar, inga sentral hub** — P2, P4, P5.
- **Grensekryssande frå dag éin** — svarer på del 2.3.
- Noreg har forplikta seg til auka bruk av eDelivery (jf. studien).

### 5.3 Kvifor Peppol — indirekte argument
- Peppol krev **kapabilitetsadressering og laus kopling**; det tvingar fram gode val (P2, P3) som òg gjer det lettare å byte teknologi seinare.
- Peppol sitt avtaleverk gir ein **modell for tillit mellom kommersielle aktørar** som eGovernment elles måtte byggje sjølv.
- **Valet kan reverserast — og det gjer det tryggare.** Dersom prinsippa blir følgde (kapabilitetsadressering, laus kopling, ende-til-ende uavhengig av transport), kan transportlaget bytast utan at avsendarar og mottakarar må byggje om. Det er eit argument *for* Peppol, ikkje mot: risikoen ved å velje Peppol er avgrensa og kjend.

### 5.4 Alternativ som er vurderte
Her er alternativa for *transport og tillit* (lag 1–3). Vurderinga er førebels og skal fyllast ut med teamet.

| Alternativ | Kort | Styrke | Svakheit | Prinsipp |
|---|---|---|---|---|
| A. Vidareføre eFormidling med integrasjonspunkt | Dagens modell | Kjend, fungerer, ende-til-ende mellom integrasjonspunkt | Særnorsk, Digdir eig all programvare, «ikke egnet for varig, tverrsektoriell meldingsutveksling» (studien) | Bryt P4, P5 |
| B. Altinn som sentral formidlar for alle | Éin hub | Enkel styring, sterk kontroll | Sentral avhengnad, berre nasjonal, statsstøtte/anskaffing for kommunar | Bryt P2 (kopling til éin plattform), svak på 2.3 |
| C. Generisk eDelivery/AS4 utan Peppol | Eige nasjonalt nettverk etter EU-standard | Full nasjonal kontroll | Må byggje PKI, avtaleverk og governance sjølv; ingen nettverkseffekt | Bryt P5 |
| D. Peppol eGovernment (tilrådd) | Peppol for lag 1, ikkje-kvalifisert ERDS for lag 2, profil for lag 3 | Finst, skalerer, grensekryssande, marknad med rundt 60 norske aktørar | Avhengnad av OpenPeppol-governance; lag 2 manglar i dag | Støttar P1–P5 |
| E. Lommebok-/QERDS-kanal (EBW) | Vente på EU-kanalen | Rettsverknad, EU-brei | Ikkje vedteke, ikkje i EØS, tidleg 2028+; krev QERDS, som ingen tilbyr i Noreg i dag | P4 på sikt, ikkje no |
| F. Hybrid D + E | Peppol no, lag 3 i retning EBW | Kombinerer det som finst med det som kjem | Krev disiplin på prinsippa | Støttar P1–P6 |

**Framlegg:** D no, med F som retning. A og B er dei reelle nullalternativa; C har ingen fordel over D; E er for tidleg.

### 5.5 Konkrete tilrådingar per tema
| Tema | ADR | Tilråding (kort) | Prinsipp |
|---|---|---|---|
| Nøkkeldistribusjon | 0003 | Vurder CertPub på rett grunnlag (Bits vidarefører Locator) | P2, P5 |
| Plattformsertifikat | 0004 | Behald D, men skriv at ende-til-ende sluttar i plattforma; legg til hentemelding og lommebok som vurderte alternativ | P4, P6 |
| Konvolutt og hovud | 0005/0007 | Minimalt signert hovud i klartekst, resten kryptert til hj.4 (jf. Peppol Payment) | P1, P6 |
| Adressering | 0006 | Kapabilitet og styrte roller framfor intern struktur; forhandling på sikt | P2, P3 |
| Taushetsbelagt | 0010/0011 | Eigen kapabilitet med plikter, inkl. varsling | P3, P6 |
| Autorisasjon | 0012/0017 | Løyvet høyrer til lag 3: verifiser hos hj.4; attestasjon på sikt | P1, P2, P3 |
| Referanse-API | 0013 | Sjekk behovet; vurder å flytte eksisterande API til hj.2 | P5 |
| PQC | 0016 | Rett for lag 3; lag 1–2 til Peppol | P1 |
| Store meldingar | ope #7 | Tilrådd mønster: referanse (med hash og tilgangsstyring) i meldinga, fila hentast frå lager. Dimensjoner nettverket for vanlege meldingar (sjå 1.4) | P1, P3 |

### 5.6 Vegkart
**[Kort: no (lag 1, migrering) — neste (lag 2-bevis, profil for lag 3) — seinare (lommebok, forhandling). Kva Digdir kan forankre i digitaliseringsrundskrivet før EU-regelverket er på plass.]**

---

## Vedlegg A — Metode
**ADR og blueprint.** Digdir dokumenterer løysingsarkitekturen som eit samanhengande utkast (blueprint) med arkitekturavgjerder (ADR) etter ein fast mal: kontekst, vurderte alternativ, avgjerd, grunngjeving, konsekvensar. Det gjer avgjerdene sporbare. Rapporten legg til eit prinsipplag over ADR-ane.

**Kjelder.** Digdir sitt arbeidsutkast (versjon 8.10.2026), produktgruppestrategien (2023), *Meldinger og muligheter* (2025), Peppol-dokumentasjon og -avtaleverk, EU-regelverk, og rådgjevaren sin erfaring frå OpenPeppol. Rådgjevarvurderingar er merkte.

**Rolleskilje.** Rådgjevaren arbeider òg i OpenPeppol. Rapporten er skriven innanfor rådgjevingsoppdraget. Forhold som krev endringar i Peppol, må takast vidare i OpenPeppol sine prosessar.

**Bruk av KI-verktøy.** Arbeidet er støtta av KI-assistenten Hermes (Claude, Anthropic). Arbeidsprosessen, kontrollane og opphavet til nøkkelomgrepa er skildra i vedlegg D.

## Vedlegg B — ADR × prinsipp-matrise
**[Fyllast ut saman med teamet.]**

## Vedlegg C — Ordliste
eDelivery, ERDS/QERDS, EUBW/EBW, attestasjon, kapabilitet, hjørne 1–4, IETF MLS, Peppol MLS, SMP/SML, WMP, …

## Vedlegg D — Bruk av KI
Sjå [vedlegg-d-bruk-av-ki.md](vedlegg-d-bruk-av-ki.md).
