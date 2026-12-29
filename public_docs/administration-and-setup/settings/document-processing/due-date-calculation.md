# Vervaldatumberekening

<figure><img src="../../../.gitbook/assets/due-date-calculation-overview-20261207-nl.png" alt="Pagina Berekening van de vervaldatum met de kaart Berekening van de vervaldatum van de factuur, de weekendconventie, het AP-toewijzingscodeveld en de twee overschrijvingskaarten"><figcaption><p>De pagina Berekening van de vervaldatum</p></figcaption></figure>

De pagina **Berekening van de vervaldatum** (**Instellingen → Documentverwerking → Berekening van de vervaldatum**) bepaalt hoe DocBits de vervaldatum van een factuur, de vervaldatum van de bijbehorende kortingsregeling voor vroege betaling (*Skonto*, een prijsverlaging bij vroege betaling) en de AP-toewijzingscode vaststelt.

**Hoe de berekening werkt**

* DocBits berekent de **factuurvervaldatum** uit de factuurdatum en de betalingsvoorwaarde die in uw leveranciersstamgegevens voor de gevonden leverancier is opgeslagen. De betalingsvoorwaarde wordt niet van de factuur zelf gelezen. Heeft de leverancier bijvoorbeeld de voorwaarde `N30` (netto 30 dagen), dan ligt de vervaldatum 30 dagen na de factuurdatum.
* De **kortingsvervaldatum** wordt berekend uit de factuurdatum en de kortingsvoorwaarde die op de factuur staat. Vermeldt de factuur er geen, dan valt DocBits terug op de voorwaarde van de leverancier.
* De **AP-opdrachtcode** wordt overgenomen uit een aangepast veld van het leveranciersstamrecord (zie hieronder).
* De berekening wordt pas uitgevoerd nadat DocBits een leverancier heeft gevonden en wanneer de factuur een factuurdatum heeft. Zonder gevonden leverancier of factuurdatum wordt niets berekend.
* Bevat een van deze velden al een waarde, dan overschrijft een (her)berekening die.
* De weekendinstelling hieronder wordt als laatste toegepast, zowel op de factuurvervaldatum als op de kortingsvervaldatum.

De pagina bestaat uit de kaart **Berekening van de vervaldatum van de factuur**, de twee koppelingskaarten **Kortingstermijn wordt overschreven** en **Betalingstermijn wordt overschreven**, en een overzicht van de ondersteunde formaten. Klik op een kolomkop in een tabel om te sorteren. Elke kaart kan met de pijl worden samengevouwen.

{% hint style="info" %}
Niet alles op deze pagina wordt met de knop **Opslaan** opgeslagen. **Opslaan** bewaart de weekendconventie en het veld voor de AP-toewijzingscode. **Berekende velden weergeven** en de koppelingstabellen worden direct opgeslagen wanneer u ze gebruikt.
{% endhint %}

## Berekening van de vervaldatum van de factuur

### Berekende velden weergeven

Schakel **Berekende velden weergeven** in zodat de berekende factuurvelden (vervaldatum, kortingsvervaldatum, betalingsvoorwaarden en AP-toewijzingscode) verschijnen in de Veldinstellingen en als variabelen in Snel zoeken en e-mailsjablonen. Aangepaste documenttypen worden nooit beïnvloed.

* **Standaard:** uit.
* **Effect:** de schakelaar wordt direct opgeslagen, zonder **Opslaan**. Hij bepaalt alleen de zichtbaarheid. DocBits berekent de velden in elk geval, dus uitschakelen stopt de berekening niet.
* **Wanneer inschakelen:** wanneer u deze velden op het document wilt tonen, erop wilt zoeken of ze in e-mailsjablonen wilt gebruiken.

### Afhandeling in het weekend

Kies de **Afhandeling in het weekend** om te bepalen hoe een vervaldatum die op een zaterdag of zondag valt, wordt aangepast. Dit geldt **zowel** voor de factuurvervaldatum als voor de kortingsvervaldatum. De standaardwaarde is **Geen**. Gebruik **Opslaan** om de keuze op te slaan.

| Conventie | Effect |
|-----------|--------|
| **Geen** (standaard) | Kalenderdatum behouden (geen aanpassing). |
| **Volgend** | Za/zo verplaatsen naar de volgende maandag. |
| **Voorafgaand** | Za/zo verplaatsen naar de vorige vrijdag. |
| **Dichtstbijzijnde bezorging** | Zaterdag → vrijdag, zondag → maandag. |
| **Gewijzigd na** | Volgende maandag, tenzij die in de volgende maand valt; dan de vorige vrijdag. |

<figure><img src="../../../.gitbook/assets/due-date-weekend-convention-20261207-nl.png" alt="Lijst Weekendconventie met de vijf opties voor de weekendconventie"><figcaption><p>De opties van de Weekendconventie</p></figcaption></figure>

Kies de conventie die bij uw betaalrun of uw contracten past. Een datum naar voren halen (**Voorafgaand**) betekent betalen vóór de contractuele datum, terwijl een datum naar achteren schuiven (**Volgend**) kan betekenen dat u na die datum betaalt en een kortingstermijn mist.

### AP-opdrachtcode

Selecteer het **AP-toewijzingscodeveld** (Custom Field 1 tot 10, standaard **Custom Field 2**). DocBits kopieert de waarde van dit aangepaste veld uit het stamrecord van de gevonden leverancier ongewijzigd naar de AP-toewijzingscode van de factuur. De code kan vervolgens worden gebruikt om facturen automatisch te routeren, bijvoorbeeld naar verschillende goedkeurders of AP-groepen. Gebruik **Opslaan** om de keuze op te slaan.

Wijzigt u het veld, zorg dan dat de leveranciersstamgegevens de routeringswaarde in dat veld bevatten; anders blijft de code leeg of wordt een verkeerde waarde overgenomen.

## Kortingstermijn wordt overschreven

Gebruik **Kortingstermijn wordt overschreven** om uw eigen betekenis voor een kortingscode te definiëren. Voer de kortingscode in zoals die op de factuur staat, of een voorvoegsel ervan (bijvoorbeeld `143`). De koppeling bepaalt het percentage en het aantal dagen voor de langste overeenkomende vermelding, zodat een vermelding voor de volledige code voorrang heeft op een vermelding voor een korter voorvoegsel. Laat **Percentage** of **DAGEN** leeg om voor dat onderdeel de standaardlezing te behouden (zie Ondersteunde formaten).

<figure><img src="../../../.gitbook/assets/due-date-discount-overwrites-20261207-nl.png" alt="Kaart Kortingstermijn wordt overschreven met een tabel van voorvoegsels, percentages en dagen"><figcaption><p>De kaart Kortingstermijn wordt overschreven</p></figcaption></figure>

Klik op **Kaart toevoegen** om een rij met de volgende velden toe te voegen:

| Veld | Regel |
|------|-------|
| **Voorvoegsel** | Verplicht, maximaal 10 tekens. |
| **Percentage** | 0 tot 100. |
| **DAGEN** | 0 tot 365. |

<figure><img src="../../../.gitbook/assets/due-date-add-discount-dialog-20261207-nl.png" alt="Dialoog Voeg korting toe (overschrijf) met de velden Voorvoegsel, Percentage en DAGEN"><figcaption><p>De dialoog Voeg korting toe (overschrijf)</p></figcaption></figure>

De tabel toont de kolommen **Voorvoegsel**, **Percentage**, **DAGEN** en **Acties**. Een percentage of aantal dagen van 0 of lager betekent geen korting.

* **Toevoegen:** een toegevoegde koppeling werkt direct.
* **Wijzigen:** er is geen bewerkactie. Klik op **Kaart toevoegen** en voer hetzelfde voorvoegsel opnieuw in: de bestaande rij wordt overschreven.
* **Verwijderen:** open het rijmenu (⋮) en kies **Verwijderen**, bevestig daarna.

<figure><img src="../../../.gitbook/assets/due-date-row-menu-delete-20261207-nl.png" alt="Rijmenu van een kortingskoppeling met alleen de optie Verwijderen"><figcaption><p>Het rijmenu bevat alleen Verwijderen</p></figcaption></figure>

Koppelingen gelden alleen voor uw organisatie.

## Betalingstermijn wordt overschreven

<figure><img src="../../../.gitbook/assets/due-date-payment-overwrites-20261207-nl.png" alt="Kaart Betalingstermijn wordt overschreven met een tabel van codes, termtypes, dagen en beschrijvingen"><figcaption><p>De kaart Betalingstermijn wordt overschreven</p></figcaption></figure>

Gebruik **Betalingstermijn wordt overschreven** om uw eigen betekenis voor een betalingsvoorwaardecode te definiëren, bijvoorbeeld een code die specifiek is voor één leverancier of uw ERP. DocBits controleert deze koppelingen eerst, vóór de standaardlezing van een code. Klik op **Kaart toevoegen** om een rij met de volgende velden toe te voegen:

| Veld | Regel |
|------|-------|
| **ERP-code** (kolom **Code**) | Verplicht, maximaal 20 tekens, opgeslagen in hoofdletters. |
| **Termtype** | Zie de tabel hieronder. Standaard: Net (Standard). |
| **DAGEN** | 0 tot 365 (bij Day of Month: 1 tot 31). |
| **Beschrijving** | Maximaal 100 tekens. |

<figure><img src="../../../.gitbook/assets/due-date-add-payment-dialog-20261207-nl.png" alt="Dialoog Betalingstermijnen toevoegen met de geopende lijst Termtype met Net, Receipt, DOM en EOM"><figcaption><p>De dialoog Betalingstermijnen toevoegen met de lijst Termtype</p></figcaption></figure>

| Termtype | Betekenis |
|-------------|-----------|
| **Net (Standard)** | Betaalbaar na het opgegeven aantal dagen vanaf de factuurdatum. |
| **Receipt (Immediate)** | Betaalbaar op de factuurdatum. |
| **DOM (Day of Month)** | Betaalbaar op een vaste dag van de maand (1 tot 31). |
| **EOM (End of Month)** | Betaalbaar aan het einde van de maand plus het opgegeven aantal dagen. |

* **Toevoegen:** een toegevoegde koppeling werkt direct.
* **Wijzigen:** er is geen bewerkactie. Klik op **Kaart toevoegen** en voer dezelfde code opnieuw in: de bestaande rij wordt overschreven.
* **Verwijderen:** open het rijmenu (⋮) en kies **Verwijderen**, bevestig daarna.

## Ondersteunde formaten

<figure><img src="../../../.gitbook/assets/due-date-formats-20261213-nl.png" alt="Ondersteunde codes voor betalingstermijnen en kortingen. De kolom Betekenis toont in deze versie Engelse tekst. De tabellen hieronder geven de Nederlandse uitleg."><figcaption><p>Ondersteunde codes voor betalingstermijnen en kortingen. De kolom Betekenis toont in deze versie Engelse tekst. De tabellen hieronder geven de Nederlandse uitleg.</p></figcaption></figure>

DocBits herkent de volgende betalingsvoorwaarde- en kortingscodes.

**Ondersteunde betalingsvoorwaardeformaten**

| Formaat | Voorbeeld | Betekenis |
|---------|-----------|-----------|
| Infor M3 | `N90`, `N30`, `B28` | Netto 90 / 30 / 28 dagen |
| Infor M3 | `NET` | Betaalbaar bij ontvangst |
| Infor M3 | `M20` | De 20e van de maand (deze maand als de factuurdatum vóór de 20e ligt, anders de volgende maand) |
| Infor M3 | `E15`, `EOM` | Einde maand + 15 dagen; einde maand |
| Infor ERP / SAP | `030`, `30` | Netto 30 dagen |
| Reversed | `14N`, `30N`, `15E` | Netto 14 / 30 dagen; einde maand + 15 dagen |
| Tekstcodes | `REC`, `DUE`, `COD`, `CIA`, `ZRO`, `PRO`, `CIP`, `IC1`, `IRC` | Betaalbaar bij ontvangst |

Plaatshouderwaarden zoals `-`, `XXX`, `ZZZ`, `TBD` en `PND` worden genegeerd.

**Kortingsvoorwaardeformaat**

De cijfers vóór de laatste twee zijn het kortingspercentage, de laatste twee cijfers zijn het aantal dagen waarbinnen moet worden betaald. De ingebouwde speciale voorvoegsels zijn `5` = 0,5%, `8` = 10% en `9` = geen korting.

| Code | Betekenis |
|------|-----------|
| `210` | 2% korting bij betaling binnen 10 dagen |
| `314` | 3% korting bij betaling binnen 14 dagen |
| `510` | 0,5% korting bij betaling binnen 10 dagen |
| `545` | 0,5% korting bij betaling binnen 45 dagen |
| `0` | Geen korting |

**Gerelateerde handleidingen** · [Documentverwerking](README.md)
