---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/07-aapne-sporsmaal.html
ingested: 2026-10-12
sha256: 2c6215f3f1b947e383ff24dbf9f700510ffb449defddaa2142f3b8ffffd672e0
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](index.md)

|  |  |
| --- | --- |
| [← Forrige: DPI-alignment](06e-migrering-dpi.md) | [Innhold](index.md) |

# 7. Åpne spørsmål

| # | Spørsmål | Berører | Status |
| --- | --- | --- | --- |
| 2 | Prioritet i det signerte meldingshodet (jf. [kap. 5](05-meldingsdefinisjon.md#AdministrativeMessage) og [ADR 0007](adr/0007-innholdet-i-det-signerte-meldingshodet.md)): trengs den i målmodellen, og hvis den beholdes, hvem sin kø styrer den — aksesspunktets inn-/utboks (hjørne 2/3) eller mottaksplattformens/fagsystemets behandlingskø (hjørne 4)? Rutingen mellom aksesspunktene skjer uansett på SBDH, så prioriteten påvirker ikke den. | Kap. 4b, 5 | Åpen |
| 3 | Skal det tilbys felles klientbibliotek for ASiC-E-bygging og CMS-kryptering, slik at fagsystemleverandørene slipper å implementere dette selv (jf. [komponentene i kap. 3](03-maalarkitektur.md#M%C3%A5larkitektur))? | Kap. 3, 4 | Åpen |
| 4 | Hvilken krypteringsalgoritme skal benyttes? I dag brukes AES-256-CBC (CMS). Bør man vurdere post-kvantesikre (PQC) algoritmer? | Kap. 4, 5 | Åpen |
| 5 | «På vegne av»-adressering: hvordan håndteres databehandler/avsendervirksomhet-skillet i SBDH og Maskinporten-token (consumer/supplier)? | Kap. 5 | Åpen |
| 7 | Tilfredsstiller Peppol AS4 sine grenser for meldingsstørrelse (spesifikasjon vs. praksis hos aksesspunktleverandører, jf. [kap. 3](03-maalarkitektur.md#Transportmodellen%20AS4%20og%20store%20meldinger)) dagens volum og filstørrelser i meldingstjenestene — og hvilke avbøtende tiltak (chunking, ekstern lagring, avtalekrav) er eventuelt nødvendig? **Det vi vet så langt:** eFormidling har testet lokalt med et modifisert aksesspunkt basert på [Oxalis-NG](https://github.com/OxalisCommunity/oxalis-ng) v1.5.0. Endringen var å gjøre både sending og mottak fullstendig strømmebasert, slik at aksesspunktet ikke lenger holder hele nyttelasten i minnet. Aksesspunktet taklet da både sending og mottak av store filer: opptil 8 samtidige overføringer med binær nyttelast på 500 MB, og binær nyttelast på opptil 1 GB. Minnebruken ser altså ut til å være et spørsmål om hvordan aksesspunktet er implementert, ikke en grense i AS4. **Det som gjenstår:** (1) det underliggende biblioteket strømmer likevel via et midlertidig område på disken, så aksesspunktet må ha ledig lagringsplass mens overføringen pågår; (2) strømming løser ikke tiden overføringen tar — å laste opp 1 GB over Internett tar så lang tid at tidsavbrudd i nettverkskomponenter og servere hos aksesspunktene trolig må justeres; (3) testene er gjort lokalt med en modifisert versjon, så det er ikke avklart om andre aksesspunkt tåler det samme, og om det i så fall må stilles som krav i avtaleverket. **Ekstern lagring som alternativ:** i stedet for å sende store vedlegg i ASiC-E-containeren kan de legges i et eksternt dokumentlager, og meldingen kan bære en referanse til dem. Eksisterende lagre det kan bygges videre på: [KS Fiks Dokumentlager](https://developers.fiks.ks.no/tjenester/dokumentlager/), som brukes av blant annet SvarUt og SvarInn, og [Altinn Formidling](https://docs.altinn.studio/nb/broker/what-do-you-get/), som støtter filer på opptil 50 GB med virusskanning og opptil 1,6 TB uten. **Utfordringen er tilgang og sikkerhet:** hvordan mottakeren får tilgang til filen og blir autentisert mot et lager som ligger utenfor Peppol; hvordan filen holdes kryptert ende-til-ende til mottakerens krypteringsnøkkel, slik at lageret ikke ser innholdet; hvordan referansen og en hash av filen bindes til den signerte og krypterte forretningsmeldingen, slik at filen ikke kan byttes ut; og hvor lenge filen skal ligge, og hvem som sletter den. Eksterne vedlegg vil dessuten være et avvik fra mønsteret om at vedleggene ligger i ASiC-E-containeren ([ADR 0009](adr/0009-forretningsmeldingen-ligger-i-asic-containeren.md)). | Kap. 3 | Åpen |
| 8 | Dokumentpakke-fingeravtrykket ligger kun i det signerte meldingshodet (JWT, jf. [kap. 4b](04b-integritet.md#Signert%20meldingshode%20%28JWT%29)). Uavklart: korrekt feilhåndtering hos hjørne 4 når fingeravtrykket ikke stemmer med mottatt dokumentpakke (ASiC-E), og om/hvordan replay-angrep håndteres i praksis. | Kap. 4b, 5 | Åpen |
| 10 | DPO brukt direkte uten integrasjonspunkt (jf. [kap. 6a](06a-migrering-dpo.md#DPO-ressursen%20brukt%20direkte%2C%20uten%20integrasjonspunkt)): noen aktører integrerer direkte mot DPO-ressursen i Altinn Formidling i dag, uten et integrasjonspunkt. Migreringsløsningen (bro i integrasjonspunktet) forutsetter at brukeren har et integrasjonspunkt å oppgradere. Hvordan skal denne gruppen migreres — ta i bruk et integrasjonspunkt (med bro) midlertidig, gå rett på aksesspunkt (kun Peppol), eller fortsette mot DPO-ressursen i Altinn inntil videre? | Kap. 6a | Åpen |

---

|  |  |
| --- | --- |
| [← Forrige: DPI-alignment](06e-migrering-dpi.md) | [Innhold](index.md) |
