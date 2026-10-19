---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/03e-dph-maalarkitektur.html
ingested: 2026-10-12
sha256: f5ffa063a264fa139226de9c28b5d944346eb829bfb70d6d8329b2b71d78ec6b
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](index.md)

|  |  |  |
| --- | --- | --- |
| [← Forrige: Målarkitektur for DPF](03d-dpf-maalarkitektur.md) | [Innhold](index.md) | [Neste: Ende-til-ende-sikkerhet →](04-ende-til-ende-sikkerhet.md) |

# 3e. Målarkitektur for DPH

Denne siden samler det som er **særegent for DPH** i målarkitekturen. Det som er felles for meldingstjenestene, og sammenligningene mellom dem, ligger i [kap. 3](03-maalarkitektur.md).
Migreringsløpet for DPH ligger i [kap. 6d](06d-migrering-dph.md).

## Innhold

* [Målarkitektur](03e-dph-maalarkitektur.md#M%C3%A5larkitektur)
* [Samanlikning av dagens løsning og målarkitektur](03e-dph-maalarkitektur.md#Samanlikning%20av%20dagens%20l%C3%B8sning%20og%20m%C3%A5larkitektur)
* [Adressering til Norsk Helsenett](03e-dph-maalarkitektur.md#Adressering%20til%20Norsk%20Helsenett)
* [Transport inn i Helsenettet](03e-dph-maalarkitektur.md#Transport%20inn%20i%20Helsenettet)
* [Sending fra Helsenettet](03e-dph-maalarkitektur.md#Sending%20fra%20Helsenettet)
* [Se også](03e-dph-maalarkitektur.md#Se%20ogs%C3%A5)

## Målarkitektur

Fagsystemet i hjørne 1 gjør ett oppslag mot SR-light med prosess, dokumenttype og HER-id/fødselsnummer, og får tilbake NHNs participant-ID og krypteringssertifikatet — som SR-light henter fra nøkkelregisteret. Fagsystemet signerer og krypterer selv, og leverer til eget aksesspunkt, som slår opp NHNs organisasjonsnummer i SML/SMP og sender over Peppol til NHNs aksesspunkt i hjørne 3. Inne i Helsenettet verifiseres og dekrypteres meldingen før den leveres til MSH-API-et, og oppslagene i Adresseregisteret, Fastlegeregisteret og Folkeregisteret gjøres på NHN-siden.

![[DPH.png]]
*Målarkitektur for DPH: fagsystem, SR-light og nøkkelregister, aksesspunkt i hjørne 2 og 3, og levering inn i Helsenettet til MSH-API-et*

## Samanlikning av dagens løsning og målarkitektur

Figuren viser dagens løp til venstre og målarkitektur til høyre, og hvordan komponentene svarer til hverandre. Til venstre går fagsystemet via integrasjonspunktet, som slår opp i Service Registry og leverer gjennom NHN-Adapteren inn i Helsenettet. Til høyre gjør fagsystemet i hjørne 1 ett oppslag mot SR-light (som henter krypteringsnøkkelen fra nøkkelregisteret), pakker og krypterer selv, og sender over Peppol via eget aksesspunkt til NHNs aksesspunkt. Oppslagene i Adresseregisteret, Fastlegeregisteret og Folkeregisteret skjer på NHN-siden.

![[integrasjonspunktDPHpeppol.png]]
*Integrasjonspunkt-løsningen for DPH i dag, sammenstilt med målmodellen over Peppol*

## Adressering til Norsk Helsenett

Dette avsnittet beskriver hvordan meldingen adresseres til Norsk Helsenett.

Meldingene som sendes over Peppol rutes til NHNs deltaker-ID i Peppol, og har HER-id/fnr som finkornet adressering på meldingsnivå(jf. [kap. 5](05-meldingsdefinisjon.md#Finkornet%20%28utvidet%29%20adressering)). Avsender finner NHNs deltaker-ID fra oppslag i [SR-light](03-maalarkitektur.md#Adresseoppslag).

Når NHN mottar meldingen så gjør dei oppslag i ulike registere etter behov. Når meldingen er adressert til ein HER-id gjør NHN oppslag i Adresseregisteret. Når meldingen er adressert til eit fødselsnummer, så gjør NHN oppslag i Folkeregisteret, Fastlegeregisteret og Adresseregisteret for å finne navn og HER-id til fastlegen.

**Andre vurderte alternativer:**

* **Digdir-komponent som integrerer mot AR (f.eks. NHN-adapteren).** Digdir drifter en Helsenett-tilkoblet komponent som oversetter HER-id/fnr til orgnr før meldingen sendes over Peppol.
* **NHN tilbyr et oppslags-API.** NHN eksponerer selv et API der avsenderen finner HER-id.
* **Adresser direkte på helse-identifikator i Peppol — ikke orgnr.** HER-id brukes som Peppol-deltakeridentifikator, via et eget/utvidet identifikatorskjema. Forutsetter et registrert identifikatorskjema for helse-identifikatorer i Peppol og at hver relevant HER-id registreres i SMP.

## Transport inn i Helsenettet

Meldingen er adressert til NHNs participant-ID og bærer fødselsnummer eller HER-id (jf. [Adressering til Norsk Helsenett](03e-dph-maalarkitektur.md#Adressering%20til%20Norsk%20Helsenett)). Resten av jobben gjøres på NHN-siden, av **NHNs aksesspunkt eller av en komponent etter det** Oppgavene som må gjøres er:

1. Dekryptere og verifisere meldingen.
2. Finne fastlegens HER-id i Fastlegeregisteret ut fra pasientens fødselsnummer.
3. Finne pasientens navn i Folkeregisteret.
4. Finne organisasjonens HER-id ut fra HER-id, i Adresseregisteret.
5. Rute meldingen videre til MSH-API-et.

Sendes meldingen med HER-id i stedet for fødselsnummer, faller punkt 2 og 3 bort. Uansett hvor oppgavene ligger, forutsetter de tilgang til Helsenettet og de rettighetene det krever.

## Sending fra Helsenettet

DPH kan også gå motsatt vei: NHN selv sender en helsemelding ut over Peppol, til et fagsystem i hjørne 4. Da bytter partene rolle — NHNs side blir avsender i hjørne 1 og 2. Meldingene som NHN sender ut er adressert til ein HER-id, så ein adapter må kunne finne ut kva orgnr det skal adresseres til på Peppol.

Det er ikke avgjort hvordan adapteren initierer sendingen. To alternativer er vurdert:

![[sending-fra-nhn.png]]
*Sending fra Helsenettet: NHN som avsender i hjørne 1 og 2, med alternativ A (NHN pusher meldingen) og alternativ B (adapteren poller)*

**A — NHN pusher meldingen.**

1. NHN pusher meldingen som skal sendes til adapteren.
2. Adapteren finner mottakerens organisasjonsnummer i Adresseregisteret ut fra HER-id.
3. Adapteren henter krypteringsnøkkelen fra nøkkelregisteret basert på mottakers orgnr og prosess/dokumenttype.
4. Adapteren signerer og krypterer meldingen.
5. Sender over Peppol, via NHNs aksesspunkt.

Forutsetter at NHN vet hvilke meldinger som skal pushes ut over Peppol. Dette er kanskje registrert i Adresseregisteret.

**B — Adapteren poller.**

1. Adapteren finner listen over HER-id-er i Adresseregisteret den skal polle på.
2. Adapteren poller på HER-id-ene.
3. Finner at det har kommet en ny melding til en av HER-id-ene.
4. Går i Adresseregisteret for å finne organisasjonsnummeret til HER-iden.
5. Henter krypteringsnøkkelen fra nøkkelregisteret basert på mottakers orgnr og prosess/dokumenttype.
6. Adapteren signerer og krypterer meldingen.
7. Sender over Peppol, via NHNs aksesspunkt.

Uansett alternativ slår NHNs aksesspunkt (hjørne 2) opp mottakerens organisasjonsnummer i SML/SMP og sender over Peppol til mottakerens aksesspunkt (hjørne 3), som leverer til fagsystemet (hjørne 4) etter verifisering og dekryptering.

**Ikke avgjort:** hvilket av alternativ A og B som velges.

## Se også

* [Kap. 3 — adresseoppslag](03-maalarkitektur.md#Adresseoppslag): hva SR-light svarer for DPH
* [Kap. 3a — meldingsflyt](03a-meldingsflyt.md#DPH): sekvensdiagram for DPH, med fødselsnummer og med HER-id, både i målmodellen og med integrasjonspunkt i overgangsperioden
* [Kap. 4a — kryptering](04a-kryptering.md#DPH%20til%20NHNs%20plattformsertifikat): krypteringen termineres på NHNs plattform
* [Kap. 5a — kvitteringer og statuser](05a-kvitteringer-og-statuser.md): hvordan statuser realiseres er åpent (jf. [åpent spørsmål #6](07-aapne-sporsmaal.md))
* [Kap. 6d — migrering av DPH](06d-migrering-dph.md)

---

|  |  |  |
| --- | --- | --- |
| [← Forrige: Målarkitektur for DPF](03d-dpf-maalarkitektur.md) | [Innhold](index.md) | [Neste: Ende-til-ende-sikkerhet →](04-ende-til-ende-sikkerhet.md) |
