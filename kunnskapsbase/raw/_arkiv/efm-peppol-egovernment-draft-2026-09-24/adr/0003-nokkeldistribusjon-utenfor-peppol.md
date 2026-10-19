---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/adr/0003-nokkeldistribusjon-utenfor-peppol.html
ingested: 2026-10-05
sha256: 29bd93588a9eb74cb983024e23ceb93009b3f69f7deeb65e555ce6b273d85f38
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](../index.md)

# ADR 0003: Nøkkeldistribusjon utenfor Peppol

* **Status:** Besluttet
* **Dato:** 2026-09-17
* **Forfatter:** Teamet
* **Erstatter:** ingen
* **Erstattet av:** -
* **Berører:** Arkitektur, Sikkerhet

## Kontekst

Innholdet krypteres ende-til-ende til mottakerens krypteringsnøkkel, eller til plattformens krypteringsnøkkel dersom mottaker benytter en plattform (Altinn, KS, NHN). Peppol har ingen mekaniske for å distribuere krypteringsnøkler for ende til ende kryptering. SMP-en pubiserer bare aksesspunktets AS4-sertifikat, som sikrer transporten mellom aksesspunktene. Avsenderen må derfor finne mottakerens krypteringsnøkkel et annet sted. Mekanismen må dekke alle tjenestene, også de plattform-terminerte. For disse avhenger riktig nøkkel av kombinasjonen organisasjonsnummer + prosess — en kommune bak KS skal for eksempel gi KS’ krypteringsnøkkel, ikke kommunens egen. Tilliten til nøkkelen må dessuten være tydelig forankret: krypteres det til feil eller falsk nøkkel, er konfidensialiteten brutt.

## Vurderte alternativer

* **A — Nøkkel i SMP**: krypteringsnøkkelen registreres i Peppol, i SMP-en, slik at ett SMP-oppslag gir både adresse og nøkkel. Det finnes ikke støtte for dette i Peppol i dag — det nærmeste man kunne tenke seg, var å legge nøkkelen i SMP-ens `Extension`-element. Fordel: ingen ny oppslagskilde. Forkastet: Peppol-spesifikasjonen krever at extensions skal kunne *ignoreres* av enhver klient — en påkrevd, interoperabel nøkkeldistribusjon kan ikke bygges på det innenfor standard Peppol. Det ville også kreve at alle SMP-/AP-leverandører støtter egendefinert innhold og governance måtte avklares med OpenPeppol.
* **B — Direkte fra sertifikatutsteder**: avsenderen henter mottakerens virksomhetssertifikat direkte fra Buypass/Commfides. Fordel: ingen ny komponent, sertifikatene finnes der allerede. Forkastet: et oppslag sier ikke entydig *hvilket* sertifikat som er riktig for meldingsmottak (en virksomhet kan ha flere), det er to utstedere å forholde seg til, og det finnes ingen kobling til mottakerens kapabiliteter. Det dekker også bare ekte E2E, for de plattform-terminerte tjenestene skal det krypteres til *plattformens* krypteringsnøkkel, og et oppslag på mottakerens organisasjonsnummer gir da feil sertifikat.
* **C — Videreføring av Virksert**: mottakerens krypteringsnøkkel distribueres videre gjennom Virksert, som Digdir drifter, med oppslag på organisasjonsnummer + prosess.
* **D — Gjenbruk av CertPub som dynamisk oppslagstjeneste**: avsenderen bruker CertPub slik den er tatt i bruk i Peppol Payment-domenet: **CertPub Locator** finner hvilken **CertPub Publisher** mottakeren bruker, og Publisher leverer krypteringssertifikatet — et dynamisk, distribuert oppslag uten sentralt register. Fordel: ferdig løsning med etablert norsk Peppol-praksis, og ingen ny sentral komponent hos Digdir. Forkastet: Locator-komponenten (selve den dynamiske oppslagsmekanismen) forsvinner når BITS overtar ansvaret for CertPub, og vi kan ikke bygge nøkkeldistribusjonen på en komponent som er på vei ut. CertPub brukes i dag bare i Payment-domenet (banker/ERP); å ta den i bruk for eGovernment ville krevd governance-avklaring med DFØ og Bits AS om domene, tillitsmodell og hvem som kan registrere seg.

## Beslutning

Vi velger **alternativ C — videreføring av Virksert**: mottakerens krypteringsnøkkel distribueres gjennom Virksert, som Digdir drifter, med oppslag på organisasjonsnummer + prosess.

## Begrunnelse

* **Peppol-konformt:** krever ingen endringer i eller utvidelser av Peppol-standarden.
* **Dekker alle tjenestene:** oppslag på orgnr + prosess gir riktig nøkkel også der krypteringen termineres på en plattform (Altinn, KS, NHN).
* **Etablert presedens:** DPI distribuerer nøkkelen via KRR og Peppol Payment via CertPub — begge utenfor SMP-en.

## Konsekvenser

* **Positivt:** Nøkkel kan registreres per bruksområde (orgnr + prosess), ikke bare per virksomhet.
* **Negativt:** Et register som må driftes og forvaltes.
* **Risiko / forutsetninger:** Virksert må støtte registrering av nøkkel per bruksområde (orgnr + prosess), ikke bare én nøkkel per organisasjon.

## Praktiske regler

* **Gjør dette:** hent mottakerens krypteringsnøkkel fra Virksert, gjennom SR-light (jf. ADR 0002); slå opp på organisasjonsnummer + prosess.
* **Ikke gjør dette:** ikke legg krypteringsnøkler i SMP-ens Extension-element.
* **Ikke gjør dette:** ikke la avsenderen hente sertifikat direkte fra utstederkataloger (LDAP).
* **Ikke gjør dette:** ikke bygg oppslaget på CertPub Locator — den dynamiske oppslagstjenesten faller bort når BITS overtar CertPub.
