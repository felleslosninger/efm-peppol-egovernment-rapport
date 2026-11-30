---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/adr/0032-utviding-av-metadata-i-meldingshovudet.html
ingested: 2026-11-30
sha256: 7dcc9fafdeb61c1c43350a51c12357f67926ac1a603dc08f7a4ccacc23091dab
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](../index.md)

# ADR 0032: Utviding av metadata i meldingshovudet

* **Status:** Foreslått
* **Dato:** 2026-10-27
* **Erstattar:** ingen
* **Erstatta av:** -
* **Gjeld:** Meldingsformat, Arkitektur

## Kontekst

Partane kan ha behov for å sende metadata om sendinga som ikkje passar inn i sjølve dokumentet, til dømes for å gjere behandlinga enklare. Slik metadata ligg i det signerte meldingshovudet (ADR 0005), og ADR 0007 avgjer kva kategoriar informasjon meldingshovudet skal bere.

Ikkje alle behova er kjende i dag, og nye vil kome til etter kvart. Eit døme er prioritet. Det er ikkje avklart om prioritet trengst, men det kan bli behov for eit felt for det seinare.

ADR 0001 seier at meldingane ikkje skal ha ikkje-standardisert metadata. Spørsmålet er korleis settet med felt i meldingshovudet skal kunne utvidast når nye behov oppstår.

## Vurderte alternativ

* **A — Ukjende felt blir avviste**: alle felt i meldingshovudet er definerte på førehand, og mottakaren avviser ei melding som har eit felt han ikkje kjenner.
  + **Fordel:** mottakaren veit nøyaktig kva felt som kan kome, og kan validere strengt.
  + **Ikkje valt:** eit nytt felt kan ikkje brukast før alle mottakarar har oppgradert, fordi dei som ikkje har gjort det, avviser meldinga.
* **B — Frie utvidingar avtalt mellom partane**: partane kan sende eigne felt som dei avtaler seg imellom, utan at felta er standardiserte.
  + **Fordel:** fleksibelt, og partane kan ta i bruk nye felt med ein gong.
  + **Ikkje valt:**
    - Det strir mot ADR 0001 og 0005, som seier at meldingane ikkje skal ha ikkje-standardisert metadata.
    - Same behov kan bli løyst med ulike felt hos ulike partar, og mellomledd og plattformer kan ikkje tolke felta likt.
* **C — Registrerte utvidingar**: ved sida av standardfelta kan partane bruke utvidingar som har fått namnet sitt registrert hos eGovernment. Ei utviding kan seinare bli eit standardfelt.
  + **Fordel:** fleksibelt, med kontroll over namna.
  + **Ikkje valt:** det gir to typar felt å forvalte, og registreringa blir i praksis den same jobben som å standardisere feltet.
* **D — Standardfelt som blir utvida etter behov**: meldingshovudet har obligatoriske felt og valfrie standardfelt. Når eit nytt behov oppstår, standardiserer eGovernment eit nytt valfritt felt i spesifikasjonen. Mottakaren ignorerer valfrie felt han ikkje kjenner. Prioritet kan til dømes bli eit valfritt standardfelt.
  + **Fordel:**
    - Alle felt er definerte i spesifikasjonen og blir tolka likt av alle partar.
    - Nye behov kan dekkjast utan å endre arkitekturen.
    - I tråd med ADR 0001 og 0005.
  + **Ulempe:** nye felt må standardiserast av eGovernment før dei kan brukast, og det tek tid.

## Avgjerd

Vi foreslår **alternativ D — meldingshovudet har obligatoriske felt og valfrie standardfelt, og eGovernment standardiserer nye valfrie felt etter kvart som behovet oppstår**.

## Grunngiving

* **Lik tolking:** alle felt er standardiserte, så avsendar, mellomledd og mottakar tolkar dei likt.
* **Rom for nye behov:** nye felt kan leggjast til utan å endre arkitekturen.
* **I tråd med tidlegare avgjerder:** meldingane har ikkje ikkje-standardisert metadata (ADR 0001, 0005).

## Konsekvensar

* **Positivt:** settet med felt kan vekse kontrollert, og alle partar veit kva felta betyr.
* **Negativt:** partar som treng eit nytt felt, må vente til eGovernment har standardisert det.
* **Risiko / føresetnader:**
  + eGovernment må ha ein prosess for å ta imot behov og standardisere nye valfrie felt.
  + Mottakarar og mellomledd må ignorere valfrie felt dei ikkje kjenner, slik at nye felt ikkje bryt eksisterande løysingar.
  + Om prioritet trengst, og kva kø han i så fall styrer, er ikkje avklart.

## Praktiske reglar

* **Gjer dette:**
  + Meld behov for ny metadata til eGovernment, som standardiserer det som eit valfritt felt.
  + Ignorer valfrie felt du ikkje kjenner.
* **Ikkje gjer dette:** ikkje send felt i meldingshovudet som ikkje er standardiserte (ADR 0001).
