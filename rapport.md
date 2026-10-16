---
title: "Meldingsutveksling i endring — arkitekturgrunnlag for felles meldingsutveksling på Peppol"
versjon: 0.1 (disposisjon med utkast til tekst)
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

### 1.1 Stafettpinnen: overlevering av ansvar
Ein prosess i forvaltninga går gjennom fleire partar. På eit tidspunkt er ein part ferdig med sitt steg, og ein annan må ta over. **Meldingsutveksling er handlinga der ansvaret for neste steg blir overlevert** — som når stafettpinnen går frå ein løpar til den neste.

Det gir tre kjenneteikn:
1. **Det finst ein avsendar som gir frå seg noko, og ein mottakar som tek over.** Etter overleveringa er det mottakaren som har ansvaret for neste steg.
2. **Overleveringa har eit tidspunkt og kan provast.** Spørsmålet «når tok du over?» har juridisk tyding (fristar, vedtak, forkynning).
3. **Mottakaren vel sjølv korleis neste steg blir utført.** Avsendaren skal ikkje trenge å vite korleis mottakaren er organisert internt — berre at mottakaren kan ta imot denne typen ansvar (*kapabilitet*).

### 1.2 Skiljet mot datadeling og informasjonsforvaltning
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

### 1.3 Konsekvensar for arkitekturen
- Meldingsutveksling treng **bevis for overlevering** (kven, kva, når) — kjem att i lag 2.
- Meldingsutveksling treng **adressering til ein kapabilitet**, ikkje til ein person eller eit system.
- Meldingsutveksling kan vere ein **dialog** før overleveringa (å finne rett mottakar) — kjem att i lag 3.

**[Figur: stafettpinne over fire hjørne — C1 gir frå seg, C4 tek over, AP-ane ber pinnen.]**

---

## Del 2 — Trendar som endrar føresetnadene
Produktgruppestrategien (vedteken 7.12.2023) og mulighetsstudien (januar–juli 2025) peikar begge på EU-initiativ, digitale lommebøker og nye utvekslingsmønster, men tek ikkje stilling til korleis dei påverkar arkitekturen. Studien seier sjølv: «Vi vet i dag for eksempel ikke hvordan innføringen av eIDAS 2.0 forordningen og Digital Lommebok vil kunne påvirke behov og muligheter». Denne delen tek opp tre trendar.

### 2.1 Kunstig intelligens og språkmodellar
**Effekt 1 — fagsystem kan lagast på ein ny måte.** Med agentisk koding kan nye fagsystem byggjast og endrast i eit tempo som ikkje var mogleg før. Domenekunnskap blir viktigare, utviklarkompetanse relativt mindre viktig. *(advisory)*
- Det kan utfordre dagens forretningsmodell i sak/arkiv-marknaden: billeg hyllevare per etat/kommune, med inntening på tilpassingar og integrasjonar. *(advisory — scenario, ikkje prognose)*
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
- Autorisasjon kan uttrykkjast som attestasjon («approved supplier», autorisert tenesteleverandør) i staden for token frå ein nasjonal teneste. *(sjå 5.x om ADR 0012/0017)*
- Lommebøker kan bli endepunkt for sikker kommunikasjon — ein «reinkarnasjon av integrasjonspunktet». *(advisory)*
- EBW-forslaget legg opp til ein kvalifisert kanal for elektronisk rekommandert levering (QERDS) mellom lommebøker og offentlege organ. **[stadfest artikkel og formulering i COM(2025) 838]**

### 2.3 Internasjonalisering — digitale landegrenser blir bygde ned
- EU arbeider aktivt med å fjerne digitale grenser i den indre marknaden: Single Digital Gateway (forordning (EU) 2018/1724), Interoperable Europe Act (forordning (EU) 2024/903), eIDAS 2 og EBW.
- **Europeiske borgarar og verksemder kjem til Noreg med rettar knytte til identiteten og informasjonen sin.** Strategien har allereie «utenlandske personer med tilknytning til Norge» og «nordiske og europeiske virksomheter» som målgrupper — men løysingane er bygde for norske identifikatorar og norske tenester (KRR, Maskinporten, Altinn).
- Norsk digitalisering har hittil vore god på særnorske problem. **Den neste endringsbølgja er å leggje til rette for data- og tillitsdeling på tvers av landegrenser — sikkert og tillitsvekkjande.** *(advisory)*
- Peppol er alt eit globalt nettverk: 1029 medlemmer i 47 land, og 34 % av medlemmene utanfor Europa (OpenPeppol, mai 2026).

**[EØS-status for EBW, IEA og ViDA må stadfestast før del 2 blir ferdig.]**

---

## Del 3 — Arkitekturprinsipp
Mulighetsstudien vurderer alternativ mot seks kriterium (tilgjengelegheit, fleksibilitet, samhandlingseffektivitet, marknadsutnytting, beredskap/tryggleik/tillit, berekraft). Kriteria er gode for å velje *portefølje*. For å velje *arkitektur* trengst prinsipp som seier noko om kopling, ansvar og endring.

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
- **Juridisk sikkert:** tenesteleverandøren er under **kontrakt med kunden sin** og under Peppol-avtaleverket. I tillegg gjeld generell regelverksutvikling for alle: eIDAS, GDPR og NIS2. ISO 27001 blir obligatorisk for Peppol-tenesteleverandørar frå 1.10.2027. **[stadfest]**
- **Aksesspunktet er ikkje utan ansvar.** Det kan regulerast med godkjenning/akkreditering av tenesteleverandørar og standardkontraktar — ikkje berre med teknologi.

### 4.2 Lag 2 — ERDS: bevis med rettsverknad
- Elektronisk rekommandert levering gir **bevis for sending og mottak** med juridisk verknad, og kvalifisert variant (QERDS) med presumsjon etter eIDAS.
- Svarer direkte på stafettpinnen: *når* og *til kven* ansvaret vart overlevert.
- Peppol har i dag transportkvitteringar (AS4) og Peppol MLS (Message Level Status), men ikkje ERDS-bevis. **[vis gapanalysen kort, utan intern OpenPeppol-detalj]**
- Utkastet til Digdir har «to og eit halvt lag»: lag 2 manglar som eige lag.

### 4.3 Lag 3 — ende-til-ende: hjørne 1 og hjørne 4
- Lag 3 er annleis fordi det **involverer partane sjølve**: kryptering og signering frå C1 til C4.
- **Prisen for ekte ende-til-ende** er at kapabiliteten må finnast hos både avsendar og mottakar, i deira eigne system — ikkje berre nøklar, men òg innhald og pakking. Ende-til-ende gjer aksesspunktet til rein transport.
- Ein må alltid seie **kvar ende-til-ende sluttar**: fagsystem, verksemd, plattform (Altinn, KS, NHN, postkasseleverandør) eller lommebok.
- **Dialog i staden for melding.** Moderne protokollar som IETF MLS (Messaging Layer Security, RFC 9420) og Wallet Messaging Protocol (WMP, uavhengig utkast) gjer det mogleg å føre ein sikker dialog — ikkje berre sende ei melding. WMP har utvidingar for ERDS-bevis og eDelivery/AS4. *(WMP er eit utkast, ikkje standard.)*

### 4.4 Ein idé: agentar som finn rett mottakar
**Døme: bekymringsmelding i barnevernet.** Bekymringsmeldingar blir samla inn i ei nasjonal teneste hos Bufdir. **[stadfest namn og rolle]** Utfordringa er å finne *kva kontor eller saksbehandlar* i ein kommune som skal ha saka — utan at avsendaren må kjenne kommunen si interne organisering.

1. Avsendaren sin agent og mottakaren sin agent opprettar ein sikker kanal.
2. Agentane forhandlar med **reinska (sanitized) data** — t.d. kommune, sakstype, ev. bydel — aldri innhaldet i meldinga.
3. Mottakaren sin agent svarar med eit konkret endepunkt og ein nøkkel.
4. Meldinga blir send ende-til-ende-kryptert direkte til rett mottakar, med bevis for overlevering (lag 2).

Dette er P2 og P3 i praksis: kompleksiteten blir løyst hos mottakaren, og avsendaren treng ikkje vite noko om han. **[Avgrensing: ein idé til utprøving, ikkje ei tilråding. Krev juridisk vurdering av ansvar, logging og kva som er sensitive opplysningar i forhandlingssteget.]**

### 4.5 Kven eig kva lag?
| Lag | Kven eig | Kva Digdir kan gjere no |
|---|---|---|
| 1 | OpenPeppol (globalt), DFØ (nasjonalt), Digdir (eGovernment-domenet) | Bruke dei lovlege dørene: domenekrav, PASR, lokale utvidingar |
| 2 | eIDAS/QTSP-regimet + Peppol (gap) | Definere kva bevis forvaltninga treng; følgje ERDS-arbeidet |
| 3 | Partane og plattformene | Profil for ende-til-ende, nøkkeldistribusjon, attestasjonar |

Kvantesikring (PQC) er eit døme: lag 3 kan Digdir løyse sjølv (ADR 0016), medan lag 1 og 2 må løysast av Peppol som heilskap.

---

## Del 5 — Frå arkitektur til løysing: tilrådingar

### 5.1 Utgangspunktet: Digdir sitt arbeid
- Mulighetsstudien tilrår seks felles tiltak, mellom anna å «fase ut eFormidling med integrasjonspunkt, og erstatte med aksesspunkter basert på eDelivery-rammeverket (PEPPOL eGovernment)» og å integrere Altinn Melding med Peppol.
- Arbeidsutkastet *eFormidling til Peppol* med ADR 0001–0018 konkretiserer løysingsarkitekturen.
- **Denne rapporten byggjer på begge og vurderer dei mot prinsippa (del 3) og trelagsmodellen (del 4).**

### 5.2 Kvifor Peppol — direkte argument
- **Lag 1 finst og fungerer i skala:** 1195 verksemder i Peppol eGovernment, DPI over Peppol, Noreg nest største jurisdiksjon i nettverket (14,6 mill. dokument i april 2026). **[sjekk tal mot studien og SPCM]**
- **Open standard (eDelivery/AS4), fleire leverandørar, inga sentral hub** — P2, P4, P5.
- **Grensekryssande frå dag éin** — svarer på del 2.3.
- Noreg har forplikta seg til auka bruk av eDelivery (jf. studien).

### 5.3 Kvifor Peppol — indirekte argument
- Peppol krev **kapabilitetsadressering og laus kopling**; det tvingar fram gode val (P2, P3) som òg gjer det lettare å byte teknologi seinare.
- Peppol sitt avtaleverk gir ein **modell for tillit mellom kommersielle aktørar** som eGovernment elles måtte byggje sjølv.
- **Same arkitektur fungerer utan Peppol:** dersom prinsippa blir følgde, er valet reversibelt (P4). Det er eit argument *for* Peppol, ikkje mot — risikoen ved å velje det er avgrensa.

### 5.4 Alternativ som er vurderte
**[Kort og ærleg: vidareføre integrasjonspunktet; Altinn som sentral formidlar; generisk eDelivery/AS4 utan Peppol; QERDS-/lommebokkanal; hybrid. Vurder mot P1–P6.]**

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
| Store meldingar | ope #7 | Ta utgangspunkt i reelle bruksmønster; store filer høyrer ikkje heime i meldinga | P1 |

### 5.6 Vegkart
**[Kort: no (lag 1, migrering) — neste (lag 2-bevis, profil for lag 3) — seinare (lommebok, forhandling). Kva Digdir kan forankre i digitaliseringsrundskrivet før EU-regelverket er på plass.]**

---

## Vedlegg A — Metode
**ADR og blueprint.** Digdir dokumenterer løysingsarkitekturen som eit samanhengande utkast (blueprint) med arkitekturavgjerder (ADR) etter ein fast mal: kontekst, vurderte alternativ, avgjerd, grunngjeving, konsekvensar. Det gjer avgjerdene sporbare. Rapporten legg til eit prinsipplag over ADR-ane.

**Kjelder.** Digdir sitt arbeidsutkast (versjon 8.10.2026), produktgruppestrategien (2023), *Meldinger og muligheter* (2025), Peppol-dokumentasjon og -avtaleverk, EU-regelverk, og rådgjevaren sin erfaring frå OpenPeppol. Rådgjevarvurderingar er merkte.

**Rolleskilje.** Rådgjevaren arbeider òg i OpenPeppol. Rapporten er skriven innanfor rådgjevingsoppdraget. Forhold som krev endringar i Peppol, må takast vidare i OpenPeppol sine prosessar.

**Bruk av KI-verktøy.** Arbeidet er støtta av KI-assistenten Hermes (Claude-modell frå Anthropic). Verktøyet er brukt til å strukturere kjeldemateriale i ein kunnskapsbase, samanlikne ADR-ar mot kjelder, lage utkast til presentasjonar og tekst, og finne inkonsistensar. Alle faglege vurderingar, tilrådingar og konklusjonar er rådgjevaren sine. Faktapåstandar er kontrollerte mot kjeldene; påstandar utan skriftleg kjelde er merkte. **[Skildr konkret døme på at kontrollen fanga feil — det styrkjer truverdet.]**

## Vedlegg B — ADR × prinsipp-matrise
**[Fyllast ut saman med teamet.]**

## Vedlegg C — Ordliste
eDelivery, ERDS/QERDS, EUBW/EBW, attestasjon, kapabilitet, hjørne 1–4, IETF MLS, Peppol MLS, SMP/SML, WMP, …
