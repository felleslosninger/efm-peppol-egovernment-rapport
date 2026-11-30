---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/adr/0002-sr-light-som-det-eine-oppslaget-til-avsendaren.html
ingested: 2026-11-30
sha256: 336802d406d10bf4c4a4152c5f6f8573bd4e0ee583faf753aa8424e6642ac433
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](../index.md)

# ADR 0002: SR-light som det eine oppslaget til avsendaren

* **Status:** Foreslått
* **Dato:** 2026-11-02
* **Erstattar:** ingen
* **Erstatta av:** -
* **Gjeld:** Arkitektur

## Kontekst

Før avsendaren kan sende ei melding, må han vite to ting:

* **Kva deltakar-ID meldinga skal adresserast til.** Det er ikkje alltid organisasjonsnummeret til mottakaren. SML/SMP finn aksesspunktet når deltakar-ID-en er kjend, men seier ikkje kva deltakar-ID som skal brukast.
* **Kva krypteringsnøkkel innhaldet skal krypterast til.** SMP-en inneheld AS4-sertifikatet til aksesspunktet, ikkje krypteringsnøkkelen til mottakaren. Nøkkelen ligg i nøkkelregisteret (ADR 0003).

Kva svaret blir, avheng av tenesta og mottakaren:

* **Mottakar som tek imot sjølv (DPO):** deltakar-ID-en er organisasjonsnummeret til mottakaren, og nøkkelen er den eigne nøkkelen til mottakaren.
* **Kommune via KS (DPF):** kommunen er registrert i SMP bak aksesspunktet til KS. Deltakar-ID-en er organisasjonsnummeret til kommunen, men nøkkelen er plattformsertifikatet til KS (ADR 0004).
* **Altinn Melding (DPV):** er mottakaren ikkje registrert i SMP for prosessen, går meldinga til Altinn Melding som fallback, med deltakar-ID-en og plattformsertifikatet til Altinn.
* **Norsk helsenett (DPH):** avsendaren adresserer på HER-id eller fødselsnummer. Meldinga går til deltakar-ID-en til NHN og blir kryptert til plattformsertifikatet til NHN (ADR 0029).
* **Meldingar til innbyggjarar (DPI):** leveringsvegen blir vald ut frå opplysningar i KRR om reservasjon, varsling og digital postkasse. Svaret kan vere ein digital postkasse, utskriftstenesta eller Altinn Melding. Har innbyggjaren ikkje aktiv digital postkasse, vel avsendaren mellom utskriftstenesta og Altinn Melding (ADR 0014).

Nokre reglar avgrensar kva svar som er lov. Taushetsbelagt skal ikkje sendast til ein mottakar eller ei plattform som ikkje kan ta imot det, heller ikkje som fallback (ADR 0011). I migreringsperioden må avsendaren òg vite om meldinga skal gå over Peppol eller over løysinga med integrasjonspunkt (ADR 0030, ADR 0033).

Deltakar-ID og nøkkel må høyre saman. Blir ei plattform valt som leveringsveg, må innhaldet krypterast til plattformsertifikatet. Valet av leveringsveg må difor gjerast før meldinga blir kryptert.

I løysinga med integrasjonspunkt gjer Service Registry alt dette. Valet her avgjer òg kvar reglane for meldingar til innbyggjarar skal liggje. ADR 0014 byggjer på denne ADR-en. Spørsmålet er kvar logikken for å finne leveringsveg og krypteringsnøkkel skal liggje i Peppol-modellen.

## Vurderte alternativ

* **A — Avsendaren gjer oppslaga og følgjer reglane sjølv**: avsendaren slår opp i SML/SMP, nøkkelregisteret og KRR. Kvar fagsystemleverandør implementerer reglane for fallback, meldingar til Norsk helsenett og meldingar til innbyggjarar etter ein felles spesifikasjon.
  + **Fordel:** ingen sentral komponent og ikkje noko bibliotek å forvalte.
  + **Ikkje valt:**
    - Kvar avsendar må integrere seg mot SML/SMP, nøkkelregisteret og KRR.
    - Reglane blir implementerte like mange gonger som det finst fagsystemleverandørar, og leverandørane kan tolke dei ulikt.
    - Blir reglane endra, må alle leverandørane endre implementasjonen sin.
* **B — Avsendaren gjer oppslaga sjølv, med eit felles bibliotek**: som A, men reglane ligg i eit referansebibliotek frå Digdir som avsendarane tek inn i systema sine.
  + **Fordel:** ingen sentral komponent, og reglane blir tolka likt.
  + **Ikkje valt:**
    - Kvar avsendar må framleis integrere seg mot SML/SMP, nøkkelregisteret og KRR.
    - Biblioteket må haldast oppdatert hos kvar avsendar, og ei regelendring slår ikkje igjennom før alle har oppdatert.
* **C — Oppslaget i aksesspunktet til avsendaren, som eit API til hjørne 1**: aksesspunktet har logikken for oppslag og reglar, og tilbyr han som eit API. Fagsystemet spør aksesspunktet før kryptering og får tilbake deltakar-ID og krypteringsnøkkel.
  + **Fordel:**
    - Fagsystemet har eitt grensesnitt, både for oppslag og sending.
    - Ingen sentral komponent hos Digdir.
    - Aksesspunktet slår opp i SML/SMP uansett.
  + **Ikkje valt:**
    - Krypteringsnøkkelen kjem frå aksesspunktet. Er aksesspunktet kompromittert, kan avsendaren få ein falsk nøkkel, og meldinga kan då lesast av andre enn mottakaren.
    - Reglane blir spreidde hos alle aksesspunktleverandørane, som kan tolke dei ulikt, og ei regelendring krev at alle oppdaterer.
    - Kvar aksesspunktleverandør må integrere seg mot nøkkelregisteret og KRR.
    - Det stiller krav til aksesspunkta ut over Peppol.
* **D — Ruting i aksesspunktet etter kryptering**: fagsystemet sender meldinga til aksesspunktet sitt, som slår opp i SML/SMP og rutar ho til mottakaren, til ei plattform eller til Altinn.
  + **Fordel:** fagsystemet slepp både oppslag og reglar.
  + **Ikkje valt:**
    - Avsendaren må kjenne krypteringsnøkkelen før meldinga blir kryptert. Når meldinga kan gå til ei plattform med eige sertifikat, kan ikkje rutevalet liggje etter krypteringa.
    - Avsendaren kan ikkje velje mellom utskriftstenesta og Altinn Melding for meldingar til innbyggjarar (ADR 0014).
* **E — Alt blir registrert i SML/SMP**: alle verksemder blir registrerte i SMP, med Altinn som endepunkt for dei som ikkje tek imot sjølv, og krypteringsnøkkelen blir publisert i SMP. Det vanlege Peppol-oppslaget gir då svaret.
  + **Fordel:** reinast Peppol, og oppslaget treffer alltid for verksemder.
  + **Ikkje valt:**
    - Tyngst å innføre og forvalte, sidan alle verksemder må registrerast og haldast oppdaterte.
    - Krypteringsnøkkelen skal ikkje liggje i SMP (ADR 0003).
    - Innbyggjarar og HER-id-ar er ikkje deltakarar i Peppol. Meldingar til innbyggjarar og til Norsk helsenett treng difor framleis eit oppslag utanfor SML/SMP.
* **F — SR-light, sentralt oppslag hos Digdir**: ei slanka vidareføring av dagens Service Registry. Avsendaren gjer eitt oppslag med mottakar og prosess. SR-light slår opp i SML/SMP, nøkkelregisteret og KRR, brukar reglane og returnerer deltakar-ID og krypteringsnøkkel.
  + **Fordel:**
    - Avsendaren treng verken reglane for leveringsveg eller integrasjonar mot nøkkelregisteret og KRR.
    - Same oppslag for alle tenestene.
    - Regelendringar krev inga utrulling hos avsendarane.
    - Deltakar-ID og nøkkel kjem i same svar og høyrer saman.
  + **Ulempe:** ein sentral komponent som Digdir må drifte, og som må vere tilgjengeleg når avsendaren sender.

## Avgjerd

Vi foreslår **alternativ F — SR-light**: avsendaren gjer eitt oppslag mot SR-light med mottakar og prosess. Svaret inneheld deltakar-ID-en meldinga skal adresserast til, og krypteringsnøkkelen innhaldet skal krypterast til. Det gjeld alle tenestene, inkludert Altinn-fallback, meldingar til Norsk helsenett og meldingar til innbyggjarar. ADR 0014 byggjer på denne avgjerda og legg difor òg reglane for meldingar til innbyggjarar i SR-light.

* Det er ikkje eit krav at kundane brukar SR-light. Dei som har enkle behov, kan implementere tilsvarande oppslag sjølve. Det gjeld til dømes dei som sender til mottakarar som tek imot sjølv.

## Grunngiving

* **Det som vog tyngst:** Altinn-fallback for verksemder (DPV).
  + Der avheng svaret av om mottakaren er registrert i SMP for prosessen, og leveringsvegen kan bli Altinn, med plattformsertifikatet til Altinn.
  + For mottakarar som tek imot sjølv (DPO) og kommunar via KS (DPF) er oppslaget ikkje strengt nødvendig, men det gir avsendaren same oppslag uansett teneste.
  + Meldingar til Norsk helsenett (DPH) går alltid til same deltakar-ID.
  + Meldingar til innbyggjarar (DPI) går over Peppol i dag.
* **Reglane blir forvalta éin stad:** fallback, reglane for meldingar til innbyggjarar og avgrensingane for taushetsbelagt ligg i SR-light. Blir dei endra, slår det igjennom for alle avsendarar med ein gong. Kundane må verken skrive om løysingane sine eller oppdatere felles bibliotek.
* **Deltakar-ID og nøkkel kan ikkje kome i utakt:** begge kjem frå same svar. Blir ei plattform valt som leveringsveg, følgjer plattformsertifikatet med.
* **Eitt oppslag for alle tenestene:** avsendaren forheld seg til same oppslag uansett teneste, og slepp å vite på førehand korleis mottakaren kan nåast.
* **Færre integrasjonar hos avsendaren:** avsendaren treng ikkje integrere seg mot nøkkelregisteret og KRR, og treng ikkje vite om nøkkelen ligg i CertPub eller Virksert. Ein avsendar kan likevel slå opp direkte i CertPub om han vil, når den løysinga er i drift.
* **Gjenbruk:** SR-light er ei slanka vidareføring av dagens Service Registry.

## Konsekvensar

* **Positivt:**
  + Avsendaren treng ingen reglar for leveringsveg sjølv.
  + Klientane blir enklare.
  + Regelendringar krev inga utrulling hos avsendarane.
* **Negativt:** ein sentral komponent som Digdir må drifte, og som må vere tilgjengeleg når avsendaren sender.
* **Risiko / føresetnader:**
  + SR-light hentar nøklane frå nøkkelregisteret, som er CertPub, med Virksert som reserve (ADR 0003). Korleis CertPub skal brukast i praksis, er ikkje avklart.
  + Altinn er registrert i SMP med sitt eige organisasjonsnummer for mottak av dokumenttypane. SR-light returnerer organisasjonsnummeret og plattformsertifikatet til Altinn når Altinn er leveringsvegen.
  + Korleis SR-light veit om reglane for vedtak eller informasjon til innbygger gjeld, avheng av ADR 0035.
  + I migreringsperioden kan SR-light òg svare at meldinga ikkje kan sendast over Peppol. Då går ho på løysinga med integrasjonspunkt (ADR 0030, ADR 0031). Ein avsendar utan integrasjonspunkt når då ikkje mottakaren, og meldinga går ikkje til Altinn Melding som fallback (ADR 0033).

## Praktiske reglar

* **Gjer dette:**
  + La avsendaren bruke svaret frå SR-light som det er.
  + La reglane for leveringsveg liggje i SR-light.
* **Ikkje gjer dette:**
  + Ikkje krev at avsendaren implementerer reglane for leveringsveg sjølv.
  + Ikkje legg reglane for leveringsveg i aksesspunktet.
  + Ikkje lagre nøklar i SR-light. Nøkkelen skal alltid hentast frå nøkkelregisteret.
