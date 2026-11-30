---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/adr/0028-cms-for-ende-til-ende-kryptering.html
ingested: 2026-11-30
sha256: 05048081e3ac3d1f7b3525bc9eef5f22bc43ba8acc1b5b644d18380b018416df
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](../index.md)

# ADR 0028: CMS som format for ende-til-ende-kryptering

* **Status:** Avgjort
* **Dato:** 2026-10-26
* **Erstattar:** ingen
* **Erstatta av:** -
* **Gjeld:** Meldingsformat, Sikkerheit

## Kontekst

Dokumentpakka (ASiC-E, ADR 0027) skal krypterast ende-til-ende når meldinga skal krypterast (ADR 0026). ASiC har ingen kryptering, så det trengst eit eige format for å kryptere containeren.

I løysinga med integrasjonspunkt blir dokumentpakka kryptert med CMS ([RFC 5652](https://www.rfc-editor.org/rfc/rfc5652.html)). Innhaldet blir kryptert med ein eingongsnøkkel, og eingongsnøkkelen blir kryptert til den offentlege nøkkelen til mottakaren (kap. 4a). DPI brukar òg CMS. Krypteringsnøklane til mottakarane blir distribuerte gjennom nøkkelregisteret (ADR 0003). Krypteringa blir post-kvantesikker ved at eingongsnøkkelen blir innkapsla med ML-KEM (ADR 0016).

## Vurderte alternativ

* **A — CMS**: dokumentpakka blir kryptert med CMS.
  + **Fordel:**
    - Same format som eFormidling og DPI brukar i dag.
    - Krypterer binært innhald direkte, utan base64-koding.
    - Algoritmane står som identifikatorar i meldinga, så eit algoritmebyte krev inga formatendring.
    - ML-KEM er standardisert for CMS ([RFC 9629](https://www.rfc-editor.org/rfc/rfc9629.html), [RFC 9936](https://www.rfc-editor.org/rfc/rfc9936.html)).
    - Brukar X.509-sertifikat og offentlege nøklar, slik nøkkelregisteret distribuerer dei.
  + **Ulempe:**
    - CMS er eit binært ASN.1-format som er vanskelegare å feilsøkje enn JSON.
    - CMS har fleire innhaldstypar og fleire måtar å gi mottakaren eingongsnøkkelen på. eGovernment må difor seie kva delar som skal brukast. Det blir fastsett i spesifikasjonen.
* **B — JWE**: dokumentpakka blir kryptert med JSON Web Encryption ([RFC 7516](https://www.rfc-editor.org/rfc/rfc7516.html)).
  + **Fordel:** JSON er kjent for mange utviklarar, og meldingshovudet er allereie ein JWT.
  + **Ikkje valt:**
    - ML-KEM for JOSE er framleis eit utkast i IETF ([draft-ietf-jose-pqc-kem](https://www.ietf.org/archive/id/draft-ietf-jose-pqc-kem-05.txt)), ikkje ein standard.
    - JWE base64url-kodar det krypterte innhaldet, så store meldingar blir om lag ein tredjedel større (ADR 0019).
    - Formatet blir eit anna enn i dag (ADR 0016).
* **C — OpenPGP**: dokumentpakka blir kryptert med OpenPGP ([RFC 9580](https://www.rfc-editor.org/rfc/rfc9580.html)).
  + **Fordel:** utbreidd for kryptering av filer og e-post.
  + **Ikkje valt:** OpenPGP har eigne nøklar og ein eigen tillitsmodell, ikkje X.509-sertifikat. Nøklane kan difor ikkje distribuerast gjennom nøkkelregisteret (ADR 0003).
* **D — Messaging Layer Security (MLS — ikkje det same som Message Level Status i Peppol)**: partane etablerer felles nøklar med MLS ([RFC 9420](https://www.rfc-editor.org/rfc/rfc9420.html)), og dokumentpakka blir send som ei kryptert MLS-melding med nøklar utleidde frå desse.
  + **Fordel:** laga for ende-til-ende-kryptering i samtalar med mange deltakarar.
  + **Ikkje valt:**
    - Kommunikasjonen i Peppol er éin-til-éin, og CMS dekkjer behovet (ADR 0016).
    - Partane må sende handshake-meldingar seg imellom for å etablere og halde ved like dei felles nøklane. MLS krev dessutan ei leveringsteneste som held orden på dei. Med CMS held det at avsendaren hentar krypteringsnøkkelen til mottakaren (ADR 0003).

## Avgjerd

Vi vel **alternativ A — dokumentpakka blir kryptert ende-til-ende med CMS**.

## Grunngiving

* **Post-kvantesikker:** ML-KEM er standardisert for CMS (ADR 0016).
* **Passar med nøkkeldistribusjonen:** CMS brukar X.509-sertifikat og offentlege nøklar frå nøkkelregisteret (ADR 0003).
* **Store meldingar:** binært innhald blir kryptert utan base64-koding (ADR 0019).
* **Kjent format:** eFormidling og DPI brukar CMS i dag.

## Konsekvensar

* **Positivt:**
  + Mottakarane kjenner formatet.
  + Eit algoritmebyte krev inga formatendring.
* **Negativt:**
  + Avsendaren og mottakaren må implementere CMS sjølve (ADR 0025).
  + Feilsøking er vanskelegare enn med JSON.
* **Risiko / føresetnader:**
  + eGovernment må spesifisere innhaldstype, til dømes EnvelopedData eller AuthEnvelopedData, algoritmar og korleis mottakaren får eingongsnøkkelen (`RecipientInfo`).
  + Integrasjonspunktet kan ha spesialtilpassingar som ikkje følgjer standard CMS (ADR 0025).

## Praktiske reglar

* **Gjer dette:** krypter heile ASiC-E-containeren med CMS etter spesifikasjonen.
* **Ikkje gjer dette:**
  + Ikkje krypter filene i containeren kvar for seg.
  + Ikkje bruk eit anna krypteringsformat.
