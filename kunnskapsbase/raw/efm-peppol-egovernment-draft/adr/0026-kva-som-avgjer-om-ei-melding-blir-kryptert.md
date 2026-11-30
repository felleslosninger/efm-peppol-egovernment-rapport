---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/adr/0026-kva-som-avgjer-om-ei-melding-blir-kryptert.html
ingested: 2026-11-30
sha256: a5e9dd6510bc6b87fdcd60bdd9ecd5f6e5465095c364f64c3d8b85388b07a7e9
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](../index.md)

# ADR 0026: Kva som avgjer om ei melding blir kryptert

* **Status:** Avgjort
* **Dato:** 2026-11-02
* **Erstattar:** ingen
* **Erstatta av:** -
* **Gjeld:** Arkitektur, Sikkerheit

## Kontekst

Ikkje alle meldingar skal krypterast ende-til-ende. Nokre har sensitivt innhald som skal krypterast, medan andre ikkje treng det (ADR 0004, 0005, 0009). Før sending må avsendaren difor vite om meldinga skal krypterast, og mottakaren må kunne ta imot ho kryptert.

Avsendaren får krypteringsnøkkelen til mottakaren frå nøkkelregisteret gjennom SR-light (ADR 0002, 0003), og krypteringa blir gjord med CMS (ADR 0016, 0028). Det seier korleis meldinga blir kryptert, men ikkje om ho skal krypterast.

I SMP registrerer mottakaren kva dokumenttypar og prosessar han kan ta imot. Eit oppslag i SMP blir gjort med deltakar-ID-en til mottakaren og dokumenttype-ID-en, og svaret er ei liste over prosessane mottakaren støttar for dokumenttypen. Det som avgjer om ei melding skal krypterast, kan difor knytast til prosessen, til dokumenttypen, eller registrerast som ein eigen kapabilitet i SMP.

Spørsmålet er kva som skal avgjere om ei melding blir kryptert, og om kapabiliteten for ende-til-ende-kryptering skal registrerast i SMP.

Med ein eigen kapabilitet i SMP (alternativ A) kunne flyten sett slik ut, der avsendaren slår opp i SMP sjølv:

```mermaid
sequenceDiagram
    participant H1 as Hjørne 1
    participant SMP as SML/SMP
    participant INFO as Krypteringsinfo(der SMP peikar)
    participant P as Hjørne 2–4
    H1->>SMP: Slå opp deltakar-ID + dokumenttype
    SMP-->>H1: Støttar ende-til-ende?Kvar finst meir info?
    opt Mottakaren støttar kryptering
        H1->>INFO: Hent sertifikat og protokoll
        INFO-->>H1: Sertifikat, protokoll (til dømes MLS)
        H1->>H1: Lag melding
        H1->>H1: Kryptering etter protokollen mottakaren støttar
    end
    H1->>P: Send over Peppol
```

## Vurderte alternativ

* **A — Kapabilitet og peikar i SMP**: mottakaren registrerer i SMP om han støttar ende-til-ende-kryptering, og kvar avsendaren finn meir informasjon. Det kan vere krypteringssertifikat, algoritmar og om til dømes Messaging Layer Security (MLS) er støtta.
  + **Fordel:** mottakaren kan seie at han støttar fleire typar ende-til-ende-kryptering.
  + **Ikkje valt:**
    - Det løyser ikkje eit behov som finst i dag, og legg ikkje til funksjonalitet som trengst.
    - Det finst ikkje støtte for dette i SMP-ane i dag.
* **B — Prosessen avgjer**: meldingar som krev kryptering, har eigne prosessar, og alt i ein slik prosess er kryptert.
  + **Fordel:** avsendaren veit ut frå prosessen om meldinga skal krypterast.
  + **Ikkje valt:**
    - Eit oppslag i SMP gir prosessane mottakaren støttar for ein dokumenttype. Avsendaren kan difor måtte gjere eit oppslag i SMP for å finne ut om mottakaren støttar den krypterte prosessen.
    - Det passar ikkje for brukstilfelle der same prosess har både krypterte og ukrypterte meldingar.
* **C — Dokumenttypen avgjer**: i ein prosess kan nokre dokumenttypar vere krypterte og andre ikkje.
  + **Fordel:** same prosess kan ha både krypterte og ukrypterte meldingar.
  + **Ikkje valt:** det passar ikkje for brukstilfelle der alle meldingane i prosessen skal krypterast. Då er det enklare at prosessen avgjer.
* **D — Brukstilfellet avgjer om prosessen eller dokumenttypen avgjer**: for kvart brukstilfelle blir det avgjort om det er prosessen eller dokumenttypen som avgjer om meldinga blir kryptert. I nokre prosessar er alle meldingane krypterte. I andre kan meldingane vere krypterte eller ikkje, og då avgjer dokumenttypen. Det blir ikkje registrert nokon eigen kapabilitet for kryptering i SMP.
  + **Fordel:**
    - Løysinga passar for ulike brukstilfelle.
    - Ingen ny registrering i SMP og ingen ny standard å lage.
  + **Ulempe:**
    - Det finst ikkje éin regel for alle meldingar. Avsendaren må vite kva som gjeld for brukstilfellet.
    - Avsendaren kan måtte gjere eit oppslag i SMP for å finne ut om mottakaren støttar den krypterte prosessen eller dokumenttypen.

## Avgjerd

Vi vel **alternativ D — brukstilfellet avgjer om det er prosessen eller dokumenttypen som avgjer om ei melding blir kryptert**. Ein eigen kapabilitet for kryptering i SMP (alternativ A) er ikkje valt. Avsendaren får krypteringsnøkkelen frå nøkkelregisteret gjennom SR-light, som før (ADR 0002, 0003).

## Grunngiving

* **Ulike brukstilfelle har ulike behov:** i nokre brukstilfelle skal alle meldingane krypterast, i andre skal nokre krypterast og andre ikkje.
* **SMP seier det som trengst:** mottakaren registrerer prosessane og dokumenttypane han støttar, og dermed òg om han støttar dei krypterte.
* **Ikkje behov for eigen kapabilitet:** ein eigen kapabilitet for kryptering løyser ikkje eit behov som finst i dag, og SMP-ane har ikkje støtte for det.

## Konsekvensar

* **Positivt:**
  + Ingen ny registrering i SMP og ingen ny standard å lage.
  + Kvart brukstilfelle kan få den løysinga som passar.
* **Negativt:**
  + Avsendaren må vite kva som gjeld for kvart brukstilfelle, og kan måtte gjere eit oppslag i SMP.
  + Skulle behovet for fleire typar ende-til-ende-kryptering kome seinare, må ein eigen kapabilitet vurderast på nytt.
* **Risiko / føresetnader:** spesifikasjonen må seie for kvart brukstilfelle om det er prosessen eller dokumenttypen som avgjer kryptering.

## Praktiske reglar

* **Gjer dette:** definer i spesifikasjonen for kvart brukstilfelle om det er prosessen eller dokumenttypen som avgjer om meldinga blir kryptert.
* **Ikkje gjer dette:** ikkje registrer ein eigen kapabilitet for ende-til-ende-kryptering i SMP.
