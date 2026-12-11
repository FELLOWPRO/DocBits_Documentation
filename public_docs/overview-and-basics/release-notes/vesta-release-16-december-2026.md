# VESTA decemberrelease V2612 (Gepland)

> **Sinds 8 december 2026 beschikbaar in de sandbox. De uitrol naar productie staat gepland voor woensdag 16 december 2026.**

Dit overzicht is gebaseerd op de sandbox van 11 december. De beschikbaarheid hangt af van de uiteindelijke versie, de ingeschakelde modules en de toegangsrechten.

## Nieuwe functies

### Company Brain

Stel vragen over documenten van uw organisatie en open de aangehaalde passages om de antwoorden te controleren. Vergelijk bijvoorbeeld een productblad met leverancierscertificaten om te zien welk certificaat het eerst verloopt en bij welk certificaat de vervaldatum ontbreekt.

Beheerders kunnen Company Brain inschakelen onder **Instellingen → Modules → Documentintegratie**. Teams kunnen documenten in kennisbanken organiseren, bronnen delen en agents inzetten voor terugkerende vragen.

[Company Brain](../../advanced-functions-and-tools/knowledge-assistant/README.md)

* **Touchless Intelligence.** Bekijk waarom een document handmatig moest worden verwerkt. Filter op leverancier, periode of documenttype en open de bijbehorende documenten in een zijpaneel.
* **Workflows.** Zoek in logboeken op document-ID, open ze in een apart venster en voeg notities toe aan workflowkaarten.
* **Inkooporders en e-facturen.** Vergelijk het pdf-bestand en de ordergegevens naast elkaar. Regels en scripts kunnen ook de oorspronkelijke inhoud van de elektronische factuur controleren.

## Verbeteringen

Met de lay-outeditor kunt u wijzigingen ongedaan maken, opnieuw uitvoeren en vooraf bekijken. Dashboardexports gebruiken getallen en Excel-datums, zodat u meteen kunt rekenen en sorteren.

## Prestaties

De app vraagt abonnementsgegevens één keer per sessie op en laadt saldi alleen wanneer dat nodig is. Bij het opslaan verwijdert DocBits alleen de betrokken cache-items en worden uitgelezen waarden niet dubbel verwerkt.

In een sandboxtest met een synthetisch document van 10,02 MB kostte de voorbereiding van de gegevens **54,8% minder tijd**. De totale tijdwinst hangt af van de omvang van het document, de regels en de systeembelasting.

## Opgeloste fouten

* Bij CII-facturen tellen prijstoeslagen mee in de toeslagen per regel en in het totaal van de toeslagen in de factuurkop.
* De instelling voor splitsen op barcode of QR-code blijft na het herladen bewaard. De lijst met toegewezen gebruikers springt bij het scrollen niet meer terug naar boven.
* Wanneer u een grote inkooporder opnieuw importeert, blijven de orderregels behouden. Als een workflow de maximale nestdiepte bereikt, verschijnt de reden waarom de uitvoering stopt.

## De release in cijfers

Van 17 november tot 11 december omvatten de versiegeschiedenissen 1.804 pull requests, waarvan 53 uit het Company Brain-pakket. In de 16 servicerepository’s kwamen er netto 12.864 testdefinities bij. Er werden 1.855 nieuwe testgeval-ID’s vastgelegd en minstens 486.712 geautomatiseerde tests uitgevoerd in de sandbox, inclusief herhalingen op verschillende builds.

[Releaseopmerkingen](README.md) · [VESTA novemberrelease V2611](vesta-hotfix-18-november-2026.md)
