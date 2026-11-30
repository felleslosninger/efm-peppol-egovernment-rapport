---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/adr/0005-administrativemessage-som-payload-i-peppol.html
ingested: 2026-11-30
sha256: e569ecbf985242ff5e2b2997e578bd9c85768b066e3bcb8777ee7c41ece18d24
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](../index.md)

# ADR 0005: AdministrativeMessage som payload i Peppol-transporten

* **Status:** Avgjort
* **Dato:** 2026-09-18
* **Erstattar:** ingen
* **Erstatta av:** -
* **Gjeld:** Arkitektur, Transport, Sikkerheit, Meldingsformat

## Kontekst

Peppol fraktar meldingar som eit **Standard Business Document (SBD)**: eit rutingshovud (SBDH) med avsendar, mottakar, dokumenttype og prosess, og **éin payload**. SBDH-en er Peppol-standard og kan ikkje utvidast på ein måte alle aksesspunkt er forplikta til å respektere. Aksesspunkta rutar på SBDH-en og fraktar payloaden utan å tolke han.

Tenestene i eFormidling treng å levere meir enn eitt element i denne eine payloaden:

* eit **signert meldingshovud (JWT)**, signert med verksemdssertifikatet til avsendaren. Det ber informasjonen om sendinga som hjørne 2, 3 og 4 skal kunne bruke utan å opne innhaldet (kap. 4b):
  + avsendar og mottakar
  + finkorna adressering
  + autentisering og autorisasjon (Maskinporten-token)
  + referansar og tidsstempel
  + annan viktig, men **ikkje sensitiv** informasjon
* ei **dokumentpakke (ASiC-E)** med forretningsdokumenta og alt anna **sensitivt** innhald. Når meldinga skal krypterast, er dokumentpakka ende-til-ende-kryptert til sertifikatet til mottakaren eller plattforma (ADR 0004, ADR 0026).

Desse krava gjeld uansett løysing:

* Det mellomledda skal kunne rute på, må liggje i klartekst og samtidig vere integritetsbeskytta. Mellomledda er hjørne 2 og 3 og mottaksplattforma i hjørne 4.
* Forretningsinnhaldet må kunne krypterast, slik at aksesspunkta ikkje kan lese det.
* Dokumentpakker kan vere store, frå titals til hundrevis av MB. Dei må kunne handterast utan at heile meldinga må inn i minnet.
* Ikkje alle meldingstypar har eit dokument. Nokre meldingar, til dømes kvitteringar, kan uttrykkjast fullstendig i det signerte meldingshovudet.
* Løysinga må vere **lik for alle tenestene**: meldingar til verksemder som tek imot sjølve, Altinn Melding, KS og Norsk helsenett. Då kan hjørne 4 plukke dei felta som er relevante for plattforma si.

DPI løyser det same problemet allereie med XML-konvolutten **Innbyggerpost**, som omsluttar signert forretningsmelding og kryptert dokumentpakke.

## Vurderte alternativ

* **A — ASiC-E direkte som SBD-payload**: dokumentpakka blir lagd rett i SBD-en, og det signerte meldingshovudet blir lagt inne i pakka.
  + **Fordel:**
    - Ikkje noko ekstra lag.
    - Rein Peppol-mekanikk.
  + **Ikkje valt:** pakka kan vere kryptert. Då blir meldingshovudet ulesleg for aksesspunkt og mottaksplattform, akkurat dei som treng det for ruting og verifisering før dekryptering.
* **B — JWT som einaste payload, med dokumentpakka inne i JWT-en**: alt blir pakka base64-koda inn i éin JWT.
  + **Fordel:** alt er signert samla.
  + **Ikkje valt:**
    - JWT er laga for små, kompakte token, ikkje for binære dokumentpakker på hundrevis av MB.
    - Base64-kodinga gjer pakka større.
    - Meldinga kan ikkje strøymast, og heile meldinga må i minnet for å verifisere signaturen.
* **C — Eigen XML-konvolutt med felta i klartekst, sikra med XML-signatur**: same konvolutt, men utan JWT. Felta blir signerte med XML-DSig.
  + **Fordel:** alt i eitt format (XML).
  + **Ikkje valt:**
    - XML-DSig er tyngre å implementere rett og meir sårbar (kanonisering, wrapping-åtak).
    - JWT er kompakt, allment støtta i alle plattformer og ber Maskinporten-tokenet naturleg (kap. 4b).
* **D — Metadata i SBDH-utvidingar (`BusinessScope`/`Extension`)**: felta i meldingshovudet blir lagde i SBDH-en, så aksesspunkta ser dei der.
  + **Fordel:** mellomledd treng ikkje lese meir enn SBDH-en.
  + **Ikkje valt:**
    - Peppol-SBDH-en er fast, og utvidingar kan ignorerast av aksesspunkta (same innvending som mot SMP-Extension i ADR 0003).
    - Felta ville heller ikkje vere ende-til-ende-signerte av avsendar.
* **E — AdministrativeMessage som rein konvolutt**: ein tenestenøytral XML-konvolutt som er payloaden i SBD-en. Konvolutten omsluttar det signerte meldingshovudet (JWT) og, når det trengst, dokumentpakka (ASiC-E), og ingenting anna. Same mønster som Innbyggerpost i DPI.
  + **Fordel:**
    - Eitt format for alle tenestene.
    - Aksesspunkt og mottaksplattform kan rute og verifisere avsendar utan å kunne lese innhaldet.
    - Lettvektsmeldingar utan dokument er mogleg.
    - Konvolutten er enkel å spesifisere og validere, og alle felt om sendinga er signerte.
  + **Ulempe:**
    - Endå eit lag, om enn tynt, i tillegg til SBDH, JWT og ASiC-E.
    - Hjørne 2, 3 og mottaksplattforma må dekode JWT-en for å lese informasjonen. Rein XML-parsing er ikkje nok.
    - Alt som skal lesast av mellomledd, ligg i klartekst i JWT-en, og må difor vere ikkje-sensitivt.
* **F — AdministrativeMessage med eigne klartekstfelt**: som E, men konvolutten har i tillegg eigne XML-felt for varsling, sikkerheitsnivå, referansar eller ein klartekstkopi av felt frå JWT-en.
  + **Fordel:** mellomledd kan lese felta som vanleg XML utan å dekode JWT-en.
  + **Ikkje valt:**
    - Er felta usignerte, kan eit kompromittert aksesspunkt endre dei (kap. 4b).
    - Er felta kopierte frå JWT-en, må dei haldast i takt med han. Då finst same opplysning to stader, utan at det gir noko JWT-en ikkje allereie gir.

## Avgjerd

Vi vel **alternativ E — AdministrativeMessage som rein konvolutt**: payloaden i Peppol-SBD-en er alltid ein AdministrativeMessage, felles for alle meldingstenestene.

* Konvolutten inneheld alltid det signerte meldingshovudet (JWT), og kan i tillegg innehalde ei dokumentpakke (ASiC-E).
* Konvolutten inneheld **ikkje noko anna**: ingen eigne felt for ruting, adressering, referansar, varsling eller annan metadata.
* All slik metadata ligg i det signerte meldingshovudet. Alt sensitivt ligg i dokumentpakka.
* Dokumentpakka er ende-til-ende-kryptert når ho ber forretningsinnhald (ADR 0004). Konvolutten tillèt også ukryptert dokumentpakke.
* Meldingstypar der meldingshovudet ber all informasjon, til dømes kvitteringar, har inga dokumentpakke.

## Grunngiving

* **Éin payload, to delar:** SBD-en ber éin payload og ikkje fleire, og vi må levere signert meldingshovud og kryptert dokumentpakke saman. Konvolutten er det som gjer det mogleg utan å røre Peppol-standarden. Det er det einaste han skal gjere.
* **Klart skilje etter sensitivitet:** meldingshovudet ber det hjørne 2, 3 og 4 skal kunne bruke: finkorna adressering, autentisering og autorisasjon, og annan viktig, men ikkje sensitiv informasjon. Dei kan lese og verifisere det før dekryptering. Alt sensitivt ligg i dokumentpakka, lukka for mellomledda.
* **Kvar opplysning éin stad:** når konvolutten ikkje har eigne felt, finst kvar opplysning om sendinga éin stad, signert av avsendar. Ingenting er duplisert, ingenting kan kome i utakt, og ingen blir freista til å stole på eit usignert klartekstfelt (kap. 4b).
* **Presedens i DPI:** Innbyggerpost er same konstruksjon og er i produksjon på Peppol. Avsendarar og aksesspunkt som allereie handterer DPI, kjenner mønsteret.
* **Tenestenøytral:** dei tenestespesifikke `dpv.*`/`dpf.*`/`sikkerhetsnivaa`-felta i dagens arkivmelding blir på sikt erstatta av generiske felt i det signerte meldingshovudet som hjørne 4 tolkar etter behov. Dagens meldingsformat, inkludert arkivmeldinga, blir støtta over Peppol til dei nye meldingane er på plass (ADR 0036, kap. 5).
* **Dokumentpakka er valfri:** nokre meldingar, til dømes kvitteringar, treng kanskje ikkje dokumentpakke. Då ber meldingshovudet (JWT) heile innhaldet.

## Konsekvensar

* **Positivt:**
  + Eitt format for alle tenestene.
  + Aksesspunkt og mottaksplattform kan rute og verifisere avsendar utan å kunne lese innhaldet.
  + Store dokumentpakker ligg som eige element og kan strøymast.
  + Lettvektsmeldingar utan dokument er mogleg.
  + Konvolutten er enkel å spesifisere og validere, og alle felt om sendinga er signerte.
* **Negativt:**
  + Endå eit lag, om enn tynt, i tillegg til SBDH, JWT og ASiC-E.
  + Hjørne 2, 3 og mottaksplattforma må dekode JWT-en (base64url-JSON) for å lese informasjonen. Rein XML-parsing er ikkje nok.
  + Alt som skal lesast av mellomledd, ligg i klartekst i JWT-en. Det som blir lagt der, må difor vere ikkje-sensitivt. For DPH kan finkorna adressering vere eit fødselsnummer (ADR 0006).
  + At konvolutten tillèt ukryptert dokumentpakke, kan bli brukt feil.
* **Risiko / føresetnader:**
  + Kva dokumenttypar som krev dokumentpakke, må definerast i spesifikasjonsrepoet.
  + For kvart brukstilfelle seier spesifikasjonen om det er prosessen eller dokumenttypen som avgjer om dokumentpakka blir kryptert (ADR 0026).
  + Om pakka er kryptert, må kunne lesast av pakka sjølv eller av meldingshovudet, ikkje av konvolutten.
  + Om hjørne 2 og 3 faktisk brukar felt i meldingshovudet, og kva felt, er framleis eit ope spørsmål.

## Praktiske reglar

* **Gjer dette:**
  + Legg alltid ein AdministrativeMessage som SBD-payload, med det signerte meldingshovudet (JWT) som obligatorisk del og dokumentpakka (ASiC-E) som valfri del.
  + Legg informasjon om sendinga som hjørne 2, 3 eller 4 skal bruke, i det signerte meldingshovudet: finkorna adressering, autentisering og autorisasjon, og referansar. Feltnamna er engelske og blir definerte i spesifikasjonsrepoet.
  + Legg alt sensitivt innhald i dokumentpakka, og krypter ho etter ADR 0004 og ADR 0026.
  + La spesifikasjonsrepoet definere per dokumenttype om pakka er påkravd.
* **Ikkje gjer dette:**
  + Ikkje legg eigne felt i konvolutten: ikkje ruting, adressering, referansar, varsling eller annan metadata, og ingen klartekstkopi av felt frå JWT-en.
  + Ikkje legg meldingshovudet inne i dokumentpakka, og ikkje legg dokumentpakka inne i JWT-en.
  + Ikkje legg meldingsmetadata i SBDH-utvidingar eller som ikkje-standardiserte felt (ADR 0001).
  + Ikkje legg sensitivt innhald i meldingshovudet. Det ligg i klartekst for aksesspunkta.
