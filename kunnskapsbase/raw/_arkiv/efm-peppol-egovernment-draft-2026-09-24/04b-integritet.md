---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/04b-integritet.html
ingested: 2026-10-05
sha256: 71e53d11da3bb1d9f35ae56927adc8b0f4a270e775da1b0aa811d7cca32e7f4d
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](index.md)

|  |  |  |
| --- | --- | --- |
| [← Forrige: Ende-til-ende-kryptering](04a-kryptering.md) | [Innhold](index.md) | [Neste: Meldingsdefinisjon →](05-meldingsdefinisjon.md) |

# 4b. Integritet ende-til-ende

Integritet sikrer at meldingen ikke kan endres uoppdaget underveis, og at mottakeren kan stole på hvem avsenderen er. I Peppol går meldingen gjennom kommersielle aksesspunkt som verken avsender eller mottaker kontrollerer, og et aksesspunkt kan i prinsippet bli kompromittert. Beskyttelsen må derfor ligge i selve meldingen, ikke i transporten, etter samme mønster som DPI.

Måten dette gjøres på, er at avsenderen lager et eget meldingshode og signerer det med virksomhetssertifikatet sitt (en JWT). Hodet inneholder en digest av dokumentpakken, slik at det er knyttet til akkurat den pakken, og dokumentpakken er dessuten signert med CAdES. I hodet ligger også Maskinporten-tokenet som viser at avsenderen hadde tillatelse til å sende. Mottakeren i hjørne 4 kontrollerer så at signatursertifikatet samsvarer med den autoriserte avsenderen (consumer/supplier-claim).

Fordi både avsenderidentiteten og innholdet er bundet sammen og signert på denne måten, kan ikke et kompromittert aksesspunkt endre ruting eller metadata, eller injisere egne meldinger, uten at det blir oppdaget hos mottakeren.

## Innhold

* [Signert meldingshode (JWT)](04b-integritet.md#Signert%20meldingshode%20%28JWT%29)

## Signert meldingshode (JWT)

Meldingsstrukturen som ligger til grunn (SBD, AdministrativeMessage og dokumentpakke) er beskrevet i [kap. 5](05-meldingsdefinisjon.md#Foresl%C3%A5tt%20meldingsstruktur).

Meldingshodet bærer to slag informasjon. Det ene er det dette kapittelet handler om: det som trengs for **integritet og autentisering** — meldingens identitet og tidsstempel, de autoritative partene, autorisasjonsbeviset og bindingen til dokumentpakken. Det andre er den øvrige **metadataen om sendingen** som hjørne 2, 3 og 4 skal kunne agere på uten å åpne innholdet — utvidet adressering hos avsender og mottaker, prioritet og andre behandlingsinstruksjoner, referanser og statusinformasjon — som ligger her nettopp fordi meldingshodet er signert og lesbart før dekryptering, mens konvolutten ikke har egne felt ([ADR 0005](adr/0005-administrativemessage-som-felles-peppol-konvolutt.md), [ADR 0007](adr/0007-innholdet-i-det-signerte-meldingshodet.md), [kap. 5](05-meldingsdefinisjon.md#AdministrativeMessage)). Alt sensitivt ligger i den krypterte dokumentpakken. Endelig innhold og format på meldingshodet er ikke besluttet og defineres i [spesifikasjonsrepoet](https://github.com/felleslosninger/efm-peppol-meldingsformat); eksempelet under viser bare integritets- og autentiseringsdelen, med illustrerende feltnavn.

```
{
  "instanceIdentifier": "<UUID>",
  "creationDateAndTime": "<ISO8601-tidsstempel>",
  "originalSender": "0192:<orgnr-avsender>",
  "finalRecipient": "0192:<orgnr-mottaker>",
  "maskinportenToken": "<token>",
  "documentPackageFingerprint": "<SHA-256>"
}
```

Hele hodet signeres som en JWT med avsenders virksomhetssertifikat. Hvert av feltene i eksempelet har en grunn:

| Felt | Hvorfor det er med |
| --- | --- |
| `instanceIdentifier` | Unik ID for meldingen (UUID) — for sporing og for å koble kvitteringer til meldingen. Samme felt som `InstanceIdentifier` i den ytre Peppol-SBDH-en, men gjentatt her slik at det er ende-til-ende-signert |
| `creationDateAndTime` | Tidsstempel for når meldingen ble opprettet. Samme felt som `CreationDateAndTime` i den ytre Peppol-SBDH-en, men gjentatt her slik at det er ende-til-ende-signert. Bidrar til at avsender ikke kan nekte for meldingen, og til at mottaker kan avvise for gamle meldinger |
| `originalSender` / `finalRecipient` | De **autoritative** avsender-/mottakerpartene som hjørne 4 kan kontrollere meldingen mot |
| `maskinportenToken` | Bevis på at avsender hadde sendetillatelse |
| `documentPackageFingerprint` | Binder det signerte hodet til den krypterte pakken (digest) |

At en gammel melding ikke kan sendes på nytt (gjenbruk), sikres ved en **kombinasjon** av `creationDateAndTime` og `instanceIdentifier`: mottaker kan avvise meldinger der tidsstempelet ligger utenfor et akseptabelt tidsvindu, og kjenner igjen `instanceIdentifier`-er som allerede er mottatt innenfor vinduet. Begge feltene tilsvarer felt i den ytre Peppol-SBDH-en (`CreationDateAndTime` og `InstanceIdentifier`).

---

|  |  |  |
| --- | --- | --- |
| [← Forrige: Ende-til-ende-kryptering](04a-kryptering.md) | [Innhold](index.md) | [Neste: Meldingsdefinisjon →](05-meldingsdefinisjon.md) |
