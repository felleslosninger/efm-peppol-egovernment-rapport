---
source_url: https://felleslosninger.github.io/efm-peppol-egovernment-draft/adr/0000-mal-for-ny-adr.html
ingested: 2026-11-30
sha256: e062db82aaa85f8bd5e54dba04b692c09da660914bccb4b76b4c33534c8250d9
converter: _meta/scripts/convert_draft.py (obsidian-lenkjer)
---

# [eFormidling til Peppol](../index.md)

# ADR 0000: Mal for nye ADR-ar

> Kopier denne fila til `NNNN-kort-tittel.md` (neste ledige nummer), fyll ut felta og slett dei kursiverte hjelpetekstane. Skriv på nynorsk, med korte setningar og lister i staden for oppramsingar i løpande tekst. Éin ADR = éi avgjerd. Som ei mellombels ordning i utkastfasen, og ikkje seinare, kan eksisterande ADR-ar endrast direkte, også når dei er avgjorde. Når utkastet er ferdig, blir ein avgjord ADR ikkje endra — han blir erstatta av ein ny.

* |  |  |  |  |
  | --- | --- | --- | --- |
  | **Status:** \*Foreslått | Avgjort | Forkasta | Erstatta\* |
* **Dato:** *ÅÅÅÅ-MM-DD (dato for siste statusendring)*
* **Erstattar:** *ADR NNNN, eller «ingen»*
* **Erstatta av:** *ADR NNNN, eller «–»*
* **Gjeld:** *tema eller område som «Arkitektur», «Sikkerheit» osv. Ikkje lenk til kapittel eller opne spørsmål sidan desse kan bli endra og bli utdaterte*

## Kontekst

*Kva situasjon tvingar fram eit val? Beskriv det som gjeld **uansett kva alternativ som blir valt**: krav, avgrensingar, avhengigheiter, tidlegare avgjerder, kva som skjer om ein ikkje bestemmer seg. Ingen argumentasjon for eit bestemt alternativ her — den høyrer heime under Grunngiving. Ikkje gjengi avgjerda. Avslutt med spørsmålet ADR-en svarar på.*

Spørsmålet er *kva som skal avgjerast.*

## Vurderte alternativ

*List opp alle reelle alternativ, også dei som blei forkasta. Dette er den viktigaste seksjonen i ADR-en: han forklarer kva som blei valt bort og kvifor, slik at valet ikkje blir opna att utan ny informasjon. Eitt punkt per alternativ, med «Fordel:» og «Ikkje valt:» som eigne underpunkt, slik at dei er lette å finne. Det eller dei valde alternativa har «Fordel:» og «Ulempe:» i staden for «Ikkje valt:». Fleire grunnar under «Fordel:», «Ulempe:» eller «Ikkje valt:» kan skrivast som underpunkt under det igjen.*

* **A — *kort namn***: *kva det inneber.*
  + **Fordel:** *kva som er bra med alternativet.*
  + **Ikkje valt:** *kvifor det ikkje blei valt.*
* **B — *kort namn***: *kva det inneber.*
  + **Fordel:** *kva som er bra med alternativet.*
  + **Ikkje valt:**
    - *første grunn.*
    - *andre grunn.*
* **C — *kort namn (valt alternativ)***: *kva det inneber.*
  + **Fordel:** *kva som er bra med alternativet.*
  + **Ulempe:** *kva som blir vanskelegare eller dyrare.*

## Avgjerd

*Éi utheva setning som seier kva som blei bestemt. Skal kunne siterast åleine. Blir fleire alternativ valde saman, skal alle nemnast. Treng avgjerda presiseringar, kjem dei som ei punktliste under setninga, eitt poeng per punkt.*

Vi vel **alternativ X — *kort namn***.

* *Presisering av kva avgjerda inneber.*
* *Presisering.*

*eller*

Vi vel **alternativ X og Y**: *kva kvart av dei dekkjer.*

## Grunngiving

*Kvifor vann dette alternativet, gitt det som står i Kontekst? Punktvis, eitt poeng per linje, det tyngste argumentet først.*

* ***Stikkord:*** *grunngiving.*
* ***Stikkord:*** *grunngiving.*

## Konsekvensar

*Kva avgjerda faktisk kostar. Ver ærleg — ein ADR utan negative konsekvensar er som regel ufullstendig. Kvar etikett står éin gong. Har han fleire poeng, blir dei underpunkt, eitt poeng per punkt.*

* **Positivt:** *kva som blir enklare eller mogleg.*
* **Negativt:**
  + *første poeng: kva som blir vanskelegare, dyrare eller meir bunde.*
  + *andre poeng.*
* **Risiko / føresetnader:**
  + *kva som må halde for at valet skal stå seg.*
  + *kva som eventuelt må avklarast vidare.*

## Praktiske reglar

*Kortfatta, sjekkbare reglar som følgjer av avgjerda — det ein skal kunne slå opp utan å lese heile ADR-en. Éin regel per punkt. Kvar etikett står éin gong, og fleire reglar under same etikett blir underpunkt.*

* **Gjer dette:**
  + *konkret regel.*
  + *konkret regel.*
* **Ikkje gjer dette:** *konkret regel.*
