---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/adr/0020-sending-og-mottak-paa-vegner-av.html
ingested: 2026-11-30
sha256: b71c4a5355ffd851ff7fbe94607b5db81a8f5fecf69f344554db8d6939f15998
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](../index.md)

# ADR 0020: Sending og mottak på vegner av

* **Status:** Avgjort
* **Dato:** 2026-10-22
* **Erstattar:** ingen
* **Erstatta av:** -
* **Gjeld:** Arkitektur, Sikkerheit, Adressering

## Kontekst

Nokre verksemder har ei anna verksemd som sender og tek imot meldingar på vegner av seg, til dømes ein leverandør av eit fagsystem. Døma i denne ADR-en brukar tre verksemder. Alle tre er testorganisasjonar frå Tenor, ikkje verkelege verksemder:

* **Hund** (STERK ULYDIG HUND DA, 311780735) har ikkje eige krypteringssertifikat.
* **Ape** (FILOSOFISK BEGEISTRET APE, 313711218) sender og tek imot meldingar på vegner av Hund.
* **Tiger** (KUL SLITEN TIGER AS, 314240979) sender til og tek imot frå Hund.

Sidan Hund ikkje har eige sertifikat, må meldingane til og frå Hund krypterast og signerast med sertifikata til Ape. Spørsmålet er korleis Hund skal vere registrert i Peppol og i nøkkelregisteret. Andre må kunne sende til Hund, og Tiger må kunne sjå at ei melding kjem frå Hund.

Mottakaren må kunne vite at Ape har lov til å sende på vegner av Hund.

## Vurderte alternativ

* **A — Ape sender og tek imot i eige namn**: Ape står som avsendar og mottakar, og Hund er ikkje registrert i Peppol.
  + **Fordel:** Hund treng ingen registrering i Peppol.
  + **Ikkje valt:**
    - Mottakaren ser ikkje at meldinga eigentleg kjem frå Hund.
    - Meldingar kan ikkje adresserast til Hund.
    - Avsendarane må bruke ein ny deltakar-ID om Hund byter frå Ape til ei anna verksemd.
* **B — Ape som plattform**: Hund ligg bak deltakar-ID-en til Ape, med organisasjonsnummeret til Hund i finkorna adressering, slik som for Altinn (ADR 0006).
  + **Fordel:** Hund treng ingen registrering i Peppol.
  + **Ikkje valt:**
    - Avsendarar må vite at Hund skal nåast gjennom Ape.
    - Avsendarane må bruke ein ny deltakar-ID om Hund byter frå Ape til ei anna verksemd.
* **C — Hund er registrert, og nøkkelen peikar til Ape**: Hund er registrert i Peppol bak aksesspunktet til Ape. I nøkkelregisteret er Hund og prosessen knytt til krypteringssertifikatet til Ape.
  + **Fordel:**
    - Hund treng ikkje eige sertifikat.
    - Avsendarar treng ikkje vite at Hund brukar systemet til Ape.
    - Hund beheld same deltakar-ID om Hund byter frå Ape til ei anna verksemd. Registreringa i SMP og i nøkkelregisteret må då oppdaterast.
  + **Ulempe:**
    - Mottakaren må godta at ei melding frå Hund er signert med sertifikatet til Ape.

## Avgjerd

Vi vel **alternativ C — verksemda det blir sendt og teke imot på vegner av, er registrert i Peppol med eige organisasjonsnummer. I nøkkelregisteret er ho knytt til krypteringssertifikatet til den som sender og tek imot på vegner av ho**.

At Ape har lov til å sende på vegner av Hund, blir vist med delegering i Maskinporten. Hund delegerer tilgangen til Ape, og meldinga har med seg eit Maskinporten-token som viser at Ape handlar på vegner av Hund (ADR 0007, 0017). Hund og Ape avtaler seg imellom at Ape tek imot meldingar på vegner av Hund.

### Sending på vegner av

Ape sender ei melding frå Hund til Tiger. Hund står som avsendar, men meldinga er signert med sertifikatet til Ape. Tiger må godta det.

```mermaid
sequenceDiagram
    actor H as Hund311780735
    participant A as Ape (hjørne 1)313711218
    participant MP as Maskinporten
    participant SR as SR-light
    participant AP2 as Aksesspunktet til Ape(hjørne 2)
    participant AP3 as Aksesspunktet til Tiger(hjørne 3)
    actor T as Tiger (hjørne 4)314240979
    H->>A: Lagar melding til Tiger i systemet til Ape
    A->>MP: Hent token på vegner av Hund (delegert)
    MP-->>A: Token: Ape handlar på vegner av Hund
    A->>SR: Oppslag på Tiger
    SR-->>A: Deltakar-ID og krypteringssertifikat til Tiger
    A->>A: Krypter til Tiger, signer med sertifikatet til Ape
    A->>AP2: Melding med token (avsendar: Hund, mottakar: Tiger)
    AP2->>AP3: Peppol, etter oppslag i SML/SMP
    AP3->>T: Lever meldinga
    T->>T: Sjekk tokenet, dekrypter, og godta at Ape har signert for Hund
```

### Mottak på vegner av

Tiger sender ei melding til Hund. Nøkkelregisteret knyter Hund til Ape, så SR-light gir Tiger krypteringssertifikatet til Ape. Ape dekrypterer og gjer meldinga tilgjengeleg for Hund.

```mermaid
sequenceDiagram
    actor T as Tiger (hjørne 1)314240979
    participant SR as SR-light
    participant AP2 as Aksesspunktet til Tiger(hjørne 2)
    participant AP3 as Aksesspunktet til Ape(hjørne 3)
    participant A as Ape (hjørne 4)313711218
    actor H as Hund311780735
    T->>SR: Oppslag på Hund
    SR-->>T: Deltakar-ID til Hund og krypteringssertifikatet til Ape
    T->>T: Krypter til Ape
    T->>AP2: Melding (mottakar: Hund)
    AP2->>AP3: Peppol, SMP peikar til aksesspunktet til Ape
    AP3->>A: Lever meldinga
    A->>A: Dekrypter med nøkkelen til Ape
    A->>H: Lever til Hund, eller vis meldinga i systemet til Ape
```

## Grunngiving

* **Hund er synleg som avsendar og mottakar:** andre kan adressere meldingar til Hund, og Tiger ser at meldinga kjem frå Hund.
* **Same deltakar-ID ved byte:** Hund beheld same deltakar-ID om Hund byter frå Ape til ei anna verksemd. Registreringa i SMP og i nøkkelregisteret må då oppdaterast.
* **Hund treng ikkje eige sertifikat.**
* **Same mønster som for plattformer:** oppslag på organisasjonsnummer + prosess gir rett nøkkel, også når nøkkelen høyrer til ein annan enn mottakaren (ADR 0003, 0004).

## Konsekvensar

* **Positivt:**
  + Hund kan sende og ta imot meldingar utan eige sertifikat.
  + Avsendarar treng ikkje vite at Hund brukar Ape, og sender til Hund på same måte som til andre mottakarar.
* **Negativt:**
  + Mottakaren må godta at ei melding frå Hund er signert med sertifikatet til Ape.
  + Ape kan lese alle meldingane til Hund, så det er ikkje ende-til-ende til Hund.
* **Risiko / føresetnader:**
  + Ape får registrert Hund i SMP, bak aksesspunktet til Ape.
  + Ape får registrert Hund i nøkkelregisteret, knytt til krypteringssertifikatet til Ape per prosess.
  + Hund delegerer tilgangen til Ape i Maskinporten.
  + Registreringane blir haldne oppdaterte når Hund byter frå Ape til ei anna verksemd.
  + Mottakaren sjekkar Maskinporten-tokenet.
  + Hund og Ape har ein avtale om at Ape tek imot på vegner av Hund.

## Praktiske reglar

* **Gjer dette:**
  + Registrer verksemda det blir sendt og teke imot på vegner av, i Peppol med eige organisasjonsnummer.
  + Registrer i nøkkelregisteret at verksemda skal krypterast til sertifikatet til den som tek imot på vegner av ho.
  + Set verksemda som avsendar når det blir sendt på vegner av ho, og signer med sertifikatet til den som sender.
  + Legg ved eit Maskinporten-token som viser at verksemda har delegert tilgangen til den som sender på vegner av ho.
* **Ikkje gjer dette:** ikkje send i eige namn når meldinga er frå ei anna verksemd.
