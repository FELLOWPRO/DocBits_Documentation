# Vervaldatumberekening

<figure><img src="../../../.gitbook/assets/core6846-due-date-calculation-nl.png" alt="Instellingen voor de vervaldatumberekening"><figcaption><p>Instellingen voor de vervaldatumberekening</p></figcaption></figure>

De pagina **Berekening van de vervaldatum** (**Instellingen → Documentverwerking → Berekening van de vervaldatum**) bepaalt hoe DocBits de vervaldatum van een factuur, de vervaldatum van de bijbehorende kortingsregeling voor vroege betaling (*Skonto*, een prijsverlaging bij vroege betaling) en de AP-toewijzingscode vaststelt.

**Hoe de berekening werkt**

* DocBits berekent de **factuurvervaldatum** uit de factuurdatum en de betalingsvoorwaarde die in uw leveranciersstamgegevens voor de gevonden leverancier is opgeslagen. De betalingsvoorwaarde wordt niet van de factuur zelf gelezen. Heeft de leverancier bijvoorbeeld de voorwaarde `N30` (netto 30 dagen), dan ligt de vervaldatum 30 dagen na de factuurdatum.
* De **kortingsvervaldatum** wordt berekend uit de factuurdatum en de kortingsvoorwaarde die op de factuur staat. Vermeldt de factuur er geen, dan valt DocBits terug op de voorwaarde van de leverancier.
* De **AP-toewijzingscode** wordt overgenomen uit een aangepast veld van het leveranciersstamrecord (zie hieronder).
* De berekening wordt pas uitgevoerd nadat DocBits een leverancier heeft gevonden en wanneer de factuur een factuurdatum heeft. Zonder gevonden leverancier of factuurdatum wordt niets berekend.
* Bevat een van deze velden al een waarde, dan overschrijft een (her)berekening die.
* De weekendinstelling hieronder wordt als laatste toegepast, zowel op de factuurvervaldatum als op de kortingsvervaldatum.

De pagina bestaat uit de kaart **Berekening van de factuurvervaldatum**, de twee koppelingskaarten **Kortingsvoorwaarde-overschrijvingen** en **Overschrijvingen van betalingsvoorwaarden**, en een overzicht van de ondersteunde formaten. Klik op een kolomkop in een tabel om te sorteren. Elke kaart kan met de pijl worden samengevouwen.

{% hint style="info" %}
Niet alles op deze pagina wordt met de knop **Opslaan** opgeslagen. **Opslaan** bewaart de weekendconventie en het veld voor de AP-toewijzingscode. **Berekende velden tonen** en de koppelingstabellen worden direct opgeslagen wanneer u ze gebruikt.
{% endhint %}

## Berekening van de factuurvervaldatum

### Berekende velden tonen

Schakel **Berekende velden tonen** in zodat de berekende factuurvelden (vervaldatum, kortingsvervaldatum, betalingsvoorwaarden en AP-toewijzingscode) verschijnen in de Veldinstellingen en als variabelen in Snel zoeken en e-mailsjablonen. Aangepaste documenttypen worden nooit beïnvloed.

* **Standaard:** uit.
* **Effect:** de schakelaar wordt direct opgeslagen, zonder **Opslaan**. Hij bepaalt alleen de zichtbaarheid. DocBits berekent de velden in elk geval, dus uitschakelen stopt de berekening niet.
* **Wanneer inschakelen:** wanneer u deze velden op het document wilt tonen, erop wilt zoeken of ze in e-mailsjablonen wilt gebruiken.

### Weekendafhandeling

Kies de **Weekendafhandeling** om te bepalen hoe een vervaldatum die op een zaterdag of zondag valt, wordt aangepast. Dit geldt **zowel** voor de factuurvervaldatum als voor de kortingsvervaldatum. De standaardwaarde is **Geen**. Gebruik **Opslaan** om de keuze op te slaan.

| Conventie | Effect |
|-----------|--------|
| **Geen** (standaard) | Kalenderdatum behouden (geen aanpassing). |
| **Volgend** | Za/zo verplaatsen naar de volgende maandag. |
| **Voorgaand** | Za/zo verplaatsen naar de vorige vrijdag. |
| **Dichtstbijzijnd** | Zaterdag → vrijdag, zondag → maandag. |
| **Aangepast volgend** | Volgende maandag, tenzij die in de volgende maand valt; dan de vorige vrijdag. |

Kies de conventie die bij uw betaalrun of uw contracten past. Een datum naar voren halen (**Voorgaand**) betekent betalen vóór de contractuele datum, terwijl een datum naar achteren schuiven (**Volgend**) kan betekenen dat u na die datum betaalt en een kortingstermijn mist.

### AP-toewijzingscode

Selecteer het **AP-toewijzingscodeveld** (Custom Field 1 tot 10, standaard **Custom Field 2**). DocBits kopieert de waarde van dit aangepaste veld uit het stamrecord van de gevonden leverancier ongewijzigd naar de AP-toewijzingscode van de factuur. De code kan vervolgens worden gebruikt om facturen automatisch te routeren, bijvoorbeeld naar verschillende goedkeurders of AP-groepen. Gebruik **Opslaan** om de keuze op te slaan.

Wijzigt u het veld, zorg dan dat de leveranciersstamgegevens de routeringswaarde in dat veld bevatten; anders blijft de code leeg of wordt een verkeerde waarde overgenomen.

## Kortingsvoorwaarde-overschrijvingen

Gebruik **Kortingsvoorwaarde-overschrijvingen** om uw eigen betekenis voor een kortingscode te definiëren. Voer de volledige kortingscode in zoals die op de factuur staat (bijvoorbeeld `143`). De koppeling bepaalt het percentage en het aantal dagen voor precies deze code. Laat **Percentage** of **Dagen** leeg om voor dat onderdeel de standaardlezing te behouden (zie Ondersteunde formaten).

Klik op **Kaart toevoegen** om een rij met de volgende velden toe te voegen:

| Veld | Regel |
|------|-------|
| **Voorvoegsel** | Verplicht, maximaal 10 tekens. |
| **Percentage** | 0 tot 100. |
| **Dagen** | 0 tot 365. |

De tabel toont de kolommen **Voorvoegsel**, **Percentage**, **Dagen** en **Acties**. Een percentage of aantal dagen van 0 of lager betekent geen korting.

* **Toevoegen:** een toegevoegde koppeling werkt direct.
* **Wijzigen:** er is geen bewerkactie. Klik op **Kaart toevoegen** en voer hetzelfde voorvoegsel opnieuw in: de bestaande rij wordt overschreven.
* **Verwijderen:** open het rijmenu (⋮) en kies **Delete**, bevestig daarna.

Koppelingen gelden alleen voor uw organisatie.

## Overschrijvingen van betalingsvoorwaarden

<figure><img src="../../../.gitbook/assets/core6846-payment-term-overwrites-nl.png" alt="Overschrijvingen van betalingsvoorwaarden"><figcaption><p>Overschrijvingen van betalingsvoorwaarden</p></figcaption></figure>

Gebruik **Overschrijvingen van betalingsvoorwaarden** om uw eigen betekenis voor een betalingsvoorwaardecode te definiëren, bijvoorbeeld een code die specifiek is voor één leverancier of uw ERP. DocBits controleert deze koppelingen eerst, vóór de standaardlezing van een code. Klik op **Kaart toevoegen** om een rij met de volgende velden toe te voegen:

| Veld | Regel |
|------|-------|
| **ERP Code** (kolom **Code**) | Verplicht, maximaal 20 tekens, opgeslagen in hoofdletters. |
| **Termijntype** | Zie de tabel hieronder. Standaard: Net (Standard). |
| **Dagen** | 0 tot 365 (bij Day of Month: 1 tot 31). |
| **Omschrijving** | Maximaal 100 tekens. |

| Termijntype | Betekenis |
|-------------|-----------|
| **Net (Standard)** | Betaalbaar het opgegeven aantal dagen na de factuurdatum. |
| **Receipt (Immediate)** | Betaalbaar op de factuurdatum. |
| **DOM (Day of Month)** | Betaalbaar op een vaste dag van de maand (1 tot 31). |
| **EOM (End of Month)** | Betaalbaar aan het einde van de maand plus het opgegeven aantal dagen. |

* **Toevoegen:** een toegevoegde koppeling werkt direct.
* **Wijzigen:** er is geen bewerkactie. Klik op **Kaart toevoegen** en voer dezelfde code opnieuw in: de bestaande rij wordt overschreven.
* **Verwijderen:** open het rijmenu (⋮) en kies **Delete**, bevestig daarna.

## Ondersteunde formaten

<figure><img src="../../../.gitbook/assets/core6846-supported-formats-nl.png" alt="Ondersteunde betalingsvoorwaarde- en kortingsformaten"><figcaption><p>Ondersteunde betalingsvoorwaarde- en kortingsformaten</p></figcaption></figure>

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
