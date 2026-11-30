---
title: SR-light og DPV-fallback
created: 2026-10-05
updated: 2026-10-12
type: omgrep
tags: [oppslag, dpv, adressering, adr]
sources:
  - "[[kunnskapsbase/raw/efm-peppol-egovernment-draft/03-maalarkitektur]]"
  - "[[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/0002-sr-light-som-det-eine-oppslaget-til-avsendaren]]"
  - "[[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/0008-ingen-altinn-fallback-ved-leveringsfeil]]"
  - "[[kunnskapsbase/raw/efm-peppol-egovernment-draft/06b-migrering-dpv]]"
provenance: digdir-draft
confidence: high
---

# SR-light og DPV-fallback

**SR-light** er ei slanka vidareføring av dagens Service Registry. Avsendaren sender inn *mottakar + prosess* og får tilbake **(1) deltakar-ID-en meldinga skal adresserast til** og **(2) krypteringsnøkkelen innhaldet skal krypterast til** — i same svar. SR-light held aldri nøklar sjølv; dei vert henta frå Virksert. Avgjort i **ADR 0002** (17.09.2026). ^[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/0002-sr-light-som-det-eine-oppslaget-til-avsendaren.md]

## Kva SR-light svarar per teneste
| Teneste | Deltakar-ID | Nøkkel | Er oppslaget strengt naudsynt? |
|---|---|---|---|
| DPO | Mottakaren sin eigen | Mottakaren sitt virksomhetssertifikat | Nei — men eitt grensesnitt for alt |
| DPF | Kommunen sin (registrert bak KS-AP) | **KS sitt plattformsertifikat** | Nei — orgnr + prosess i registeret gir KS-nøkkel |
| DPV | **Altinn sin** (fallback) | **Altinn sitt plattformsertifikat** | **Ja** |
| DPH | **NHN sin** | **NHN sitt plattformsertifikat** | **Ja** (avsendar kjenner berre HER-id/fnr) |
^[kunnskapsbase/raw/efm-peppol-egovernment-draft/03-maalarkitektur.md]

## Reglane for DPV-fallback
| Vilkår | Resultat |
|---|---|
| Ikkje i SMP, har SvarUt | DPF |
| Ikkje i SMP, ikkje SvarUt, nivå 4 | Feil |
| Ikkje i SMP, ikkje SvarUt, ikkje nivå 4 | **DPV** |
| I SMP for prosessen | DPO |
| I SMP, men feil prosess, ikkje nivå 4 | **DPV** |

Altinn vert registrert i SMP som **universelt DPV-mottak** (hj.4); den faktiske mottakarverksemda står i meldinga (finkorna adressering). Sikkerheitsnivå 4 skal aldri degraderast til DPV.

## Vurderte alternativ (ADR 0002)
| Alt. | Kort | Kvifor ikkje |
|---|---|---|
| A | Avsendarstyrt oppslag + referansebibliotek | Reglane spreidde i alle installasjonar; endring krev at alle oppgraderer |
| B | Aksesspunktstyrt fallback | DPV skal krypterast til Altinn-nøkkel *før* AP ser meldinga; fungerer ikkje for nivå 4 |
| C | Obligatorisk SMP-registrering av alle (frå Einingsregisteret) | Tyngst å innføre; nivå-4 krev prosesspesifikk registrering |
| **D** | **SR-light sentralt hos Digdir** | **Valt**: reglar éin stad, ID og nøkkel kan ikkje kome i utakt |

**Pris:** ein sentral komponent som må vere tilgjengeleg i sendevegen; Altinn som universelt DPV-mottak i SMP har **uavklart governance**.

## Ingen Altinn-fallback ved leveringsfeil (ADR 0008)
Fallback gjeld berre ved *oppslag*. Er mottakaren registrert og leveringa feilar, skal meldinga **ikkje** sendast til Altinn — det overstyrer mottakaren sitt val, «levert er ikkje det same som framme», og meldinga måtte uansett krypterast på nytt. ^[kunnskapsbase/raw/efm-peppol-egovernment-draft/adr/0008-ingen-altinn-fallback-ved-leveringsfeil.md]

> [!note] Rådgjevar
> - SR-light blir ein **sentral køyretidsavhengnad** i eit elles distribuert nettverk: krev SLA, kapasitet og ein klar regel for caching (ADR 0004 nemner avgrensa cache-levetid ved sertifikatrotasjon).
> - SR-light ser **kven som sender til kven** på kva prosess — eit metadataregister som bør vurderast i DPIA-en.
> - «Er mottakaren registrert?» må løysast via **SML (DNS) → vilkårleg SMP**, ikkje berre ELMA.
> - Samspelet med **taushetsbelagt som eigen prosess** (ADR 0011) er ikkje skildra (framlegg: [[kunnskapsbase/omgrep/taushetsbelagt-som-kapabilitet]]): mottakar i SMP for `administration` men ikkje `administration-confidential` → fell regelen «feil prosess, ikkje nivå 4 → DPV» inn, og er Altinn då registrert for den taushetsbelagde prosessen (jf. Altinn sine kategoriar for taushetsbelagd post og varslingskravet i ADR 0010)?
> - Alternativ C kan vere ein **langsiktig sluttilstand** som gjer SR-light tynnare over tid — verdt å halde opent.
> Sjå [[kunnskapsbase/vurderingar/radgjevar-observasjonar]].

> [!note] 08.10: SR-light veks
> ADR 0014 legg fallback-logikken for vedtak til innbyggar (KRR-reglane) i SR-light, med to svar i punkt 4. ADR 0018 byggjer scope-valet på at avsendaren ikkje veit leveringsvegen før oppslaget. SR-light går dermed frå oppslag til regelmotor. Sjå [[kunnskapsbase/samanlikningar/endringar-utkast-2026-09-24-mot-2026-10-08]].

## Relatert
[[kunnskapsbase/omgrep/kryptering-og-nokkeldistribusjon]] · [[kunnskapsbase/omgrep/finkorna-adressering]] · [[kunnskapsbase/omgrep/migrering]]
