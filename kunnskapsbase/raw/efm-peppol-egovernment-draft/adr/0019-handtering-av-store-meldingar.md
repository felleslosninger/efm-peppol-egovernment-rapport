---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/adr/0019-handtering-av-store-meldingar.html
ingested: 2026-11-30
sha256: c897ec361f5e1bf49bf2d8fbd17630382e2b5d5248bb8f997d68d0a468d7ec0b
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](../index.md)

# ADR 0019: Handtering av store meldingar

* **Status:** Avgjort
* **Dato:** 2026-10-23
* **Erstattar:** ingen
* **Erstatta av:** -
* **Gjeld:** Arkitektur, Transport, Sikkerheit

## Kontekst

Peppol fraktar meldingar mellom aksesspunkta med AS4. Heile meldinga, med dokumentpakka, går synkront gjennom begge aksesspunkta (kap. 3). Tenestene i eFormidling har i dag mykje høgare grenser enn det som er vanleg i Peppol.

* **Grenser i dag:** DPO og DPF opptil 1 GB, Altinn Melding (DPV) 250 MB, DPI 50 MB og DPH 18 MB (kap. 3).
* **Dei fleste meldingane er små:** 99,5 % av meldingane i DPO er under 10 MB. Meldingane over 10 MB er få, men står for størsteparten av datavolumet (kap. 3).
* **Spesifikasjon mot praksis:** AS4 set inga fast grense, men mange aksesspunktleverandørar har i praksis grenser rundt 10 MB (kap. 3).
* **Testar:** eFormidling har testa lokalt med eit modifisert aksesspunkt basert på [Oxalis-NG](https://github.com/OxalisCommunity/oxalis-ng) v1.5.0. Både sending og mottak er gjort fullstendig strøymebaserte, slik at aksesspunktet ikkje held heile payloaden i minnet. Aksesspunktet takla opptil 8 samtidige overføringar på 500 MB og enkeltmeldingar opptil 1 GB. Minnebruken er altså eit spørsmål om korleis aksesspunktet er implementert, ikkje ei grense i AS4.
* **Det som står att etter testane:**
  + Biblioteket strøymer via eit mellombels område på disken, så aksesspunktet må ha ledig lagringsplass under overføringa.
  + Strøyming løyser ikkje tida overføringa tek. Å laste opp 1 GB over Internett tek så lang tid at tidsavbrot i nettverkskomponentar og serverar truleg må justerast.
  + Testane er gjorde lokalt med ein modifisert versjon, så det er ikkje avklart om andre aksesspunkt taklar det same.
* **Eksisterande lager:** to døme på lager som finst i dag:
  + [KS Fiks Dokumentlager](https://developers.fiks.ks.no/tjenester/dokumentlager/), som mellom anna SvarUt og SvarInn brukar.
  + [Altinn Formidling](https://docs.altinn.studio/nb/broker/what-do-you-get/), som støttar filer opptil 50 GB med virusskanning og opptil 1,6 TB utan.
* **Presedens:** Enhanced Peppol i Payment-domenet krev at aksesspunkta handterer meldingar opptil 2 GB (kap. 3).
* **Vedlegg ligg i ASiC-E-containeren:** forretningsmeldinga og vedlegga ligg i dokumentpakka (ADR 0009). Vedlegg som blir lagde utanfor, er eit avvik frå dette.
* **Sikkerheita må haldast:** innhaldet er kryptert ende-til-ende og integritetsbeskytta (ADR 0004, kap. 4a og 4b), same kva veg det går.

## Vurderte alternativ

* **A — Krav til aksesspunkta:** alle meldingar går i Peppol. Aksesspunkta må strøyme og handtere meldingar opptil 1 GB, og kravet står i avtaleverket.
  + **Fordel:**
    - Éin transport.
    - Ingen avvik frå ADR 0009.
    - Sikkerheita er den same som for andre meldingar.
  + **Ulempe:**
    - Går ut over standard Peppol, og alle aksesspunktleverandørane må støtte det.
    - Diskplass og tidsavbrot må løysast hos kvar leverandør.
* **B — Ekstern lagring:** store vedlegg blir lagde i eit eksternt dokumentlager, og meldinga ber ein referanse og eit fingeravtrykk av fila. Lageret må ha same sikkerheit som meldinga over Peppol. Innhaldet skal vere kryptert ende-til-ende til krypteringsnøkkelen til mottakaren. Fila skal vere bunden til den signerte meldinga, og ingen andre enn mottakaren skal få tilgang.
  + **Fordel:** aksesspunkta treng ikkje handtere store filer.
  + **Ikkje valt:**
    - Det er eit avvik frå ADR 0009.
    - Tilgang og autentisering mot lageret, levetid og sletting må løysast.
    - Ekstern henting kan likevel vere ein moglegheit for dei største meldingane, men vi går ikkje for det i denne omgangen.
* **C — Chunking:** store meldingar blir delte opp i fleire Peppol-meldingar og sette saman att hos mottakaren.
  + **Fordel:** kvar del held seg innanfor vanlege grenser i Peppol.
  + **Ikkje valt:** chunking er ikkje standardisert i Peppol. Rekkjefølgje, samansetjing og kvitteringar måtte spesifiserast.
* **D — Kombinasjon av A og B:** meldingar opptil 1 GB går i Peppol med krav til aksesspunkta. Større meldingar går via ekstern lagring.
  + **Fordel:** dekkjer meldingar over 1 GB.
  + **Ikkje valt:** meldingane i dag er opptil 1 GB, så A dekkjer behovet.

## Avgjerd

Vi vel **alternativ A — aksesspunkta må støtte meldingar opptil 1 GB**.

Vi tilrår at meldingane er så små og strukturerte som mogleg. Ekstern henting av store meldingar frå eit dokumentlager kan vere ein moglegheit, men vi går ikkje for det i denne omgangen (alternativ B, ADR 0037).

## Grunngiving

* **Éin transport:** alle meldingar går over Peppol, med same sikkerheit, og utan avvik frå ADR 0009.
* **Det er mogleg:** testane viser at eit strøymande aksesspunkt taklar meldingar opptil 1 GB.
* **Dekkjer dagens grenser:** DPO og DPF har i dag grenser opptil 1 GB.
* **Presedens:** Enhanced Peppol krev at aksesspunkta handterer meldingar opptil 2 GB.

## Konsekvensar

* **Positivt:**
  + Alle meldingar går same veg, med same sikkerheit.
  + For dei aller fleste meldingane endrar ikkje avgjerda noko, sidan dei er små.
* **Negativt:**
  + Kravet går ut over standard Peppol.
  + Aksesspunktleverandørane må strøyme, ha nok diskplass og justere tidsavbrot.
* **Risiko / føresetnader:**
  + Kravet om 1 GB står i avtaleverket.
  + Det er ikkje avklart om andre aksesspunkt enn det som er testa, taklar store meldingar.

## Praktiske reglar

* **Gjer dette:**
  + Krev i avtaleverket at aksesspunkta støttar meldingar opptil 1 GB.
  + Lag meldingane så små og strukturerte som mogleg.
  + Blir ekstern lagring teken i bruk seinare (ADR 0037), skal lageret ha same sikkerheit som meldinga over Peppol: ende-til-ende-kryptering, integritet og tilgang for ingen andre enn mottakaren.
* **Ikkje gjer dette:** ikkje legg vedlegg ukrypterte eller utan binding til den signerte meldinga i eit eksternt lager.
