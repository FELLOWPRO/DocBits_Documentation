# Validatiescherm

[Videotheek](../../../video-library.md) · Gebruikers · 1:36 · [Hoofdstukken en ondertiteling](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/invoice-validation-customer/v1/nl.html) · [Transcript](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/invoice-validation-customer/v1/nl.txt)

Vergelijk de OCR-tekst met het origineel en zoek de regel die het veld markeerde.

[Uw eerste factuur in 15 minuten](../../../practice/first-invoice.md) · [Koptekstveldcontrole: waar de gegevens vandaan komen](header-field-check.md) · [Regeluitvoeringslogboeken](../../../administration-and-setup/settings/global-settings/document-types/rule-execution-logs.md)

## Een factuur corrigeren en opslaan als beoordelaar

Vergelijk de oorspronkelijke factuur met de velden en drie factuurregels, corrigeer het factuurnummer, sla op en laad opnieuw om de opgeslagen waarde te controleren. De opname gebruikt een synthetische elektronische factuur en een gewoon beoordelaarsaccount. Deze correctie opslaan staat los van extractietraining, goedkeuring en export.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/invoice-validation-customer/v1/nl.mp4" %}

[Bekijk met ondertiteling](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/invoice-validation-customer/v1/nl.html)

## Een factuur controleren en de verificatie afronden

Volg een factuur van het dashboard tot de overdracht: vergelijk leverancier, datums, factuurnummer, bedragen en valuta met het origineel en lees een melding over een verplicht veld. Selecteer het nummer rechtstreeks op het document, bevestig de koppeling en bewaar de extractieregel met **Regels opslaan**. In dit voorbeeld wordt de gecontroleerde factuur daarna ter goedkeuring doorgestuurd. De beschikbare acties hangen af van je rechten en het proces van je bedrijf.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/invoice-review-customer/v2/nl.mp4" %}

## Het validatiescherm openen en gebruiken

Open een document vanuit het dashboard. In **Veldvalidatie** vergelijk je de bewerkbare velden met het origineel ernaast. Het documenttype en de ingestelde lay-out bepalen welke velden, tabellen en actieknoppen verschijnen. Versleep de scheidingslijn om de velden of het document meer ruimte te geven.

Gebruik de paginabediening bij documenten met meerdere pagina’s en de zoom om kleine tekst te lezen. De pijlen onderaan wisselen tussen documenten en staan los van de paginabediening.

### Oorsprong van het document

Controleer de **Oorsprong van het document** voordat je datums en bedragen bekijkt. Deze bepaalt hoe DocBits datum- en getalnotaties interpreteert; de instelling vertaalt het document niet en wijzigt de interfacetaal niet. Kies de oorsprong die bij het document hoort en vergelijk de waarden met het origineel.

Als je de oorsprong wijzigt, verschijnt een bevestigingsvenster. Ga je verder, dan wordt het document opnieuw verwerkt. Controleer daarna de opnieuw uitgelezen waarden.

## Een veld corrigeren en DocBits de bronlocatie leren

Als het factuurnummer verkeerd is uitgelezen:

1. Selecteer het veld **Factuurnummer**.
2. Dubbelklik op het volledige nummer in het origineel of selecteer het gebied waarin het staat.
3. Controleer het voorgestelde veld en bevestig de koppeling met het vinkje wanneer daarom wordt gevraagd.
4. Controleer de veldwaarde en het gemarkeerde brongebied. Selecteer opnieuw als het nummer onvolledig is of aan het verkeerde veld is gekoppeld.
5. Sla het document op. Gebruik daarnaast **Regels opslaan** en bevestig het venster om de extractietraining te bewaren.

<figure><img src="../../../.gitbook/assets/validation-source-selection-nl-2026.png" alt="Het nummer geselecteerd op het origineel en gekoppeld aan het veld. Bevestig de koppeling voordat je de regel opslaat."><figcaption><p>Het nummer geselecteerd op het origineel en gekoppeld aan het veld. Bevestig de koppeling voordat je de regel opslaat.</p></figcaption></figure>

{% hint style="info" %}
Een vervangende waarde intypen corrigeert dit document, maar maakt niet de koppeling met het brongebied die voor deze extractietraining nodig is. Selecteer de waarde op het origineel, bevestig de koppeling en sla de regel op voor hergebruik bij documenten die DocBits aan dezelfde lay-out toewijst. Meestal komen die van dezelfde leverancier. Training op basis van de afbeelding is niet beschikbaar voor documenten die rechtstreeks als elektronische factuurgegevens zijn gelezen.
{% endhint %}

### De knoppen in de pop-up met de veldwaarde

Als je een gebied op het document selecteert, opent boven de selectie een kleine pop-up met ronde knoppen. Beweeg de aanwijzer over een knop om te lezen wat die doet: de geëxtraheerde waarde verwijderen, leegmaken of de toewijzing bevestigen. De tooltip verschijnt na een korte vertraging en gebruikt dezelfde formulering als de toegankelijke naam van de knop.

## Opslaan, regels bewaren en verder verwerken

| Actie | Resultaat |
| --- | --- |
| **Opslaan** — diskette boven de velden | Bewaart wijzigingen aan het huidige document. Deze actie keurt het document op zichzelf niet goed en exporteert het niet. |
| **Regels opslaan** | Bewaart extractieregels op basis van het document en de koppelingen met brongebieden. Dit staat los van het opslaan van veldwaarden. |
| **Exporteren**, goedkeuring of een andere ingestelde actie | Stuurt het document na de bijbehorende controles naar de volgende ingestelde stap. Actie en nieuwe status hangen af van het proces en je rechten. |

In de video wordt de gecontroleerde factuur ter goedkeuring doorgestuurd. Een knop **Exporteren** garandeert niet dat de factuur al in het doelsysteem voor ERP is aangekomen. Controleer de nieuwe status op het dashboard en eventuele verwerkingsfouten.

## Verplichte velden en validatiemeldingen

Een rode rand of waarschuwingspictogram vraagt aandacht voor een veld. Lees de informatie: er kan een verplichte waarde ontbreken, de extractie kan controle vereisen of een ingestelde controle kan zijn mislukt. Een zichtbare waarde bewijst op zichzelf niet dat het veld geldig is.

Vergelijk leverancier, nummer, datums, bedragen en valuta met het origineel. Controleer bij totalen de betreffende kopvelden en eventuele regels. Verhelp de aangegeven oorzaak voordat je verdergaat.

Sommige meldingen komen van een regel met de ernst **Waarschuwing**. Ze verdwijnen niet vanzelf: selecteer **Erkennen** onder het veld om de waarde te bevestigen, waarna de melding wordt vervangen door **Bevestigd. Als de waarde wordt gewijzigd, wordt er opnieuw om gevraagd.** Wijzig je de waarde daarna, dan komt de waarschuwing terug en moet je haar opnieuw bevestigen. Een veld met een harde fout moet je in plaats daarvan corrigeren — daarvoor is er geen knop.

Als alleen waarschuwingen een opslag of een export tegenhouden, toont het scherm de waarschuwingstekst van het veld in een amberkleurige melding met de knop **Erkennen**, en scrolt het naar dat veld. Dezelfde knop bevestigt alle gewaarschuwde velden in één keer, net als de link onder een veld. Een echte fout levert nog steeds de rode melding **Eén of meer velden moeten worden gevalideerd.** op.

De controles hangen af van het documenttype en de organisatie-instellingen; zie [Automatische controles](automatic-checks-on-the-validation-screen.md).

## De assistent gebruiken

De knop **Assistent** boven de velden toont openstaande validatieproblemen. Open deze en kies **Naar veld** om het betreffende veld te controleren. AI-vragen en suggesties hangen af van activering voor je organisatie en je rechten. Lees de melding in het paneel als ze niet beschikbaar zijn. Suggesties wijzigen het formulier: controleer ze en sla het document op om de wijzigingen te bewaren.

## Stamgegevens selecteren

Velden met een ingestelde zoekfunctie kunnen leveranciers, inkooporders of andere stamgegevens doorzoeken. Open de zoekfunctie bij het veld, beperk de resultaten en selecteer de juiste record. Hierdoor kunnen meerdere gekoppelde velden worden ingevuld: controleer die ook. Deze waarden komen uit stamgegevens en kunnen afwijken van de gedrukte tekst. Zie [Fuzzy Data](fuzzy-data.md).

### Alleen-lezen velden

Een alleen-lezen veld biedt de zoekfunctie niet aan. Alleen-lezen kan komen door een vergrendeld document, je veldrechten of de veldconfiguratie zelf. Zo'n veld behoudt de waarde die een regel of de lay-out erin schrijft; controleer die waarde in plaats van haar opnieuw op te zoeken.

## Factuurregels op het validatiescherm: de geëxtraheerde tabel controleren <a id="review-line-items"></a>

De tabel op het validatiescherm toont de factuurregels die DocBits uit het document heeft gelezen. Vergelijk regels, omschrijvingen, aantallen, prijzen en bedragen met het origineel.

<figure><img src="../../../.gitbook/assets/ai-table-overview-nl.png" alt="Tabelgebied met de tabbladen AI-geëxtraheerde tabel en Geëxtraheerde tabel en vier regels"><figcaption><p>Het tabelgebied: bovenaan de tabbladen, daaronder de kolomkoppen en één rij per regel.</p></figcaption></figure>

### Tabbladen boven de tabel

* **AI-geëxtraheerde tabel:** de tabel die de AI heeft gelezen. Dit tabblad opent als eerste wanneer het document een AI-tabel heeft. Is het grijs met de tooltip *Tabel AI gedeactiveerd: Er is een op maat getrainde tabel in gebruik.*, dan heeft dit document geen AI-tabel: opgeslagen regels hebben de tabel gemaakt, of de AI heeft er geen teruggegeven.
* **Geëxtraheerde tabel:** de klassieke tabel uit getrainde tabelregels.
* **Inkoopordernummer:** de regels van een inkooporder, als de lay-out de inkoopordertabel bevat.

Welke tabbladen verschijnen, hangt af van de ingeschakelde extractiemethoden en de lay-out. Een leeg of ontbrekend tabblad verklaart op zichzelf geen extractieprobleem; zie [Welk extractiepad is gebruikt?](../../../overview-and-basics/faq/document-processing/which-extraction-path-was-used.md).

### De tabel corrigeren met de werkbalk

Klik op een cel om de waarde te wijzigen. In de AI-tabel verwijdert de **x** aan het begin van een rij die rij. De tabelpictogrammen staan in de balk onderaan het scherm; houd de muisaanwijzer op een pictogram om de naam te lezen.

| Pictogram (tooltip) | Gebruik | Beschikbaar |
| --- | --- | --- |
| **Ga naar tabel-extractieweergave** | Tabeltraining voor dit document openen. | Altijd |
| **Lege toegewezen kolommen toevoegen** | Geconfigureerde kolommen toevoegen die de AI niet heeft gevuld, zodat je de waarden kunt typen. | AI-tabel |
| **Niet-toegewezen kolommen weergeven** / **Niet-toegewezen kolommen verbergen** | Kolommen tonen of verbergen die niet aan een geconfigureerde kolom zijn gekoppeld. | Elke tabel |
| **Bloktabelextractie voor deze leverancier** | Tabelextractie uitschakelen voor de lay-out van dit document. De tabel van het document wordt daarbij geleegd. | Altijd |
| **Tabel verwijderen** | De tabel in de editor leegmaken. | AI-tabel |
| **Nieuwe tabelkolom toevoegen** | Een eigen kolom toevoegen. | AI-tabel, alleen beheerders |
| **Nieuwe tabelrij toevoegen** | Een lege rij toevoegen. | AI-tabel |
| **Negeer tabelvalidatie** | De tabelcontroles voor dit document negeren. | Altijd |
| **Tabelkolom herstellen** | Verwijderde kolommen terughalen. | AI-tabel |

Is tabelextractie voor de lay-out uitgeschakeld, dan toont de balk *Tabelextractie is uitgeschakeld* en het pictogram **Leverancier deblokkeren** in plaats van deze pictogrammen.

Deze wijzigingen betreffen het huidige document; sla het op om ze te bewaren. Herbruikbare tabeltraining, AI-tags en de training van kopvelden zijn afzonderlijke handelingen. Zie [Kolommen en correcties](../ai-table/columns-and-corrections.md), [AI-tabeltags](../ai-table/ai-table-tags.md) en [Tabeltraining](../../../administration-and-setup/setup/document-training/training-line-fields-table-training/README.md). Hoe je de AI de tabel opnieuw laat lezen, staat bij [De AI-tabel opnieuw extraheren](../ai-table/README.md#re-extract-the-ai-table).

### Symbolen in de tabel

* **Rood uitroepteken in een cel of aan het begin van een rij:** een waarde of de rij doorstaat een controle niet. Houd de muisaanwijzer erop om de melding te lezen.
* **Groen vinkje of waarschuwingsdriehoek in een cel:** de zoekactie heeft wel of geen passend stamgegevensrecord gevonden.
* **Klein symbool naast een kolomnaam in de AI-tabel:** toont hoe de AI de kolom heeft gekoppeld. Je ziet het alleen als je toegang hebt tot de analyses.
* **Training toegepast** of **Geen training toegepast** onder de AI-tabel: geeft aan of de laatste run een opgeslagen training heeft gebruikt.

### Wat de goedkeuring blokkeert

De tabel houdt het document in deze gevallen tegen:

* Een verplichte kolom is leeg in een rij, of een cel die bevestigd moet worden is niet bevestigd.
* Een datum, getal of bedrag kan niet als zodanig worden gelezen.
* Het regeltotaal klopt niet met aantal, eenheidsprijs, toeslagen en korting.
* Een gevulde kolom is niet gekoppeld terwijl niet-gekoppelde kolommen worden getoond. Koppel de kolom of verberg de niet-gekoppelde kolommen.

Wijkt de som van de regeltotalen af van het nettobedrag in de kop, dan kan een waarschuwing het document tegenhouden totdat je **Erkennen** kiest.

**Negeer tabelvalidatie** laat dit ene document zonder de tabelcontroles door. Een beheerder kan hetzelfde voor een heel documenttype doen met **Tabelvalidatie overslaan** in de instellingen van het documenttype. Meldingen kunnen nog in de rijen verschijnen en de kopcontroles blijven gelden. De meldingen en oplossingen staan in [Problemen met tabelextractie oplossen](../../../overview-and-basics/faq/document-processing/table-extraction-troubleshoot.md).

Lees de bevestiging voordat je een nieuwe AI-extractie toepast: bestaande koppelingen met inkooporders kunnen worden verwijderd en moeten dan opnieuw worden gemaakt.

## Documentweergave en samenwerking

Beweeg de aanwijzer over een pictogram om de naam te lezen. Sommige hulpmiddelen vereisen bepaalde modules, documenttypen of rechten.

| Hulpmiddel | Gebruik |
| --- | --- |
| **Vergrootglas** en zoom | Kleine details in het origineel bekijken. |
| **Afbeelding openen in nieuw venster** | Dezelfde afbeelding in een apart venster tonen, bijvoorbeeld op een tweede monitor. De interface vermeldt dat dit een Chrome-functie is. |
| **Sneltoetsen** | De hulp openen; zie [Sneltoetsen](keyboard-shortcuts.md). |
| **Taken** | Intern werk voor een persoon of groep aanmaken en volgen. |
| **Activiteitenstroom** | Vastgelegde activiteiten van het document bekijken. |
| **Goedkeuringsgeschiedenis** | Goedkeuringen en afwijzingen bekijken wanneer de functie is ingeschakeld. |
| **Annotatiemodus** | Notities op het document plaatsen als annotaties zijn ingeschakeld. |
| **Merge / add pages** | Documenten combineren of ontbrekende pagina’s toevoegen via het beschikbare venster. Controleer de gekozen pagina’s voordat je bevestigt. |
| **OCR-weergave** | Reeds herkende tekst bekijken. Het openen start geen nieuwe OCR-extractie. De functie is niet beschikbaar voor bepaalde elektronische documenten. |
| **Ticket aanmaken** | Een ondersteuningsverzoek met documentcontext en probleembeschrijving voorbereiden. Interne taken worden apart behandeld. |
| **Scriptlogboeken** | Meldingen van documentscripts bekijken als de module is ingeschakeld. Dit is een logboekweergave, geen scripteditor. |

## Meer opties en beheerinstellingen

Bij facturen opent **Meer opties → Documentstroom** het verwerkingsverloop. Afhankelijk van toegang en inrichting kan het menu ook documentsplitsing, een koppeling naar de lay-outsjabloon en extractie-instellingen voor de lay-out van dit document bevatten.

**Gebruik E-tekst indien beschikbaar**, **Gebruik gestructureerde extractie (AI)** en **AI-model** zijn extractie-instellingen voor de lay-out die DocBits voor dit document heeft herkend, geen gewone veldcorrecties. Alleen bevoegde beheerders kunnen ze wijzigen. Volg de herstartbevestiging als nieuwe verwerking nodig is. Een lay-outsjabloon stelt het validatieformulier in en wijzigt niet de gedrukte vormgeving van de factuur. Zie [AI-model per leverancier](supplier-specific-ai-model-for-field-and-table-extraction.md).

## Als je niet kunt bewerken of doorgaan

Lees de weergegeven reden: het document kan vergrendeld, alleen-lezen, in een andere status of beperkt voor je rol zijn. Los validatiemeldingen op en overleg met de verantwoordelijke collega of beheerder over toegang en instellingen. Blijft de fout bestaan, raadpleeg dan [Problemen oplossen](troubleshooting/README.md) of bereid een ticket voor met het document en de exacte melding.

Zie voor de pagina-indeling [Een pdf splitsen en de pagina’s ordenen](../dashboard/manual-pdf-splitting.md).
