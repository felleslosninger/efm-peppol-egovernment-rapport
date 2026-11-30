---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/04b-integritet.html
ingested: 2026-11-30
sha256: 13da03693264ca25f54c186eb2e8cc2a4274c38657d4a296661a7d6e3033bb8c
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](index.md)

|  |  |  |
| --- | --- | --- |
| [← Førre: Ende-til-ende-kryptering](04a-kryptering.md) | [Innhald](index.md) | [Neste: Meldingsdefinisjon →](05-meldingsdefinisjon.md) |

# 4b. Integritet ende-til-ende

Integritet sikrar at meldinga ikkje kan endrast utan at det blir oppdaga undervegs, og at mottakaren kan stole på kven avsendaren er. I Peppol går meldinga gjennom kommersielle aksesspunkt som verken avsendaren eller mottakaren kontrollerer, og eit aksesspunkt kan i prinsippet bli kompromittert. Vernet må difor liggje i sjølve meldinga, ikkje i transporten, etter same mønster som DPI.

Avsendaren lagar eit eige meldingshovud og signerer det med verksemdssertifikatet sitt (ein JWT). Hovudet inneheld eit fingeravtrykk (digest) av dokumentpakka, slik at det er knytt til akkurat den pakka. Dokumentpakka er dessutan signert. I dag blir CAdES brukt, men signaturformatet blir fastsett i spesifikasjonen ([ADR 0027](adr/0027-asic-e-som-dokumentpakke.md)).

I hovudet ligg òg Maskinporten-tokenet som viser at avsendaren hadde lov til å sende. Tokenet har to opplysningar (claims) om kven det gjeld:

* `consumer` er den eigentlege avsendaren: verksemda som har tilgangen. `consumer` er alltid med.
* `supplier` er verksemda som sender teknisk på vegner av den eigentlege avsendaren. `supplier` er med når den eigentlege avsendaren har delegert tilgangen i Maskinporten.

Mottakaren i hjørne 4 kan då kontrollere at signatursertifikatet samsvarer med den autoriserte avsendaren. Sender verksemda sjølv, er det `consumer`. Blir meldinga send på vegner av ei anna verksemd, er det `supplier`, sidan meldinga då er signert med sertifikatet til den som sender ([ADR 0020](adr/0020-sending-og-mottak-paa-vegner-av.md)). Sjå [token-dokumentasjonen til Maskinporten](https://docs.digdir.no/docs/Maskinporten/maskinporten_protocol_token) for ei fullstendig skildring.

Tokenet dekkjer både autentisering og autorisasjon, så alle hjørna kan bruke det ([ADR 0012](adr/0012-autentisering-og-tilgangsstyring.md)):

* aksesspunktet til avsendaren (hjørne 2) kan avvise sendinga
* aksesspunktet til mottakaren (hjørne 3) kan nekte å ta imot meldinga
* mottakaren (hjørne 4) kan nekte å behandle ho

Peppol har mange aktørar, og overføringa kan ta tid. Har hjørne 3 nedetid, eller leverer det ikkje meldinga til hjørne 4 med ein gong, kan Maskinporten-tokenet ha gått ut på tid før meldinga blir kontrollert. Partane må ta høgd for det. Meldingshovudet og innhaldet er likevel signerte av avsendaren og til å stole på.

Avsendaridentiteten og innhaldet er altså bundne saman og signerte. Eit kompromittert aksesspunkt kan difor ikkje endre ruting eller metadata, eller injisere eigne meldingar, utan at mottakaren oppdagar det.

## Innhald

* [Signert meldingshovud (JWT)](04b-integritet.md#Signert%20meldingshovud%20%28JWT%29)

## Signert meldingshovud (JWT)

[Kap. 5](05-meldingsdefinisjon.md#F%C3%B8resl%C3%A5tt%20meldingsstruktur) skildrar meldingsstrukturen som ligg til grunn: SBD, AdministrativeMessage og dokumentpakke.

Meldingshovudet ber to slag informasjon:

* **Integritet og autentisering**, som dette kapittelet handlar om: identiteten og tidsstempelet til meldinga, dei autoritative partane, autorisasjonsbeviset og bindinga til dokumentpakka.
* **Annan metadata om sendinga**, som hjørne 2, 3 og 4 skal kunne bruke utan å opne innhaldet: utvida adressering hos avsendar og mottakar, behandlingsinstruksjonar og referansar.

Metadataen ligg i meldingshovudet fordi det er signert og kan lesast før dekryptering. Konvolutten har ingen eigne felt ([ADR 0005](adr/0005-administrativemessage-som-payload-i-peppol.md), [ADR 0007](adr/0007-innhaldet-i-det-signerte-meldingshovudet.md), [kap. 5](05-meldingsdefinisjon.md#AdministrativeMessage)). Alt sensitivt ligg i den krypterte dokumentpakka.

Endeleg innhald og format på meldingshovudet er ikkje avgjort, og blir definert i [spesifikasjonsrepoet](https://github.com/felleslosninger/efm-peppol-meldingsformat). Eksempelet under avgrensar seg til integritets- og autentiseringsdelen og brukar illustrerande feltnamn.

```
{
  "instanceIdentifier": "<UUID>",
  "creationDateAndTime": "<ISO8601-tidsstempel>",
  "originalSender": "0192:<orgnr-avsendar>",
  "finalRecipient": "0192:<orgnr-mottakar>",
  "maskinportenToken": "<token>",
  "documentPackageFingerprint": "<SHA-256>"
}
```

Heile hovudet blir signert som ein JWT med verksemdssertifikatet til avsendaren. Blir meldinga send på vegner av ei anna verksemd, er ho signert med sertifikatet til den som sender. `originalSender` er då verksemda det blir sendt på vegner av. Maskinporten-tokenet viser at sendinga er delegert, og mottakaren må godta det ([ADR 0020](adr/0020-sending-og-mottak-paa-vegner-av.md)).

Kvart av felta i eksempelet har ein grunn:

| Felt | Kvifor det er med |
| --- | --- |
| `instanceIdentifier` | Unik ID for meldinga (UUID). Blir brukt til sporing og til å kople kvitteringar til meldinga |
| `creationDateAndTime` | Tidsstempel for når meldinga vart oppretta. Bidreg til at avsendaren ikkje kan nekte for meldinga, og til at mottakaren kan avvise for gamle meldingar |
| `originalSender` / `finalRecipient` | Dei **autoritative** partane, avsendar og mottakar, som hjørne 4 kan kontrollere meldinga mot |
| `maskinportenToken` | Bevis på at avsendaren hadde lov til å sende ([ADR 0012](adr/0012-autentisering-og-tilgangsstyring.md), [ADR 0017](adr/0017-avgrense-misbruk-av-maskinporten-token-i-meldingshovudet.md)) |
| `documentPackageFingerprint` | Bind det signerte hovudet til den krypterte pakka (fingeravtrykk) |

`instanceIdentifier` og `creationDateAndTime` er dei same felta som `InstanceIdentifier` og `CreationDateAndTime` i den ytre Peppol-SBDH-en. Dei er gjentekne i meldingshovudet slik at dei er ende-til-ende-signerte.

**Saman** gjer dei to felta at ei gammal melding ikkje kan sendast på nytt (gjenbruk). Mottakaren kan avvise meldingar der tidsstempelet ligg utanfor eit akseptabelt tidsvindauge. Innanfor vindauget kjenner mottakaren att `instanceIdentifier`-ar som alt er mottekne.

---

|  |  |  |
| --- | --- | --- |
| [← Førre: Ende-til-ende-kryptering](04a-kryptering.md) | [Innhald](index.md) | [Neste: Meldingsdefinisjon →](05-meldingsdefinisjon.md) |
