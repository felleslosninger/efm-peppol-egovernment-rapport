---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/03e-dph-maalarkitektur.html
ingested: 2026-11-30
sha256: 958757d5b479d5c487338ff1e077ff48b08e4894b7ee3ab43f6c291fa62301c0
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](index.md)

|  |  |  |
| --- | --- | --- |
| [← Førre: Målarkitektur for DPF](03d-dpf-maalarkitektur.md) | [Innhald](index.md) | [Neste: Ende-til-ende-sikkerheit →](04-ende-til-ende-sikkerheit.md) |

# 3e. Målarkitektur for DPH

Denne sida samlar det som er **særeige for DPH** i målarkitekturen. Det som er felles for meldingstenestene, og samanlikningane mellom dei, ligg i [kap. 3](03-maalarkitektur.md). Migreringsløpet for DPH ligg i [kap. 6d](06d-migrering-dph.md).

## Innhald

* [Målarkitektur](03e-dph-maalarkitektur.md#M%C3%A5larkitektur)
* [Samanlikning av løysinga med integrasjonspunkt og målarkitekturen](03e-dph-maalarkitektur.md#Samanlikning%20av%20l%C3%B8ysinga%20med%20integrasjonspunkt%20og%20m%C3%A5larkitekturen)
* [Adressering til Norsk helsenett](03e-dph-maalarkitektur.md#Adressering%20til%20Norsk%20helsenett)
* [Transport inn i helsenettet](03e-dph-maalarkitektur.md#Transport%20inn%20i%20helsenettet)
* [Sending frå helsenettet](03e-dph-maalarkitektur.md#Sending%20fr%C3%A5%20helsenettet)
* [Sjå også](03e-dph-maalarkitektur.md#Sj%C3%A5%20ogs%C3%A5)

## Målarkitektur

Meldinga går slik frå fagsystemet til helsenettet:

1. Fagsystemet i hjørne 1 gjer eitt oppslag mot SR-light med prosess, dokumenttype og HER-id eller fødselsnummer. Det får tilbake deltakar-ID-en til NHN og krypteringssertifikatet, som SR-light hentar frå nøkkelregisteret.
2. Fagsystemet signerer og krypterer sjølv, og leverer til eige aksesspunkt.
3. Aksesspunktet slår opp organisasjonsnummeret til NHN i SML/SMP og sender over Peppol til aksesspunktet til NHN i hjørne 3.
4. Inne i helsenettet blir meldinga verifisert og dekryptert før ho blir levert til MSH-API-et. Oppslaga i Adresseregisteret, Fastlegeregisteret og Folkeregisteret blir gjorde på NHN-sida.

![[DPH.png]]
*Målarkitektur for DPH: fagsystem, SR-light og nøkkelregister, aksesspunkt i hjørne 2 og 3, og levering inn i helsenettet til MSH-API-et*

## Samanlikning av løysinga med integrasjonspunkt og målarkitekturen

Figuren viser løysinga med integrasjonspunkt til venstre og målarkitekturen til høgre, og korleis komponentane svarar til kvarandre.

Til venstre går fagsystemet via integrasjonspunktet, som slår opp i Service Registry og leverer gjennom NHN-Adapteren inn i helsenettet.

Til høgre gjer fagsystemet i hjørne 1 eitt oppslag mot SR-light, som hentar krypteringsnøkkelen frå nøkkelregisteret. Fagsystemet pakkar og krypterer sjølv, og sender over Peppol via eige aksesspunkt til aksesspunktet til NHN. Oppslaga i Adresseregisteret, Fastlegeregisteret og Folkeregisteret skjer på NHN-sida.

![[integrasjonspunktDPHpeppol.png]]
*Integrasjonspunkt-løysinga for DPH i dag, samanstilt med målarkitekturen over Peppol*

## Adressering til Norsk helsenett

Dette avsnittet skildrar korleis meldinga blir adressert til Norsk helsenett.

Meldingane som blir sende over Peppol, blir ruta til deltakar-ID-en til NHN. Dei har HER-id eller fødselsnummer som finkorna adressering på meldingsnivå (jf. [kap. 5](05-meldingsdefinisjon.md#Finkorna%20%28utvida%29%20adressering)). Avsendaren finn deltakar-ID-en til NHN med eit oppslag i [SR-light](03-maalarkitektur.md#Adresseoppslag).

Når NHN tek imot meldinga, gjer dei oppslag i ulike register etter behov:

* Er meldinga adressert til **HER-id-en til fastlegen**, slår NHN opp i Adresseregisteret for å finne den overliggande HER-id-en til legekontoret.
* Er meldinga adressert til eit **fødselsnummer**, slår NHN opp i Folkeregisteret, Fastlegeregisteret og Adresseregisteret for å finne HER-id-en til fastlegen og namnet til pasienten.

Adresseringa over er foreslått i [ADR 0029](adr/0029-adressering-til-norsk-helsenett.md), som òg viser dei andre måtane som er vurderte.

## Transport inn i helsenettet

Meldinga er adressert til deltakar-ID-en til NHN og ber fødselsnummer eller HER-id (jf. [Adressering til Norsk helsenett](03e-dph-maalarkitektur.md#Adressering%20til%20Norsk%20helsenett)). Resten av jobben blir gjord på NHN-sida, av **adapteren**, ein eigen komponent etter aksesspunktet til NHN. Oppgåvene som må gjerast, er:

1. Dekryptere og verifisere meldinga.
2. Finne HER-id-en til fastlegen i Fastlegeregisteret ut frå fødselsnummeret til pasienten.
3. Finne namnet til pasienten i Folkeregisteret.
4. Finne HER-id-en til organisasjonen (legekontoret) som fastlegen høyrer til, ut frå HER-id-en til fastlegen, i Adresseregisteret.
5. Rute meldinga vidare til MSH-API-et.

Avsendaren oppgir anten fødselsnummeret til pasienten eller HER-id-en til fastlegen. Blir meldinga send med HER-id-en til fastlegen, fell punkt 2 bort. Punkt 3 og 4 trengst uansett: NHN treng både namnet til pasienten og HER-id-en til legekontoret.

I løysinga med integrasjonspunkt gjer NHN-Adapter oppslaget i Adresseregisteret. Integrasjonspunktet får namnet til pasienten frå Service Registry, som hentar det frå Folkeregisteret.

Oppgåvene føreset tilgang til helsenettet og dei rettane det krev.

## Sending frå helsenettet

DPH kan også gå motsett veg: NHN sjølv sender ei helsemelding ut over Peppol, til eit fagsystem i hjørne 4. Då byter partane rolle, og NHN-sida blir avsendar i hjørne 1 og 2. Meldingane som NHN sender ut, er adresserte til ein HER-id. Ein adapter må difor kunne finne ut kva organisasjonsnummer meldinga skal adresserast til på Peppol.

Det er ikkje avgjort korleis adapteren initierer sendinga. To alternativ er vurderte:

![[sending-fra-nhn.png]]
*Sending frå helsenettet: NHN som avsendar i hjørne 1 og 2, med alternativ A (NHN pushar meldinga) og alternativ B (adapteren pollar)*

**A — NHN pushar meldinga.**

1. NHN pushar meldinga som skal sendast, til adapteren.
2. Adapteren finn organisasjonsnummeret til mottakaren i Adresseregisteret ut frå HER-id.
3. Adapteren slår opp mottakaren i SR-light med organisasjonsnummer og prosess, og får deltakar-ID og krypteringsnøkkel ([ADR 0002](adr/0002-sr-light-som-det-eine-oppslaget-til-avsendaren.md)).
4. Adapteren signerer og krypterer meldinga.
5. Adapteren sender meldinga over Peppol, via aksesspunktet til NHN.

Alternativet føreset at NHN veit kva meldingar som skal pushast ut over Peppol. Det er kanskje registrert i Adresseregisteret.

**B — Adapteren pollar.**

1. Adapteren finn lista over HER-id-ar i Adresseregisteret som han skal polle på.
2. Adapteren pollar på HER-id-ane.
3. Adapteren finn at det har komme ei ny melding til ein av HER-id-ane.
4. Adapteren slår opp i Adresseregisteret for å finne organisasjonsnummeret til HER-id-en.
5. Adapteren slår opp mottakaren i SR-light med organisasjonsnummer og prosess, og får deltakar-ID og krypteringsnøkkel ([ADR 0002](adr/0002-sr-light-som-det-eine-oppslaget-til-avsendaren.md)).
6. Adapteren signerer og krypterer meldinga.
7. Adapteren sender meldinga over Peppol, via aksesspunktet til NHN.

Resten er likt for begge alternativa. Aksesspunktet til NHN (hjørne 2) slår opp organisasjonsnummeret til mottakaren i SML/SMP og sender over Peppol til aksesspunktet til mottakaren (hjørne 3). Det leverer til fagsystemet (hjørne 4), som verifiserer og dekrypterer meldinga.

**Ikkje avgjort:** kva for eit av alternativ A og B som blir valt (jf. [ope spørsmål #15](07-opne-sporsmaal.md)).

## Sjå også

* [Kap. 3 — adresseoppslag](03-maalarkitektur.md#Adresseoppslag): kva SR-light svarar for DPH
* [Kap. 3a — meldingsflyt](03a-meldingsflyt.md#DPH): sekvensdiagram for DPH, med fødselsnummer og med HER-id, både i målarkitekturen og med integrasjonspunkt i migreringsperioden
* [Kap. 4a — kryptering](04a-kryptering.md#DPH%20til%20plattformsertifikatet%20til%20NHN): krypteringa blir terminert på plattforma til NHN
* [Kap. 5a — kvitteringar og statusar](05a-kvitteringar-og-statusar.md)
* [Kap. 6d — migrering av DPH](06d-migrering-dph.md)

---

|  |  |  |
| --- | --- | --- |
| [← Førre: Målarkitektur for DPF](03d-dpf-maalarkitektur.md) | [Innhald](index.md) | [Neste: Ende-til-ende-sikkerheit →](04-ende-til-ende-sikkerheit.md) |
