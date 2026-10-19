---
title: ADR-register — eFormidling til Peppol
created: 2026-10-05
updated: 2026-10-12
type: adr
tags: [adr, governance]
sources:
  - "[[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/index]]"
  - "raw/efm-peppol-egovernment-draft/adr/"
provenance: digdir-draft
confidence: high
---

# ADR-register

Regel i kjelda: ein ADR med status *Besluttet* som ikkje er erstatta, er **bindande for kapitla**; ein besluttet ADR vert ikkje endra, men erstatta av ein ny. Mal: ADR 0000 (Kontekst · Vurderte alternativ · Beslutning · Begrunnelse · Konsekvenser · Praktiske regler). Status per 2026-10-05 (henta frå raw). ^[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/index.md]

| Nr | Tittel | Status | Dato | Valt | Wiki |
|---|---|---|---|---|---|
| 0001 | Bruk av kanal hos avsendar | Besluttet | 14.09 | C: ikkje del av formatet — bruk finkorna adressering / AP-funksjon | [[kunnskapsbase/omgrep/finkorna-adressering]] |
| 0002 | SR-light som avsendaren sitt eine oppslag | Besluttet | 17.09 | D: SR-light hos Digdir (leveringsveg + nøkkel, inkl. DPV-fallback) | [[kunnskapsbase/omgrep/sr-light-og-dpv-fallback]] |
| 0003 | Nøkkeldistribusjon utanfor Peppol | Besluttet | 17.09 | C: Virksert, oppslag orgnr + prosess. ⚠ Premisset for å forkaste D er feil: Bits vidarefører CertPub (brev 10.09.2026), sjå [[kunnskapsbase/einingar/certpub]] | [[kunnskapsbase/omgrep/kryptering-og-nokkeldistribusjon]] |
| 0004 | Kryptering til plattforma sitt sertifikat | Besluttet | 18.09 | D: Altinn/KS/NHN-sertifikat når sluttmottakar ikkje er i Peppol. ❓ Hentemelding / mellombels mottakarnøkkel i Altinn er ikkje vurdert (O14) | [[kunnskapsbase/omgrep/kryptering-og-nokkeldistribusjon]] |
| 0005 | AdministrativeMessage som payload | Besluttet | 18.09 | E: rein konvolutt (JWT + valfri ASiC-E), ingen eigne felt (⚠ Payment-presedensen er skildra upresist, sjå [[kunnskapsbase/samanlikningar/adr-0005-0007-mot-peppol-payment]]) | [[kunnskapsbase/omgrep/administrativemessage-og-meldingsstruktur]] |
| 0006 | Finkorna adressering på meldingsnivå | Besluttet | 18.09 | E: standardiserte felt i JWT, avsendar- og mottakarside (⚠ Forenkla: roller, kapabilitet, underenheit og tredje ledd i ISO 6523 er ikkje vurdert, sjå O15) | [[kunnskapsbase/omgrep/finkorna-adressering]] |
| 0007 | Innhaldet i det signerte meldingshovudet | *Foreslått* | 18.09 | D: tenestenøytral, ikkje-sensitiv metadata i kategoriar (💡 Payment-mønsteret: minimal klartekst for hj.2/3, resten kryptert til hj.4, sjå [[kunnskapsbase/samanlikningar/adr-0005-0007-mot-peppol-payment]]) | [[kunnskapsbase/omgrep/signert-meldingshovud]] |
| 0008 | Ingen Altinn-fallback ved leveringsfeil | Besluttet | 14.09 | B: ingen fallback når registrert veg feilar | [[kunnskapsbase/omgrep/sr-light-og-dpv-fallback]] |
| 0009 | Forretningsmeldinga alltid i ASiC-E | Besluttet | 14.09 | B: alltid i containeren, kryptert eller ikkje | [[kunnskapsbase/omgrep/administrativemessage-og-meldingsstruktur]] |
| 0010 | Varslingsevne for å ta imot taushetsbelagt | Besluttet | 14.09 | B: hj.4 må kunne varsle (delegerbart til hj.3); tekst lagast av varslar, ikkje i meldinga. 💡 Bør inngå i kapabiliteten «taushetsbelagt» (O17) | [[kunnskapsbase/omgrep/taushetsbelagt-som-kapabilitet]] |
| 0011 | Taushetsbelagt som eigen eining i SMP | *Foreslått* | 22.09 | **Ikkje avgjort** (A flagg vs B eigen prosess/dokumenttype); repoet har alt `administration-confidential` (og `-confidential`-dokumenttypar). 💡 Framlegg: eigen kapabilitet (prosess) med plikter inkl. varsling, same dokumenttypar, sjå [[kunnskapsbase/omgrep/taushetsbelagt-som-kapabilitet]] | [[kunnskapsbase/vurderingar/opne-sporsmal]] |
| 0012 | Autentisering og tilgangsstyring hos mottakar | *Foreslått* | 22.09 | **Berre spørsmål**, ingen alternativ | [[kunnskapsbase/vurderingar/opne-sporsmal]] |
| 0013 | Referanse-API hj.1↔2 og 3↔4 | Besluttet | 23.09 | B: referanse-API etter DPI-mønsteret. 💡 Ikkje vurdert: flytte eFormidling 2-API-et frå hj.1 til hj.2; behovet er ikkje dokumentert (O18) | [[kunnskapsbase/samanlikningar/adr-0013-eksisterande-api-mot-nytt]] |
| 0014 | Vedtak til innbyggar: Altinn-fallback | Besluttet | 05.10 | A: fallback-logikken (KRR) i SR-light; to svar i punkt 4 (utskrift/DPV), avsendaren vel | [[kunnskapsbase/samanlikningar/endringar-utkast-2026-09-24-mot-2026-10-08]] |
| 0015 | Informasjon til innbyggar: overstyring av reservasjon | Besluttet | 05.10 | A: Altinn handhevar kven som kan overstyre (t.d. eige Maskinporten-scope) | [[kunnskapsbase/samanlikningar/endringar-utkast-2026-09-24-mot-2026-10-08]] |
| 0016 | Post-kvantesikker E2E med CMS | *Foreslått* | 07.10 | B: CMS, ML-KEM via `KEMRecipientInfo` i staden for RSA-OAEP; hybrid/parametersett/AES-GCM ope | [[kunnskapsbase/samanlikningar/endringar-utkast-2026-09-24-mot-2026-10-08]] |
| 0017 | Avgrense misbruk av Maskinporten-tokenet | *Foreslått* | 08.10 | B+C: færrast mogleg scope + DPoP der støtta. 💡 Ikkje vurdert: kryptere tokenet til hj.4 / signert påstand | [[kunnskapsbase/samanlikningar/endringar-utkast-2026-09-24-mot-2026-10-08]] |
| 0018 | Scope per meldingsteneste | *Foreslått* | 08.10 | C: felles eGovernment-scope for DPO/DPV/DPF, eigne for DPI og DPH | [[kunnskapsbase/samanlikningar/endringar-utkast-2026-09-24-mot-2026-10-08]] |

## Avhengnadskart
```mermaid
graph TD
    A3[0003 Virksert] --> A2[0002 SR-light]
    A3 --> A4[0004 Plattformsertifikat]
    A2 --> A4
    A2 --> A8[0008 Ingen fallback ved feil]
    A4 --> A5[0005 AdministrativeMessage]
    A5 --> A6[0006 Finkorna adressering]
    A6 --> A1[0001 Ingen kanal]
    A5 --> A7[0007 Innhald i JWT]
    A6 --> A7
    A5 --> A9[0009 Alltid ASiC-E]
    A10[0010 Varslingskrav] -.-> A11[0011 Taushetsbelagt i SMP]
    A12[0012 Autorisasjon hos mottakar] -.-> DPV[DPV-migrering]
    A2 --> A14[0014 Vedtak: fallback i SR-light]
    A12 -.-> A15[0015 Altinn handhevar overstyring]
    A9 --> A16[0016 PQC i CMS]
    A7 --> A17[0017 Avgrense token-misbruk]
    A17 --> A18[0018 Scope per teneste]
    A2 --> A18
```

## ADR 0010 — kort (har ikkje eiga side)
Taushetsbelagt krev varsling. Kravet gjeld berre når hj.4 er ein **plattform** som tek imot på vegner av andre. Hj.4 kan delegere varslinga til hj.3. Inga varslingsfelt med ferdig tekst i meldingshovudet — den som varslar lagar teksten. Handheving via **avtaleverk**, ikkje teknisk sjekk per sending — avsendar kan ikkje verifisere etterleving ved sendetid. ^[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/0010-varslingskrav-for-taushetsbelagt.md]

> [!note] Rådgjevar
> - Rekkjefølgja på datoane er ikkje monoton (0008–0010 er datert 14.09, før 0002–0007) — truleg nummerert ved publisering. Ikkje eit problem, men dato ≠ rekkjefølgje.
> - Tre ADR-ar seier at noko er «ope» som andre ADR-ar har avgjort, eller som ikkje står i kap. 7. Sjå [[kunnskapsbase/vurderingar/inkonsistensar-i-utkastet]].
