---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/adr/0017-begrense-misbruk-av-maskinporten-token-i-meldingshodet.html
ingested: 2026-10-12
sha256: dce479ba842c78f100827c44a856fd112d0870b0e030a1f6eca6071af51edfb9
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](../index.md)

# ADR 0017: Begrense misbruk av Maskinporten-tokenet i meldingshodet

* **Status:** Foreslått
* **Dato:** 2026-10-08
* **Erstatter:** ingen
* **Erstattet av:** –
* **Berører:** Sikkerhet

## Kontekst

Det signerte meldingshodet (JWT) bærer avsenderens Maskinporten-token som bevis på sendetillatelse (kap. 4b, ADR 0007). Meldingshodet er ikke kryptert, så tokenet kan leses av hjørne 2, hjørne 3 og eventuelt hjørne 4.

* **Tokenet kan gjenbrukes:** et vanlig Maskinporten-token er et «bearer»-token. Den som har det, kan bruke det mot ethvert API som godtar scopet, så lenge tokenet er gyldig.
* **Slik er det i dag:** i DPI er det vanlig at avsenderen bruker det samme tokenet som ligger i meldingshodet, til å autentisere seg mot DPI-API-et. En utro tjener hos et aksesspunkt kunne i teorien brukt tokenet mot andre API-er.
* **Skadeomfanget avhenger av scopet:** jo flere scope tokenet har, jo flere API-er kan det misbrukes mot.
* **Avgrensning:** om tilgangsstyring hos mottakeren i det hele tatt skal bruke Maskinporten-token, er et eget spørsmål (ADR 0012). Hvilke scope tjenestene skal ha, står i ADR 0018. Denne ADR-en forutsetter at tokenet ligger i meldingshodet, og handler om hvordan misbruk begrenses.

## Vurderte alternativer

* **A — Ingen tiltak:** tokenet legges i meldingshodet med de scopene avsenderen tilfeldigvis har. *Forkastet fordi* et token med mange scope kan misbrukes mot mange API-er av alle som ser meldingshodet.
* **B — Færrest mulig scope:** tokenet i meldingshodet skal bare ha det scopet tjenesten krever. Et token for DPI har bare DPI-scopet, et token for DPH bare DPH-scopet og så videre. *Fordel:* misbruk begrenses til den ene tjenesten. Det krever ingen ny teknologi. *Svakhet:* tokenet kan fortsatt misbrukes mot API-er som godtar det samme scopet.
* **C — Binde tokenet til avsenderens nøkkel med DPoP:** tokenet utstedes som et DPoP-token ([RFC 9449](https://www.rfc-editor.org/rfc/rfc9449.html)), knyttet til et nøkkelpar som bare avsenderen har. Et API som støtter DPoP, godtar bare tokenet sammen med et bevis signert med avsenderens private nøkkel. *Fordel:* et token som er kopiert fra meldingshodet, er verdiløst uten nøkkelen.
* **D — Begrense tokenet til ett API (audience):** tokenet utstedes med en bestemt mottaker ([audience-begrensede token i Maskinporten](https://docs.digdir.no/docs/Maskinporten/maskinporten_func_audience_restricted_tokens)), slik at andre API-er avviser det. *Ikke valgt som hovedtiltak fordi* tokenet i meldingshodet skal kunne verifiseres av flere ledd (hjørne 2, 3 og 4). Det kan likevel kombineres med B og C.
* **E — Eget token til API-kallet og eget token til meldingshodet:** avsenderen bruker ikke tokenet fra meldingshodet mot API-et. *Ikke valgt fordi* tokenet i meldingshodet har det samme scopet og fortsatt kan misbrukes mot de samme API-ene. Det løser ikke problemet alene.

## Beslutning

Vi velger **B og C — tokenet i meldingshodet skal bare ha det scopet tjenesten krever, og det skal bindes til avsenderens nøkkel med DPoP der det støttes**.

## Begrunnelse

* ***Minste privilegium:*** færrest mulig scope begrenser hva et misbrukt token kan brukes til. Dette kan innføres med en gang.
* ***Kopien blir verdiløs:*** med DPoP er tokenet ikke nok alene, så det hjelper ikke å lese det i meldingshodet.
* ***Tiltakene utfyller hverandre:*** scopet avgrenser hva tokenet gir tilgang til, og DPoP avgrenser hvem som kan bruke det.

## Konsekvenser

* **Positivt:** et kompromittert aksesspunkt kan ikke lenger bruke tokenet fra meldingshodet fritt mot andre API-er. Med DPoP kan det ikke bruke tokenet i det hele tatt.
* **Negativt:** avsenderne må hente egne token med smalt scope per tjeneste i stedet for ett bredt token. DPoP krever at avsenderen har et eget nøkkelpar, og at både Maskinporten og API-ene som tar imot tokenet, støtter DPoP.
* **Risiko / forutsetninger:**
  + Digdir har dokumentert [DPoP for ID-porten](https://docs.digdir.no/docs/idporten/oidc/oidc_func_dpop.html). Om Maskinporten kan utstede DPoP-token, er ikke avklart. Maskinportens dokumentasjon for `/token` nevner bare bearer-token.
  + DPoP er laget for HTTP-kall: beviset knyttes til metode og URL. Hjørne 4 mottar ikke et HTTP-kall fra avsenderen, men en melding. Hvordan hjørne 4 skal kontrollere at tokenet er bundet til avsenderen, for eksempel ved å sjekke tokenets nøkkelbinding mot nøkkelen som signerte meldingshodet, må utredes.
  + Maskinporten-token er kortlivede. Hvis hjørne 4 skal verifisere tokenet når meldingen kommer fram, kan det ha utløpt. Det må avklares hvordan levetid og verifisering skal henge sammen.

## Praktiske regler

* **Gjør dette:** hent tokenet til meldingshodet med bare det scopet tjenesten krever. Bind tokenet til avsenderens nøkkel med DPoP der Maskinporten og mottakerne støtter det.
* **Ikke gjør dette:** ikke legg et token med flere scope enn tjenesten krever, i meldingshodet.
