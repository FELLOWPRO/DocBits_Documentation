# Problemen oplossen

De meeste problemen lost u op met **Rebuild Document** (het document opnieuw verwerken) of met een preciezere vraag. De tabellen bevatten alleen gevallen die wij in onze tests hebben waargenomen. Hoe u elke functie bereikt, leest u in [Taken en waar u ze vindt](tasks-and-where-to-find-them.md).

## Documenten en verwerking

| Symptoom | Oorzaak (kort) | Actie |
| --- | --- | --- |
| Het document toont **May be stuck**; de tijdlijn meldt "No progress for N minutes" | De verwerking heeft lange tijd niets gemeld. | Open het document, open de verwerkingspipeline, kies **Stop parsing** en daarna **Rebuild Document**. Doet u niets, dan zet het systeem het document na een tijdje zelf op Failed. |
| Het document toont **Failed** met "task stuck in processing…" | Een stilstand is automatisch beëindigd. | **Rebuild Document**. Blijft het zo, meld dan de documentnaam aan de support. |
| Een gescande PDF heeft na de verwerking geen tekst, of toont Failed en de melding noemt tekstherkenning | De tekstherkenning was niet bereikbaar, of de afbeelding beslaat maar een deel van de pagina en de pagina wordt als tekstpagina behandeld. | **Rebuild Document** iets later. Maak scans waar mogelijk over de volledige pagina. Houdt het aan, neem dan contact op met uw beheerder. |
| Een beschadigd bestand toont **Failed** | Het bestand kan niet worden gelezen. Bij beschadigde Word-bestanden kan het tot ongeveer 3 minuten duren voordat Failed verschijnt. | Open het bestand in het oorspronkelijke programma, sla het opnieuw op en upload het opnieuw. |
| De upload wordt geweigerd | E-mailbestanden (.eml), XML-bestanden, lege bestanden en een bestand dat al in de kennisbank staat, worden niet geaccepteerd. Import via een webadres is uitgeschakeld. | Zet het bestand om naar een ondersteund formaat, bijvoorbeeld PDF. Bij een dubbel bestand blijft het bestaande document ongewijzigd. |
| De upload stopt met **Storage quota exceeded** | Het opslagquotum van uw organisatie is bereikt. | Verwijder documenten die u niet meer nodig hebt; de ruimte komt vrij. Neem voor meer ruimte contact op met uw beheerder. Een document dat met **Online Edit** is geschreven, kan later ook op Failed eindigen als het quotum is bereikt. |
| Een foto kan niet worden geüpload, **Upload and parse** is grijs | In eerdere testversies moest de beeldverwerking ("Multimodal") aan staan en een model gekozen zijn voordat foto's op het scherm konden worden geüpload. Wij hebben dit in de huidige versie niet opnieuw gecontroleerd. | Schakel de beeldverwerking in en kies een model (beheerder). Blijft de knop grijs, neem dan contact op met de support. |
| Na **Save and Close** in de instellingen van de kennisbank zijn de waarden onjuist | In onze tests werkte het opslaan van de sectiegrootte niet betrouwbaar; bestaande instellingen konden worden teruggezet. Wij hebben dit in de huidige versie niet opnieuw gecontroleerd. | Controleer de waarden na het opslaan en wijzig ze niet zonder noodzaak. Bekijken en sluiten zonder opslaan is onschuldig. |
| Een Excel-document is doorzoekbaar maar heeft geen korte beschrijving | De automatische beschrijving van tabeldocumenten mislukt soms. De inhoud wordt wel gelezen. | Geen actie nodig, vragen werken. Voer zelf een beschrijving in als u er een wilt. |

## Vragen en antwoorden

| Symptoom | Oorzaak (kort) | Actie |
| --- | --- | --- |
| Het antwoord is "niet in de documenten" hoewel u het document kent | Het document is nog niet Completed, is verwijderd, of het nummer in uw vraag wijkt af. De assistent haalt vergelijkbare nummers niet door elkaar. | Controleer de status, kopieer het nummer exact uit het document en stel de vraag opnieuw. |
| Het antwoord zegt dat het een nummer of naam die in het document staat **niet kan verifiëren** | Het document is onvolledig geïndexeerd, of de vraag doorzocht alle kennisbanken in plaats van die waarin het document staat. | Kies de kennisbank met **@**, kies daarna **Rebuild Document** en stel de vraag opnieuw. Zie [Kennisbanken: wat wordt gelezen en hoe u vraagt](knowledge-bases-and-search.md). |
| Een geldigheidsvraag ("Is … nog geldig?") eindigt met "To be clarified" of "Not unambiguous" in plaats van Ja of Nee | Het document noemt een verstreken geldig-tot-datum, maar bevat zelf de aantekening "geldig". Het antwoord blijft dan vaag. | Voeg toe: **"Antwoord met ja of nee en noem de geldig-tot-datum."** Met deze formulering gaf de assistent in de gecontroleerde gevallen een duidelijk Nee met de datum. |
| Een antwoord heeft geen aanklikbare bronverwijzing | In zeldzame afzonderlijke gevallen was de waarde juist, maar ontbrak de verwijzing. | Stel de vraag opnieuw of voeg toe "Noem de bron." Controleer de waarde altijd in het document. |
| Een paginanummer bij een lang document is één pagina verschoven | In één testrun noemde het antwoord pagina 8; de passage stond op pagina 7. | Open altijd het voorbeeld en bevestig de pagina daar. |
| Een vraag over een foto blijft onbeantwoord, of de galerij is leeg ("No caption") | Foto's die apart worden geüpload, worden met tekstherkenning gelezen: vraag naar de **tekst** in de foto, niet naar wat de afbeelding toont. De galerij toont alleen afbeeldingen die in documenten zijn ingebed, en de beschrijvingen zijn momenteel leeg. | Vraag naar waarden die in de foto staan, bijvoorbeeld nummers, klassen of hoeveelheden. Voor de galerij moet de beeldverwerking van de kennisbank aan staan. |
| Excel als bron opent, maar de rij wordt niet gemarkeerd | Het voorbeeld kan niet naar een rij in tabellen springen. | Het bestand opent; zoek daar naar de genoemde waarde. |
| Een antwoord duurt langer | In onze tests duurden antwoorden gemiddeld 6 tot 9 seconden, enkele tot 25 seconden; vragen over tegenstrijdigheden duurden het langst. | Wacht en verstuur de vraag niet opnieuw. |

## Brancheprofiel en rechten

| Symptoom | Oorzaak (kort) | Actie |
| --- | --- | --- |
| Het tabblad **Organisation** met **Industry templates** ontbreekt in Settings | U bent geen beheerder. Alleen beheerders zien het tabblad. | Vraag uw beheerder het profiel in te schakelen. |
| Het profiel is ingeschakeld, maar de assistenten ontbreken in Chat | U bent aangemeld bij een andere organisatie, of het profiel is uitgeschakeld met **Switch off**. Profielen gelden per organisatie; assistenten verdwijnen bij uitschakelen, documenten blijven. | Controleer de organisatie rechtsboven en controleer of de kaart onder **Industry templates** "On" toont. |
| Uploaden, bewerken, verwijderen en downloaden worden niet aangeboden | Uw rol is Viewer. | Vraag uw beheerder uw rol te wijzigen in Contributor. |

## Bediening

| Symptoom | Oorzaak (kort) | Actie |
| --- | --- | --- |
| Een map kan niet worden verplaatst; de melding verschijnt in het Chinees | De doelmap ligt binnen de map die wordt verplaatst. De melding is nog niet vertaald. | Kies een doelmap buiten de verplaatste map. Ook andere meldingen, bijvoorbeeld bij het annuleren van de verwerking, zijn deels nog niet vertaald. |
| Bij het opslaan van metagegevens verschijnt een fout | Er zijn maximaal 20 velden per document mogelijk. | Verwijder velden die u niet nodig hebt. |
| "Chunk was modified by another user" verschijnt bij het bewerken van een sectie | Een tweede persoon heeft dezelfde sectie gewijzigd. | Laad de pagina opnieuw en voer de wijziging opnieuw uit. |
| Een Mermaid-diagram in een Markdown-document verschijnt als één regel tekst | Diagrammen in Markdown worden niet getekend. | Sla de informatie ook op als tekst of tabel. |
| De kopie van een kennisbank is niet van het origineel te onderscheiden | De kopie heeft dezelfde naam. | Hernoem de kopie. |

## Voorzorgsopmerkingen

Deze zijn in onze tests niet voorgekomen:

* **Een document blijft lang op "In queue" staan.** Bij grote imports wachten documenten op hun beurt. Wacht enkele minuten; verschijnt **May be stuck**, ga dan te werk zoals hierboven.
* **Getallen uit PDF-tabellen lijken onjuist.** Controleer de waarde in het voorbeeld (zie [Wat het wel en niet kan](what-it-can-and-cannot-do.md#pdf-tabellen)).
* **Het antwoord is in de verkeerde taal.** In alle tests volgde het antwoord de taal van de vraag, ook bij documenten in een andere taal. Dit is niet gegarandeerd. Geef indien nodig in de vraag aan in welke taal u het antwoord wilt.
* **Het menu-item Company Brain ontbreekt.** De module moet voor uw organisatie zijn ingeschakeld. Neem contact op met uw beheerder.
