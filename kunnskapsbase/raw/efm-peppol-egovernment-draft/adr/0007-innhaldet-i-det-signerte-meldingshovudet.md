---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/adr/0007-innhaldet-i-det-signerte-meldingshovudet.html
ingested: 2026-11-30
sha256: c0e106d1be8963aeb24189de2a1a93ce51710f60d9abf47178f9f6dd6cd6331b
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](../index.md)

# ADR 0007: Innhaldet i det signerte meldingshovudet (JWT)

* **Status:** Foreslått
* **Dato:** 2026-09-18
* **Erstattar:** ingen
* **Erstatta av:** -
* **Gjeld:** Arkitektur, Sikkerheit, Meldingsformat

## Kontekst

AdministrativeMessage er ein rein konvolutt som omsluttar det signerte meldingshovudet (JWT) og dokumentpakka (ASiC-E), og ingenting anna. Konvolutten har ingen eigne felt (ADR 0005). Dokumentpakka er kryptert for mellomledda (ADR 0004). Alt som nokon skal kunne lese eller bruke utan å opne innhaldet, må difor liggje i meldingshovudet.

Meldingshovudet blei innført for integritet og autentisering (kap. 4b), og ber allereie finkorna adressering (ADR 0006). Spørsmålet er kva *anna* informasjon om sendinga det skal bere.

Dagens arkivmelding blandar forretningsinnhald med tenestespesifikke instruksjonar om sendinga, som varsling, sikkerheitsnivå og forsendingstype. Integrasjonspunktet gjer dei om for kvar teneste (kap. 5). I Peppol-modellen må slik informasjon uttrykkjast tenestenøytralt, og på éin stad som alle hjørna kan lese.

Dette gjeld uansett kva alternativ som blir valt:

* Mellomledd (hjørne 2 og 3) og mottaksplattform (hjørne 4) må kunne lese informasjonen **før dekryptering**. Informasjonen må vere **integritetsbeskytta**, sidan aksesspunkta ikkje er under kontrollen til avsendar eller mottakar (kap. 4b).
* Meldingshovudet ligg i **klartekst** for alle aksesspunkt. Det som blir lagt der, er synleg for kommersielle tredjepartar.
* JWT er laga for kompakte tokens, ikkje for store datamengder (ADR 0005).
* Løysinga skal vere lik for alle meldingstenestene.
* Det konkrete meldingsformatet blir utvikla i spesifikasjonsrepoet og vil endre seg. Denne ADR-en kan avgjere *kva slags* informasjon som høyrer heime i meldingshovudet, ikkje feltnamn eller format.

## Vurderte alternativ

* **A — Minimalt meldingshovud**: meldingshovudet ber det som trengst for integritet og autentisering, og ingenting meir: meldingsidentitet, tidsstempel, autoritative partar, autorisasjonsbevis og binding til dokumentpakka. All annan informasjon om sendinga ligg i dokumentpakka.
  + **Fordel:**
    - Lite eksponert i klartekst.
    - Lite å spesifisere.
  + **Ikkje valt:** dokumentpakka er kryptert, så mellomledd og mottaksplattform kan ikkje varsle eller rute internt før dekryptering. Konvolutten kan heller ikkje ta den rolla (ADR 0005).
* **B — Meldingshovudet ber all metadata om sendinga, også sensitiv**: alt som ikkje er sjølve dokumentet, blir lagt i meldingshovudet, også saksopplysningar, titlar og skildringar. Då slepp hjørne 4 å opne pakka for å sortere.
  + **Fordel:** rik informasjon tidleg i kjeda.
  + **Ikkje valt:** meldingshovudet er klartekst for aksesspunkta, og sensitivt innhald skal ende-til-ende-krypterast (ADR 0004, ADR 0005).
* **C — Tenestespesifikt meldingshovud**: kvar meldingsteneste definerer sitt eige innhald i meldingshovudet (eigne instruksjonar for Altinn, KS, NHN).
  + **Fordel:** treffer kvar plattform presist.
  + **Ikkje valt:**
    - Det er nettopp den tenestespesifikke koplinga Peppol-modellen skal bort frå (kap. 5).
    - Avsendar og aksesspunkt måtte kjenne variantane til kvar plattform.
* **D — Tenestenøytral, ikkje-sensitiv metadata om sendinga i meldingshovudet**: meldingshovudet ber det som trengst for integritet og autentisering, og i tillegg den informasjonen om sendinga som hjørne 2, 3 og 4 skal kunne bruke. Informasjonen er uttrykt som tenestenøytrale kategoriar, som kvar plattform tolkar etter behov. Sensitivt innhald ligg i dokumentpakka.
  + **Fordel:** aksesspunkt og mottaksplattform kan rute, varsle og verifisere utan tilgang til innhaldet, og tenestespesifikke instruksjonar forsvinn på sikt frå forretningsmeldinga.
  + **Ulempe:** alt i meldingshovudet er synleg for aksesspunkta, så grensa mellom sensitiv og ikkje-sensitiv informasjon må trekkjast tydeleg.

## Avgjerd

Vi vel **alternativ D — tenestenøytral, ikkje-sensitiv metadata om sendinga i meldingshovudet**: det signerte meldingshovudet ber all informasjon om sendinga som mellomledd og mottakar skal kunne bruke utan å opne innhaldet, og ingenting sensitivt.

Informasjonen fell i desse kategoriane:

* **Identitet og tid:** eintydig identifikasjon av meldinga, og når ho blei oppretta. Blir brukt til sporing, kopling av kvitteringar og vern mot gjenbruk.
* **Partar og adressering:** dei autoritative partane, avsendar og mottakar, og finkorna adressering på mottakar- og avsendarsida (ADR 0006).
* **Autentisering og autorisasjon:** bevis på kven som sende, og at dei hadde lov. Det er signatur med verksemdssertifikat og Maskinporten-token.
* **Binding til dokumentpakka:** det som knyter meldingshovudet til akkurat den pakka, og det mottakaren treng for å vite korleis pakka skal behandlast.
* **Ruting og behandling:** instruksjonar om korleis sendinga skal handterast undervegs og ved levering. Det omfattar instruksjonar til mottaksplattforma, som varsling og sikkerheitsnivå.
* **Referansar:** referansane til avsendar og mottakar, som knyter sendinga til sak eller forsending hos partane.

Endeleg innhald, feltnamn og format på meldingshovudet er **ikkje avgjort**. Det blir definert og versjonert i spesifikasjonsrepoet.

## Grunngiving

* **Éin stad å lese, alt signert:** når konvolutten ikkje har eigne felt (ADR 0005), er meldingshovudet den einaste staden mellomledda kan lese noko, og alt dei les, er signert av avsendar (kap. 4b).
* **Skilje etter sensitivitet, ikkje etter type:** grensa går ikkje mellom «metadata» og «dokument», men mellom det som kan liggje ope for aksesspunkta, og det som ikkje kan. Det gir éin enkel regel å halde seg til.
* **Tenestenøytralt erstattar tenestespesifikt:** dagens instruksjonar til Altinn, KS og NHN i arkivmeldinga blir på sikt generelle kategoriar som kvar plattform tolkar, slik at meldinga er den same uansett mottakarteneste (kap. 5). Dagens meldingsformat, inkludert arkivmeldinga, blir støtta over Peppol til dei nye meldingane er på plass (ADR 0036).
* **Kategoriar toler utvikling:** feltnamn og format vil endre seg gjennom utviklingsløpet. Å avgjere på kategorinivå gir stabil retning utan å låse spesifikasjonen.

## Konsekvensar

* **Positivt:**
  + Aksesspunkt og mottaksplattform kan rute, varsle og verifisere avsendar utan tilgang til innhaldet.
  + Dagens tenestespesifikke instruksjonar forsvinn på sikt frå forretningsmeldinga.
* **Negativt:**
  + Alt i meldingshovudet er synleg for kommersielle aksesspunkt. Alle må difor vere nøye med kva som blir rekna som ikkje-sensitivt.
  + For helsemeldingar kan finkorna adressering vere fødselsnummer eller HER-id. Då er det anbefalt å leggje ho kryptert i dokumentpakka (ADR 0006).
  + Mellomledd må dekode JWT-en for å lese informasjonen.
  + Meldingshovudet må haldast kompakt. Det som er stort eller varierande, høyrer heime i dokumentpakka.
  + Kvar ny kategori er ei endring i eit signert format som alle partar må følgje.
* **Risiko / føresetnader:** grensa mellom sensitiv og ikkje-sensitiv informasjon må trekkjast eksplisitt i spesifikasjonsrepoet, per kategori og ved behov per dokumenttype.

## Praktiske reglar

* **Gjer dette:**
  + Legg informasjon om sendinga som hjørne 2, 3 eller 4 skal bruke, i det signerte meldingshovudet: partar og finkorna adressering, autentisering og autorisasjon, behandlingsinstruksjonar og referansar.
  + Hald kategoriane tenestenøytrale, og la kvar mottaksplattform tolke det som er relevant for henne.
  + Definer feltnamn og format på meldingshovudet i spesifikasjonsrepoet.
* **Ikkje gjer dette:**
  + Ikkje legg sensitivt innhald i meldingshovudet. Saksopplysningar, dokumentinnhald og personopplysningar utover det adresseringa krev, høyrer heime i den krypterte dokumentpakka.
  + Ikkje legg store eller variable datamengder i meldingshovudet.
