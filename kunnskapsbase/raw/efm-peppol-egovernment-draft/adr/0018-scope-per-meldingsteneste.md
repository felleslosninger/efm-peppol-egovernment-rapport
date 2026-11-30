---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/adr/0018-scope-per-meldingsteneste.html
ingested: 2026-11-30
sha256: 000c61493ecec75588f9c192d60e99872b1d09019451e80aae4731fb810abf5e
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](../index.md)

# ADR 0018: Scope per meldingsteneste i Maskinporten

* **Status:** Avgjort
* **Dato:** 2026-10-28
* **Erstattar:** ingen
* **Erstatta av:** –
* **Gjeld:** Sikkerheit, Arkitektur

## Kontekst

Før sending må avsendaren hente eit Maskinporten-token med rett scope. Tokenet blir lagt i det signerte meldingshovudet (kap. 4b) og kan òg bli brukt mot aksesspunktet. Etter ADR 0017 skal det ha det scopet meldinga krev og ingen andre. Spørsmålet er korleis scopa skal delast inn, slik at avsendaren veit kva scope han skal hente.

For meldingar til verksemder veit ikkje avsendaren alltid kva veg meldinga går. Det er oppslaget mot SR-light som avgjer leveringsvegen. Med Altinn-fallback (ADR 0002) kan meldinga gå til Altinn i staden for til det eigne aksesspunktet til mottakaren. Ei melding til ein kommune kan gå via KS.

Skulle kvar av desse leveringsvegane ha eige scope, måtte SR-light òg fortelje avsendaren kva scope tokenet skal ha. Avsendaren kunne då først hente tokenet etter oppslaget.

Digital post til innbyggjarar og helsemeldingar er annleis, fordi avsendaren veit kva han sender. Digital post til innbyggjarar (DPI) har allereie eit eige scope. Helsemeldingar får mest sannsynleg eigne prosessar og dokumenttypar.

## Vurderte alternativ

* **A — Eitt scope per leveringsveg for alle:** eigne scope for meldingar til verksemder som tek imot sjølv, til Altinn, til KS, for DPI og for helsemeldingar.
  + **Fordel:**
    - Finast mogleg tilgangsstyring.
    - Eit misbrukt token gjeld éin leveringsveg og ingen andre.
  + **Ikkje valt:** avsendaren veit ikkje kva scope som trengst før SR-light har avgjort leveringsvegen, og kan difor ikkje hente tokenet før etter oppslaget.
* **B — Eitt felles scope for alle meldingar:** eitt eGovernment-scope for alle meldingar, også DPI og helsemeldingar.
  + **Fordel:** enklast for avsendaren.
  + **Ikkje valt:**
    - DPI har allereie sitt eige scope.
    - Eit misbrukt token ville gitt tilgang til alle meldingar, også helsemeldingar (ADR 0017).
* **C — Felles eGovernment-scope der SR-light avgjer leveringsvegen, eigne scope for DPI og helsemeldingar:** meldingar til verksemder som tek imot sjølv, og til mottakarar som brukar Altinn eller KS, deler eitt scope. DPI beheld det eksisterande scopet sitt, og helsemeldingar til Norsk helsenett får eit eige. Det er eGovernment som tildeler tilgang til eGovernment-scopet.
  + **Fordel:** SR-light slepp å returnere scope, og avsendaren kan hente tokenet før oppslaget.
  + **Ulempe:** scopet skil ikkje mellom meldingar til verksemder som tek imot sjølv, til Altinn og til KS, så eit misbrukt token gjeld alle tre.

## Avgjerd

Vi vel **alternativ C — eitt felles eGovernment-scope og to eigne scope**.

* Meldingar til verksemder som tek imot sjølv, og til mottakarar som brukar Altinn eller KS, deler eitt felles scope.
* Digital post til innbyggjarar (DPI) og helsemeldingar til Norsk helsenett får eigne scope.
* Informasjon til innbygger krev to scope: DPI-scopet, som gir lov til å bruke DPI, og eit eige scope, som gir lov til å overstyre reservasjonen i KRR (ADR 0015).

## Grunngiving

* **SR-light slepp å returnere scope:** avsendaren kan hente tokenet utan å vite om meldinga endar hos mottakaren sjølv, i Altinn eller hos KS.
* **Følgjer leveringsvegen:** eGovernment-scopet dekkjer nettopp dei meldingane der SR-light avgjer leveringsvegen. Det er meldingar til verksemder som tek imot sjølv, og til mottakarar som brukar Altinn eller KS.
* **Avsendarar av DPI og helsemeldingar veit kva dei sender:** avsendaren kan hente tokenet med rett scope utan å slå opp i SR-light.
* **DPI er allereie etablert:** det eksisterande DPI-scopet blir ført vidare.
* **Helsemeldingar blir haldne skilde frå resten:** eit eige scope for helsemeldingar gjer at eit token for dei andre meldingane ikkje gir tilgang til helsemeldingar.

## Konsekvensar

* **Positivt:**
  + Avsendarane forheld seg til tre scope, fire med informasjon til innbygger, i staden for fem.
  + SR-light treng ikkje vite noko om scope.
* **Negativt:**
  + Scopet skil ikkje mellom meldingar til verksemder som tek imot sjølv, til Altinn og til KS. Eit misbrukt eGovernment-token gjeld alle tre (jf. ADR 0017).
  + Skal det styrast kven som kan sende til ein bestemt mottaksplattform, til dømes Altinn eller KS, må det gjerast på annan måte enn med scope.
* **Risiko / føresetnader:**
  + Scopenamna er ikkje bestemde. «eGovernment» er eit arbeidsnamn.
  + Tokenet for informasjon til innbygger har både DPI-scopet og scopet for å overstyre reservasjonen. Då kan Altinn avvise avsendarar som ikkje har fått lov til å overstyre (ADR 0015).

## Praktiske reglar

* **Gjer dette:**
  + Hent token med eGovernment-scopet for meldingar til verksemder som tek imot sjølv, og til Altinn og KS.
  + Bruk DPI-scopet for DPI, og eige scope for helsemeldingar til Norsk helsenett.
  + La eGovernment tildele tilgang til eGovernment-scopet.
  + Hent token med både DPI-scopet og scopet for å overstyre reservasjonen når meldinga er informasjon til innbygger.
* **Ikkje gjer dette:**
  + Ikkje la SR-light returnere scope.
  + Ikkje lag eigne scope for meldingar til verksemder som tek imot sjølv, til Altinn og til KS kvar for seg.
