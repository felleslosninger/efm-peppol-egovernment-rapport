---
title: ADR 0005 og 0007 samanlikna med Peppol Payment (Enhanced Peppol eDelivery)
created: 2026-10-06
updated: 2026-10-20
type: samanlikning
tags: [analyse, adr, meldingsformat, kryptering, integritet, status, peppol]
sources:
  - "[[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/0005-administrativemessage-som-felles-peppol-konvolutt]]"
  - "[[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/0007-innholdet-i-det-signerte-meldingshodet]]"
  - "[[kunnskapsbase/raw/payment-rulebook/rulebook-1.1.0]]"
  - "[[kunnskapsbase/raw/payment-rulebook/step-2-metadata]]"
  - "[[kunnskapsbase/raw/payment-rulebook/step-3-inner-asic]]"
  - "[[kunnskapsbase/raw/payment-rulebook/step-4-sbdh-in-outer-asic]]"
  - "[[kunnskapsbase/raw/payment-rulebook/step-5-outer-asic]]"
provenance: advisory
confidence: high
---

# ADR 0005 og 0007 samanlikna med Peppol Payment

> [!summary] Kort svar
> **Nei, dei er ikkje utforma likt, og ADR 0005 skildrar Payment-mønsteret upresist.** Begge løyser same problem: signert metadata i klartekst og kryptert innhald i éin SBD-payload. Payment gjer det med **to ASiC-E-lag**. Det ytre laget er signert og ukryptert og ber ein SBDH-kopi; det indre laget er kryptert og ber forretningsdokumentet og metadata for behandling hos mottakaren. ADR 0005 vel ein **XML-konvolutt med JWT + ASiC-E**. ADR-en forkastar alternativ A med grunngjevinga at meldingshovudet blir ulesbart når pakka er kryptert, og viser til Payment. Men i Payment ligg hovudet nettopp *ikkje* inne i den krypterte delen.
> Fakta om Payment: *anchored* (Rulebook v1.1.0 og payment-g1-package). Vurderingane: *advisory*.

## Strukturane side om side
```
Peppol Payment (Rulebook 8.2.5–8.3.1, pakkesteg 2–6)      eGovernment-utkastet (ADR 0005/0007/0009)
SBD                                                        SBD
├── SBDH (ruting hj.2/3)                                   ├── SBDH (ruting hj.2/3)
└── Payload = YTRE ASiC-E  (signert, ikkje kryptert)       └── Payload = AdministrativeMessage (XML)
    ├── sbdh.xml   ← SBDH-kopi, signert av avsendar            ├── JWT (signert meldingshovud, klartekst)
    ├── content.asice.p7m  ← CMS AES256-GCM                    │     adressering, finkorna adressering,
    │   └── INDRE ASiC-E  (signert)                            │     Maskinporten-token, prioritet, status …
    │       ├── content.xml   (ISO 20022)                      └── ASiC-E (CMS-kryptert) — valfri
    │       ├── metadata.xml  (CustomerId, UserId)                   forretningsmelding + vedlegg
    │       └── signatur(ar): verksemdsertifikat (+ banksertifikat)
    └── META-INF: manifest (hash etter kryptering) + CAdES-signatur
```

| Aspekt | Peppol Payment | ADR 0005 (eGovernment) |
|---|---|---|
| Konvolutt i payload | Ytre ASiC-E | AdministrativeMessage (XML) |
| Signert metadata i klartekst | `sbdh.xml` i ytre ASiC, CAdES-signert; manifesthash laga **etter** kryptering, så integriteten kan sjekkast utan dekryptering ^[kunnskapsbase/raw/payment-rulebook/step-5-outer-asic.md] | JWT, signert med verksemdsertifikat |
| Kva metadata som er i klartekst | Berre SBDH-felt: partar, dokumenttype, prosess, `InstanceIdentifier` | Alt som hj.2–4 skal handle på: finkorna adressering, autorisasjon, prioritet, statusar, referansar |
| Metadata for behandling hos mottakaren | `metadata.xml` (CustomerIdentifier, UserIdentifier) **inne i den krypterte, indre ASiC-en** ^[kunnskapsbase/raw/payment-rulebook/step-3-inner-asic.md] | I JWT-en, i klartekst for AP-ane (ADR 0007); for DPH kan det vere fødselsnummer (ADR 0006) |
| Autorisasjon | Banksertifikat-signatur inne i indre ASiC (eller godkjenning i nettbanken) ^[kunnskapsbase/raw/payment-rulebook/rulebook-1.1.0.md] | Maskinporten-token i JWT-en |
| Kryptering | CMS, **AES256-GCM** (autentisert) | CMS, AES-256-CBC (ikkje autentisert, jf. O10) |
| Nøkkeloppslag | CertPub (deltakar + prosess) | Virksert via SR-light (ADR 0003) |
| Kvitteringar | MDN med SHA-512 (AP), RC4 mottaksstadfesting og RC4b unntak (sluttmottakar) | Statusar i JWT, Peppol MLS |
| Bevis | **REM-bevis (ETSI)**: AP lagar, signerer og lagrar ^[kunnskapsbase/raw/payment-rulebook/rulebook-1.1.0.md] | Ingen eksplisitte bevis (lag 2 manglar) |
| Meldingar utan dokument | Eigne dokumenttypar (RC4/RC4b) | JWT åleine, utan ASiC-E |

## Kor ADR 0005 skildrar Payment upresist
Alternativ A i ADR 0005: «dokumentpakken legges rett i SBD-en, og det signerte meldingshodet legges inne i pakken … Ikke valgt: pakken kan være kryptert, så meldingshodet blir ulesbart for aksesspunkt og mottaksplattform … Peppol Payment løser betalingsfiler i ASiC-E slik.» ^[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/0005-administrativemessage-som-felles-peppol-konvolutt.md]

I Payment er det berre den **indre** ASiC-en som er kryptert. Den **ytre** ASiC-en ber `sbdh.xml` i klartekst, signert av avsendaren, og integriteten kan sjekkast utan å dekryptere. Payment har altså allereie det ADR 0005 etterlyser: signert, lesbar metadata saman med kryptert innhald i éin payload. Payment har med vilje lite metadata i klartekst og legg resten i den krypterte delen.

Eit korrekt alternativ A' ville vore: **ytre ASiC-E med signert meldingshovud (t.d. JWT eller tilsvarande) + kryptert indre ASiC-E**. ADR-en har ikkje vurdert det.

## Det som talar for ADR 0005 sitt val
- **Maskinporten-token** passar naturleg i ein JWT; Payment løyser autorisasjon annleis (banksertifikat).
- **Statusar utan dokument** blir lette: ein JWT utan pakke, i staden for eigne dokumenttypar.
- **DPI-presedens:** Innbyggerpost er same konstruksjon og er i drift på Peppol eGovernment, så avsendarar og AP-ar kjenner mønsteret.
- **Lesbarheit for mellomledd:** å lese felt i ein JWT er enklare enn å opne ein ytre ASiC og verifisere CAdES.
- **Tenestenøytralitet:** éin konvolutt for DPO, DPV, DPF og DPH.

## Det Payment gjer som eGovernment kan lære av
1. **Metadata bak mottakaren si dør er kryptert.** `CustomerIdentifier`/`UserIdentifier` ligg inne i den krypterte delen. Det er nettopp skiljet i trelagsmodellen ([[kunnskapsbase/omgrep/trelagsmodellen]]): ruting bak døra er berre synleg for mottakaren. For eGovernment tilsvarar det finkorna adressering (HER-id, fnr), som i dag ligg i klartekst i JWT-en.
2. **Bevis er spesifisert.** REM-bevis frå AP-ane og RC4/RC4b frå sluttmottakaren gir eit revisjonsspor, som er eit fungerande lag 2 i liten skala. Payment er såleis eit norsk Peppol-døme som allereie har alle tre lag.
3. **Autentisert kryptering:** AES256-GCM i staden for CBC.
4. **Manifesthash etter kryptering:** integriteten kan sjekkast utan dekryptering.
5. **Fleire signaturar:** verksemdsegl og banksignatur i same pakke. Tilsvarande kunne ein lagt inn signatur frå sakshandsamar eller eit vedtak.

## Konsekvens for ADR 0005
Ikkje nødvendigvis eit anna val; JWT-konvolutten har reelle føremoner. Men grunngjevinga mot A byggjer på ei feil skildring av presedensen, og A' (dobbel ASiC) er ikkje vurdert. Framlegg til Digdir:
- Rett skildringa av Payment i alternativ A, og vurder A' eksplisitt.
- Uansett konvolutt: flytt metadata for behandling bak mottakaren si dør inn i den krypterte delen (jf. ADR 0006/0007), slik Payment gjer.
- Vurder AES-GCM (O10), og REM- eller ERDS-bevis for lag 2 etter Payment-mønsteret.


## ADR 0007: kva meldingshovudet skal bere
ADR 0007 har status **Foreslått**, så dette kan framleis påverkast. ADR-en forkastar alternativ A (*minimalt meldingshovud*: identitet, tid, partar, autorisasjon og binding til pakka) fordi «mellomledd og mottaksplattform kan ikke prioritere, varsle eller rute internt før dekryptering». Ho vel D: all ikkje-sensitiv metadata som hj.2–4 skal handle på, i klartekst i JWT-en. ^[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/0007-innholdet-i-det-signerte-meldingshodet.md]

**Payment har i praksis valt alternativ A, og det fungerer i drift.** Den signerte klartekstdelen er ein SBDH-kopi med partar, dokumenttype, prosess, `InstanceIdentifier` og `CreationDateAndTime`. Alt som mottakaren treng for intern behandling (`metadata.xml`), og all autorisasjon (banksignatur), ligg i den krypterte delen. ^[kunnskapsbase/raw/payment-rulebook/step-4-sbdh-in-outer-asic.md] ^[kunnskapsbase/raw/payment-rulebook/step-3-inner-asic.md]

### Lærdom 1 · Skil mellom hj.2/3 og hj.4
Grunngjevinga i ADR 0007 slår saman to ulike lesarar:
| Lesar | Kva han treng før dekryptering | Dekrypterer han? |
|---|---|---|
| hj.2/3, kommersielle AP-ar | Ruting (SBDH) og kanskje prioritet | Nei |
| hj.4, mottakar eller plattform (Altinn, KS, NHN) | Kva pakka er, og at ho er autentisk | **Ja.** Ifølgje ADR 0004 krypterer avsendaren til plattforma sitt sertifikat |

Sidan hj.4 dekrypterer uansett, kan instruksjonar til plattforma (varsling, sikkerheitsnivå), finkorna adressering og referansar liggje i den **krypterte** delen utan at nokon mistar noko. I klartekst treng berre det hj.2/3 faktisk brukar liggje. Det er den same delinga som i trelagsmodellen ([[kunnskapsbase/omgrep/trelagsmodellen]]): transportmetadata for AP-ane, ruting bak døra berre for mottakaren.

### Lærdom 2 · Bruk SBDH-strukturen om att i den signerte klartekstdelen
Payment signerer ein kopi av SBDH-en (`StandardBusinessDocumentHeader` som rotelement) i den ytre ASiC-en. Då kjem `InstanceIdentifier` og `CreationDateAndTime` med på kjøpet, med same semantikk som AP-ane kjenner. JWT-skjemaet i utkastet (`jsonforjwt.json`) manglar nettopp desse to felta ([[kunnskapsbase/omgrep/signert-meldingshovud]]).

### Lærdom 3 · Autorisasjon som signatur, ikkje berartoken
Payment løyser autorisasjon på forretningsnivå med ein **signatur** frå banksertifikatet på innhaldet (eller godkjenning i nettbanken), inne i den krypterte delen. Kven som godkjende, ligg som `UserIdentifier` («account owner or a power of attorney»). ^[kunnskapsbase/raw/payment-rulebook/rulebook-1.1.0.md] ADR 0007 legg Maskinporten-tokenet, som er eit berartoken, i klartekst for AP-ane. Lærdommen er å la autorisasjonsbeviset vere ikkje-gjenbrukbart (signert påstand) eller kryptert til hj.4, som er den som kontrollerer det.

### Lærdom 4 · Metadata-semantikk er bilateral
«The actual content values to be included in the metadata file will be governed by the agreement between the business partners. The default setup is that the metadata attributes are not in use.» ^[kunnskapsbase/raw/payment-rulebook/rulebook-1.1.0.md] Payment held nettverksfelta minimale og lèt partane avtale resten. `Division` er alt *Deprecated*. ADR 0007 seier sjølv at «enhver ny kategori er en endring i et signert format som alle parter må følge». Payment-mønsteret avgrensar kva som må styrast i fellesskap.

### Lærdom 5 · Status og tenestenivå utanfor hovudet
- **Status:** Payment sender RC4 og RC4b som eigne meldingar frå sluttmottakaren, kopla med `InstanceIdentifier`. Mellom AP-ane brukar han MDN og REM-bevis. Statusar ligg ikkje i noko felles hovud. ADR 0007 held statusar i hovudet, og spørsmålet er framleis ope (kap. 7).
- **Prioritet:** Payment har ingen prioritet per melding. Tenestenivået står i krava til AP-ane (Enhanced Peppol: tidsfristar for kvittering, oppfølging etter 30 min). Om prioritet i hovudet faktisk blir brukt av AP-ane, er eit ope spørsmål i ADR 0007, og Payment tyder på at SLA i AP-profilen kan vere nok.

### Framlegg til ADR 0007
1. Del D i to: **D1** felt for hj.2/3 i signert klartekst (minimalt, gjerne som SBDH-kopi), og **D2** felt for hj.4 i den krypterte delen (instruksjonar, finkorna adressering, referansar, autorisasjon).
2. Ta inn Payment som eit vurdert alternativ: «minimalt hovud, resten kryptert til hj.4», med erfaring frå drift.
3. Avklar prioritet og status saman med lag 2 (bevis), ikkje som felt i hovudet.

## Oppfølging 20.10: JWT og ASiC i arbeidsutkastet til teamet
Frå Slack-diskusjon 20.10.2026 (Randi Eggum, Joachim Hagheim, Rune):
- **Randi:** i AdministrativeMessage er det tenkt ein JWT med det hj.3 treng, og ein ASiC med resten — altså alt i same retning som framlegget. JWT-skjemaet seier «kun ting som er nødvendig for å rute meldingen», men inneheld òg hj.4-spesifikke felt, t.d. `asicEntryPoint` (kvar hj.4 skal byrje i ASiC-en). Alternativ: alt (JWT og ASiC) er til hj.4, og hj.3 rutar på vegner av hj.4. *(Arbeidsutkast, ikkje i det publiserte utkastet.)*
- **Joachim:** rart å kode JSON inn i XML når hj.3 alt handterer XML; signering kan gjerast i XML òg. Viss alt utanom SBDH er til hj.4, er det som i e-faktura. Signert JWT betyr at han må vere tilgjengeleg for hj.4 for å samanlikne med ev. transformert innhald.
- **Randi:** signerer hj.1, kan ikkje hj.2 transformere.

**Rune si oppklaring:**
1. Poenget er å vere medviten om **kva informasjon som blir lagd kvar, for kva bruk**. I Payment er det tre nivå: ytre konvolutt for ruting (hj.2/hj.3), indre konvolutt for ruting *inne i* hj.4, og nyttelast for prosessering i mottakarsystemet.
2. Når treng hj.3 eigentleg informasjon? Truleg berre når same aktør er hj.3+4.
3. Hj.3 sitt ansvar er avgrensa — sjå [[kunnskapsbase/omgrep/hjorne-ansvar]].
4. **Kryptering stoppar transformasjon, ikkje signering.** Er innhaldet berre signert, kan hj.2 transformere og signere på nytt, og ta vare på originalen som bevis.
5. Opphavet til JWT-en må teamet spørje Espen om; Rune er samd med Joachim i at det er uklart kvifor han trengst.

**Konsekvens for framlegget D1/D2:** utkastet er nærare framlegget enn det e-posten gav inntrykk av. Det som står att, er å (a) flytte hj.4-felt som `asicEntryPoint` inn i den krypterte delen, (b) avklare om hj.3 treng noko anna enn SBDH, og (c) vurdere XML-signatur i staden for JWT.

## Relatert
[[kunnskapsbase/omgrep/administrativemessage-og-meldingsstruktur]] · [[kunnskapsbase/omgrep/signert-meldingshovud]] · [[kunnskapsbase/einingar/certpub]] · [[kunnskapsbase/omgrep/transport-og-store-meldingar]] · [[kunnskapsbase/vurderingar/inkonsistensar-i-utkastet]] · [[kunnskapsbase/adr/adr-register]]
