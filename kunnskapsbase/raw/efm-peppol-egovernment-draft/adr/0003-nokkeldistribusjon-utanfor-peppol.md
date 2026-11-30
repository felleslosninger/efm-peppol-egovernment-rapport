---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/adr/0003-nokkeldistribusjon-utanfor-peppol.html
ingested: 2026-11-30
sha256: 3a8e82996dd0cbe13cba2a70b726bf96a591b49e49d45de5553affa0fe879555
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](../index.md)

# ADR 0003: Nøkkeldistribusjon utanfor Peppol

* **Status:** Avgjort
* **Dato:** 2026-10-20
* **Erstattar:** ingen
* **Erstatta av:** -
* **Gjeld:** Arkitektur, Sikkerheit

## Kontekst

Innhaldet blir kryptert ende-til-ende til krypteringsnøkkelen til mottakaren, eller til krypteringsnøkkelen til plattforma dersom mottakaren brukar ei plattform (Altinn, KS, NHN). SMP-en publiserer AS4-sertifikatet til aksesspunktet, som sikrar transporten mellom aksesspunkta, men Peppol har ingen mekanisme for å distribuere krypteringsnøklar for innhaldet. Avsendaren må difor finne krypteringsnøkkelen til mottakaren ein annan stad.

Mekanismen må dekkje alle tenestene, også dei der mottakaren brukar ei plattform. Der avheng rett nøkkel av kombinasjonen av organisasjonsnummer og prosess. Ein kommune bak KS skal til dømes gi krypteringsnøkkelen til KS, ikkje den eigne nøkkelen til kommunen.

## Vurderte alternativ

* **A — Nøkkel i SMP**: krypteringsnøkkelen blir registrert i SMP-en, slik at eitt SMP-oppslag gir både adresse og nøkkel. Avsendaren må då slå opp i SMP-en sjølv, og ikkje overlate det til aksesspunktet, for å kunne kryptere meldinga før ho blir send. Peppol støttar ikkje dette i dag. Det nærmaste ein kan tenkje seg, er å leggje nøkkelen i `Extension`-elementet i SMP-en.
  + **Fordel:** ingen ny oppslagskjelde.
  + **Ikkje valt:**
    - Peppol-spesifikasjonen krev at alle klientar skal kunne ignorere `Extension`-elementet. Ein påkravd nøkkeldistribusjon som fungerer på tvers av leverandørar, kan difor ikkje byggjast på det innanfor Peppol.
    - Det ville krevje at alle SMP- og aksesspunktleverandørar støttar eigendefinert innhald, og forvaltninga måtte avklarast med OpenPeppol.
    - Tilliten til nøkkelen ville kvile på signaturen til SMP-leverandøren, ikkje på ei tydeleg PKI-kjede.
    - Ingen av presedensane gjer dette. DPI legg nøkkelen i KRR, og Payment-domenet bygde CertPub som ei eiga løysing.
* **B — Direkte frå sertifikatutstedar**: avsendaren hentar verksemdssertifikatet til mottakaren direkte frå dei offentlege sertifikatkatalogane til Buypass og Commfides.
  + **Fordel:**
    - Ingen ny komponent.
    - Sertifikata finst der allereie.
  + **Ikkje valt:**
    - Eit oppslag seier ikkje eintydig kva sertifikat som er rett for meldingsmottak, sidan ei verksemd kan ha fleire.
    - Det er to utstedarar å forhalde seg til, og det finst inga kopling til kapabilitetane til mottakaren.
    - Det dekkjer ikkje tenestene der mottakaren brukar ei plattform. Der skal det krypterast til krypteringsnøkkelen til plattforma, og eit oppslag på organisasjonsnummeret til mottakaren gir då feil sertifikat.
    - Katalogane kan i beste fall vere ei kjelde bak nøkkelregisteret, ikkje noko avsendaren slår opp i direkte.
* **C — Vidareføring av Virksert**: krypteringsnøkkelen til mottakaren blir distribuert vidare gjennom Virksert, som Digdir driftar, med oppslag på organisasjonsnummer og prosess.
  + **Fordel:**
    - Digdir har full kontroll.
    - Mekanismen er i bruk i dag.
  + **Ikkje valt:**
    - Digdir må drifte og forvalte eit eige register for meldingstenestene, i staden for å bruke same mekanisme som Payment-domenet.
    - Virksert må utvidast til å støtte nøkkel per organisasjonsnummer og prosess, ikkje éin felles nøkkel for heile verksemda.
    - Virksert er ikkje i bruk utanfor eFormidling og er ikkje etablert Peppol-praksis.
    - Virksert er reserveløysinga dersom CertPub ikkje blir eit reelt og ope tilgjengeleg alternativ.
* **D — Gjenbruk av CertPub som dynamisk oppslagsteneste**: avsendaren brukar CertPub slik han er teken i bruk i Peppol Payment-domenet. **CertPub Locator** finn kva **CertPub Publisher** mottakaren brukar, og Publisher leverer krypteringssertifikatet. Oppslaget er dynamisk og distribuert, utan eit sentralt register. Korleis CertPub skal brukast for meldingstenestene i praksis, må avklarast i samarbeid med Payment-domenet. Digdir kan ha sin eigen CertPub for meldingstenestene, til dømes ved å gjere Virksert til ein CertPub Publisher. Kven som skal ha CertPub Locator, må avgjerast.
  + **Fordel:**
    - Ferdig løysing med etablert norsk Peppol-praksis.
    - Ingen ny sentral komponent hos Digdir.
  + **Ulempe:**
    - Krev samarbeid med Payment-domenet for å finne ut korleis CertPub skal brukast i praksis.
    - Kven som eig og forvaltar CertPub Locator, er ikkje avgjort. Ligg han utanfor Digdir, er nøkkeldistribusjonen avhengig av forvaltning hos andre.

## Avgjerd

Vi vel **alternativ D — CertPub**: krypteringsnøkkelen til mottakaren blir distribuert gjennom CertPub. Dersom CertPub ikkje blir eit reelt og ope tilgjengeleg alternativ, går vi for **alternativ C — vidareføring av Virksert**.

## Grunngiving

* **I tråd med Peppol:** krev ingen endringar i eller utvidingar av Peppol-standarden.
* **Gjenbruk av norsk Peppol-praksis:** CertPub er alt i bruk i Peppol Payment-domenet. Same mekanisme på tvers av domena er betre enn eit eige register for meldingstenestene.
* **Ingen ny sentral komponent hos Digdir:** nøkkeldistribusjonen kviler på ei løysing som finst.
* **Etablert presedens:** DPI distribuerer nøkkelen via KRR og Peppol Payment via CertPub. Begge ligg utanfor SMP-en.
* **Virksert som reserve:** Virksert er i bruk i dag og kan vidareførast dersom CertPub ikkje lèt seg bruke, slik at arbeidet ikkje stoppar opp.

## Konsekvensar

* **Positivt:** tenestene i eFormidling og Payment-domenet brukar same mekanisme for nøkkeldistribusjon.
* **Negativt:**
  + Det krevst samarbeid med Payment-domenet for å finne ut korleis CertPub skal brukast i praksis.
  + Kven som eig og forvaltar CertPub Locator, er ikkje avgjort. Ligg han utanfor Digdir, er nøkkeldistribusjonen avhengig av forvaltning hos andre.
* **Risiko / føresetnader:**
  + Mekanismen må gi rett nøkkel for kombinasjonen av organisasjonsnummer og prosess, også krypteringsnøkkelen til plattforma når mottakaren brukar ei plattform (Altinn, KS, NHN).
  + Kven som skal eige CertPub Locator, må avgjerast.
  + Blir Virksert brukt i staden, må Digdir drifte og forvalte eit eige register for meldingstenestene. Virksert må då støtte registrering av nøkkel per organisasjonsnummer og prosess, ikkje éin felles nøkkel for heile verksemda.
  + Nøkkelregisteret må òg kunne distribuere post-kvantesikre nøklar (ML-KEM, jf. ADR 0016).

## Praktiske reglar

* **Gjer dette:**
  + Hent krypteringsnøkkelen til mottakaren frå CertPub, eller frå Virksert dersom CertPub ikkje blir eit reelt og ope tilgjengeleg alternativ.
  + Slå opp på organisasjonsnummer og prosess.
* **Ikkje gjer dette:**
  + Ikkje legg krypteringsnøklar i `Extension`-elementet i SMP-en.
  + Ikkje la avsendaren hente sertifikat direkte frå sertifikatkatalogane til utstedarane.
