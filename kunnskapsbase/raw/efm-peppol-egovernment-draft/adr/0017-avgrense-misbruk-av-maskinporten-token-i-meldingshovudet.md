---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/adr/0017-avgrense-misbruk-av-maskinporten-token-i-meldingshovudet.html
ingested: 2026-11-30
sha256: dd64a7f1cb937a0639005ecd0550d42e1d413ce56b5dca03460f37b07b86f64d
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](../index.md)

# ADR 0017: Avgrense misbruk av Maskinporten-tokenet i meldingshovudet

* **Status:** Avgjort
* **Dato:** 2026-10-28
* **Erstattar:** ingen
* **Erstatta av:** –
* **Gjeld:** Sikkerheit

## Kontekst

Det signerte meldingshovudet (JWT) ber Maskinporten-tokenet til avsendaren som bevis på at avsendaren har lov til å sende (kap. 4b, ADR 0007). Meldingshovudet er ikkje kryptert, så tokenet kan lesast av hjørne 2, hjørne 3 og eventuelt hjørne 4.

Eit vanleg Maskinporten-token er eit «bearer»-token. Den som har det, kan bruke det mot kva API som helst som godtek scopet, så lenge tokenet er gyldig. Di fleire scope tokenet har, di fleire API-ar kan det misbrukast mot. I DPI er det i dag vanleg at avsendaren brukar det same tokenet som ligg i meldingshovudet, til å autentisere seg mot DPI-API-et. Ein utru tenar hos eit aksesspunkt kunne i teorien brukt tokenet mot andre API-ar.

Tilgangen blir styrt med Maskinporten-token (ADR 0012), og kva scope tenestene skal ha, står i ADR 0018. Denne ADR-en føreset at tokenet ligg i meldingshovudet, og handlar om korleis misbruk av det blir avgrensa.

## Vurderte alternativ

* **A — Ingen tiltak:** tokenet blir lagt i meldingshovudet med dei scopa avsendaren tilfeldigvis har.
  + **Fordel:** ikkje noko ekstra arbeid for avsendaren.
  + **Ikkje valt:** eit token med mange scope kan misbrukast mot mange API-ar av alle som ser meldingshovudet.
* **B — Færrast mogleg scope:** tokenet i meldingshovudet skal ha det scopet tenesta krev og ingen andre. Eit token for DPI har DPI-scopet og ingen andre, eit token for helsemeldingar har scopet for helsemeldingar og ingen andre, og så vidare.
  + **Fordel:**
    - Misbruk blir avgrensa til den eine tenesta.
    - Det krev inga ny teknologi.
  + **Ulempe:** tokenet kan framleis misbrukast mot API-ar som godtek det same scopet.
* **C — Binde tokenet til nøkkelen til avsendaren med DPoP:** tokenet blir utstedt som eit DPoP-token ([RFC 9449](https://www.rfc-editor.org/rfc/rfc9449.html)), knytt til eit nøkkelpar som ingen andre enn avsendaren har. Eit API som støttar DPoP, avviser tokenet om det ikkje kjem saman med eit bevis signert med den private nøkkelen til avsendaren.
  + **Fordel:** eit token som er kopiert frå meldingshovudet, er verdilaust utan nøkkelen.
  + **Ulempe:**
    - Krev at avsendaren har eit eige nøkkelpar, og at Maskinporten og API-a støttar DPoP.
    - Hjørne 3 og 4 er utanfor HTTP-konteksten (jf. kap. 7).
* **D — Avgrense tokenet til eitt API (audience):** tokenet blir utstedt med ein bestemt mottakar ([audience-avgrensa token i Maskinporten](https://docs.digdir.no/docs/Maskinporten/maskinporten_func_audience_restricted_tokens)), slik at andre API-ar avviser det.
  + **Fordel:** tokenet kan ikkje brukast mot andre API-ar.
  + **Ikkje valt:** ikkje som hovudtiltak, fordi tokenet i meldingshovudet skal kunne verifiserast av fleire ledd (hjørne 2, 3 og 4). Det kan likevel kombinerast med B og C.
* **E — Eige token til API-kallet og eige token til meldingshovudet:** avsendaren brukar ikkje tokenet frå meldingshovudet mot API-et.
  + **Fordel:** tokenet som blir brukt mot API-et, ligg ikkje i meldingshovudet.
  + **Ikkje valt:** tokenet i meldingshovudet har det same scopet og kan framleis misbrukast mot dei same API-a. Det løyser ikkje problemet åleine.

## Avgjerd

Vi vel **B — tokenet i meldingshovudet skal ha det scopet tenesta krev og ingen andre**.

* **C — DPoP** kan i tillegg brukast der det er eit HTTP-kall å binde tokenet til. Det er når kunden brukar referanse-API-et mot aksesspunktet sitt (hjørne 1↔2 og 3↔4, ADR 0013).
* Hjørne 3 og 4 får ei melding og ikkje eit HTTP-kall. For kontrollen av tokenet i meldingshovudet er DPoP difor ikkje eit krav.

## Grunngiving

* **Minste privilegium:** færrast mogleg scope avgrensar kva eit misbrukt token kan brukast til. Dette kan innførast med ein gong.
* **Kopien blir verdilaus i API-kallet:** med DPoP er tokenet ikkje nok åleine mot aksesspunktet.
* **Tiltaka utfyller kvarandre:** scopet avgrensar kva tokenet gir tilgang til, og DPoP avgrensar kven som kan bruke det.

## Konsekvensar

* **Positivt:**
  + Eit kompromittert aksesspunkt kan ikkje lenger bruke tokenet frå meldingshovudet fritt mot andre API-ar.
  + Med DPoP kan det heller ikkje bruke tokenet mot referanse-API-et.
* **Negativt:**
  + Avsendarane må hente eigne token med smalt scope per teneste i staden for eitt breitt token.
  + DPoP krev at avsendaren har eit eige nøkkelpar, og at både Maskinporten og API-a som tek imot tokenet, støttar DPoP.
* **Risiko / føresetnader:**
  + Digdir har dokumentert [DPoP for ID-porten](https://docs.digdir.no/docs/idporten/oidc/oidc_func_dpop.html). Om Maskinporten kan utstede DPoP-token, er ikkje avklart. Dokumentasjonen til Maskinporten for `/token` nemner bearer-token, ikkje DPoP.
  + DPoP er laga for HTTP-kall: beviset blir knytt til metode og URL. Difor blir DPoP brukt i kalla mot referanse-API-et, og ikkje for tokenet i meldingshovudet hos hjørne 3 og 4.
  + Peppol har mange aktørar, og overføringa kan ta tid. Har hjørne 3 nedetid, eller leverer det ikkje meldinga til hjørne 4 med ein gong, kan Maskinporten-tokenet ha gått ut på tid før meldinga blir kontrollert. Partane må ta høgd for det. Meldingshovudet og innhaldet er framleis signerte av avsendaren og til å stole på.

## Praktiske reglar

* **Gjer dette:**
  + Hent tokenet til meldingshovudet med det scopet tenesta krev og ingen andre.
  + Bruk DPoP i kalla mot referanse-API-et der aksesspunktet og Maskinporten støttar det.
* **Ikkje gjer dette:**
  + Ikkje legg eit token med fleire scope enn tenesta krev, i meldingshovudet.
  + Ikkje avvis ei melding fordi Maskinporten-tokenet har gått ut på tid når meldinga kjem fram.
