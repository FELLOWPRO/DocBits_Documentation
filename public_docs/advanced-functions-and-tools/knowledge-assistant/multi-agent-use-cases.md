# 12 praktijkgevallen met meerdere agenten

Welke taak kost uw team elke week tijd? Kies een geval en probeer het eerst uit met de verzonnen gegevens in de opdracht. U hebt daarvoor geen eigen bestanden nodig.

## Welke opdracht wilt u oplossen?

Kies hieronder uw vakgebied. De korte gevallen werken direct in de chat. Op de gekoppelde oefenpagina's vindt u bestanden, rollen en controlevragen voor het werken met eigen kennisbases.

| Praktijkwerkplaats | Vraag | Messpecificatie |
| --- | --- | --- |
| [Inkoop](multi-agent-use-cases/supplier-change.md) | Welke onderdelen moeten we bij een omschakeling opnieuw controleren? | Artikelen zonder passend bewijs |
| [Onderhoud](multi-agent-use-cases/maintenance-handover.md) | Welke van de twee ogenschijnlijk gelijk uitziende pompen is omgebouwd? | Vraaggesprekken van de vervanger tot de juiste onderdeelkeuze |
| [Verkoop](multi-agent-use-cases/tender-check.md) | Welke post mogen we nog niet bindend aanbieden? | Open eisen vóór het indienen van de offerte |
| [Service](multi-agent-use-cases/service-diagnosis.md) | Heeft de nieuwe fout dezelfde oorzaak als de laatste? | gevallen met aangetoonde oplossing bij het eerste gesprek |
| [Advocatenkantoor](multi-agent-use-cases/legal-offers.md) | Welke bedragen zijn daadwerkelijk aangeboden? | Onterecht als aanbod ingedeelde concepten |
| [Vastgoed](multi-agent-use-cases/property-charges.md) | Welke prestatie is tweemaal in rekening gebracht? | Dubbel aangetekende posten voor navraag |
| [Personeel](multi-agent-use-cases/onboarding.md) | Waaraan ziet een nieuwe collega dat het standaardproces hier niet toereikend is? | Correct herkende uitzonderingen in een blindtest |
| [Bouw](multi-agent-use-cases/construction-changes.md) | Welke prestatie is ten opzichte van de bestede stand gewijzigd? | Wijzigingen zonder toegewezen opdracht |
| [Logistiek](multi-agent-use-cases/freight-handover.md) | Bij welke overdrachtslocatie is de eerste afwijking gedocumenteerd? | Tijd tot het volledige bewijzenpakket |
| [IT](multi-agent-use-cases/it-instructions.md) | Welk werkvoorschrift moeten we na de update herzien? | Verouderde stappen na de update |
| [Kwaliteit](multi-agent-use-cases/quality-check.md) | Is de corrigerende actie bij de volgende lot gecontroleerd? | Maatregelen zonder gedocumenteerde navraag |
| [Klantendienst](multi-agent-use-cases/customer-promises.md) | Welke toezeggingen uit het laatste gesprek zijn nog open? | Toezeggingen met onduidelijke status |

[Alle twaalf oefenpakketten (ZIP)](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/nl/public_docs/.gitbook/assets/Company-Brain-nl-144.zip) · [Tijdsbesteding en pilotproject](multi-agent-use-cases/pilot.md)

## Start met twee agenten

1. Open in Company Brain een nieuwe chat. Kies onder het invoerveld de agent voor grondig onderzoek. Kopieer de volledige opdracht van een voorbeeld naar het invoerveld en verstuur het.
2. Open de aanroepen van de hulpmiddelen en controleer of beide deeltaken zijn afgerond. Twee alinea's bewijzen geen delegatie. Ontbreekt de functie, laat dan de twee controles in aparte chats draaien en vergelijk de resultaten zelf.

De schermafbeeldingen tonen de opdracht of een deel ervan. Kopieer de volledige tekst uit het codeblok. Bij de leverancierswissel ziet u ook een echt antwoord uit de testomgeving. Vergelijk uw bevindingen met de verwachte resultaten. Uw team beslist over goedkeuring.

[Zo werkt de samenwerking van de agenten](multi-agent.md) · [Kennisbank met voorbeeldbestanden instellen](knowledge-transfer.md)

## 1. Inkoop · Leverancierswissel

Welke onderdelen moeten we bij een omschakeling opnieuw controleren?

**Documenten voor de praktijktest** · Stuklijst, wijzigingsmelding, goedkeuringslijst

**Opdracht om te kopiëren**

```text
Welke onderdelen moeten we bij een omschakeling opnieuw controleren?
Start twee subagenten parallel met spawn_agent. Gebruik allebei uitsluitend dit bericht. Doorzoek geen kennisbanken of websites.
Stuklijst S1 noemt D7/A. Wijziging S2 vervangt D7/A door D7/B. Goedkeuring S3 noemt alleen D7/A.
Agent A · Koppel oude en nieuwe artikelnummers aan elkaar. Markeer niet-opgehelderde koppelingen.
Agent B · Bepaal op welk artikelnummer en welke revisie elke goedkeuring betrekking heeft.
Wacht op beide. Koppel de resultaten via Artikel en revisie. Noem bewijzen en open vragen. Alleen lezen. Als delegatie niet mogelijk is, zeg dat dan. Antwoord uitsluitend in het Nederlands.
```

<figure><img src="../../.gitbook/assets/cb-workshop-nl-1.png" alt="Leverancierswissel · In de chat vóór het versturen"><figcaption><p>Leverancierswissel · In de chat vóór het versturen</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/cb-workshop-nl-13.png" alt="De eerste reactie was in het Engels. Na de vervolgvraag ‘Vertaal je volledige vorige antwoord naar het Nederlands’ gaf de chat dit overzicht. Alleen D7/A staat in de goedkeuring."><figcaption><p>De eerste reactie was in het Engels. Na de vervolgvraag ‘Vertaal je volledige vorige antwoord naar het Nederlands’ gaf de chat dit overzicht. Alleen D7/A staat in de goedkeuring.</p></figcaption></figure>

**Controleantwoord** · Voor D7/B ontbreekt de goedkeuring. De inkoop vraagt naar de nieuwe revisie voordat hij bestelt.

* Verantwoordelijk · Inkoop en kwaliteitsleiding
* Messpecificatie · Artikelen zonder passend bewijs

## 2. Onderhoud · Kennis vóór pensionering veiligstellen

Welke van de twee ogenschijnlijk gelijk uitziende pompen is omgebouwd?

**Documenten voor de praktijktest** · Overdrachtsprotocol, onderhoudsboek, reservelijst

**Opdracht om te kopiëren**

```text
Welke van de twee ogenschijnlijk gelijk uitziende pompen is omgebouwd?
Start twee subagenten parallel met spawn_agent. Gebruik allebei uitsluitend dit bericht. Doorzoek geen kennisbanken of websites.
Overdracht H1 noemt P7-12 en P7-13. Onderhoudsboek H2 vermeldt de ombouw van P7-13. Volgens H3 heeft alleen de omgebouwde pomp D8 nodig in plaats van D7.
Agent A · Zoek bijnamen en bijbehorende serienummers. Noem twijfelgevallen.
Agent B · Koppel aan elk serienummer de laatste gedocumenteerde ombouw en het passende reservenummer.
Wacht op beide. Koppel de resultaten via Serienummer. Noem bewijzen en open vragen. Alleen lezen. Als delegatie niet mogelijk is, zeg dat dan. Antwoord uitsluitend in het Nederlands.
```

<figure><img src="../../.gitbook/assets/cb-workshop-nl-2.png" alt="Kennis vóór pensionering veiligstellen · In de chat vóór het versturen"><figcaption><p>Kennis vóór pensionering veiligstellen · In de chat vóór het versturen</p></figcaption></figure>

**Controleantwoord** · P7-13 heeft D8 nodig. De vervanger controleert het serienummer aan het apparaat voordat hij het onderdeel bestelt.

* Verantwoordelijk · Shiftleiding
* Messpecificatie · Vraaggesprekken van de vervanger tot de juiste onderdeelkeuze

## 3. Verkoop · Aanbesteding

Welke post mogen we nog niet bindend aanbieden?

**Documenten voor de praktijktest** · Werkbeschrijving, productbladen, meerwerken

**Opdracht om te kopiëren**

```text
Welke post mogen we nog niet bindend aanbieden?
Start twee subagenten parallel met spawn_agent. Gebruik allebei uitsluitend dit bericht. Doorzoek geen kennisbanken of websites.
Post 14 vereist volgens T1 minstens 60 liter per minuut. Gegevensblad T2 toont 55 liter per minuut. Meerwerk T3 verandert alleen de kleur.
Agent A · Extraheer alle must-eisen met postnummer en eenheid.
Agent B · Zoek in de goedgekeurde productbladen de aangetoonde waarde en de eenheid.
Wacht op beide. Koppel de resultaten via Post en eenheid. Noem bewijzen en open vragen. Alleen lezen. Als delegatie niet mogelijk is, zeg dat dan. Antwoord uitsluitend in het Nederlands.
```

<figure><img src="../../.gitbook/assets/cb-workshop-nl-3.png" alt="Aanbesteding · In de chat vóór het versturen"><figcaption><p>Aanbesteding · In de chat vóór het versturen</p></figcaption></figure>

**Controleantwoord** · Voor post 14 ontbreekt 5 liter per minuut. Het verkoopteam vraagt naar een alternatief voordat het de prestatie toezegt.

* Verantwoordelijk · Verkoopleiding
* Messpecificatie · Open eisen vóór het indienen van de offerte

## 4. Service · Klacht

Heeft de nieuwe fout dezelfde oorzaak als de laatste?

**Documenten voor de praktijktest** · Stoormeldingen, release notes, inzetrapporten

**Opdracht om te kopiëren**

```text
Heeft de nieuwe fout dezelfde oorzaak als de laatste?
Start twee subagenten parallel met spawn_agent. Gebruik allebei uitsluitend dit bericht. Doorzoek geen kennisbanken of websites.
Melding F1 meldt E7 bij model M4 met versie 3.2. Rapport F2 beschrijft E7 bij M4 met versie 3.1 na een kabelbreuk. Een test voor 3.2 ontbreekt.
Agent A · Vergelijk symptomen, type en softwarestand. Behandel gelijkenissen als aanwijzingen.
Agent B · Controleer welke maatregelen bij precies deze stand zijn gedocumenteerd en of de fout terugkwam.
Wacht op beide. Koppel de resultaten via Type en versie. Noem bewijzen en open vragen. Alleen lezen. Als delegatie niet mogelijk is, zeg dat dan. Antwoord uitsluitend in het Nederlands.
```

<figure><img src="../../.gitbook/assets/cb-workshop-nl-4.png" alt="Klacht · In de chat vóór het versturen"><figcaption><p>Klacht · In de chat vóór het versturen</p></figcaption></figure>

**Controleantwoord** · De foutcode komt overeen. Voor de nieuwere versie is de oorzaak open. De service vraagt het testprotocol aan.

* Verantwoordelijk · Serviceleiding
* Messpecificatie · gevallen met aangetoonde oplossing bij het eerste gesprek

## 5. Advocatenkantoor · Een schikking voorbereiden

Welke bedragen zijn daadwerkelijk aangeboden?

**Documenten voor de praktijktest** · Advocatenbrief, concept, interne notitie uit precies één zaak

**Opdracht om te kopiëren**

```text
Welke bedragen zijn daadwerkelijk aangeboden?
Start twee subagenten parallel met spawn_agent. Gebruik allebei uitsluitend dit bericht. Doorzoek geen kennisbanken of websites.
Zaak L7 van 12 mei. Brief L1 biedt 8200 EUR aan voorbehouden aan instemming. Concept L2 noemt 9000 EUR. Interne notitie L3 noemt 9500 EUR.
Agent A · Vermeld alleen uitspraken van de wederpartij met bedrag, voorbehoud, datum en vindplaats.
Agent B · Koppel elk bedrag aan een bron. Houd het interne standpunt, het concept en de ontvangen brief uit elkaar.
Wacht op beide. Koppel de resultaten via Zaaknummer en documentstatus. Noem bewijzen en open vragen. Alleen lezen. Als delegatie niet mogelijk is, zeg dat dan. Antwoord uitsluitend in het Nederlands.
```

<figure><img src="../../.gitbook/assets/cb-workshop-nl-5.png" alt="Een schikking voorbereiden · In de chat vóór het versturen"><figcaption><p>Een schikking voorbereiden · In de chat vóór het versturen</p></figcaption></figure>

**Controleantwoord** · Alleen 8200 EUR komt uit de brief van de wederpartij. Het kantoor controleert het voorbehoud en houdt de interne grens uit het antwoord.

* Verantwoordelijk · Verantwoordelijke advocate of verantwoordelijke advocaat
* Messpecificatie · Onterecht als aanbod ingedeelde concepten

## 6. Vastgoed · Servicekosten controleren

Welke prestatie is tweemaal in rekening gebracht?

**Documenten voor de praktijktest** · Onderhoudscontract, portierrapporten, facturen

**Opdracht om te kopiëren**

```text
Welke prestatie is tweemaal in rekening gebracht?
Start twee subagenten parallel met spawn_agent. Gebruik allebei uitsluitend dit bericht. Doorzoek geen kennisbanken of websites.
Huis B in maart. Contract V1 bevat de aanrijdkosten voor onderhoud W4. Rapport V2 bevestigt W4. Factuur V3 rekent daarbovenop 85 EUR aanrijdkosten.
Agent A · Bepaal per object welke prestaties in de forfait zijn opgenomen.
Agent B · Koppel afgerekende meerwerkprestaties aan de inzetrapporten.
Wacht op beide. Koppel de resultaten via Object, periode en prestatie. Noem bewijzen en open vragen. Alleen lezen. Als delegatie niet mogelijk is, zeg dat dan. Antwoord uitsluitend in het Nederlands.
```

<figure><img src="../../.gitbook/assets/cb-workshop-nl-6.png" alt="Servicekosten controleren · In de chat vóór het versturen"><figcaption><p>Servicekosten controleren · In de chat vóór het versturen</p></figcaption></figure>

**Controleantwoord** · De beheerder vraagt de dienstverlener waarom er voor W4 nog 85 EUR in rekening is gebracht. Controleer de factuur voordat u het bedrag aanpast.

* Verantwoordelijk · Vastgoedbeheer
* Messpecificatie · Dubbel aangetekende posten voor navraag

## 7. Personeel · Nieuwe medewerkers inwerken

Waaraan ziet een nieuwe collega dat het standaardproces hier niet toereikend is?

**Documenten voor de praktijktest** · Gecontroleerde overdracht, werkvoorschrift, geanonimiseerde uitzonderingsgevallen

**Opdracht om te kopiëren**

```text
Waaraan ziet een nieuwe collega dat het standaardproces hier niet toereikend is?
Start twee subagenten parallel met spawn_agent. Gebruik allebei uitsluitend dit bericht. Doorzoek geen kennisbanken of websites.
Werkvoorschrift A1 staat extra verzending toe na adrescontrole. Overdracht A2 vereist overleg bij afwijkend leveradres. Casus A3 noemt een nieuw leveradres.
Agent A · Maak van het geldige werkvoorschrift de normale stappen.
Agent B · Zoek in de casusprotocollen de kenmerken die een vraag naar buiten toe hebben opgeroepen.
Wacht op beide. Koppel de resultaten via Processtap. Noem bewijzen en open vragen. Alleen lezen. Als delegatie niet mogelijk is, zeg dat dan. Antwoord uitsluitend in het Nederlands.
```

<figure><img src="../../.gitbook/assets/cb-workshop-nl-7.png" alt="Nieuwe medewerkers inwerken · In de chat vóór het versturen"><figcaption><p>Nieuwe medewerkers inwerken · In de chat vóór het versturen</p></figcaption></figure>

**Controleantwoord** · De nieuwe collega herkent de uitzondering en controleert het adres vóór verzending. De teamleiding vult de werkinstructie na controle aan.

* Verantwoordelijk · Teamleiding
* Messpecificatie · Correct herkende uitzonderingen in een blindtest

## 8. Bouw · Meerwerk controleren

Welke prestatie is ten opzichte van de bestede stand gewijzigd?

**Documenten voor de praktijktest** · Werkbeschrijving, wijzigingsopdracht, bouwdagboek

**Opdracht om te kopiëren**

```text
Welke prestatie is ten opzichte van de bestede stand gewijzigd?
Start twee subagenten parallel met spawn_agent. Gebruik allebei uitsluitend dit bericht. Doorzoek geen kennisbanken of websites.
Opdracht B8, post 6. Werkbeschrijving B1 noemt 40 m. Wijzigingsopdracht B2 verhoogt naar 45 m. Bouwdagboek B3 documenteert op 14 mei 48 m.
Agent A · Zet de oorspronkelijk bestelde hoeveelheden en de gewijzigde posten apart op een rij.
Agent B · Zoek de daadwerkelijk gedocumenteerde uitvoering met datum. Markeer ontbrekende bewijzen.
Wacht op beide. Koppel de resultaten via Opdracht en post. Noem bewijzen en open vragen. Alleen lezen. Als delegatie niet mogelijk is, zeg dat dan. Antwoord uitsluitend in het Nederlands.
```

<figure><img src="../../.gitbook/assets/cb-workshop-nl-8.png" alt="Meerwerk controleren · In de chat vóór het versturen"><figcaption><p>Meerwerk controleren · In de chat vóór het versturen</p></figcaption></figure>

**Controleantwoord** · De bouwleiding zoekt de opdracht voor de extra 3 m. Vergelijk met de gewijzigde 45 m en niet met de oorspronkelijke 40 m.

* Verantwoordelijk · Projectleiding
* Messpecificatie · Wijzigingen zonder toegewezen opdracht

## 9. Logistiek · Transportschade

Bij welke overdrachtslocatie is de eerste afwijking gedocumenteerd?

**Documenten voor de praktijktest** · Verpakkingslijst, vrachtbrief, goederenontvangstprotocol, beeldbeschrijvingen

**Opdracht om te kopiëren**

```text
Bij welke overdrachtslocatie is de eerste afwijking gedocumenteerd?
Start twee subagenten parallel met spawn_agent. Gebruik allebei uitsluitend dit bericht. Doorzoek geen kennisbanken of websites.
Zending S9. Verpakkingslijst P1 noemt om 08 uur 12 dozen. Vrachtbrief P2 noemt om 09 uur 12. Goederenontvangst P3 telt om 14 uur 11. Een tussencontrole ontbreekt.
Agent A · Maak per zendingnummer een tijdlijn met hoeveelheid en toestand.
Agent B · Controleer de eerste afwijking en som alle gaten in de overdrachtsketen op. Leid geen aansprakelijkheid af.
Wacht op beide. Koppel de resultaten via Zendingnummer en tijdstip. Noem bewijzen en open vragen. Alleen lezen. Als delegatie niet mogelijk is, zeg dat dan. Antwoord uitsluitend in het Nederlands.
```

<figure><img src="../../.gitbook/assets/cb-workshop-nl-9.png" alt="Transportschade · In de chat vóór het versturen"><figcaption><p>Transportschade · In de chat vóór het versturen</p></figcaption></figure>

**Controleantwoord** · Om 14 uur ontbreekt voor het eerst aantoonbaar één doos. De logistiek vraagt de overdrachtsbon aan. Het tijdstip van het verlies blijft open.

* Verantwoordelijk · klachtensteam
* Messpecificatie · Tijd tot het volledige bewijzenpakket

## 10. IT · Versiewissel

Welk werkvoorschrift moeten we na de update herzien?

**Documenten voor de praktijktest** · Release Notes, interne handleidingen, opgeschoonde supportzaken

**Opdracht om te kopiëren**

```text
Welk werkvoorschrift moeten we na de update herzien?
Start twee subagenten parallel met spawn_agent. Gebruik allebei uitsluitend dit bericht. Doorzoek geen kennisbanken of websites.
In versie R4 verandert de naam van de optie Nu verzenden in Direct verzenden volgens I1. Handleiding I2 gebruikt Nu verzenden in stap 3. Ticket I3 verwijst naar stap 3.
Agent A · Zet gewijzigde instellingen op een rij met de oude en de nieuwe benaming.
Agent B · Zoek handleidingen en zaken met de oude benamingen. Noem elke geraakte stap.
Wacht op beide. Koppel de resultaten via Versie en instelling. Noem bewijzen en open vragen. Alleen lezen. Als delegatie niet mogelijk is, zeg dat dan. Antwoord uitsluitend in het Nederlands.
```

<figure><img src="../../.gitbook/assets/cb-workshop-nl-10.png" alt="Versiewissel · In de chat vóór het versturen"><figcaption><p>Versiewissel · In de chat vóór het versturen</p></figcaption></figure>

**Controleantwoord** · De redactie past stap 3 aan en controleert de verwijzing in de supportmelding. Een nieuwe medewerker probeert de optie te vinden.

* Verantwoordelijk · Productverantwoordelijken
* Messpecificatie · Verouderde stappen na de update

## 11. Kwaliteit · Terugkerende afwijking

Is de corrigerende actie bij de volgende lot gecontroleerd?

**Documenten voor de praktijktest** · Controleprotocollen, maatregelenlijst, vervolgrapport

**Opdracht om te kopiëren**

```text
Is de corrigerende actie bij de volgende lot gecontroleerd?
Start twee subagenten parallel met spawn_agent. Gebruik allebei uitsluitend dit bericht. Doorzoek geen kennisbanken of websites.
Lot Q8, maatregel M2. Rapport Q1 vereist vóór 15 juni een filtervervanging. Q2 meldt op 12 juni afgehandeld. Voor volglot Q9 ontbreekt in Q3 een meetwaarde.
Agent A · Bepaal per afwijking de afgesproken maatregel en de doeldatum.
Agent B · Zoek in het vervolgrapport het effectiviteitsbewijs. Een afsluitvermelding alleen is niet voldoende.
Wacht op beide. Koppel de resultaten via Lot en maatregel-ID. Noem bewijzen en open vragen. Alleen lezen. Als delegatie niet mogelijk is, zeg dat dan. Antwoord uitsluitend in het Nederlands.
```

<figure><img src="../../.gitbook/assets/cb-workshop-nl-11.png" alt="Terugkerende afwijking · In de chat vóór het versturen"><figcaption><p>Terugkerende afwijking · In de chat vóór het versturen</p></figcaption></figure>

**Controleantwoord** · De filtervervanging is gedocumenteerd. De kwaliteitszorg vraagt voor Q9 de meetwaarde aan voordat ze de effectiviteit bevestigt.

* Verantwoordelijk · Kwaliteitsleiding
* Messpecificatie · Maatregelen zonder gedocumenteerde navraag

## 12. Klantendienst · Contractverlenging

Welke toezeggingen uit het laatste gesprek zijn nog open?

**Documenten voor de praktijktest** · Gespreksverslag, contract, meerwerk, prestatierapport

**Opdracht om te kopiëren**

```text
Welke toezeggingen uit het laatste gesprek zijn nog open?
Start twee subagenten parallel met spawn_agent. Gebruik allebei uitsluitend dit bericht. Doorzoek geen kennisbanken of websites.
Klant K4. Verslag K1 noemt de wens naar dagelijkse support. Meerwerk K2 bevestigt wekelijkse rapporten. Prestatiebewijs K3 bevat alleen de maandelijkse rapportage.
Agent A · Onderscheid klantwens, mondelinge uitspraak en schriftelijk bevestigde toezegging.
Agent B · Controleer waarvoor er een prestatiebewijs is bij de schriftelijke toezeggingen.
Wacht op beide. Koppel de resultaten via Klantidentificatie en prestatie. Noem bewijzen en open vragen. Alleen lezen. Als delegatie niet mogelijk is, zeg dat dan. Antwoord uitsluitend in het Nederlands.
```

<figure><img src="../../.gitbook/assets/cb-workshop-nl-12.png" alt="Contractverlenging · In de chat vóór het versturen"><figcaption><p>Contractverlenging · In de chat vóór het versturen</p></figcaption></figure>

**Controleantwoord** · De klantendienstmedewerker vraagt naar de weekrapporten. Voor dagelijkse support is hier alleen een wens.

* Verantwoordelijk · Klantverantwoordelijken
* Messpecificatie · Toezeggingen met onduidelijke status

## Van het voorbeeld naar de eigen proef

Maak een eigen kennisbank voor de test. Neem alleen goedgekeurde documenten op. Vervang in de opdracht de verzonnen gegevens door een verwijzing naar deze collectie. Laat bij elk resultaat de bestand en de vindplaats noemen.

Verwijder in een testkopie één bewijs. Wordt de lacun opgemerkt? Vergelijk ook een geval met tegenstrijdige gegevens. Laat een tweede persoon de uitspraken aan de originalen controleren.

Meet de minuten per geval vóór en na de test, inclusief broncontrole en nabewerking. Bij 24 gevallen per maand en 15 in plaats van 20 minuten per geval bespaart het team 120 minuten. Dat is een rekenvoorbeeld. Noteer ook over het hoofd geziene uitzonderingen en valse alarmen.

[Zo werkt de samenwerking van de agenten](multi-agent.md) · [Kennisbank met voorbeeldbestanden instellen](knowledge-transfer.md)
