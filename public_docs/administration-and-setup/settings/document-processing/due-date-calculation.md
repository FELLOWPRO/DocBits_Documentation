# Vervaldatumberekening

<figure><img src="../../../.gitbook/assets/core6846-due-date-calculation-nl.png" alt="Instellingen voor de vervaldatumberekening"><figcaption><p>Instellingen voor de vervaldatumberekening</p></figcaption></figure>

De pagina **Vervaldatumberekening** (**Settings → Document Processing → Due Date Calculation**) bepaalt hoe DocBits vervaldatums van facturen, kortingsvervaldatums (Skonto) en betalingsvoorwaarden berekent op basis van de betalingsvoorwaardecodes die op facturen worden gevonden. De code `N30` betekent bijvoorbeeld netto 30 dagen; de weekendinstelling hieronder bepaalt dan wat er gebeurt als de resulterende datum op een zaterdag of zondag valt. De kortingsvervaldatum volgt dezelfde logica op basis van de kortingsvoorwaarden (een korting, of *Skonto*, is een prijsverlaging voor vroege betaling).

De kaart **Invoice Due Date Calculation** bevat de algemene instellingen. Gebruik **Opslaan** in de koptekst om wijzigingen op te slaan. Verderop staan de tabellen voor kortings- en betalingsvoorwaarden en een overzicht van de ondersteunde formaten.

## Berekende velden tonen

Schakel **Berekende velden tonen** in zodat de automatisch berekende factuurvelden — vervaldatum, kortingsvervaldatum, betalingsvoorwaarden en AP-toewijzingscode — verschijnen in de Veldinstellingen en als variabelen in Snel zoeken en e-mailsjablonen. Aangepaste documenttypen worden nooit beïnvloed.

## Berekening van de factuurvervaldatum

### Weekendafhandeling

Kies de **Weekendafhandeling** om te bepalen hoe een vervaldatum die op een zaterdag of zondag valt, wordt aangepast. Dit geldt **zowel** voor de factuurvervaldatum als voor de kortingsvervaldatum (Skonto).

| Conventie | Effect |
|-----------|--------|
| **Geen** | Kalenderdatum behouden (geen aanpassing). |
| **Volgend** | Za/zo verplaatsen naar de volgende maandag. |
| **Voorgaand** | Za/zo verplaatsen naar de vorige vrijdag. |
| **Dichtstbijzijnd** | Zaterdag → vrijdag, zondag → maandag. |
| **Aangepast volgend** | Volgende maandag, tenzij die in de volgende maand valt; dan de vorige vrijdag. |

### AP-toewijzingscode

Selecteer het **AP-toewijzingscodeveld** om de AP-toewijzingscode van de factuur te vullen op basis van de betalingsvoorwaarden van de leverancier. De code kan vervolgens worden gebruikt om facturen automatisch te routeren, bijvoorbeeld naar verschillende goedkeurders of AP-groepen, afhankelijk van de betalingsvoorwaarden.

## Kortingsvoorwaarde-overschrijvingen

<figure><img src="../../../.gitbook/assets/core6846-discount-term-overwrites-nl.png" alt="Kortingsvoorwaarde-overschrijvingen"><figcaption><p>Kortingsvoorwaarde-overschrijvingen</p></figcaption></figure>

Gebruik **Kortingsvoorwaarde-overschrijvingen** om uw eigen betekenis voor een kortingscode te definiëren. Een **Voorvoegsel** is het begin van de code zoals die op de factuur staat. De koppeling wijst dit voorvoegsel een kortingspercentage en een aantal dagen toe, in plaats van de standaardlezing van de code (zie Ondersteunde formaten). Klik op **Koppeling toevoegen** om een rij toe te voegen met **Voorvoegsel**, **Percentage** en **Dagen**. Gebruik het menu (⋮) aan het einde van een rij om een bestaande koppeling te wijzigen of te verwijderen.

## Overschrijvingen van betalingsvoorwaarden

<figure><img src="../../../.gitbook/assets/core6846-payment-term-overwrites-nl.png" alt="Overschrijvingen van betalingsvoorwaarden"><figcaption><p>Overschrijvingen van betalingsvoorwaarden</p></figcaption></figure>

Gebruik **Overschrijvingen van betalingsvoorwaarden** om uw eigen betekenis voor een betalingsvoorwaardecode te definiëren, bijvoorbeeld een code die specifiek is voor één leverancier. Een rij wijst de code een termijntype, een aantal dagen en een omschrijving toe. Klik op **Koppeling toevoegen** om een rij met **Code**, **Termijntype**, **Dagen** en **Omschrijving** toe te voegen en gebruik het menu (⋮) aan het einde van de rij om een koppeling te wijzigen of te verwijderen.

## Ondersteunde formaten

<figure><img src="../../../.gitbook/assets/core6846-supported-formats-nl.png" alt="Ondersteunde betalingsvoorwaarde- en kortingsformaten"><figcaption><p>Ondersteunde betalingsvoorwaarde- en kortingsformaten</p></figcaption></figure>

DocBits herkent de volgende betalingsvoorwaarde- en kortingscodes.

**Ondersteunde betalingsvoorwaardeformaten**

| Formaat | Voorbeeld | Betekenis |
|---------|-----------|-----------|
| Infor M3 | `N90`, `N30` | Netto 90 / 30 dagen |
| Infor M3 | `NET` | Betaalbaar bij ontvangst |
| Infor M3 | `M20` | De 20e van de volgende maand |
| Infor M3 | `E15` | Einde maand + 15 dagen |
| Infor LN | `030`, `30` | Netto 30 dagen |
| Reversed | `14N`, `30N` | Netto 14 / 30 dagen |
| Tekstcodes | `REC`, `DUE`, `COD` | Betaalbaar bij ontvangst |

**Kortingsvoorwaardeformaat** — kortingsvoorwaarden coderen kortingen voor vroege betaling als codes van 3 cijfers: het eerste cijfer is het kortingspercentage, de laatste twee zijn de dagen waarbinnen moet worden betaald.

| Code | Betekenis |
|------|-----------|
| `210` | 2% korting bij betaling binnen 10 dagen |
| `130` | 1% korting bij betaling binnen 30 dagen |
| `545` | 5% korting bij betaling binnen 45 dagen |
| `0` | Geen korting |
