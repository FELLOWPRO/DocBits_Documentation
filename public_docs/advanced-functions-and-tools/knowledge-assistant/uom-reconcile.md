# Verschillen in maateenheden in de chat laten toelichten

Komen hoeveelheid, eenheid of prijs op een factuur niet overeen met de inkooporder, de goederenontvangst of de vrachtbrief, dan kan Company Brain u vertellen **waarom**. U vraagt naar één factuur. De assistent vergelijkt factuur, inkooporder, goederenontvangst en vrachtbrief regel voor regel, rekent alles om naar één basiseenheid en noemt de omrekeningsfactor en waar die vandaan komt. Zonder deze functie zou u zelf twee of drie plekken moeten controleren.

{% hint style="info" %}
Deze functie is optioneel en staat **standaard uit**. Een beheerder schakelt haar per organisatie in (zie [Afstemming van maateenheden instellen](uom-reconcile-setup.md)). Vergelijkt de assistent de documenten niet, vraag uw beheerder dan of **Unit of measure reconcile** is ingeschakeld.
{% endhint %}

{% hint style="info" %}
De voorbeelden op deze pagina gebruiken **verzonnen demodocumenten**. De waarden zijn herberekend in de geautomatiseerde tests van de functie. Hoe de functie zich gedraagt met uw documenten en in uw omgeving, valt buiten deze pagina.
{% endhint %}

## Wat u krijgt

Voor één factuur vergelijkt de assistent voor elke factuurregel de **hoeveelheid, de eenheid, de prijs per eenheid en het totaal** over deze documenten:

1. **Factuur**
2. **Inkooporder**
3. **Goederenontvangst**
4. **Vrachtbrief**

Hij rekent elk document om naar een **basiseenheid** en noemt de **omrekeningsfactor** met zijn **bron**. Hij noemt ook de **tolerantie** die hij heeft toegepast en de **document-ID's** die hij als bron heeft gebruikt.

De assistent kan deze soorten afwijkingen melden:

| Afwijking | Betekenis |
| --- | --- |
| Eenheid | De documenten gebruiken verschillende eenheden, bijvoorbeeld dozen tegenover stuks. |
| Verpakkingsgrootte | Dezelfde eenheid bevat een andere hoeveelheid, bijvoorbeeld een doos van 40 lb op de order en een doos van 50 lb bij de levering. |
| Hoeveelheid | De hoeveelheid verschilt na omrekening, buiten de tolerantie. |
| Prijs per eenheid | De prijs per basiseenheid verschilt buiten de tolerantie. Een andere prijs per doos met dezelfde prijs per basiseenheid is **geen** prijsafwijking. |
| Bedrag | Het totaal verschilt hoewel hoeveelheid en prijs per eenheid overeenkomen. |
| Factorconflict | De voor het artikel opgeslagen factor is in strijd met de standaardtabel, bijvoorbeeld een Britse gallon tegenover de Amerikaanse gallon. Met deze factor wordt niets vergeleken en de assistent zegt dat ook. |

Waar DocBits ze heeft, bevat het antwoord ook:

* de **matchreden** die DocBits voor de regel heeft vastgelegd bij de matching met de inkooporder, of "not logged" als die er niet is,
* de **leveringshistorie** van de leverancier voor het artikel, zodat een wijziging van de verpakkingsgrootte zichtbaar wordt.

## Hoe u het vraagt

1. Open **Company Brain** → **Chat**.
2. Kies onder het invoerveld de agent **Smart Reasoning**. Zie [De juiste agent kiezen](choose-the-right-agent.md).
3. Vraag naar één factuur en geef het **factuurnummer**, de **bestandsnaam** of de **document-ID**.

Voorbeelden van vragen:

* "Waarom komen de hoeveelheden van factuur FB-INV-1001B niet overeen?"
* "Waarom komt factuur FB-INV-1002 niet overeen met de goederenontvangst?"
* "Factuur FB-INV-1007B is mislukt. Heeft de leverancier de kartongrootte gewijzigd ten opzichte van eerdere leveringen?"
* "Waarom is de prijs op factuur FB-INV-1008 gemarkeerd?"

De assistent heeft **één factuur** nodig. Passen meerdere facturen bij uw gegevens, dan noemt hij ze en vraagt hij welke u bedoelt. Een vraag over veel facturen tegelijk wordt door deze functie niet beantwoord. Zie [Beperkingen](#beperkingen).

## Het antwoord lezen

Een antwoord heeft elke keer dezelfde bouwstenen. De formulering verschilt per geval.

* **Documenten per regel.** Hoeveelheid, eenheid, prijs per eenheid en totaal van elk document, met de document-ID.
* **Basiseenheid en factor.** Elke hoeveelheid wordt omgerekend naar de basiseenheid getoond. De assistent noemt de factor en zijn bron (zie [Waar de factor vandaan komt](#waar-de-factor-vandaan-komt)).
* **Soort afwijking.** Eén of meer van de soorten uit de bovenstaande tabel, of geen afwijking.
* **Tolerantie.** De waarde, of het een percentage of een absolute waarde is, en waar die vandaan komt.
* **Oordeel.** Per regel: geen afwijking, binnen de tolerantie (alleen de eenheden verschillen, of de rest is afronding), afwijking, of niet te verifiëren.
* **Bronnen.** De ID's van de documenten die de assistent heeft gebruikt.

### Waar de factor vandaan komt

| Bron | Betekenis |
| --- | --- |
| Artikelstamgegevens | De basiseenheid en factor die voor het artikel op de inkooporderregel zijn opgeslagen. |
| Vrachtbrief | Afgeleid uit de vrachtbrief, bijvoorbeeld nettohoeveelheid per stuk. De assistent markeert dit als **afgeleid**. |
| Goederenontvangst | Afgeleid uit de goederenontvangst. De assistent markeert dit als **afgeleid**. |
| Standaardomrekening | Een vaste tabel voor gewicht (lb, kg, oz, g) en volume (gal, l, ml). |

De volgorde waarin de assistent de bronnen vertrouwt:

* Voor de **inkooporderregel**: artikelstamgegevens, dan de standaardtabel, dan de levering.
* Voor **factuur, goederenontvangst en vrachtbrief**: vrachtbrief, dan artikelstamgegevens, dan de standaardtabel.

Een factor die **alleen uit de goederenontvangst** is afgeleid, kan diezelfde goederenontvangst niet bevestigen. De assistent zegt dan **"not verifiable"** voor deze vergelijking en noemt haar niet correct. Is er helemaal geen factor bekend, dan ziet u **"factor not determinable"**. De assistent raadt nooit een factor.

### Tolerantie

De assistent leest de toleranties uit DocBits, op dezelfde manier als de matching met de inkooporder:

* **Hoeveelheid en eenheidsprijs:** de tolerantie van het artikel, anders de instelling van het documenttype **INVOICE**. De instelling van het documenttype telt alleen mee als de tolerantie daar is geactiveerd.
* **Totaal:** de totaaltolerantie van het documenttype INVOICE, anders de afrondingsinstellingen van de organisatie.

Heeft uw organisatie niets hiervan geconfigureerd, dan gebruikt de assistent een **standaard** van 0,1 procent voor hoeveelheid en eenheidsprijs en 2,00 voor het totaal, en markeert dat in het antwoord als **"Standard"**. Het antwoord noemt de waarde, de eenheid en de bron.

## Voorbeelden

De waarden komen uit verzonnen demodocumenten. Alle bedragen zijn in USD.

### Voorbeeld 1: verpakkingsgrootte, doos van 40 lb tegenover doos van 50 lb

Factuur FB-INV-1001B: 80 dozen (CS) à 97,50. Inkooporder FB-PO-1001B: 100 CS à 78,00. De artikelstamgegevens zeggen 1 CS = 40 lb. De leverancier leverde dozen van 50 lb.

| Document | Hoeveelheid | Prijs per eenheid | Totaal | Factor | Basishoeveelheid |
| --- | ---: | ---: | ---: | --- | ---: |
| Factuur FB-INV-1001B | 80 CS | 97,50 | 7.800,00 | 50 lb per CS, vrachtbrief (afgeleid) | 4.000 lb |
| Inkooporder FB-PO-1001B | 100 CS | 78,00 | 7.800,00 | 40 lb per CS, artikelstamgegevens | 4.000 lb |
| Goederenontvangst FB-GR-1001B | 4.000 lb | | | basiseenheid | 4.000 lb |
| Vrachtbrief FB-BOL-1001B | 80 dozen, netto 4.000 lb | | | | 4.000 lb |

* Soorten afwijking: **Eenheid** en **Verpakkingsgrootte** ("40 lb in de artikelstamgegevens, 50 lb volgens de vrachtbrief").
* De prijs per lb is 1,95 op de factuur en op de order. Dit is **geen prijsafwijking**.
* De assistent toont ook wat de factor uit de artikelstamgegevens zou opleveren: 80 x 40 lb = 3.200 lb.
* Oordeel: **afwijking** (verpakkingsgrootte).

### Voorbeeld 2: dozen tegenover stuks, factor alleen uit de goederenontvangst

Factuur FB-INV-1002: 50 CS à 42,00, totaal 2.100,00. De goederenontvangst FB-GR-1002 boekt 300 stuks (EA). De vrachtbrief noemt 50 dozen. In de artikelstamgegevens is geen factor opgeslagen.

* De assistent leidt 1 CS = 6 EA af uit de levering en markeert dat als **afgeleid**: 50 CS = 300 EA, 42,00 per CS = 7,00 per EA.
* Soort afwijking: **Eenheid**.
* Omdat de factor alleen uit de goederenontvangst komt, kan hij de goederenontvangst niet bevestigen. Het oordeel is **niet te verifiëren**.
* Een beheerder kan basiseenheid en factor in de artikelstamgegevens onderhouden, zodat de factor niet uit de levering hoeft te worden afgeleid. Zie [Afstemming van maateenheden instellen](uom-reconcile-setup.md).

### Voorbeeld 3: kilogram tegenover pond, afronding

Factuur FB-INV-1003: 1.200 kg à 5,80, totaal 6.960,00. Inkooporder FB-PO-1003: 2.646 lb à 2,63, totaal 6.958,98. Goederenontvangst FB-GR-1003: 2.645 lb.

* Bron van de factor: **standaardomrekening** (niet afgeleid). 1.200 kg = 2.645,55 lb.
* Prijs per lb: 2,63 op de factuur (5,80 per kg) en 2,63 op de order.
* Het totaal verschilt 1,02. Met de standaardtolerantie van 2,00 valt dit binnen de tolerantie.
* Soort afwijking: **Eenheid**. Oordeel: **binnen de tolerantie**. Ook de hoeveelheidsvergelijkingen vallen alle binnen de tolerantie.

### Voorbeeld 4: de leverancier heeft de verpakkingsgrootte gewijzigd

Factuur FB-INV-1007B: 120 dozen (CTN) à 60,00. Inkooporder: 100 CTN à 72,00, artikelstamgegevens 1 CTN = 30 lb. Goederenontvangst FB-GR-1007B: 3.000 lb. Een eerdere levering van dezelfde leverancier, FB-GR-1007A, had kartons van 30 lb.

* De prijs per lb is 2,40 op de factuur en op de order.
* Soorten afwijking: **Eenheid** en **Verpakkingsgrootte**.
* Uit de leveringshistorie voegt de assistent toe: "eerdere levering FB-GR-1007A: 1 CTN = 30 lb, nu 25 lb".
* Oordeel: **afwijking** (verpakkingsgrootte). Het gewicht en de prijs per lb zijn gelijk; alleen de kartongrootte is gewijzigd.

## Wat "not logged" en "not verifiable" betekenen

* **not logged:** DocBits heeft voor deze regel geen vermelding van de reden van de matching met de inkooporder. De assistent raadt geen reden.
* **not verifiable:** een document kon niet worden omgerekend of vergeleken, bijvoorbeeld omdat de factor alleen uit dezelfde goederenontvangst komt, de valuta verschilt of een factor ontbreekt. Het betekent **niet** dat de regel in orde is.

## Waarom "no invoice found" verschijnt

U ziet alleen facturen van **uw eigen weergave**. Werkt uw gebruiker in een suborganisatie, dan worden facturen van andere suborganisaties **niet gevonden**. De assistent antwoordt dan dat hij geen factuur heeft gevonden en zegt niet of de factuur elders bestaat. Verwacht u dat de factuur bestaat, controleer dan het factuurnummer en vraag uw beheerder in welke organisatie u werkt.

## Beperkingen

* **Lezen, niet wijzigen.** De assistent legt uit. Hij wijzigt geen omrekeningsfactoren, eenheden of documenten. Een voorstel voor een correctie maakt geen deel uit van deze functie.
* **Eén factuur per vraag.** De functie werkt voor facturen. Voor andere documenttypen vindt zij geen beginpunt.
* **Maximaal 50 factuurregels en 5 inkooporders per vraag.** Heeft een factuur er meer, dan zegt het antwoord dat ("gaps") en vergelijkt het alleen de eerste.
* **Deelleveringen, deelfacturen en creditnota's worden niet als afwijking beoordeeld.** Een hoeveelheid onder de order of de levering wordt niet als afwijking gemeld. Regels met een negatieve hoeveelheid of een negatief bedrag (creditnota, terugboeking) worden niet vergeleken.
* **Valuta.** De valuta van de factuur wordt vergeleken met die van de inkooporder. Verschilt zij of is zij onbekend, dan zijn prijs en totaal **niet vergelijkbaar**.
* **Geen getallen raden.** Een getal dat op twee manieren gelezen kan worden, zoals "12,500", wordt niet vergeleken.
* **Gegevens moeten in DocBits bestaan.** Inkooporder, goederenontvangst en vrachtbrief moeten in DocBits beschikbaar zijn, bijvoorbeeld via de ERP-synchronisatie. Ontbreekt een document, dan toont het antwoord dat als lacune.

## Meldingen die u kunt zien

| Melding | Wat het betekent | Wat u doet |
| --- | --- | --- |
| no invoice found | Er bestaat in uw weergave geen factuur met dit nummer, deze bestandsnaam of ID, of de factuur hoort bij een andere suborganisatie. | Controleer het nummer of de ID. Vraag uw beheerder in welke organisatie u werkt. |
| several invoices match | Meer dan één factuur past bij uw gegevens. | Zeg welke u bedoelt, bijvoorbeeld met de document-ID. |
| factor not determinable | Voor een eenheid is geen omrekeningsfactor bekend. | Vraag uw beheerder basiseenheid en factor in de artikelstamgegevens te onderhouden. |
| not verifiable | De vergelijking kan niet betrouwbaar worden gemaakt. | Lees de reden in het antwoord, bijvoorbeeld "factor derived from the same goods receipt". |
| not logged | DocBits heeft voor deze regel geen vastgelegde matchreden. | Niets nodig. |
| Standard (tolerance) | Er is geen tolerantie van uw organisatie gevonden; de standaardwaarden gelden. | Vraag uw beheerder of een tolerantie moet worden geconfigureerd. |

Zie ook: [Taken en waar u ze vindt](tasks-and-where-to-find-them.md), [De juiste agent kiezen](choose-the-right-agent.md), [Verwerkingstijden van facturen in de chat laten toelichten](invoice-processing-times.md) en [Wat het wel en niet kan](what-it-can-and-cannot-do.md).
