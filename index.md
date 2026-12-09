---
title: Meldingsutveksling i endring
---

# Meldingsutveksling i endring
*Arkitekturgrunnlag for felles meldingsutveksling — og kvifor Peppol*

Utkast til høyring i produktrådet · versjon 0.9 · 3. desember 2026

## Kva er dette?

Digdir arbeider med overgangen frå eFormidling til Peppol eGovernment. Denne rapporten gir eit arkitekturfagleg grunnlag for vala i det arbeidet. Han forklarer kva meldingsutveksling er, kva trendar som endrar føresetnadene, og kvifor Peppol er eit godt utgangspunkt. Rapporten føreslår ein modell med tre lag (eDelivery, ikkje-kvalifisert ERDS og ende-til-ende) og tilrår at Digdir over tid går frå å vere løysingsbyggjar til å bli orkestrator for økosystemet.

Rapporten er skriven av Rune Kjørlaug (Emning AS) på oppdrag frå Digdir. Han byggjer på og utfyller arbeidsutkastet [*eFormidling til Peppol*](https://felleslosninger.github.io/efm-peppol-egovernment-draft/), der Digdir-teamet dokumenterer løysinga med arkitekturavgjerder (ADR).

## Les rapporten

**[Les heile rapporten →](rapport/rapport.html)**

| Del | Innhald |
|---|---|
| [Samandrag](rapport/rapport.html#samandrag) | Hovudpunkta på éi side |
| [Del 1 — Kva er meldingsutveksling?](rapport/rapport.html#del-1--kva-er-meldingsutveksling) | Overlevering av ansvar, skiljet mot datadeling |
| [Del 2 — Trendar som endrar føresetnadene](rapport/rapport.html#del-2--trendar-som-endrar-føresetnadene) | KI, tillitstenester og den indre marknaden |
| [Del 3 — Arkitekturprinsipp](rapport/rapport.html#del-3--arkitekturprinsipp) | Prinsippa som ligg til grunn for vurderingane |
| [Del 4 — Trelagsmodellen](rapport/rapport.html#del-4--trelagsmodellen) | eDelivery, ERDS og ende-til-ende |
| [Del 5 — Tilrådingar](rapport/rapport.html#del-5--frå-arkitektur-til-løysing-tilrådingar) | Alternativ, Digdir si rolle, migreringsstrategi og vegkart |
| [Vedlegg A–C](rapport/rapport.html#vedlegg-a--metode) | Metode, vurdering av ADR-ane og ordliste |
| [Vedlegg D — Bruk av KI](rapport/vedlegg-d-bruk-av-ki.html) | Korleis KI er brukt i arbeidet |

## Gi tilbakemelding

Vi tek imot spørsmål og innspel som *issues* i GitHub. Det krev ein (gratis) GitHub-konto.

1. **[Skriv eit nytt innspel →](https://github.com/felleslosninger/efm-peppol-egovernment-rapport/issues/new?template=tilbakemelding.yml)**
2. Vel kva del av rapporten innspelet gjeld, og skriv kva du meiner, gjerne med forslag til endring.
3. Lag eitt issue per tema. Det gjer det lettare å svare og følgje opp.

Sjå også [innspel som alt er komne inn](https://github.com/felleslosninger/efm-peppol-egovernment-rapport/issues?q=label%3Ah%C3%B8yring). Kommenter gjerne på dei i staden for å opprette nye.

> **Merk:** Innspel i GitHub er opne for alle. Ikkje skriv personopplysningar eller informasjon som ikkje skal vere offentleg.

**Høyringsfrist:** 18. desember 2026

## Om kjeldene

Kunnskapsbasen som rapporten byggjer på, ligg i [repoet](https://github.com/felleslosninger/efm-peppol-egovernment-rapport/tree/main/kunnskapsbase). Han er laga for å lesast i Obsidian, og er difor ikkje publisert her.
