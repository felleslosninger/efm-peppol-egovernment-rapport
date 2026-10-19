---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/adr/0010-varslingskrav-for-taushetsbelagt.html
ingested: 2026-10-05
sha256: f03ac1f7a09165631e3f629a4336be028a99afd3adb5a3482c82bce07a6df063
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](../index.md)

# ADR 0010: Krav om varslingsevne for å motta taushetsbelagt

* **Status:** Besluttet
* **Dato:** 2026-09-14
* **Forfatter:** Teamet
* **Erstatter:** ingen
* **Erstattet av:** -
* **Berører:** Arkitektur, Sikkerhet, Meldingsformat

## Kontekst

Taushetsbelagt skal ha varsling, og ansvaret ligger hos hjørne 4, som kan delegere det til hjørne 3. Varslingsteksten settes ikke i meldingen, men lages av den som varsler. Kravet gjelder bare når hjørne 4 er en plattform som mottar på vegne av noen andre, ikke når hjørne 4 selv er den faktiske mottakeren.

## Vurderte alternativer

* **A — Ingen krav om varsling**: en mottaksplattform kan ta imot taushetsbelagt uten å varsle mottaker. Fordel: Hjørne 4 slipper å varsle. Ulempe: meldingen kan bli liggende ubehandlet i plattformen uten at noen oppdager det.
* **B — Krav om varslingsevne hos hjørne 4, delegerbart til hjørne 3**: hjørne 4 må kunne varsle den faktiske mottakeren. Hjørne 4 kan overlate selve varslingen til hjørne 3. Varslingsteksten lages av den som varsler, ikke av avsenderen.

## Beslutning

Vi velger **alternativ B — krav om varslingsevne hos hjørne 4, delegerbart til hjørne 3**: for å kunne motta taushetsbelagt må hjørne 4 kunne varsle den faktiske mottakeren om at en melding har kommet inn. Hjørne 4 kan overlate selve varslingen til hjørne 3. Det finnes ikke noe eget varslingsfelt i meldingshodet, så den som varsler, må lage varslingsteksten selv. Kravet føres inn i spesifikasjonen for de prosessene og dokumenttypene som er taushetsbelagte.

## Begrunnelse

* **Taushetsbelagt innhold krever varsling:** uten varsling kan en taushetsbelagt melding bli liggende ubehandlet uten at noen oppdager det.

## Konsekvenser

* **Positivt:** mottaker blir varslet om taushetsbelagt. Hjørne 3 og 4 står fritt til å velge varslingskanal og -tekst.
* **Negativt:** hjørne 4 (eller hjørne 3 på vegne av hjørne 4) må bygge og vedlikeholde egen logikk for å lage varslingstekst, i stedet for å få ferdig tekst fra avsenderen. En mottaksplattform uten varslingsevne må bygge det før den kan ta imot taushetsbelagt.
* **Risiko / forutsetninger:** kravet håndheves gjennom avtaleverket når hjørne 4 kobler seg til prosessen, ikke gjennom en teknisk sjekk ved hver sending. Avsenderen har dermed ingen måte å verifisere ved sendetidspunktet at en gitt hjørne 4 faktisk overholder avtalen.

## Praktiske regler

* **Gjør dette:** dokumenter i spesifikasjonen for taushetsbelagt at hjørne 4 skal varsle mottakeren.
* **Gjør dette:** krev varsling bare når hjørne 4 er en plattform som mottar på vegne av noen andre, ikke når hjørne 4 selv er den faktiske mottakeren.
* **Ikke gjør dette:** ikke legg et eget varslingsfelt med ferdig tekst i meldingshodet.
