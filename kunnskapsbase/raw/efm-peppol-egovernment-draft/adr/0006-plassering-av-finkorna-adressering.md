---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/adr/0006-plassering-av-finkorna-adressering.html
ingested: 2026-11-30
sha256: 50d252d87982e174b080727699da128d74f003e2de16547e6f0fac93858011dc
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](../index.md)

# ADR 0006: Plassering av finkorna adressering

* **Status:** Avgjort
* **Dato:** 2026-10-21
* **Erstattar:** ingen
* **Erstatta av:** -
* **Gjeld:** Arkitektur, Sikkerheit, Meldingsformat

## Kontekst

I Noreg adresserer og rutar Peppol på **verksemdsnivå**. Avsendaren og mottakaren i SBDH-en er deltakar-ID-ar med organisasjonsnummeret (`0192:<orgnr>`). Undereiningar i Einingsregisteret har eigne organisasjonsnummer, så Peppol støttar òg undereiningar som eigne deltakarar.

I eGovernment er det behov for meir presis adressering. Den finkorna adresseringa kan gjelde begge sider av sendinga: kven meldinga skal til hos mottakaren, og kven ho kjem frå hos avsendaren.

* **Hos mottakar** finst det to konkrete brukstilfelle i dag:
  + **Altinn Melding:** meldinga blir send til deltakar-ID-en til Altinn, og organisasjonsnummeret til den faktiske mottakarverksemda ligg som finkorna adressering.
  + **Norsk helsenett:** meldinga blir send til deltakar-ID-en til Norsk helsenett, og HER-id eller fødselsnummer ligg som finkorna adressering (kap. 3e).

  Andre tenkte døme er ei bestemd avdeling, eit bestemt system eller ei bestemd sak hos mottakaren, til dømes byggjesaksavdelinga i ein kommune.
* **Hos avsendar** kan fleire system eller avdelingar sende med same deltakar-ID. Kvart system må kunne kjenne att sine eigne meldingar, og mottakaren må kunne svare tilbake til rett system eller avdeling. ADR 0001 føreset at dette blir dekt av finkorna adressering, ikkje av eit eige «kanal»-felt.

Finkorna adressering fører til at avsendaren må kjenne den interne organiseringa til mottakaren. Det gir tett kopling mellom avsendar og mottakar.

Avhengig av brukstilfellet kan førehandsdefinerte roller vere eit alternativ til å adressere direkte til ein intern mottakar. Det blir då definert eit lite, felles sett med roller, og avsendaren adresserer til ei rolle. Mottakaren avgjer sjølv kva som ligg bak rolla, så avsendaren treng ikkje kjenne den interne organiseringa til mottakaren.

Det er ikkje bestemt at roller skal brukast. Kva roller som eventuelt skal finnast, kvar dei skal publiserast, og kven som skal definere dei, er heller ikkje avklart.

Finkorna adressering kan måtte krypterast. Inneheld ho personopplysningar, kan det vere naudsynt å kryptere ho til hjørne 4, slik at aksesspunkta ikkje kan lese ho. For meldingar til Norsk helsenett er det anbefalt å kryptere fødselsnummer og HER-id.

## Vurderte alternativ

* **A — Utvide Peppol-adressa**: leggje ein intern mottakar inn i deltakar-ID-en (`0192:<orgnr>:<intern-mottakar>`), slik at adressering og ruting skjer i same lag. Ein intern mottakar kan til dømes vere ei avdeling, ein funksjon eller eit system. Dette svarar til det tredje leddet i ISO 6523, organization part identifier (OPI), som peikar på ein del av ein organisasjon. Alternativet utelukkar ikkje adressering på meldingsnivå: ei grov oppdeling kan liggje i Peppol-adressa og ei finare på meldingsnivå.
  + **Fordel:**
    - Eitt lag.
    - Ingen eigne felt.
  + **Ikkje valt:**
    - Det er ikkje støtte for det i dag. `0192` krev eit gyldig organisasjonsnummer, og ein deltakar-ID med tillegg etter organisasjonsnummeret blir avvist. Alternativet krev ei utviding av den norske deltakar-ID-en.
    - Det finst ikkje noko passande identifikatorskjema i dag. GLN (`0088`, GS1) er laga for vareflyt og krev betalt medlemskap. Finland har ein presedens i OVT-tunnus (`0216`), der eit valfritt suffiks kan peike på ein del av organisasjonen. Noko tilsvarande finst ikkje i Noreg, og det måtte standardiserast mot OpenPeppol.
    - Sensitiv finkorna adressering, som fødselsnummer og HER-id, blir ikkje kryptert. Deltakar-ID-en må vere lesbar for SML/SMP og aksesspunkta.
    - Kvar destinasjon må registrerast i SML/SMP.
    - Den interne organiseringa til mottakaren blir synleg i felles register.
    - Det fungerer ikkje for Norsk helsenett. Der kan mottakaren vere kven som helst med fødselsnummer i Noreg, eller ein av ei stor mengd HER-id-ar. Alle desse måtte ha vore registrerte i SML/SMP.
* **B — Eigne prosessar/dokumenttypar per destinasjon**: gi kvar destinasjon sin eigen prosess eller dokumenttype, som mottakaren registrerer i SMP. Eit døme: skal ein kommune kunne ta imot meldingar direkte til byggjesaksavdelinga, får avdelinga sin eigen prosess. Avsendaren sender med den prosessen, og kommunen rutar meldinga til avdelinga ut frå han.
  + **Fordel:**
    - Avsendaren kan slå opp i SMP før sending og sjå om mottakaren støttar destinasjonen.
    - Alternativet brukar eksisterande Peppol-mekanismar utan nye felt.
  + **Ikkje valt:**
    - Mekanismen er meir eigna for variantar som er felles for mange mottakarar, enn for den interne organiseringa hos éin mottakar. DPI skil til dømes digital post frå utskrift på denne måten.
    - Kvar destinasjon blir ein eigen prosess eller dokumenttype som må definerast, registrerast og forvaltast i SMP. Talet på prosessar og dokumenttypar veks med talet på destinasjonar.
    - Den interne organiseringa til mottakaren blir synleg i SMP, og destinasjonen står i klartekst i SBDH-en.
    - Det fungerer ikkje for Norsk helsenett, der destinasjonen kan vere eit fødselsnummer eller ein HER-id.
* **C — Felt i AdministrativeMessage-konvolutten åleine**: den finkorna adresseringa ligg i klartekst i konvolutten, utan signatur.
  + **Fordel:** enkelt å lese for alle mellomledd.
  + **Ikkje valt:**
    - Eit kompromittert eller feilande aksesspunkt kan endre feltet utan at mottakar oppdagar det, i strid med kap. 4b.
    - Konvolutten har ingen eigne felt (ADR 0005).
* **D — Felt i dokumentpakka (ASiC-E)**: finkorna adressering blir lagd i dokumentpakka. Pakka er kryptert til mottakaren (ADR 0004), så adresseringa kan først lesast etter dekryptering.
  + **Fordel:**
    - Adresseringa er verna ende-til-ende saman med innhaldet.
    - Sensitiv finkorna adressering, som fødselsnummer og HER-id, blir ikkje synleg for mellomledd.
  + **Ulempe:**
    - Adressering i dokumentpakka kan ikkje lesast av hjørne 3, så ruting på ho skjer først hos hjørne 4 etter dekryptering.
* **E — Felt i det signerte meldingshovudet (JWT), både for avsendar og mottakar**: finkorna adressering blir uttrykt som standardiserte felt i JWT-en, ved sida av avsendar og mottakar. JWT-en er lesbar for mellomledd (payloaden er koda, ikkje kryptert) og samtidig signert av avsendar med verksemdssertifikatet.
  + **Fordel:** hjørne 3 og mottaksplattforma kan rute på adresseringa utan å dekryptere.
  + **Ulempe:** finkorna adressering i JWT-en er synleg for aksesspunkta.
* **F — Forhandling, slik [Wallet Messaging Protocol (WMP)](https://github.com/sirosfoundation/wmp/tree/952237a9f2d71b50c26bf23406e146ef7c1b80c7) legg opp til**: før sending opprettar avsendaren og mottakaren ein sesjon der dei blir samde om kva kapabilitetar som skal brukast ([wmp-core §4](https://github.com/sirosfoundation/wmp/blob/952237a9f2d71b50c26bf23406e146ef7c1b80c7/spec/wmp-core.md)). WMP er eit tidleg utkast, meint som utgangspunkt for meldingskrava til EU business wallet.
  + **Fordel:** avsendaren og mottakaren blir samde om kapabilitetane før sending.
  + **Ikkje valt:** WMP er eit tidleg utkast, og er ein eigen transport ved sida av AS4 ([wmp-edelivery §7](https://github.com/sirosfoundation/wmp/blob/952237a9f2d71b50c26bf23406e146ef7c1b80c7/spec/wmp-edelivery.md)).

## Avgjerd

Vi vel **alternativ D og E**: finkorna adressering kan oppgjevast både i det signerte meldingshovudet (JWT) og i dokumentpakka (ASiC-E).

* I **JWT-en** er adresseringa synleg og signert. Hjørne 3 og mottaksplattforma kan rute på ho utan å dekryptere, og mottakaren kan verifisere at ho er uendra.
* I **dokumentpakka** er adresseringa kryptert. Rutinginformasjon som ikkje skal vere synleg for mellomledd, kan dermed sendast kryptert, men ho kan først brukast etter dekryptering.

Finkorna adressering kan oppgjevast både på **mottakarsida** (kvar inne hos mottakaren meldinga skal) og på **avsendarsida** (kva system eller avdeling hos avsendaren ho kjem frå). Peppol-adressa i SBDH-en held seg alltid på verksemdsnivå.

## Grunngiving

* **Ruting utan dekryptering:** JWT-en er den staden i meldinga som både kan lesast av hjørne 3 og mottaksplattforma før dekryptering og er integritetsbeskytta av avsendaren. Mellomledd kan rute på adresseringa, og mottakaren kan verifisere at ho er uendra (kap. 5, 4b).
* **Kryptert ruting når det trengst:** finkorna adressering som inneheld personopplysningar, kan sendast kryptert til hjørne 4 i dokumentpakka. Ho blir då ikkje synleg for aksesspunkta. Det gjeld til dømes fødselsnummer og HER-id i meldingar til Norsk helsenett.
* **Inga endring i Peppol:** SBDH, deltakar-ID-ar og SML/SMP blir brukte akkurat som i løysinga med integrasjonspunkt. Mottakaren kan leggje til eller endre interne destinasjonar utan å registrere noko i felles register.
* **Felles for alle tenestene:** same felt uansett om hjørne 4 er mottakaren sjølv, Altinn Melding, KS eller Norsk helsenett. Plattforma tolkar verdien i sitt eige domene: avdelingskode, organisasjonsnummer, HER-id eller fødselsnummer.
* **Symmetri:** avsendarsida kan oppgjevast på same måte som mottakarsida. Systema hos avsendaren får då det ADR 0001 lova dei, og mottakaren får ei signert avsendaradresse å svare til. Det trengst ikkje noko eige «kanal»-omgrep.
* **Presedens:** Peppol BIS skil på same måte mellom `EndpointID` (verksemd) og `BuyerReference` (intern ruting i dokumentet). Adresseringa til Norsk helsenett i plattform-modellen føreset allereie finkorna adressering på meldingsnivå (kap. 3e).

## Konsekvensar

* **Positivt:**
  + Éin mekanisme erstattar på sikt dagens tenestespesifikke felt.
  + Mellomledd kan rute på adresseringa i JWT-en, og mottakaren kan verifisere at ho er uendra.
  + Sensitiv adressering kan sendast kryptert i dokumentpakka.
  + Mottakaren forvaltar sine interne destinasjonar sjølv.
* **Negativt:**
  + Feltet er standardisert, men **verdiane** høyrer til mottakaren eller plattforma. Det finst ikkje noko oppslag for verdiane i Peppol.
  + Ein ugyldig verdi blir først oppdaga hos hjørne 4.
  + Finkorna adressering i JWT-en er synleg for aksesspunkta.
  + Adressering i dokumentpakka kan ikkje lesast av hjørne 3, så ruting på ho skjer først hos hjørne 4 etter dekryptering.
  + To stader for adresseringa gir meir å spesifisere og teste.
  + Meldingar tilbake til avsendaren må bere felta for at avsendarsida skal ha verdi.
* **Risiko / føresetnader:**
  + Avsendaren må vite kva verdiar mottakaren forstår.
  + Hjørne 4 må kunne dekryptere dokumentpakka og rute internt på adresseringa der.
  + Endrar mottakaren den interne organiseringa si, kan meldingar bli sende til destinasjonar som ikkje finst lenger.
  + Adresseringa kan liggje to stader. Same felt kan då få ulike verdiar i JWT-en og i dokumentpakka.
  + Sensitiv adressering kan bli lagd i JWT-en ved ein feil. Då er ho synleg for aksesspunkta.

## Praktiske reglar

* **Gjer dette:**
  + Hald Peppol-adressa (avsendar og mottakar i SBDH-en) på verksemdsnivå. Uttrykk alt finare i dei standardiserte felta for finkorna adressering: avdeling, sak, HER-id, fødselsnummer og system hos avsendaren.
  + Legg finkorna adressering som skal brukast til ruting før dekryptering, i JWT-en.
  + Legg finkorna adressering som inneheld personopplysningar, eller som av andre grunnar ikkje skal vere synleg for mellomledd, kryptert i dokumentpakka.
  + La mottakaren eller mottaksplattforma eige verdiane på mottakarsida, og avsendaren verdiane på avsendarsida.
  + La spesifikasjonsrepoet definere feltnamn og verdiformat.
  + Gjengi finkorna adressering i meldingar tilbake til avsendaren, slik at systemet hos avsendaren finn att meldingane sine.
* **Ikkje gjer dette:**
  + Ikkje bygg ein intern mottakar inn i deltakar-ID-en.
  + Ikkje registrer interne destinasjonar som eigne prosessar eller dokumenttypar i SMP som generell løysing.
  + Ikkje legg finkorna adressering i konvolutten. Konvolutten har ingen eigne felt (ADR 0005).
  + Ikkje bruk felta til vilkårleg, ikkje-standardisert metadata (ADR 0001). Felta ber adressering, ikkje instruksjonar.
