# Aanbevolen werkwijzen

Aanbevelingen voor scripts die in de documentverwerking van DocBits draaien. Voor de werking zelf, zie [Scripts activeren en beheren](script-activation-and-management.md) en [Scripting in DocBits](scripting-in-docbits/README.md).

## Houd elk script klein en met één doel

* Eén script per taak, bijvoorbeeld "vervaldatum berekenen" of "leverancier controleren". Kleine scripts zijn makkelijker te testen, uit te schakelen en uit te leggen.
* Meerdere scripts op een documenttype draaien na elkaar. Stel de **Execution order** in wanneer een script afhangt van het resultaat van een ander script met dezelfde trigger (lagere nummers draaien eerst). Scripts met verschillende triggers draaien in de volgorde van de verwerkingsstappen.
* Geef elk script een naam die zegt wat het doet.

## Kies de trigger bewust

* Gebruik `AFTER_FORMATTING` voor controles en berekeningen op net verwerkte documenten; die trigger draait één keer per verwerkingsrun.
* Gebruik `ON_FIELD_CHANGE` alleen voor regels die moeten reageren terwijl iemand een document bewerkt, zoals "verplicht als". Hij draait telkens wanneer een veld wijzigt, dus houd deze scripts kort.
* De lijst met triggers staat in [Voorbeeldscripts](scripting-in-docbits/sample-scripts/README.md#triggers).

## Gebruik de functies die DocBits biedt

* Lees en schrijf waarden met `get_field_value()` en `set_field_value()` en controleer het resultaat met `set_field_as_invalid()` en `set_field_as_valid()`, zodat gebruikers een duidelijke melding bij het veld zien.
* Bescherm berekeningen: een veld kan leeg zijn en `float("abc")` geeft een fout. Omring conversies met `try` / `except ValueError` en gebruik standaardwaarden.
* Reken niet op `print()`; de uitvoer gaat naar het serverlogboek en is niet zichtbaar in de editor.

## Test voordat u activeert

* Test elk nieuw of gewijzigd script in een testorganisatie met representatieve documenten, inclusief documenten met lege velden en ongebruikelijke waarden.
* Een gepubliceerde versie is alleen-lezen. Wijzig haar door in de **Versiegeschiedenis** een concept aan te maken, test het concept en maak het daarna de actieve versie. Houd de vorige versie beschikbaar om terug te kunnen gaan.
* Scripts die statussen wijzigen, taken aanmaken of documenten exporteren hebben gevolgen verderop in het proces. Test ze extra zorgvuldig.

## Houd scripts veilig en traceerbaar

* Zet geen wachtwoorden, tokens of andere geheimen in een script.
* Schakel een script dat niet meer nodig is uit (**Inactive**) in plaats van het actief te laten met een onduidelijk doel.
* Voeg korte opmerkingen toe die de zakelijke reden uitleggen ("Leverancier X stuurt het nettobedrag altijd zonder vracht"), niet alleen wat de code doet.
