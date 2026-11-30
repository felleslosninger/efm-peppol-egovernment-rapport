---
title: Ende-til-ende-kryptering og nøkkeldistribusjon
created: 2026-10-05
updated: 2026-10-06
type: omgrep
tags: [kryptering, oppslag, adr, presedens]
sources:
  - "[[kunnskapsbase/raw/efm-peppol-egovernment-draft/04-ende-til-ende-sikkerheit]]"
  - "[[kunnskapsbase/raw/efm-peppol-egovernment-draft/04a-kryptering]]"
  - "[[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/0003-nokkeldistribusjon-utanfor-peppol]]"
  - "[[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/0004-kryptering-til-sertifikatet-til-plattforma]]"
  - "[[kunnskapsbase/raw/digdir-docs/dpi-nyinfrastruktur/oversikt/sikkerhet]]"
provenance: digdir-draft
confidence: high
---

# Ende-til-ende-kryptering og nøkkeldistribusjon

**Utgangspunkt:** Peppol sikrar berre transporten mellom aksesspunkta (AS4). SMP publiserer **AP-et sitt AS4-sertifikat** (Peppol PKI), ikkje sluttmottakaren sin krypteringsnøkkel. Innhaldskryptering er avsendar og mottakar sitt ansvar. ^[kunnskapsbase/raw/efm-peppol-egovernment-draft/04a-kryptering.md]

## Krypteringsnivå per teneste
| Teneste | I dag | I målmodellen | Terminering |
|---|---|---|---|
| DPO | CMS til mottakar sitt virksomhetssertifikat | Uendra (nøkkel via SR-light) | Mottakarverksemda — **ekte E2E** |
| DPF | CMS til KS sitt plattformsertifikat | Uendra | KS/FIKS |
| DPH | Til NHN-plattforma | Uendra | NHN |
| DPV | **Ukryptert** (TLS, Altinn ser klartekst) | **CMS til Altinn sitt plattformsertifikat** | Altinn |
| DPI | Til postkasseleverandøren sin nøkkel (KRR) | Uendra | Postkasseleverandør |

Kvifor DPV må endrast: i dag går DPV berre gjennom Digdir-eigd infrastruktur; i Peppol går ho gjennom **kommersielle aksesspunkt** som elles ville sett klarteksten.

**Algoritmar i dag:** ASiC-E signert med CAdES; CMS med AES-256-CBC engangsnøkkel, nøkkelen pakka med RSA-OAEP. Val av algoritme vidare, inkl. PQC, er **opent spørsmål #4**.

> [!important] Prisen for ekte ende-til-ende
> Ekte E2E krev at kapabiliteten (nøklar, kryptering, signering, nøkkelforvaltning) finst hos **både avsendaren og mottakaren, i deira eigne system**. Det er den reelle splitten: kva som blir bygd hos partane, og kva som blir sett ut til plattform eller AP. Sjå [[kunnskapsbase/omgrep/prisen-for-ende-til-ende]].

## ADR 0003 — nøkkeldistribusjon utanfor Peppol (besluttet 17.09.2026)
Valt: **Virksert vidareført**, oppslag på **orgnr + prosess** (slik at ein kommune bak KS gir KS-nøkkelen). ^[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/0003-nokkeldistribusjon-utanfor-peppol.md]

| Forkasta alternativ | Kvifor |
|---|---|
| Nøkkel i SMP `Extension` | Peppol krev at extensions kan **ignorerast** av klientar; krev at alle SMP-leverandørar støttar det; governance med OpenPeppol; tillit kviler på SMP-signatur, ikkje PKI-kjede |
| Direkte frå sertifikatutferdar (Buypass/Commfides LDAP) | Ikkje eintydig kva sertifikat; to katalogar; ingen kopling til kapabilitet; feil nøkkel for plattform-terminerte tenester |
| CertPub (Peppol Payment) | Utkastet: «Locator-komponenten forsvinn når Bits overtek CertPub»; berre brukt i Payment; governance med DFØ/Bits. **Premisset er feil (Bits 10.09.2026) — sjå under og [[kunnskapsbase/einingar/certpub]].** |

> [!warning] Korreksjon: CertPub blir vidareført — ADR 0003 byggjer på eit feil premiss
> Ifølgje Bits (informasjonsbrev 10.09.2026) blir funksjonaliteten i CertPub Locator vidareført: Bits overtek drift og eigarskap frå DFØ, same svar, nytt endepunkt (frå 1.10.2026, frist 15.3.2027). Våren 2027 kjem i tillegg ein **Bits CertPub Publisher**. CertPub blir brukt i Peppol Payment, DSOP Finansdata og NICS. ^[Bits, informasjonsbrev til berørte aktørar 10.09.2026 (ikkje publisert)]
> CertPub slår opp på **deltakar + prosess + rolle**, altså same granularitet som ADR 0003 krev, og plattformer kan registrere same sertifikat på alle dei tek imot for. Dei fleste motargumenta mot alternativ D fell difor. Full gjennomgang: [[kunnskapsbase/einingar/certpub]]. Rådgjevarsyn: [[kunnskapsbase/vurderingar/radgjevar-observasjonar]] O13.

**Føresetnad:** Virksert må støtte nøkkel per bruksområde (orgnr + prosess), ikkje berre éin per organisasjon, og truleg betre sjølvbetening.

## ADR 0004 — kryptering til plattformen sitt sertifikat (besluttet 18.09.2026)
Der sluttmottakaren ikkje sjølv er i Peppol for prosessen, krypterer avsendaren til **plattforma i hj.4** (Altinn/KS/NHN). Presedens: DPI, der KRR gir postkasseleverandøren sin nøkkel. Forkasta: ukryptert (AP ser klartekst), ekte E2E til sluttmottakar (plattforma må lese; mange har ingen nøkkel), lagdelt kryptering (dobbel kompleksitet, ingen presedens). ^[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/0004-kryptering-til-sertifikatet-til-plattforma.md]

> [!question] Ikkje vurdert i ADR 0004: hentemelding og mellombels mottakarnøkkel *(advisory — Rune, 2026-10-06)*
> **E — hentemelding:** eit varsel får mottakaren til å registrere nøkkel, og så blir meldinga send ende-til-ende. **F — Altinn som hj.4 med mellombels nøkkel per mottakar:** innhaldet forblir kryptert i Altinn til mottakaren har sin eigen nøkkel. Med CertPub (deltakar × prosess) endrar dette berre *kva* sertifikat som er publisert; avsendaren får same oppslag. Mest aktuelt for DPV. Treng ikkje endre utfallet, men utfordrar den praktiske regelen om at ekte E2E ikkje skal vere eit mål. Sjå [[kunnskapsbase/vurderingar/radgjevar-observasjonar]] O14.

**Konsekvensar:** plattforma ser klartekst — tillit til Altinn/KS/NHN er ein føresetnad for konfidensialitet; Altinn får ny oppgåve (dekryptere CMS for DPV); ved **sertifikatrotasjon** må plattforma kunne dekryptere med gamalt og nytt sertifikat i ein overgang, og avsendarar må avgrense cache-levetida på SR-light-svaret.

## Flyt (DPO)
```mermaid
sequenceDiagram
    participant F as Avsendar (hj.1)
    participant R as SR-light
    participant AP as AP hj.2/3
    participant V as Mottakar (hj.4)
    F->>R: mottakar + prosess
    R-->>F: deltakar-ID + mottakar sitt sertifikat
    F->>F: ASiC-E, CMS-krypter, signer JWT
    F->>AP: AdministrativeMessage
    Note over AP: ser berre SBDH + JWT
    AP->>V: AS4
    V->>V: dekrypter med eigen privatnøkkel
```

> [!note] Rådgjevar
> - **AES-256-CBC er ikkje autentisert kryptering.** Integriteten kviler på signaturane (CAdES + JWT-digest). Ved revisjon av algoritmeval (#4) bør AES-GCM / CMS `AuthEnvelopedData` vere minimum, og PQC-sporet kan følgje KEM i CMS (RFC 9629) med hybride nøklar. Krypto-smidigheit (algoritme-ID i JWT `metadata.encryption`) er allereie påbyrja.
> - **Truverdet til Virksert** blir eit kritisk tillitsanker: kven kan registrere ein nøkkel for orgnr + prosess, og korleis vert ein plattform sin rett til å «ta over» nøkkelen for ein kommune verifisert? Dette er det nye angrepsflata (nøkkelsubstitusjon).
> - ADR 0002 og 0004 seier framleis at registervalet er «ope» — utdatert etter ADR 0003. Sjå [[kunnskapsbase/vurderingar/inkonsistensar-i-utkastet]].

## Relatert
[[kunnskapsbase/omgrep/sr-light-og-dpv-fallback]] · [[kunnskapsbase/omgrep/signert-meldingshovud]] · [[kunnskapsbase/omgrep/dpi-som-presedens]]
