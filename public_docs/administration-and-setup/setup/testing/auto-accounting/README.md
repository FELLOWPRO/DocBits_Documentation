# Test Automatische boekhouding

Automatische boekhouding vereist een ingeschakelde module, boekhoudstamgegevens en een factuur met bruikbare bedragen of regels. Deze gids maakt onderscheid tussen de instellingen die u kunt controleren voordat u een factuur opent en de controles die een geconfigureerde LN- of M3-verbinding vereisen.

## Controleer de module-instellingen

1. Open **Instellingen → Module → Bestellen & Financiering** (zijbalkgroep **Documentverwerking**) en vouw de kaart **Automatische boekhouding** uit. Elke wijziging op deze pagina wordt direct opgeslagen.
2. Kies het **Type** voor uw gekoppelde systeem (**LN** of **M3**). Schakel **Automatische boekhouding** alleen in wanneer de vereiste stamgegevens en de verbinding gereed zijn.
3. Wanneer de functie is ingeschakeld, selecteert u de lijst **Rekeningen** en de dimensielijsten die bij uw systeem passen. Voor LN zijn de zichtbare velden **Keuzelijst Dimensiebereik** en **Naam van de dimensielijst**. Voor M3 zijn het **Keuzelijst Dimensiebereik**, **Algemene dropdown** en **Naam van de PO-accountlijst**. Gebruik **Maak de boekhoudkundige regels duidelijk wanneer belastinggegevens worden bewerkt.** alleen als gebruikers om bevestiging moeten worden gevraagd om de bestaande boekingsregels te verwijderen wanneer het nettobedrag, de belastingcode of het belastingland van een belastingregel wijzigt.

<figure><img src="../../../../.gitbook/assets/dbdc-622-auto-accounting-off-nl.png" alt="Nederlandse module-instellingen voor Bestellen & Financiering met Automatische boekhouding uitgeschakeld en Type ingesteld op LN"><figcaption><p>Automatische boekhouding staat uit in de Nederlandse Sandbox-testorganisatie.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/modules-auto-accounting-m3-20261207-nl.png" alt="De kaart Automatische boekhouding met de schakelaar aan en Type M3, met de lijsten Rekeningen, Keuzelijst Dimensiebereik, Algemene dropdown en Naam van de PO-accountlijst en de schakelaar Maak de boekhoudkundige regels duidelijk wanneer belastinggegevens worden bewerkt."><figcaption><p>De velden die worden getoond wanneer de instelling is ingeschakeld (type M3).</p></figcaption></figure>

## Testen met een geconfigureerde factuur

Gebruik een factuur waarvan de regels en de boekhoudstamgegevens beschikbaar zijn. Open de factuur in het validatiescherm en selecteer **Automatische boekhouding**. Als de actie ontbreekt, controleer dan de module-instelling en of deze factuur in aanmerking komt. Valideer de factuur voordat u verder navigeert; de toepassing slaat op en valideert zodra de actie wordt geselecteerd.

Controleer in het boekhoudscherm het volgende met uw eigen LN- of M3-gegevens:

1. Voer **Validate Setup** uit waar beschikbaar en los ontbrekende rekening- of dimensieconfiguratie op voordat u verdergaat. Een groen resultaat beschrijft alleen de controles in uw omgeving.
2. Controleer of de factuur op **totaal** of per **afzonderlijke regel** moet worden toegewezen. Vergelijk de boekhoudbedragen met de oorspronkelijke factuur.
3. Als u een bedrag splitst, selecteert u de beoogde rekening voor elke gesplitste regel. Voer bedragen of percentages in en controleer of de toegewezen waarden samen het hoofdbedrag vormen. Voeg een regel alleen toe of verwijder een regel alleen wanneer dat nodig is.
4. Beoordeel eventuele **Unsettled amount** of validatiewaarschuwing en corrigeer deze voordat u opslaat of exporteert. Bevestig het resultaat apart in het gekoppelde systeem.

### Met regels werken

Elke regel op het boekhoudscherm heeft in de actiekolom een knop **verwijderen**, zodat een hoofdregel van de boeking kan worden gehaald en niet alleen de gesplitste regels eronder. Het verwijderen van een regel herberekent de totalen direct; controleer daarna het **Unsettled amount** en zorg dat het nog met de factuur overeenkomt.

Regels die u toevoegt, worden genummerd na de regel waartoe ze behoren: een regel die onder positie 1 wordt toegevoegd, wordt **1.1**, de volgende **1.2**. De nummering laat in één oogopslag zien welke gesplitste regels bij welke factuurregel horen wanneer een positie over meerdere rekeningen is verdeeld.

### Een optionele dimensie wissen

Een dimensie die u hebt ingevuld, kunt u weer leegmaken: open de dimensie en gebruik het wisbesturingselement. Dit werkt alleen voor **optionele** dimensies. Een dimensie die voor uw configuratie verplicht is, of die alleen-lezen is, behoudt haar waarde en biedt geen wisbesturingselement; vul in dat geval de juiste waarde in in plaats van te proberen haar te legen.

De Sandbox-testorganisatie die voor de bovenstaande schermafbeeldingen is gebruikt, heeft geen geconfigureerde rekening- en dimensielijsten of factuurregels voor deze flow. Het boekhoudscherm, het splitsen en de export zijn daarom **hier niet getest of afgebeeld**. Gebruik de instellingen-schermafbeeldingen niet als bewijs dat boekhouding of export is geslaagd.

Voor systeemspecifieke instellingen gaat u verder met de [LN-gids](ln.md) of de [M3-gids](m3.md).
