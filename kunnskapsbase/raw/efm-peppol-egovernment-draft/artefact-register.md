---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/artefact-register.html
ingested: 2026-11-30
sha256: dd3406002afd443da53afeebc4120219ee8130565d010f12700148169c7bc040
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](index.md)

|  |  |
| --- | --- |
| [← Målarkitektur](03-maalarkitektur.md) | [Innhald](index.md) |

# Artefact register

Artefact registeret viser kva komponentar som finst i målarkitekturen, kven som eig kvar av dei, og kva dei er avhengige av. Det har éi rad per komponent. Registeret utfyller [målarkitekturen i kap. 3](03-maalarkitektur.md#M%C3%A5larkitektur), som viser korleis komponentane heng saman, og [arkitekturavgjerdene (ADR)](adr/index.md), som grunngir kvifor dei er valde.

## Komponentar

| Komponent | Ansvarsområde | Eigar | Avhengig av | Endring frå integrasjonspunktet |
| --- | --- | --- | --- | --- |
| **Avsendarsystem** | Slår opp leveringsveg og krypteringsnøkkel, og byggjer, krypterer og signerer meldinga | Avsendarverksemda | SR-light, aksesspunktet til avsendaren, Maskinporten | Endra: slår opp, pakkar, krypterer og signerer sjølv i staden for å bruke integrasjonspunktet |
| **Mottakarsystem** | Dekrypterer og validerer meldinga, og varslar mottakaren | Mottakarverksemda | Aksesspunktet til mottakaren, Maskinporten | Endra: dekrypterer og validerer sjølv i staden for å bruke integrasjonspunktet |
| **Aksesspunkt** | Peppol-transport mellom hjørne 2 og 3 | Aksesspunktleverandør | SML/SMP | Ny: tek over transporten frå integrasjonspunktet |
| **SML/SMP** | Ruting og kapabilitetsoppslag mellom aksesspunkta | OpenPeppol og SMP-leverandøren | - | Ny: tek over ruting frå Service Registry |
| **SR-light** | Finn leveringsveg og krypteringsnøkkel for mottakaren, og vel fallback ved behov | Digdir | Nøkkelregister, SML/SMP, KRR | Ny: tek over val av leveringsveg, fallback og utlevering av krypteringsnøkkel frå Service Registry |
| **Nøkkelregister** | Lagrar og utleverer krypteringsnøkkelen til mottakaren | Uavklart | - | Ny: CertPub frå Payment-domenet, med Virksert som reserve |
| **KS’ aksesspunkt** | Aksesspunktet til FIKS i Peppol | KS | SML/SMP | Ny |
| **KS-plattform (FIKS)** | Dekrypterer og leverer meldingar til kommunen, og sender på vegner av kommunen | KS | KS’ aksesspunkt, nøkkelregister, SR-light | Vidareført |
| **Altinns aksesspunkt** | Aksesspunktet til Altinn Melding Proxy i Peppol | Digdir / Altinn | SML/SMP | Ny |
| **Altinn Melding Proxy** | Dekrypterer, autentiserer og autoriserer, konverterer og rutar meldinga til Altinn Melding på vegner av avsendaren, og lagar kvitteringar. | Digdir / Altinn | Altinns aksesspunkt, Altinn Melding, nøkkelregister, Maskinporten, tilgangslista i Altinn 3 | Ny: erstattar DPV Proxy, og tek over konvertering, ruting og kvitteringar frå integrasjonspunktet |
| **Altinn Melding** | Leverer meldinga til Altinn-innboksen til verksemda | Digdir / Altinn | - | Vidareført |
| **NHNs aksesspunkt** | Aksesspunktet til helsenettet i Peppol | NHN | SML/SMP | Ny |
| **Adapter** | Koplar aksesspunktet til NHN til helsenettet, dekrypterer og slår opp i helseregistera | NHN | NHNs aksesspunkt, nøkkelregister, Fastlegeregisteret, Folkeregisteret, Adresseregisteret, helsenettet | Ny: erstattar NHN-Adapter hos Digdir |
| **Mottakar i helsenettet** | Tek imot og sender helsemeldingar | NHN | Adapter | Vidareført |
| **Digitale postkassar** | Tek imot og dekrypterer digital post til innbyggjar | Postkasseleverandørane | SML/SMP, KRR | Vidareført (DPI) |
| **Utskriftstenesta i DPI** | Skriv ut og sender digital post som brev til innbyggjar |  | SML/SMP, KRR | Vidareført (DPI) |

|  |  |
| --- | --- |
| [← Målarkitektur](03-maalarkitektur.md) | [Innhald](index.md) |
