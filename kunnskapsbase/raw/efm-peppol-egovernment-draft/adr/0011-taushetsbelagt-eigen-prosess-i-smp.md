---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/adr/0011-taushetsbelagt-eigen-prosess-i-smp.html
ingested: 2026-11-30
sha256: 4ec943b3408af4e4c2f3c14005b04c7764fb8443549cb76a778e794e40658c46
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](../index.md)

# ADR 0011: Taushetsbelagt skal vere ein eigen, identifiserbar prosess i SMP

* **Status:** Avgjort
* **Dato:** 2026-10-20
* **Erstattar:** ingen
* **Erstatta av:** -
* **Gjeld:** Arkitektur, Meldingsformat

## Kontekst

Avsendaren skal kunne sjå av registreringa i SMP om ein gitt mottakar kan ta imot taushetsbelagt. I løysinga med integrasjonspunkt er taushetsbelagt saksbehandling ein eigen eFormidling-prosess, skild frå vanleg saksbehandling, men med same eFormidling-dokumenttype, arkivmelding (kap. 5).

Det som skil taushetsbelagt frå anna, er ikkje dokumentet, men korleis mottakaren handterer det:

* **Tilgangsstyring:** ingen andre enn dei som skal ha tilgang, får sjå meldinga.
* **Varsling:** mottakaren skal varslast om at det har kome inn ei taushetsbelagt melding (ADR 0010).
* **Inga nedgradering:** taushetsbelagt skal ikkje sendast til ein mottakar eller ei plattform som ikkje kan ta imot det, heller ikkje som fallback.

Det kan òg vere ønske om å bruke eigne krypteringsnøklar for taushetsbelagt, som ekstra sikring.

Dette gjeld uansett korleis taushetsbelagt blir uttrykt i Peppol.

## Vurderte alternativ

* **A — Ikkje noko eige skilje**: taushetsbelagt blir merkt med eit flagg eller ein attributt inne i ein delt saksbehandling-prosess.
  + **Fordel:** færre prosessar å halde styr på i SMP.
  + **Ikkje valt:** avsendaren kan ikkje sjå av SMP-registreringa åleine om mottakaren støttar taushetsbelagt.
* **B — Eigen prosess, same dokumenttypar som den tilsvarande prosessen utan teieplikt**: taushetsbelagt blir ein eigen prosess i SMP, men brukar dei same dokumenttypane som den tilsvarande prosessen utan teieplikt.
  + **Fordel:**
    - Avsendaren ser av SMP-registreringa åleine om mottakaren kan ta imot taushetsbelagt.
    - Pliktene er knytte til éin stad.
  + **Ulempe:**
    - Pliktene må spesifiserast for prosessen.
    - Ein mottakar må registrere seg for ein prosess til for å ta imot taushetsbelagt.
* **C — Eigne dokumenttypar**: taushetsbelagt blir uttrykt med eigne «-confidential»-variantar av dokumenttypane.
  + **Fordel:** avsendaren ser av dokumenttypen at innhaldet er taushetsbelagt.
  + **Ikkje valt:** dokumenttypane blir dobla, sjølv om det ikkje er dokumentet som er annleis, men korleis mottakaren handterer det.
* **D — Både eigen prosess og eigne dokumenttypar**:
  + **Ikkje valt:** same dobling av dokumenttypar som C, utan at det gir noko B ikkje gir.

## Avgjerd

Vi vel **alternativ B — eigen prosess med same dokumenttypar som den tilsvarande prosessen utan teieplikt**.

* Taushetsbelagt er ein eigen prosess i SMP, med plikter for mottakaren: tilgangsstyring, varsling (ADR 0010) og inga nedgradering.
* Mottakaren kan i tillegg ha ein eigen krypteringsnøkkel for prosessen som ekstra sikring.

## Grunngiving

* **Pliktene høyrer til mottakaren, ikkje dokumentet:** ein prosess er ein kapabilitet mottakaren erklærer, og pliktene følgjer med.
* **Registreringa er ei erklæring:** når mottakaren registrerer seg for prosessen i SMP, erklærer han at han oppfyller pliktene.
* **Ingen dobling av dokumenttypar:** taushetsbelagt og den tilsvarande prosessen utan teieplikt brukar dei same dokumenttypane.

## Konsekvensar

* **Positivt:**
  + Avsendaren ser av SMP-registreringa åleine om mottakaren kan ta imot taushetsbelagt.
  + Pliktene er knytte til éin stad.
* **Negativt:**
  + Pliktene må spesifiserast for prosessen.
  + Ein mottakar må registrere seg for ein prosess til for å ta imot taushetsbelagt.
* **Risiko / føresetnader:** ein eigen krypteringsnøkkel for prosessen føreset at nøkkelregisteret kan halde nøkkel per organisasjonsnummer og prosess (ADR 0003).

## Praktiske reglar

* **Gjer dette:** registrer taushetsbelagt som ein eigen prosess i SMP, med dei same dokumenttypane som den tilsvarande prosessen utan teieplikt.
* **Ikkje gjer dette:**
  + Ikkje lag eigne «-confidential»-variantar av dokumenttypane.
  + Ikkje send taushetsbelagt til ein mottakar eller ei plattform som ikkje er registrert for den taushetsbelagde prosessen.
