---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/06b-migrering-dpv.html
ingested: 2026-10-05
sha256: 50041933cb119fb74c177787e175ac10f5901aa1ea628fbf8c1429b120b04329
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](index.md)

|  |  |  |
| --- | --- | --- |
| [← Forrige: Migrering av DPO](06a-migrering-dpo.md) | [Innhold](index.md) | [Neste: Migrering av DPF →](06c-migrering-dpf.md) |

# 6b. Migrering av DPV

## Innhold

* [Forutsetning](06b-migrering-dpv.md#Forutsetning)
* [DPV Proxy i dag](06b-migrering-dpv.md#DPV%20Proxy%20i%20dag)
* [Migreringsløsning](06b-migrering-dpv.md#Migreringsl%C3%B8sning)
* [Hvor blir proxyens oppgaver av?](06b-migrering-dpv.md#Hvor%20blir%20proxyens%20oppgaver%20av%3F)
* [Kryptering og oppslag](06b-migrering-dpv.md#Kryptering%20og%20oppslag)
* [Faser](06b-migrering-dpv.md#Faser)

> Se også: [DPV-fallback (kap. 3)](03-maalarkitektur.md#DPV-fallback) — hvordan «alltid nåbar via Altinn» kan bevares i Peppol.

## Forutsetning

Altinn er hjørne 4, og virksomheten nås via sin Altinn-innboks (Altinn Melding), med varsling som i dag.

## DPV Proxy i dag

I dagens løsning går DPV **ikke** direkte til Altinn Melding. All kommunikasjon går gjennom en mellomliggende tjeneste — **DPV Proxy** — som står foran Altinn Melding og har tre oppgaver:

* **Autentisering.** Den autentiserer forespørslene fra kundenes integrasjonspunkt ved å kreve et gyldig Altinn-token.
* **Autorisering.** Den autoriserer forespørslene ved å verifisere scope på token og sjekke tilgangslisten på ressursen i Altinn 3 — altså at virksomheten har lov til å bruke tjenesten.
* **På vegne av.** Den påfører sitt eget access token for å utføre forespørselen mot Altinn Melding **på vegne av** virksomheten.

```mermaid
graph LR
    IP[Integrasjonspunkt] --> PX[DPV Proxy autentiser · autoriser · påfør token]
    PX --> AM[Altinn Melding]
    AM -.->|Varsling| MOT[Mottaker]
```

## Migreringsløsning

* **Gammelt løp (uendret):** Integrasjonspunkt → DPV Proxy → Altinn Melding, som i dag.
* **Nytt løp:** Fagsystem → eget aksesspunkt → Altinns aksesspunkt → Altinn Melding (hjørne 4).

Migreringen går ut på at brukerne går over til det nye løpet i stedet for det opprinnelige.

```mermaid
graph LR
    subgraph Gammelt["Gammelt løp (uendret)"]
        IP[Integrasjonspunkt] --> PX[DPV Proxy autentiser · autoriser · påfør token]
        PX --> AM1[Altinn Melding]
    end
    subgraph Nytt["Nytt løp"]
        FA[Fagsystem] -->|"REST + Maskinporten"| AP[Aksesspunkt]
        AP -->|AS4| ALTAP[Altinns aksesspunkt tilgangssjekk?]
        ALTAP --> AM2[Altinn Melding hjørne 4]
    end
    AM1 -.->|Varsling| MOT[Mottaker]
    AM2 -.->|Varsling| MOT
```

## Hvor blir proxyens oppgaver av?

Kjernespørsmålet ved migrering er at DPV Proxyens tre oppgaver **ikke forsvinner** — de må re-hjemmes i Peppol-modellen, siden det nye løpet ikke går gjennom proxyen:

* **Autentisering** av avsender løses i Peppol av **Maskinporten** ved sending (hjørne 1↔2): avsenderens fagsystem/aksesspunkt autentiserer med Maskinporten-token i stedet for Altinn-token.
* **Autorisering** (scope + tilgangsliste) må fortsatt håndheves. Scope kan bæres i Maskinporten-token (ev. et eget DPV-scope), mens **tilgangslisten på Altinn-ressursen** naturlig håndheves av **Altinns aksesspunkt (hjørne 3)** som inngang til Altinn Melding — det er der lista fortsatt kan sjekkes før meldingen slippes inn på plattformen.
* **«På vegne av»** (proxyens påføring av eget access token mot Altinn) svarer til at **Altinns aksesspunkt** opptrer på plattformens vegne inn mot Altinn Melding, og på avsendersiden til databehandler-/på-vegne-av-modellen der `sender` (ruting) kan avvike fra `originalSender` (jf. [åpent spørsmål #5](07-aapne-sporsmaal.md)).

Hvordan autentisering og autorisering fordeles — Maskinporten ved sending, Altinns aksesspunkt (hjørne 3), eller en kombinasjon — er et **åpent veivalg** som må avklares før DPV kan migreres.

## Kryptering og oppslag

DPV er i dag ikke innholdskryptert. Ved overgang til Peppol rutes den via kommersielle aksesspunkt, og innholdet **krypteres derfor til Altinns plattformsertifikat** (jf. [kap. 4a](04a-kryptering.md#DPV%20kryptert%20til%20Altinns%20plattformsertifikat)).

Både rutevalget og krypteringen kommer fra **ett og samme oppslag mot SR-light** (jf. [kap. 3](03-maalarkitektur.md#Adresseoppslag)). Avsenderen sender mottaker og prosess inn, og får leveringsvei og krypteringsnøkkel tilbake i samme svar: er mottakeren registrert i SMP for prosessen, returneres mottakerens egen deltaker-ID og nøkkel; er den ikke det, returneres Altinns deltaker-ID og Altinns plattformsertifikat (jf. [DPV-fallback, kap. 3](03-maalarkitektur.md#DPV-fallback)).

DPV er dermed tjenesten der oppslaget faktisk trengs. For DPO og DPF er leveringsveien mottakerens eget organisasjonsnummer, mens det for DPV er selve fallback-vurderingen som avgjør hvem meldingen skal adresseres til. At leveringsvei og nøkkel kommer fra samme svar, er også det som gjør at de to ikke kan komme i utakt: velges Altinn som vei, får avsenderen Altinns sertifikat å kryptere til. Avsenderen har dermed ingen fallback-logikk selv.

## Faser

| Fase | Innhold |
| --- | --- |
| 1 | DPV-prosesser/dokumenttyper registreres i ELMA; Altinn etablerer aksesspunkt og hjørne 4-mottak; autentisering/autorisering re-hjemmes (Maskinporten og/eller Altinns aksesspunkt) |
| 2 | Nye brukere sender DPV rett mot aksesspunkt; gammelt løp (via DPV Proxy) fortsetter uendret |
| 3 | Gammelt Altinn Melding-løp og DPV Proxy fases ut når gjenværende virksomheter selv har gått over |

---

|  |  |  |
| --- | --- | --- |
| [← Forrige: Migrering av DPO](06a-migrering-dpo.md) | [Innhold](index.md) | [Neste: Migrering av DPF →](06c-migrering-dpf.md) |
