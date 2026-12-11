# Afstemming van maateenheden instellen

Met **Unit of measure reconcile** kan Company Brain voor één factuur uitleggen waarom hoeveelheid, eenheid of prijs niet overeenkomen met de inkooporder, de goederenontvangst of de vrachtbrief. Het vergelijkt de vier documenten regel voor regel, rekent ze om naar een basiseenheid en noemt de omrekeningsfactor met zijn bron. Deze pagina is bedoeld voor **beheerders**. Uw gebruikers vinden de voorbeeldvragen onder [Verschillen in maateenheden in de chat laten toelichten](uom-reconcile.md).

De functie is een schakelaar **per organisatie** en staat **standaard uit**. Ze leest alleen; ze wijzigt geen documenten, eenheden of factoren.

{% hint style="info" %}
Hoe de functie zich gedraagt met uw documenten en in uw omgeving, valt buiten deze pagina. De voorbeelden op de gebruikerspagina zijn verzonnen demodocumenten waarvan de waarden in de geautomatiseerde tests van de functie zijn herberekend.
{% endhint %}

## Inschakelen

1. Open **Company Brain** → **Settings** en kies het tabblad **Organisation**. Alleen beheerders zien dit tabblad.
2. Scrol naar **Functions**.
3. Schakel **Unit of measure reconcile** in.

De instelling geldt voor de hele organisatie. In de Duitse interface heet de schakelaar **Mengeneinheiten-Abgleich**; de naam in de Nederlandse interface is niet gecontroleerd.

## Voorwaarden

De assistent kan alleen vergelijken wat in DocBits bestaat.

* **Factuur.** De factuur staat in DocBits met zijn geëxtraheerde regeltabel (artikelnummer, hoeveelheid, eenheid, eenheidsprijs, nettobedrag).
* **Inkooporder.** De inkooporder is beschikbaar in DocBits, bijvoorbeeld via de ERP-synchronisatie of een import. De factuur moet het inkoopordernummer vermelden, of de ERP-factuur moet het bevatten.
* **Goederenontvangst en vrachtbrief.** Goederenontvangsten en vrachtbriefgegevens zijn beschikbaar in DocBits, bijvoorbeeld via de ERP-synchronisatie of een import. Zonder goederenontvangst toont de assistent een lacune en werkt hij met de basiseenheid van de artikelstamgegevens, als die er is.
* **Artikelstamgegevens met basiseenheid en factor.** De inkooporderregel bevat de basiseenheid en de omrekeningsfactor van het artikel. Dit is de meest vertrouwde bron voor een factor. Zonder deze bron leidt de assistent een factor af uit de levering of gebruikt hij de standaardtabel voor gewicht en volume.
* **Toleranties in het documenttype INVOICE.** Wilt u eigen toleranties voor hoeveelheid en eenheidsprijs, configureer ze dan in de PO-matchinginstellingen van het documenttype **INVOICE** en activeer de tolerantie daar. Zonder geconfigureerde tolerantie geldt de standaard.

## Wat u vóór en na het inschakelen controleert

1. **Kwaliteit van de stamgegevens.** Een ontbrekende factor leidt tot **"factor not determinable"** en een factor die alleen uit de goederenontvangst is afgeleid tot **"not verifiable"**. Controleer de basiseenheid en de factor voor de artikelen waarnaar uw gebruikers vragen. Een factor die in strijd is met de standaardtabel (bijvoorbeeld 1 gal = 4,54609 l) wordt gemeld als **factorconflict** en er wordt niets mee vergeleken.
2. **Toleranties.** Controleer welke toleranties in uw organisatie gelden. De assistent leest ze zoals de matching met de inkooporder: tolerantie van het artikel, daarna de instelling van het documenttype INVOICE (alleen als de tolerantie daar is geactiveerd), en voor het totaal de totaaltolerantie van het documenttype of de afrondingsinstellingen. Is niets hiervan geconfigureerd, dan geldt de **standaard** van 0,1 procent voor hoeveelheid en eenheidsprijs en 2,00 voor het totaal. Het antwoord markeert dit als **"Standard"**.
3. **Test met één bekende factuur.** Vraag in **Chat** met de agent **Smart Reasoning** naar een factuur waarvan u de inkooporder, de goederenontvangst en de vrachtbrief kent. Vergelijk hoeveelheid, eenheid, factor en de bron daarvan met de documenten in DocBits.
4. **Test een kloppende factuur.** Een factuur zonder verschillen moet geen afwijking tonen.
5. **Test als gebruiker van een andere suborganisatie.** De factuur mag niet worden gevonden.

## Wie welke facturen ziet

De functie volgt de **weergave van suborganisaties van de gebruiker die de vraag stelt**. Facturen van andere suborganisaties worden niet gevonden: de assistent antwoordt dat hij geen factuur heeft gevonden en geeft geen aanwijzing of de factuur bestaat. Inkooporders, goederenontvangsten en vrachtbrieven worden gelezen binnen de organisatie en de suborganisatie van de factuur. Een gebruiker die "no invoice found" meldt voor een factuur die wel bestaat, werkt dus vaak in een andere suborganisatie.

## Gegevensbescherming

* De assistent werkt met de gegevens van **uw organisatie** en alleen voor de facturen die de vragende gebruiker mag zien.
* De functie **leest alleen**. Ze schrijft niets naar DocBits of naar uw ERP.
* Tekst uit documenten wordt teruggebracht tot **codes**, bijvoorbeeld artikelnummers, eenheden en documentnummers. Vrije tekst zoals omschrijvingen, opmerkingen en namen wordt niet doorgegeven.
* Het antwoord noemt document-ID's als bronnen. Wie het antwoord ziet, ziet deze ID's.

## Beperkingen van deze fase

* **Eén factuur per vraag.** Een analyse over veel facturen bestaat niet.
* **Alleen facturen.** Voor andere documenttypen, bijvoorbeeld pakbonnen, vindt de functie geen beginpunt.
* **Maximaal 50 factuurregels en 5 inkooporders per vraag.** Het antwoord toont wat is weggelaten ("gaps").
* **Deelleveringen, deelfacturen en creditnota's** worden niet als afwijking beoordeeld. Regels met een negatieve hoeveelheid of een negatief bedrag worden niet vergeleken.
* **Valuta.** Verschilt de valuta van de factuur van die van de inkooporder of is zij onbekend, dan zijn prijs en totaal niet vergelijkbaar.
* **Dubbelzinnige getallen** zoals "12,500" worden niet geraden en niet vergeleken.
* **Geen onderhoud van factoren.** De functie wijzigt geen factoren, eenheden of toleranties. Voorstellen voor correcties maken geen deel uit van deze functie.
* **De matchreden** komt uit het logboek van de matching met de inkooporder. Heeft DocBits voor een regel niets vastgelegd, dan zegt het antwoord "not logged".

Zie ook: [Verschillen in maateenheden in de chat laten toelichten](uom-reconcile.md), [Taken en waar u ze vindt](tasks-and-where-to-find-them.md) en [Wat het wel en niet kan](what-it-can-and-cannot-do.md).
