# Automatisch exporteren bij een PO-overeenkomst van 100%

## Overzicht

De schakelaar **Automatische export indien inkooporder 100% overeenkomt** bepaalt of **Auto Match** op het Purchase Order-matchingscherm de factuur ook mag exporteren. Het is een schakelaar voor de hele organisatie en staat uit tot u hem inschakelt. De inkooporder is alleen de vergelijkingsreferentie; deze instelling exporteert de inkooporder zelf niet.

## Werking

Als de schakelaar **aan** staat, start het openen van het Purchase Order-matchingscherm voor een factuur (via de knop **PO** in het validatiescherm of via het dashboard) automatisch de match. Is het resultaat een volledige match (of de status "no matchable PO lines") en staat er geen bedrag open, dan exporteert DocBits de factuur direct, zonder nog een klik. Als de schakelaar **uit** staat, exporteert deze actie niets; de gebruiker controleert de match en exporteert handmatig. De controle wordt ook op de server afgedwongen: een exportverzoek dat op Auto Match steunt, wordt geweigerd zolang de schakelaar uit staat.

De schakelaar wijzigt **niet** het automatisch exporteren tijdens het importeren of in een DocFlow-workflow. Daar beslissen het PO-matchresultaat en de instellingen van het documenttype. Voor een documenttype is het recht **Auto Match and Export permission** (documenttype **More settings → Purchase Order**) een tweede regeling voor deze actie; controleer dus beide als een factuur niet wordt geëxporteerd zoals verwacht.

{% hint style="warning" %}
Wanneer deze optie aan staat, worden facturen die aan de voorwaarden voldoen geëxporteerd zonder verdere handmatige controle van de PO-match. Zorg dat uw PO-matchcriteria betrouwbaar zijn voordat u de optie inschakelt. De instelling staat uit, tenzij u haar inschakelt.
{% endhint %}

## Voordelen

Minder handmatige stappen voor facturen die volledig met hun PO overeenkomen: de match en de export gebeuren in één actie.

## Gebruik

<figure><img src="../../../../.gitbook/assets/modules-order-finance-overview-20261207-nl.png" alt="De pagina Bestellen &amp; Financiering met de geopende kaart Inkooporder; Automatische export indien inkooporder 100% overeenkomt is de eerste schakelaar."><figcaption><p><strong>Automatische export indien inkooporder 100% overeenkomt</strong> is de eerste schakelaar van de kaart Inkooporder.</p></figcaption></figure>

1. **Functie inschakelen:**
   * Ga naar **Instellingen** → **Module** → **Bestellen & Financiering** → **Inkooporder** (zijbalkgroep **Documentverwerking**). Alleen beheerders kunnen deze pagina openen.
   * Zet de schakelaar **Automatische export indien inkooporder 100% overeenkomt** aan. Hij wordt direct opgeslagen; er is geen **Opslaan**-knop.
2. **Verwerking volgen:**
   * Open het Purchase Order-matchingscherm voor een factuur en controleer de match- en exportstatus.
   * Wordt de factuur ondanks een overeenkomst van 100% niet geëxporteerd, controleer dan de exportconfiguratie van het documenttype, de **Auto Match and Export permission** en openstaande taken.
3. **Configuratie controleren:**
   * Controleer of de PO-matchcriteria en exportinstellingen bij het gewenste proces passen.
   * Beoordeel regelmatig de geëxporteerde facturen en uitzonderingen.

## Wanneer gebruiken?

Gebruik het voor grote aantallen routinematige inkopen waarbij hoeveelheden en prijzen consistent zijn, bijvoorbeeld terugkerende leveringen van dezelfde leveranciers, en waarbij volledig gematchte facturen zonder verdere controle moeten worden geëxporteerd. De schakelaar is bedoeld voor een financieel beheerder die de PO-matchingregels vertrouwt.

**Gerelateerde handleidingen** · [Module](README.md)
