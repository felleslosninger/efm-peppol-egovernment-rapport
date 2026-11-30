---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/adr/0034-meldingar-til-mottakarar-utan-integrasjonspunkt.html
ingested: 2026-11-30
sha256: a1db58a5e6566a25e4377b95058a7def46a4ca1479d2943e69eb7590373b399c
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](../index.md)

# ADR 0034: Meldingar til mottakarar utan integrasjonspunkt

* **Status:** Avgjort
* **Dato:** 2026-11-06
* **Erstattar:** ingen
* **Erstatta av:** -
* **Gjeld:** Migrering

## Kontekst

I migreringsperioden kan det vere avsendarar med integrasjonspunkt som ikkje er oppgradert. Dei sender over Altinn Formidling og ikkje over Peppol. Samtidig kan det vere mottakarar utan integrasjonspunkt, som tek imot over Peppol og ikkje over Altinn Formidling, til dømes nye verksemder.

Meldingar over Peppol har nye prosessar og dokumenttypar, og dei gamle blir brukte over Altinn Formidling (ADR 0033). Ein mottakar utan integrasjonspunkt er registrert for dei nye og ikkje for dei gamle. Når avsendaren slår opp i Service Registry, er mottakaren ikkje registrert for den gamle prosessen. Service Registry sender då meldinga til Altinn Melding som fallback, og mottakaren får ho i innboksen i Altinn, ikkje i systemet i hjørne 4.

Spørsmålet er kva som skal skje med slike meldingar fram til sluttdatoen (ADR 0030).

## Vurderte alternativ

* **A — Meldinga går til Altinn Melding**: Service Registry fungerer som i dag. Er mottakaren ikkje registrert for den gamle prosessen, går meldinga til Altinn Melding som fallback.
  + **Fordel:**
    - Ingenting treng endrast.
    - Meldinga kjem fram til mottakaren.
  + **Ulempe:**
    - Mottakaren får meldinga i innboksen i Altinn og ikkje i systemet i hjørne 4, og må hente ho der.
    - Mottakaren har valt å ta imot i systemet sitt, men får likevel meldingar i Altinn.
* **B — Meldinga blir avvist**: Service Registry ser at mottakaren er registrert for dei nye prosessane, og svarar at mottakaren ikkje kan nåast. Avsendaren får ein feil.
  + **Fordel:** meldinga hamnar ikkje ein stad mottakaren ikkje ventar ho.
  + **Ikkje valt:**
    - Meldinga kjem ikkje fram, og avsendaren må finne ein annan veg.
    - Service Registry må endrast til å kjenne til dei nye prosessane.
    - Før mottakaren blei registrert for dei nye prosessane, nådde avsendaren han med Altinn Melding som fallback. Etter registreringa kan avsendaren ikkje lenger sende meldingar til mottakaren i det heile.
* **C — Mottakaren må òg ta imot over Altinn Formidling**: ein mottakar utan integrasjonspunkt må setje opp eit integrasjonspunkt med bru og registrere seg for dei gamle prosessane fram til sluttdatoen.
  + **Fordel:** alle avsendarar når mottakaren, og meldinga kjem fram i systemet i hjørne 4.
  + **Ikkje valt:** kravet råkar nettopp dei som har gått rett på Peppol. Dei må drifte eit integrasjonspunkt som skal fjernast på sluttdatoen.
* **D — Ingen mottakarar utan integrasjonspunkt før alle avsendarar har oppgradert**: mottakarar utan integrasjonspunkt blir først tillatne når alle integrasjonspunkt er oppgraderte, til dømes etter ein fastsett dato.
  + **Fordel:** saka oppstår ikkje.
  + **Ikkje valt:**
    - Nye verksemder og verksemder som vil gå rett på Peppol, må vente.
    - Det krev ein fastsett dato som alle avsendarar må ha oppgradert innan.

## Avgjerd

Vi vel **alternativ A — meldinga går til Altinn Melding**: Service Registry fungerer som i dag. Er mottakaren ikkje registrert for den gamle prosessen, går meldingar frå integrasjonspunkt som ikkje er oppgradert, til Altinn Melding som fallback fram til sluttdatoen.

## Grunngiving

* **Meldinga kjem fram:** mottakaren får meldinga, sjølv om ho hamnar i innboksen i Altinn og ikkje i systemet i hjørne 4.
* **Inga endring i Service Registry:** fallbacken fungerer slik han gjer i dag.
* **Ingen krav til mottakarane:** verksemder som går rett på Peppol, treng verken setje opp eit integrasjonspunkt eller vente til alle avsendarar har oppgradert.
* **Mellombels:** saka gjeld avsendarar med integrasjonspunkt som ikkje er oppgradert. Ho fell bort når dei oppgraderer, og seinast på sluttdatoen (ADR 0030).

## Konsekvensar

* **Positivt:** alle avsendarar når mottakarar utan integrasjonspunkt i migreringsperioden, utan endringar i Service Registry og utan krav til mottakarane.
* **Negativt:** mottakarar utan integrasjonspunkt må følgje med på innboksen i Altinn i migreringsperioden, sjølv om dei har valt å ta imot i systemet sitt.
* **Risiko / føresetnader:**
  + Mottakarane må vite at dei kan få meldingar i innboksen i Altinn i migreringsperioden.
  + Jo fleire avsendarar som oppgraderer integrasjonspunktet, jo færre meldingar går til Altinn Melding.

## Praktiske reglar

* **Gjer dette:**
  + Følg med på innboksen i Altinn i migreringsperioden når verksemda tek imot over Peppol utan integrasjonspunkt.
  + Oppgrader integrasjonspunktet (ADR 0030), slik at meldingar til mottakarar utan integrasjonspunkt går over Peppol og kjem fram i systemet i hjørne 4.
* **Ikkje gjer dette:** ikkje endre fallback-logikken i Service Registry for desse meldingane.
