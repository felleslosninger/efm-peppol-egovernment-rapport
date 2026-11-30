---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/adr/0037-eksterne-vedlegg-til-forretningsmeldinga.html
ingested: 2026-11-30
sha256: fb1f5a0945cc625ae4b2e6a7259ec1d6381ec80525338d2ce6eaa2dc8185bf92
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](../index.md)

# ADR 0037: Eksterne vedlegg til forretningsmeldinga

* **Status:** Avgjort
* **Dato:** 2026-11-30
* **Erstattar:** ingen
* **Erstatta av:** -
* **Gjeld:** Arkitektur, Meldingsformat, Sikkerheit

## Kontekst

Forretningsmeldinga og vedlegga ligg i dokumentpakka, som er ein ASiC-E-container (ADR 0009, ADR 0027). Aksesspunkta må støtte meldingar opptil 1 GB, og meldingane bør vere så små og strukturerte som mogleg (ADR 0019).

Eit **eksternt vedlegg** er eit vedlegg som ikkje ligg i dokumentpakka. Forretningsmeldinga har i staden ein referanse til vedlegget. Referansen er ei lenkje til eit eksternt lager, saman med informasjon om kva autentisering og autorisasjon som gjeld for å hente vedlegget. eFormidling har ikkje støtte for eksterne vedlegg i dag.

Figuren viser ei AdministrativeMessage der forretningsmeldinga viser til to vedlegg i dokumentpakka og eitt vedlegg i eit eksternt lager:

```mermaid
graph LR
    subgraph AM["AdministrativeMessage"]
        JWT["Signert meldingshovud (JWT)"]
        subgraph DP["Dokumentpakke (ASiC-E-container)"]
            FM["Forretningsmelding"]
            V1["Vedlegg 1"]
            V2["Vedlegg 2"]
        end
    end
    subgraph LAGER["Eksternt lager"]
        V3["Vedlegg 3"]
    end
    JWT ~~~ FM
    FM -->|"viser til"| V1
    FM -->|"viser til"| V2
    FM -.->|"viser til med lenkje og fingeravtrykk"| V3
```

Eksterne vedlegg kan vere nyttige på fire måtar:

* **Felles informasjon til mange mottakarar:** i dag blir same vedlegg sendt i kvar melding, til dømes ein PDF med generell informasjon. Eit eksternt vedlegg blir lagra éin gong, og kvar mottakar hentar det.
* **Mindre dokumentpakker:** når vedlegg ligg utanfor, blir dokumentpakka mindre. Meldingane blir då enklare og raskare å sende over Peppol.
* **Vedlegg over 1 GB:** forretningsmeldinga kan vise til vedlegg som er større enn grensa på 1 GB i ADR 0019. Dei eksterne lagera har API-ar som strøymer filene. Store overføringar er då ikkje eit spørsmål om minne, men om kor lang tid overføringa tek.
* **Lenkjer til anna enn filer:** ei ekstern lenkje treng ikkje vise til eit filvedlegg. Ho kan òg vise til ei teneste hos avsendaren, der mottakaren går frå sitt eige system og over i tenesta. Det gir PunchOut-funksjonalitet. PunchOut-funksjonalitet finst andre stader i Peppol, sjå [Peppol BIS Punch Out 3.1](https://docs.peppol.eu/poacc/upgrade-3/profiles/18-punchout/).

Eksterne vedlegg er ikkje heilt ukjende i Peppol. Peppol BIS Billing 3.0 (EHF) har støtte for lenkjer til eksterne vedlegg, i `cac:AdditionalDocumentReference/cac:Attachment/cac:ExternalReference/cbc:URI`, sjå [Peppol BIS Billing 3.0, BT-124](https://docs.peppol.eu/poacc/billing/3.0/syntax/ubl-invoice/cac-AdditionalDocumentReference/cac-Attachment/cac-ExternalReference/cbc-URI/). For slike lenkjer gjeld dette:

* Bruken bør avtalast med mottakaren på førehand.
* Ikkje alle rekneskapssystem eller mottakarsystem hentar eksterne URL-ar automatisk.
* Lenkjer kan gå ut på tid, krevje innlogging eller feile ved seinare bokføringskontroll eller revisjon.

Tidlegare avgjerder:

* **Forretningsmeldinga ligg alltid i ASiC-E-containeren (ADR 0009):** det gjeld også når vedlegg er eksterne.
* **Ekstern lagring er vurdert for store filer (ADR 0019):** det blei ikkje valt i denne omgangen. ADR 0019 kallar vedlegg utanfor dokumentpakka eit avvik frå ADR 0009.
* **Reglar for ekstern lagring (ADR 0019):** lageret skal ha same sikkerheit som meldinga over Peppol. Det vil seie ende-til-ende-kryptering, integritet og tilgang for ingen andre enn mottakaren.

Dette gjeld uansett korleis eksterne vedlegg blir løyste:

* **Referansen erstattar ikkje forretningsmeldinga:** forretningsmeldinga blir alltid send i dokumentpakka.
* **Eksterne vedlegg høyrer til forretningsmeldinga, ikkje transporten:** referansane ligg i forretningsmeldinga. Systemet i hjørne 1 legg vedlegget i lageret, og systemet i hjørne 4 hentar det. Peppol og aksesspunkta har inga rolle.
* **Eignar seg først og fremst for vedlegg utan sensitivt innhald:** til dømes følgjebrev, reglar, lover og generell informasjon.
* **Sensitive vedlegg må sikrast ende-til-ende:** det eksterne vedlegget kan til dømes pakkast i ein ASiC-E-container og krypterast med CMS. Det er same måte som for dokumentpakka (ADR 0027, ADR 0028). Systema i hjørne 1 og hjørne 4 må alt støtte ASiC-E og kryptering for dokumentpakka (ADR 0025).
* **Lageret krev autentisering og autorisasjon:** det gjeld både sensitive og ikkje-sensitive vedlegg, og både krypterte og ukrypterte. To moglege måtar:
  + Signerte URL-ar, der sjølve adressa gir tilgang. Dei kan fungere når forretningsmeldinga ligg i ei kryptert dokumentpakke, sidan adressa då ikkje er open. Ein signert URL kan òg gi ekstra funksjonalitet, til dømes:
    - Eingongslenkjer, eller lenkjer som er avgrensa i tid eller i talet på nedlastingar.
    - Nekta nedlasting: avsendaren kan stengje lenkja, slik at innhaldet ikkje lenger kan lastast ned.
  + Forretningsmeldinga seier kva autentisering og autorisasjon som gjeld, til dømes Maskinporten med oppgitte scope. Systema i hjørne 1 og hjørne 4 må alt støtte Maskinporten. Eit gyldig token er ein del av det signerte meldingshovudet (JWT) i AdministrativeMessage (ADR 0012).
* **Lager med autentisering finst frå før:** til dømes [KS Fiks Dokumentlager](https://developers.fiks.ks.no/tjenester/dokumentlager/) og [Altinn Formidling](https://docs.altinn.studio/nb/broker/what-do-you-get/) (Altinn Broker).
* **Vedlegget er bunde til den signerte meldinga:** referansen har med eit fingeravtrykk av vedlegget. Mottakaren kan då kontrollere at vedlegget han hentar, er det avsendaren viste til (ADR 0019).
* **Ikkje alle fagsystem kan hente eksterne vedlegg:** avsendaren må difor vite om mottakaren kan ta imot ei melding med eksterne vedlegg.

Spørsmålet er om forretningsmeldinga skal kunne vise til eksterne vedlegg, og korleis avsendaren i så fall ser at mottakaren kan ta imot slike meldingar.

## Vurderte alternativ

* **A — Ingen eksterne vedlegg**: alle vedlegg ligg i dokumentpakka, som i dag.
  + **Fordel:**
    - eFormidling har ikkje støtte for eksterne vedlegg i dag. Overgangen til Peppol blir då ikkje meir komplisert enn nødvendig.
    - Alt innhaldet går same veg, med same sikkerheit (ADR 0019).
    - Mottakaren har heile meldinga når ho er levert.
    - Avsendar og mottakar er ikkje avhengige av eit eksternt lager.
  + **Ulempe:**
    - Felles vedlegg blir sende i kvar melding.
    - Dokumentpakka blir større enn ho treng å vere.
    - Forretningsmeldinga kan ikkje vise til vedlegg som er større enn grensa på 1 GB (ADR 0019).
    - Lenkjer til tenester er ikkje med, og dermed heller ikkje PunchOut-funksjonalitet.
* **B — Eksterne vedlegg med eigne dokumenttypar**: ein dokumenttype får ein variant som kan ha eksterne vedlegg, i same prosess. Eit døme er dokumenttypane `arkivmelding` og `arkivmelding_med_eksterne_vedlegg`. Mottakaren registrerer seg i SMP for varianten med eksterne vedlegg når fagsystemet kan hente dei.
  + **Fordel:**
    - Avsendaren ser av SMP-registreringa om mottakaren kan ta imot eksterne vedlegg. Kapabiliteten er synleg i Peppol.
    - Ein mottakar med eit fagsystem som ikkje kan hente eksterne vedlegg, tek framleis imot meldingar der vedlegga ligg i dokumentpakka.
    - Løysinga brukar registreringa av dokumenttypar i SMP, som finst frå før.
    - Systema i hjørne 1 og hjørne 4 må alt støtte ASiC-E, kryptering og Maskinporten. Eksterne vedlegg er difor ikkje nødvendigvis mykje ekstra arbeid.
  + **Ikkje valt:**
    - Eksterne vedlegg er ny funksjonalitet som eFormidling ikkje har i dag. Det gjer overgangen til Peppol meir komplisert.
    - Kvar dokumenttype som skal kunne ha eksterne vedlegg, får to variantar som må spesifiserast og forvaltast. Det blir lite å forvalte, sidan variantane i hovudsak er like. Det som skil dei, er nokre attributt som seier om eit vedlegg ligg i dokumentpakka eller utanfor. I praksis kan dei ha same skjema, med kvar si validering.
    - Avsendaren må kunne lage begge variantane, sidan ikkje alle mottakarar tek imot eksterne vedlegg.
    - Avsendar og mottakar blir avhengige av eit eksternt lager.
    - Mottakaren har ikkje heile meldinga før vedlegga er henta, og må ta vare på vedlegga sjølv.
* **C — Eksterne vedlegg med kapabiliteten i SR-light**: dokumenttypen er den same, anten vedlegga er eksterne eller ikkje. Svaret frå SR-light seier om mottakaren støttar eksterne vedlegg.
  + **Fordel:**
    - Ingen nye dokumenttypar.
    - Avsendaren får svaret i same oppslag som leveringsvegen og krypteringsnøkkelen (ADR 0002).
  + **Ikkje valt:**
    - Eksterne vedlegg er ny funksjonalitet som eFormidling ikkje har i dag.
    - Kapabiliteten er ikkje synleg i Peppol. Ein avsendar som slår opp i SML/SMP sjølv, ser han ikkje.
    - Det må avgjerast kvar mottakaren registrerer kapabiliteten, slik at SR-light kan hente han.
    - Dokumenttypen er den same, så ingenting i Peppol hindrar at ein mottakar som ikkje støttar eksterne vedlegg, får ei slik melding.
* **D — Eksterne vedlegg med eigen prosess**: meldingar med eksterne vedlegg får ein eigen prosess i SMP, med dei same dokumenttypane. Det er same mønster som for taushetsbelagt (ADR 0011).
  + **Fordel:**
    - Avsendaren ser av SMP-registreringa om mottakaren kan ta imot eksterne vedlegg.
    - Ingen nye dokumenttypar.
  + **Ikkje valt:**
    - Eksterne vedlegg er ny funksjonalitet som eFormidling ikkje har i dag.
    - Kvar prosess som skal kunne ha eksterne vedlegg, må finnast i to variantar. Det gjeld også dei taushetsbelagde prosessane.
    - Det som skil, er innhaldet i forretningsmeldinga. Det høyrer til dokumenttypen, ikkje prosessen.
* **E — Eksterne vedlegg utan eigen kapabilitet**: dokumenttypen er den same, og alle mottakarar må kunne hente eksterne vedlegg.
  + **Fordel:**
    - Éin dokumenttype, og ingenting å slå opp.
    - Avsendaren lagar éin variant av meldinga.
  + **Ikkje valt:**
    - Eksterne vedlegg er ny funksjonalitet som eFormidling ikkje har i dag.
    - Ein mottakar med eit fagsystem som ikkje kan hente eksterne vedlegg, kan ikkje ta imot meldingane.
    - Eksterne vedlegg kan ikkje takast i bruk før alle mottakarane støttar det.

## Avgjerd

Vi vel **alternativ A — ingen eksterne vedlegg**.

* Alle vedlegg ligg i dokumentpakka, saman med forretningsmeldinga (ADR 0009).
* Avgjerda hindrar ikkje at eksterne vedlegg blir tekne inn i spesifikasjonen seinare. Denne ADR-en kan då vere eit godt grunnlag.

## Grunngiving

* **Ikkje støtta i dag:** eFormidling har ikkje støtte for eksterne vedlegg i dag. Vi treng difor ikkje gjere overgangen til Peppol meir komplisert.
* **I tråd med tidlegare avgjerder:**
  + Dagens meldingsformat blir støtta over Peppol frå starten, så overgangen ikkje ventar på nye spesifikasjonar (ADR 0036).
  + ADR 0019 valde heller ikkje ekstern lagring for store filer i denne omgangen.
* **Kan takast inn seinare:** alternativ B til E og punkta som då må avklarast, står i denne ADR-en.

## Konsekvensar

* **Positivt:**
  + Overgangen til Peppol krev ikkje ny funksjonalitet for vedlegg.
  + Alt innhaldet går same veg, med same sikkerheit. Reglane i ADR 0019 gjeld som før.
  + Mottakaren har heile meldinga når ho er levert.
  + Avsendar og mottakar er ikkje avhengige av eit eksternt lager.
  + Det blir ingen nye dokumenttypar eller kapabilitetar å spesifisere og forvalte.
* **Negativt:**
  + Felles vedlegg blir sende i kvar melding.
  + Dokumentpakka blir større enn ho treng å vere.
  + Forretningsmeldinga kan ikkje vise til vedlegg som er større enn grensa på 1 GB (ADR 0019).
  + Lenkjer til tenester er ikkje med, og dermed heller ikkje PunchOut-funksjonalitet.
* **Risiko / føresetnader:**
  + Blir eksterne vedlegg tekne inn i spesifikasjonen seinare, må dette avklarast:
    - Korleis avsendaren ser at mottakaren kan ta imot eksterne vedlegg, må avgjerast. Alternativ B til E viser fire måtar.
    - Ukrypterte, felles vedlegg bryt med reglane for ekstern lagring i ADR 0019. Skal slike vedlegg vere tillatne, må ADR 0019 endrast.
    - ADR 0019 valde ikkje ekstern lagring for store filer i denne omgangen. Blir eksterne vedlegg over 1 GB støtta, må ADR 0019 oppdaterast.
    - Kva autentisering og autorisasjon lageret skal krevje, må avgjerast. Signerte URL-ar i ei ukryptert dokumentpakke kan lesast av aksesspunkta. Med Maskinporten må mottakaren ha tilgang til scopet lageret krev.
    - Korleis sensitive eksterne vedlegg skal krypterast, må avgjerast. Eit vedlegg som er kryptert til éin mottakar, kan ikkje delast med andre mottakarar.
    - Kva lager som kan brukast, må avgjerast. Mottakaren hentar frå ei adresse avsendaren har oppgitt, og må kunne stole på lageret.
    - Avsendaren må halde vedlegget tilgjengeleg til mottakaren har henta det. Kor lenge, må spesifiserast.
    - Det må spesifiserast kva som skjer når mottakaren ikkje får henta eit vedlegg, og korleis avsendaren får vite det (ADR 0022).
    - Det må avklarast kva SR-light svarer når mottakaren ikkje kan ta imot eksterne vedlegg (ADR 0002).
    - Tek mottakaren imot gjennom ei plattform, må det avklarast om plattforma hentar vedlegga eller gir referansen vidare (ADR 0004).
    - Referanse-API-et kan få ein funksjon for å hente eksterne vedlegg, som gjer løysinga enklare å ta i bruk (ADR 0013). Då hentar den som tilbyr API-et, vedlegget for mottakaren. Det må avklarast korleis det går saman med at aksesspunkta elles ikkje har noka rolle.
    - Ei lenkje til ei teneste er ikkje ei fil. Kva som då gjeld for fingeravtrykk, autentisering og arkivering, må avklarast.
  + EU Business Wallet ([European Business Wallets](https://digital-strategy.ec.europa.eu/en/policies/business-wallets)) skal ha ein kanal for sikker kommunikasjon. Han kan kanskje inngå i løysinga for eksterne vedlegg ein gong i framtida. Korleis det vil arte seg, er uklart.

## Praktiske reglar

* **Gjer dette:** legg alle vedlegg i dokumentpakka, saman med forretningsmeldinga (ADR 0009).
* **Ikkje gjer dette:** ikkje legg referansar til eksterne vedlegg i forretningsmeldinga, i meldingshovudet eller i konvolutten.
