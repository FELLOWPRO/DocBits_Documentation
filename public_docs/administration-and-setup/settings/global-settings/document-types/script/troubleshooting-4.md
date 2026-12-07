# Problemen oplossen

Veelvoorkomende redenen waarom een script niet doet wat u verwacht, en wat u kunt controleren. De editor toont het script; de scriptlijst toont de trigger, uitvoeringsvolgorde, versie en status (zie [Scripts activeren en beheren](script-activation-and-management.md)).

## Het script draait helemaal niet

| Controle | Uitleg |
| --- | --- |
| Is het script **Active**? | Een inactief script draait niet tijdens de documentverwerking. Controleer de schakelaar op de scriptkaart. |
| Is de juiste versie actief? | Het opslaan van een concept activeert het niet. In **Version History** is de versie met het label **ACTIVE** degene die draait. |
| Is het aan het juiste documenttype toegewezen? | Een script draait alleen voor documenten van het documenttype dat in het script is geselecteerd. |
| Is de trigger juist? | Een script met `AFTER_FORMATTING` draait één keer per verwerkingsrun en reageert niet op latere bewerkingen door een gebruiker; daarvoor is `ON_FIELD_CHANGE` de trigger. Zie [Voorbeeldscripts](scripting-in-docbits/sample-scripts/README.md#triggers). |
| Overschrijft een ander script het resultaat? | Scripts met dezelfde trigger draaien in uitvoeringsvolgorde en een script met een hoger nummer kan een waarde opnieuw wijzigen. Scripts met verschillende triggers draaien in de volgorde van de verwerkingsstappen (bijvoorbeeld **After Extraction** vóór **Before Validation**), ongeacht hun nummers; **All** draait als laatste. Controleer de labels voor trigger en **Execution order** op de kaarten. |

## Het script draait, maar het resultaat is fout of ontbreekt

| Symptoom | Waarschijnlijke oorzaak | Wat te doen |
| --- | --- | --- |
| Een veld blijft leeg of ongewijzigd | De veldnaam in het script verschilt van de veldnaam van uw documenttype | Vergelijk de naam met de veldenlijst van het documenttype. |
| `ValueError` bij het rekenen | De waarde is leeg of geen gewoon getal, bijvoorbeeld `1.234,56` of een lege tekenreeks | Converteer met `try` / `except ValueError` en gebruik een standaardwaarde, zoals in de [voorbeelden](scripting-in-docbits/sample-scripts/README.md). |
| Een tabel wordt niet gevonden | De tabelnaam in `tables_dict.get("...")` is niet de naam van uw tabel | Controleer de tabelnaam van het documenttype. Een script dat op `INVOICE_TABLE` werkt, vindt niets in een andere tabel. |
| Een datum of bedrag ziet er anders uit dan verwacht | Waarden worden opgemaakt met het datum- en bedragformaat van het document | Gebruik `set_date_value()` en `set_amount_value()`, die het formaat toepassen, zie [Veldfuncties](scripting-in-docbits/field-functions.md). |
| Een zoekfunctie geeft `Fulltext search license is missing` | Full-text search is niet ingeschakeld voor de organisatie | Zie [Fulltext & Vector Zoekfuncties](scripting-in-docbits/fulltext-search-functions.md), of neem contact op met uw DocBits-contactpersoon. |

## De oorzaak vinden

1. Reproduceer het probleem met één testdocument in een testorganisatie.
2. Maak tussenwaarden zichtbaar: gebruik `set_field_as_invalid()` of `set_field_as_valid()` met een melding die de waarde bevat, bijvoorbeeld `f"net={net}"`. De uitvoer van `print()` gaat naar het serverlogboek, niet naar de editor. Verwijder dergelijke testmeldingen daarna.
3. Schakel andere scripts van het documenttype tijdelijk uit, of vergelijk hun uitvoeringsvolgorde, om te vinden welk script de waarde wijzigt.
4. Wijzig één ding tegelijk in een concept, test het en maak het concept pas daarna de actieve versie.
5. Gebruikt u de [AI-assistent in de scripteditor](script-ai-assistant.md), geef hem dan het symptoom en een voorbeeldwaarde; vergelijk zijn suggestie met deze pagina voordat u haar activeert.

Blijft de oorzaak onduidelijk, neem dan contact op met support met de scriptnaam, versie, het documenttype, de trigger en een voorbeelddocument.
