---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/06a-migrering-dpo.html
ingested: 2026-10-12
sha256: 6a2d07494bc03b6acc2ba934c663378ee8eeda3a4416cbba406b258b36640bc6
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](index.md)

|  |  |  |
| --- | --- | --- |
| [← Forrige: Migreringsstrategi](06-migrering.md) | [Innhold](index.md) | [Neste: Migrering av DPV →](06b-migrering-dpv.md) |

# 6a. Migrering av DPO

## Innhold

* [Mål](06a-migrering-dpo.md#M%C3%A5l)
* [Migreringsløsning](06a-migrering-dpo.md#Migreringsl%C3%B8sning)
* [DPO-ressursen brukt direkte, uten integrasjonspunkt](06a-migrering-dpo.md#DPO-ressursen%20brukt%20direkte%2C%20uten%20integrasjonspunkt)
* [Andre vurderte migreringsløsninger](06a-migrering-dpo.md#Andre%20vurderte%20migreringsl%C3%B8sninger)
* [Hvem må gjøre hva](06a-migrering-dpo.md#Hvem%20m%C3%A5%20gj%C3%B8re%20hva)

## Mål

* Nye virksomheter tar i bruk DPO uten å installere et integrasjonspunkt.
* Integrasjonspunktet fases til slutt helt ut
* Overgangen skal være gradvis slik at virksomheter kan migrere i eget tempo innen tidsfristen.

## Migreringsløsning

I overgangen vil noen virksomheter være på Peppol mens andre fortsatt er på dagens løsning (Integrasjonspunkt + Altinn Formidling). For at de to verdenene skal henge sammen, trengs en **bro**, en komponent som per melding velger riktig vei (Peppol eller dagens transport) og samler innkommende meldinger fra begge verdener på ett sted. Broen er midlertidig og forsvinner når dagens transport skrus av.

DPO migreres ved at denne bro-logikken legges i **integrasjonspunktet**. Integrasjonspunktet oppdateres slik at det selv slår opp i SML/SMP og velger vei per melding. Det betyr at hver virksomhet må oppdatere integrasjonspunktet sitt.

Slik fungerer det i begge retninger:

* **Sending.** Når fagsystemet leverer en melding, slår integrasjonspunktet opp mottakeren i SML/SMP. Finnes mottakeren der, henter integrasjonspunktet leveringsvei og krypteringsnøkkel fra SR-light, bygger dokumentpakken og sender den på Peppol via et aksesspunkt. Finnes den ikke, faller integrasjonspunktet tilbake til dagens transport (oppslag i Service Registry, levering via Altinn Formidling).
* **Henting.** Integrasjonspunktet henter innkommende fra Peppol og Altinn formidling. Peppol-meldinger via aksesspunktet det er koblet til, og meldinger på dagens transport fra Altinn Formidling. Virksomheten får dermed alle meldingene sine gjennom integrasjonspunktet, uansett hvilken vei avsenderen brukte.

```mermaid
graph LR
    FA[Fagsystem] <--> IP[Integrasjonspunkt med SML/SMP-bro]
    IP -->|"Mottaker i peppol?"| Q{Oppslag}
    Q -->|Ja| PEP[Peppol AS4 via aksesspunkt]
    Q -->|Nei| ALT[Dagens transport Altinn Formidling]
    IP -.->|Endepunktoppslag| SMP[SML/SMP]
    IP -.->|"Leveringsvei og nøkkel (Peppol-løpet)"| SRL[SR-light]
    IP -.->|"Nøkkel- og kapabilitetsoppslag (dagens løp)"| SR[Service Registry]
```

**Begge registrene er i bruk gjennom overgangen.** Integrasjonspunktet slår opp i SR-light for meldinger som går på Peppol, og i dagens Service Registry for dem som fortsatt går via Altinn Formidling. De to lever altså side om side i bro-perioden, men bruken av Service Registry avtar gradvis etter hvert som flere motparter er registrert i SML/SMP og trafikken flytter seg over på Peppol-løpet.

Når alle mottakere er i SML/SMP, fjernes fallbacken til dagens transport, og både dagens transport og Service Registry skrus av.

**Svakhet: nye virksomheter som ikke bruker integrasjonspunkt eller Altinn formidling når ikke motparter som ennå ikke har oppgradert sitt integrasjonspunkt.** Broen som binder Peppol og den gamle transporten (Altinn Formidling) sammen, ligger inne i integrasjonspunktet. En ny virksomhet har ikke noe integrasjonspunkt, og kobler seg rett på et aksesspunkt, som bare snakker Peppol og ikke har noen bro til Altinn. Derfor kan den nye virksomheten bare kommunisere med motparter som er registrert i SML/SMP, det vil si motparter som har oppgradert integrasjonspunktet sitt (eller selv er nye på Peppol uten IP). En motpart som ennå ikke har oppgradert, og som bare er nåbar via Altinn, kan den **verken sende til eller motta fra**. Begrensningen varer til alle motparter har oppgradert.

Risikoen for at dette faktisk inntreffer er likevel lav: det kommer sjelden til nye virksomheter. Skulle en ny virksomhet ha behov for å nå en motpart som ennå ikke har oppgradert, kan den dessuten midlertidig sette opp sitt eget integrasjonspunkt (med bro) som en mellomløsning eller koble seg på Altinn Formidling inntil motparten har oppgradert.

**Hvem når hvem i overgangen:**

I overgangsfasen finnes ulike typer avsendere og mottakere, avhengig av hvor langt de har kommet i migreringen. Hvem som når hvem avhenger av hvilke transporter hver part støtter, **Altinn** (A) og/eller **Peppol** (P), og to parter når hverandre bare hvis de deler minst én. Matrisen oppsummerer dette; diagrammet under viser hvordan boksene henger sammen via transport-knutepunktene.

| Avsender ↓ \ Mottaker → | Ikke oppgradert (A) | Oppgradert IP (P+A) | IP + direkte AP (P+A) | Kun aksesspunkt (P) |
| --- | --- | --- | --- | --- |
| **Ikke oppgradert IP** (A) | ✓ Altinn | ✓ Altinn | ✓ Altinn | ❌ |
| **Oppgradert IP** (P+A) | ✓ Altinn | ✓ Peppol | ✓ Peppol | ✓ Peppol |
| **IP + direkte AP** (P+A) | ✓ Altinn | ✓ Peppol | ✓ Peppol | ✓ Peppol |
| **Kun aksesspunkt** (P) | ❌ | ✓ Peppol | ✓ Peppol | ✓ Peppol |

**Om diagrammet:** Avsendere til venstre, transport-knutepunktene (Peppol / Altinn) i midten og mottakere til høyre; to parter når hverandre når de er koblet til samme knutepunkt. En **rød stiplet pil** betyr at parten *ikke* kan sende eller hente via den transporten (mangler støtte for den). **Borderfargen** på boksene markerer versjonen, og er lik for tilsvarende avsender og mottaker: blå = kun aksesspunkt, grønn = oppgradert IP + direkte AP, oransje = oppgradert IP (ingen direkte AP), rød = ikke oppgradert IP.

```mermaid
%%{init: {'flowchart': {'rankSpacing': 140, 'nodeSpacing': 55}}}%%
graph LR
    subgraph S4["Avsender - kun aksesspunkt"]
        FA4[Fagsystem] --> AP4[Aksesspunkt]
    end
    subgraph S3["Avsender - oppgradert IP + direkte AP"]
        FA3[Fagsystem] --> AP3[Aksesspunkt]
        FA3 --> IPB3[IP m/ bro]
    end
    subgraph S2["Avsender - oppgradert IP (ingen direkte AP)"]
        FA2[Fagsystem] --> IPB2[IP m/ bro]
    end
    subgraph S1["Avsender - ikke oppgradert IP"]
        FA1[Fagsystem] --> IP1[IP uten bro]
    end
    PEP([Peppol AS4])
    ALT[Altinn Formidling]
    subgraph R4["Mottaker - kun aksesspunkt"]
        APr4[Aksesspunkt] --> FAr4[Fagsystem]
    end
    subgraph R3["Mottaker - oppgradert IP + direkte AP"]
        APr3[Aksesspunkt] --> FAr3[Fagsystem]
        IPr3[IP m/ bro] --> FAr3
    end
    subgraph R2["Mottaker - oppgradert IP (ingen direkte AP)"]
        IPr2[IP m/ bro] --> FAr2[Fagsystem]
    end
    subgraph R1["Mottaker - ikke oppgradert IP"]
        IPr1[IP uten bro] --> FAr1[Fagsystem]
    end
    AP4 --> PEP
    AP4 -.-> ALT
    AP3 --> PEP
    IPB3 --> ALT
    IPB2 --> PEP
    IPB2 --> ALT
    IP1 --> ALT
    PEP --> APr4
    PEP --> APr3
    ALT --> IPr3
    PEP --> IPr2
    ALT --> IPr2
    ALT --> IPr1
    PEP -.-> IPr1
    ALT -.-> APr4
    IP1 -.-> PEP
    linkStyle 11,23,24,25 stroke:#e02424,stroke-width:3px,color:#e02424
    style S4 fill:transparent,stroke:#2e86c1,stroke-width:3px
    style R4 fill:transparent,stroke:#2e86c1,stroke-width:3px
    style S3 fill:transparent,stroke:#28b463,stroke-width:3px
    style R3 fill:transparent,stroke:#28b463,stroke-width:3px
    style S2 fill:transparent,stroke:#e67e22,stroke-width:3px
    style R2 fill:transparent,stroke:#e67e22,stroke-width:3px
    style S1 fill:transparent,stroke:#cb4335,stroke-width:3px
    style R1 fill:transparent,stroke:#cb4335,stroke-width:3px
```

**Faser:**

```mermaid
graph LR
    F1[Fase 1: Pilot Utvalgte virksomheter oppgraderer IP til SML/SMP-bro og registrerer seg i SML/SMP] --> F2[Fase 2: Bred utrulling Resten oppgraderer IP i eget tempo; fallback dekker de øvrige]
    F2 --> F3[Fase 3: Avvikling Alle mottakere i SML/SMP: fjern Altinn-fallback, skru av dagens transport]
```

| Fase | Innhold | Avhengigheter |
| --- | --- | --- |
| 1: Pilot | Utvalgte virksomheter oppgraderer integrasjonspunktet til SML/SMP-bro-versjonen og registrerer DPO-kapabiliteter i SML/SMP. De sender via Peppol når mottakeren er i SML/SMP, ellers via Altinn-fallback. | Ny IP-versjon, nøkkelregister og SR-light klart |
| 2: Bred utrulling | Resten av virksomhetene oppgraderer integrasjonspunktet og registrerer seg i SML/SMP, i eget tempo. Altinn-fallback sikrer at motparter som ennå ikke har oppgradert, fortsatt nås. | Pilot gjennomført |
| 3: Avvikling | Når alle mottakere er i SML/SMP: fjern Altinn-fallback og skru av dagens transport og Service Registry, slik at SR-light står igjen som eneste oppslag. Integrasjonspunktet kan deretter fases ut til fordel for direkte aksesspunkt-tilkobling. | Ingen mottakere igjen kun på Altinn |

## DPO-ressursen brukt direkte, uten integrasjonspunkt

Ikke alle som bruker DPO i dag, gjør det via et integrasjonspunkt. Noen aktører integrerer **direkte mot DPO-ressursen i Altinn Formidling** (Altinns API), uten å ha et integrasjonspunkt i egen drift. Migreringsløsningen over forutsetter derimot at brukeren har et integrasjonspunkt å oppgradere, siden det er der broen til Peppol legges. For disse aktørene finnes det ikke noe integrasjonspunkt å oppgradere, og de faller derfor utenfor den skisserte veien.

Hvordan denne gruppen skal migreres, må avklares (jf. [åpent spørsmål #10](07-aapne-sporsmaal.md)). Aktuelle veier:

* **Ta i bruk et integrasjonspunkt (med bro) midlertidig** gjennom overgangen, på linje med øvrige virksomheter, og fase det ut når dagens transport skrus av.
* **Gå rett på et aksesspunkt (kun Peppol)** og akseptere at motparter som ennå bare er nåbare via Altinn, ikke kan nås i overgangsperioden (samme begrensning som for nye virksomheter uten integrasjonspunkt, jf. [Migreringsløsning](06a-migrering-dpo.md#Migreringsl%C3%B8sning)).
* **Bygge egen bro mot både Peppol og Altinn Formidling.** Siden disse aktørene allerede integrerer direkte mot Altinn Formidling, kan de utvide egen løsning med et Peppol-løp og selv velge vei per melding — samme prinsipp som broen i integrasjonspunktet, men egenutviklet. Da unngår de begrensningen over (motparter kun på Altinn nås fortsatt), mot at de selv må utvikle og vedlikeholde dobbeltløpet.

## Andre vurderte migreringsløsninger

To andre tilnærminger ble vurdert, men ikke valgt:

* **Hard overgang på fast dato.** Alle virksomheter bytter fra dagens løsning til Peppol samtidig på én fast dato, uten noen bro i overgangen. Ikke valgt fordi risikoen er for høy: alle må være klare samtidig, det finnes ingen fallback, og nøkkelregisteret må være ferdig fra dag én.
* **Bro sentralt i aksesspunktet.** Samme bro-idé som den valgte løsningen, men Altinn-integrasjonen (sending og henting) ligger sentralt i aksesspunktet i stedet for i integrasjonspunktet. Ikke valgt fordi den legger en tung, varig byrde på aksesspunktleverandørene, som måtte bygge og drifte en toveis Altinn-integrasjon gjennom hele overgangen (et eksplisitt krav til aksesspunktet. Den valgte løsningen gjenbruker i stedet integrasjonspunktets eksisterende logikk for dokumentpakke og ende-til-ende-kryptering.

## Hvem må gjøre hva

Inkluderer både forutsetningene som må på plass sentralt og selve migreringen hos virksomhetene.

| Aktør | Oppgave |
| --- | --- |
| **Digdir (forvalter)** | Registrere prosesser/dokumenttyper i SML/SMP; få på plass SR-light med adresse- og nøkkeloppslag (jf. [kap. 3](03-maalarkitektur.md#Adresseoppslag) og [kap. 4a](04a-kryptering.md)); standardisere grensesnittet mot aksesspunkt; lage ny versjon av integrasjonspunktet med bro-støtte |
| **Aksesspunktleverandør** | Tilby aksesspunkt for eGovernment |
| **Virksomheter** | Oppgradere integrasjonspunktet til SML/SMP-bro-versjonen og registrere kapabiliteter i SML/SMP |
| **Fagsystemleverandør** | Legge til støtte for Peppol (direkte aksesspunkt-tilkobling) i fagsystemet, slik at integrasjonspunktet kan fjernes på sikt; tilpasse felt ved behov |

---

|  |  |  |
| --- | --- | --- |
| [← Forrige: Migreringsstrategi](06-migrering.md) | [Innhold](index.md) | [Neste: Migrering av DPV →](06b-migrering-dpv.md) |
