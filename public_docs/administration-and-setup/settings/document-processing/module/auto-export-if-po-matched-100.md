# Automatisch exporteren bij een PO-overeenkomst van 100%

## Overzicht

De instelling **Auto Export if PO matched 100%** in de module voor inkooporders (PO) bepaalt of een volledige overeenkomst met de PO de huidige factuur of het huidige document kan laten doorgaan naar automatische export. De inkooporder is de vergelijkingsreferentie; deze instelling exporteert de inkooporder zelf niet.

## Werking

Als de instelling actief is, wordt het resultaat van de PO-matching van het huidige document gecontroleerd. Een overeenkomst van 100% voldoet aan deze matchvoorwaarde, maar garandeert geen onmiddellijke export. Documentvalidatie, het geconfigureerde exportproces, vereiste goedkeuringen en openstaande taken kunnen de export nog blokkeren of vertragen. Een onvolledige overeenkomst blokkeert automatische export normaal op grond van deze voorwaarde. Een afzonderlijk attribuut van het documenttype, `ALLOW_AUTO_EXPORT_FOR_NON_MATCHABLE_PO_LINES`, kan de status `NO_MATCHABLE_PO_LINES` toestaan; het maakt geen deel uit van de pagina Module en geeft andere onvolledige matches niet algemeen vrij voor export.

{% hint style="warning" %}
Wanneer deze optie aan staat, worden facturen die aan de voorwaarden voldoen geëxporteerd zonder verdere handmatige controle van de PO-match. Zorg dat uw PO-matchcriteria betrouwbaar zijn voordat u de optie inschakelt. De instelling staat uit, tenzij u haar inschakelt.
{% endhint %}

## Voordelen

Minder handmatige stappen voor facturen die volledig overeenkomen met hun PO en aan de overige verwerkingsvereisten voldoen. Het moment van export hangt af van de andere procesvoorwaarden.

## Gebruik

1. **Functie inschakelen:**
   * Ga naar **Settings** → **Document Processing** → **Module** → **Purchase Order** (zijbalkgroep **Documentverwerking**).
   * Zoek de schakelaar **Auto Export if PO matched 100%** en zet deze aan.
2. **Verwerking volgen:**
   * Controleer de match-, validatie- en exportstatus van de huidige factuur.
   * Wordt deze ondanks een overeenkomst van 100% niet geëxporteerd, controleer dan de exportconfiguratie, vereiste goedkeuringen en openstaande taken.
3. **Configuratie controleren:**
   * Controleer of de matchcriteria en exportinstellingen bij het gewenste proces passen.
   * Beoordeel regelmatig de geëxporteerde facturen en uitzonderingen.

## Wanneer gebruiken?

Gebruik het voor grote aantallen routinematige inkopen waarbij hoeveelheden en prijzen consistent zijn, bijvoorbeeld terugkerende leveringen van dezelfde leveranciers, en waarbij geschikte facturen automatisch moeten doorgaan zodra aan alle vereiste voorwaarden is voldaan.

