---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/adr/0002-sr-light-som-avsenderens-ene-oppslag.html
ingested: 2026-10-05
sha256: aaf3bb3b09014e77fa3e9946d26c708078ed1050f2b338a75a8f8dc0e419ae9b
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](../index.md)

# ADR 0002: SR-light som avsenderens ene oppslag

* **Status:** Besluttet
* **Dato:** 2026-09-17
* **Forfatter:** Teamet
* **Erstatter:** ingen
* **Erstattet av:** -
* **Berører:** Arkitektur

## Kontekst

Før en melding kan sendes må avsenderen vite to ting: hvilken deltaker-ID meldingen skal
adresseres til, og hvilken krypteringsnøkkel innholdet skal krypteres til. Peppol svarer ikke
på noen av delene: SMP-en inneholder bare aksesspunktets AS4-sertifikat, ikke mottakerens
krypteringsnøkkel, og deltaker-ID-en er ikke alltid mottakerens eget organisasjonsnummer —
DPV bruker Altinn som fallback når mottakeren ikke er registrert i SMP for prosessen, og DPH
adresseres til NHNs deltaker-ID. Uten DPV-fallback og DPH hadde avsenderen strengt tatt ikke
trengt et eget oppslag; det er disse tilfellene som tvinger fram et svar.

I eFormidling med integrasjonspunkt gjøres dette oppslaget mot Service Registry. Når integrasjonspunktet
fases ut, må ansvaret plasseres på nytt. Uansett alternativ gjelder: fallback-reglene må
vedlikeholdes et sted og holdes i takt med nøkkelvalget (feil nøkkel til feil mottak er et
sikkerhetsbrudd), og regelen om at sikkerhetsnivå 4 aldri degraderes til DPV må håndheves
der valget tas.

## Vurderte alternativer

* **A — Avsenderstyrt oppslag med referansebibliotek**: avsenderen gjør selv
  reachability-oppslaget i SML/SMP og henter nøkkelen rett fra nøkkelregisteret;
  fallback-logikken ligger i et referansebibliotek hos hver avsender. Fordel: ingen sentral
  komponent i sendeveien. Ikke valgt: reglene spres ut i like mange installasjoner som det
  finnes avsendere, biblioteket må holdes oppdatert hos hver enkelt, og i praksis er det
  lett å glemme.
* **B — Aksesspunktstyrt fallback**: fagsystemet sender én melding, og aksesspunktet
  (hjørne 2) slår opp i SMP og ruter til mottakeren hvis registrert, ellers til Altinn.
  Fordel: fagsystemet slipper fallback-logikk. Ikke valgt: DPV krypteres til Altinns
  plattformsertifikat, så avsenderen må kjenne nøkkelen *før* kryptering — rutevalget kan
  da ikke ligge etter krypteringen, i aksesspunktet. Fungerer heller ikke for nivå 4, som
  ikke skal degraderes til DPV.
* **C — Obligatorisk SMP-registrering, ingen fallback**: alle virksomheter registreres i
  SMP med minst én basis-mottakskapabilitet, holdt à jour via automatisk registrering.
  Fordel: renest Peppol, vanlig oppslag treffer alltid. Ikke valgt: tyngst å innføre og
  forvalte; nivå-4-innhold krever prosesspesifikk registrering, ikke den generiske.
* **D — SR-light, sentralt oppslag hos Digdir**: en slanket videreføring av dagens
  Service Registry som avsenderen gjør ett oppslag mot før sending.

## Beslutning

Vi velger **alternativ D — SR-light**: avsenderen gjør ett oppslag mot SR-light, som tar
mottaker og prosess inn og returnerer deltaker-ID-en meldingen skal adresseres til
(inkludert DPV-fallback) og krypteringsnøkkelen innholdet skal krypteres til, i samme svar.

## Begrunnelse

* **Reglene forvaltes ett sted:** justeres fallback-vilkårene, slår det igjennom for alle
  avsendere umiddelbart, uten at noen må oppgradere noe hos seg.
* **Deltaker-ID og nøkkel kan ikke komme i utakt:** begge kommer fra samme svar — velges
  Altinn som mottak, følger Altinns plattformsertifikat med.
* **Ett ensartet grensesnitt:** avsenderen forholder seg til samme oppslag uansett
  tjeneste, og slipper å vite på forhånd hvilken tjeneste mottakeren nås på.
* **Gjenbruk:** SR-light er en slanket videreføring av dagens Service Registry.

## Konsekvenser

* **Positivt:** avsenderen trenger ingen fallback-logikk selv; enklere klienter;
  regelendringer krever ingen utrulling hos avsenderne.
* **Negativt:** en sentral komponent Digdir må drifte, og som må være tilgjengelig i
  sendeveien når avsenderen sender.
* **Risiko / forutsetninger:** hvilket nøkkelregister SR-light henter nøkler fra, er
  fortsatt et åpent veivalg (se kap. 7); Altinn må registreres og forvaltes som universelt
  DPV-mottak i SMP (governance uavklart).

## Praktiske regler

* **Gjør dette:** la avsenderen bruke svaret fra SR-light som det er; beskriv
  fallback-reglene som SR-lights ansvar.
* **Gjør dette:** omtal nøkkelen som hentet fra et nøkkelregister *gjennom* SR-light —
  SR-light holder aldri nøkkelmateriale selv.
* **Ikke gjør dette:** ikke skriv at nøkkelen *bare* er tilgjengelig gjennom SR-light —
  DPO og DPF trenger strengt tatt ikke oppslaget (orgnr + prosess rett mot nøkkelregisteret
  gir riktig nøkkel); DPV og DPH er tilfellene der oppslaget trengs.
* **Ikke gjør dette:** ikke legg fallback-logikk hos avsenderen eller i aksesspunktet.
