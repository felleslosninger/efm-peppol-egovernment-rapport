---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/adr/0022-kvitteringar-og-statusar-fra-mottakaren.html
ingested: 2026-11-30
sha256: 4be77ab90f8dcd7b5564df6a98dc46d61d69e501049bf21010c44fd05523e696
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](../index.md)

# ADR 0022: Kvitteringar og statusar frå mottakaren som eigne Peppol-meldingar

* **Status:** Avgjort
* **Dato:** 2026-10-23
* **Erstattar:** ingen
* **Erstatta av:** -
* **Gjeld:** Arkitektur, Meldingsformat

## Kontekst

Ei kvittering eller ein status frå mottakaren er eit svar på forretningsnivå (business level response, BLR). Ho seier kva mottakaren har gjort med meldinga. Det kan til dømes vere at meldinga er motteken, lagd i innboksen eller lesen, eller at mottakaren ikkje klarer å behandle ho. Avsendaren kan ha behov for å vite dette.

Denne ADR-en gjeld ikkje transportstatusane frå aksesspunkta i hjørne 2 og hjørne 3. For dei har Peppol eigne mekanismar: den tekniske kvitteringa på at meldinga er overført (MDN), og Message Level Status (MLS). Dei er omtalte i ADR 0023.

Sender Bergen kommune ei melding til Digdir, er det ein transportstatus at aksesspunktet til Digdir har teke imot meldinga. At meldinga er lesen hos Digdir, er ein status frå mottakaren.

Spørsmålet er korleis kvitteringar og statusar frå mottakaren skal kome tilbake til avsendaren.

## Vurderte alternativ

* **A — Eigne Peppol-meldingar med eigne dokumenttypar**: kvitteringar og statusar blir sende som vanlege meldingar over Peppol, tilbake til den som sende den opphavlege meldinga.
  + **Fordel:** partane kan sende kvitteringar og statusar til kvarandre.

## Avgjerd

**Kvitteringar og statusar frå mottakaren blir sende som eigne Peppol-meldingar med eigne dokumenttypar.**

Dei er forretningsmeldingar og blir sende over Peppol på same måte som andre forretningsmeldingar. Kva kvitteringar og statusar som finst, og kva dokumenttypar dei får, blir definert i spesifikasjonsrepoet. Kap. 5a viser døme.

## Grunngiving

* **Svaret må kome frå mottakaren:** at meldinga har kome fram, og korleis ho blir behandla, kan ingen andre enn mottakaren stadfeste.
* **Same mekanisme som andre meldingar:** kvitteringane og statusane blir sende, signerte og ruta på same måte som andre meldingar, og treng ingen eigen transport.

## Konsekvensar

* **Positivt:** partane kan sende kvitteringar og statusar til kvarandre.
* **Negativt:** for å få kvitteringar og statusar må avsendaren vere registrert i SMP for dokumenttypane deira, også om han elles ikkje tek imot meldingar.
* **Risiko / føresetnader:**
  + Avsendaren er registrert i SMP for dokumenttypane for kvitteringar og statusar.
  + Kvitteringane og statusane har ein ID eller ein annan referanse som knyter dei til meldinga dei gjeld.

## Praktiske reglar

* **Gjer dette:** send kvitteringar og statusar frå mottakaren som eigne Peppol-meldingar med eigne dokumenttypar.
* **Ikkje gjer dette:** ikkje bruk transportstatusane mellom aksesspunkta til kvitteringar og statusar frå mottakaren (ADR 0023).
