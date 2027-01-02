---
description: "Referentie voor alle rijacties van het dashboard: het duplicaatpictogram en elke optie van het actiemenu, met doel, effect, zichtbaarheid en risico's."
---

# Rijacties

De actiekolom van het dashboard bevat per document twee dingen: een pictogram dat op mogelijke duplicaten wijst en het actiemenu met de drie puntjes. Deze pagina legt elke optie uit: waarvoor ze dient, wat ze precies met het document doet, wie ze ziet en waarop u moet letten.

Welke opties u ziet, hangt af van uw rechten, de documentstatus, de instellingen van uw organisatie en de actieve modules. Een optie die niet op een document van toepassing is, wordt niet getoond. Ontbreekt een verwachte optie, controleer dan eerst de voorwaarden in de onderstaande tabel en vraag daarna uw beheerder.

<!-- screenshots pending: duplicate panel, restart workflows confirmation, workflow log panel, e-invoice download options -->

<figure><img src="../../../.gitbook/assets/row-actions-menu-0101-nl.png" alt="Acties voor een pdf-factuur die klaar is voor validatie" width="248"><figcaption><p>Open het menu met de drie puntjes in de rij. Voor deze factuur zijn tien acties beschikbaar. De opties voor workflows hangen af van de voorwaarden verderop.</p></figcaption></figure>

## Alle opties in één overzicht

| Optie | Wat ze doet | Getoond wanneer |
| --- | --- | --- |
| Duplicaatpictogram (oranje) | Opent het duplicatenpaneel om gerelateerde documenten te vergelijken. Wijzigt niets. | Het document heeft mogelijke duplicaten. |
| **Valideren** | Opent het document in het validatiescherm. | U mag het document bewerken en het is niet actief in verwerking, in een workflow, bezig met herstarten, voltooid, in een foutstatus of in afwachting van kwaliteitsbevestiging. |
| **Toewijzen aan** | Wijst het document toe aan een gebruiker of groep. | U mag het document bijwerken, het is niet voltooid, in een workflow, actief in verwerking of bezig met herstarten, en de instelling **Toewijzen aan** staat het u toe. |
| **Documentstroom** | Toont de verwerkingsstappen als genummerde kaarten. | Altijd. |
| **Download** | Slaat het originele bestand op. | U mag het document bekijken en het is niet actief in verwerking of bezig met herstarten. |
| **Previewbestanden downloaden** | Slaat de leesbare preview-pdf van een elektronisch document op. | Het document heeft een previewbestand. |
| **Opnieuw starten** | Verwerkt het document opnieuw vanuit het originele bestand. Verwijdert geëxtraheerde gegevens. | Beheerders, of gebruikers die de instelling **Opnieuw starten** toestaat, afhankelijk van de status. |
| **Opnieuw beginnen met pagina's** | Zoals **Opnieuw starten**, beperkt tot de eerste pagina's. | Zoals **Opnieuw starten**, maar niet zolang het document op kwaliteitsbevestiging wacht. |
| **Werkprocessen opnieuw starten** | Voert de workflows van de huidige status opnieuw uit. Behoudt alle gegevens. | Beheerders, Workflows ingeschakeld, en alleen in bepaalde statussen. |
| **Documentlogboeken** | Toont de vastgelegde geschiedenis van het document. | Altijd. |
| **Workflowlogboeken** | Toont de workflow-uitvoeringen van het document. | Beheerders, Workflows ingeschakeld. |
| **Logboeken van regeluitvoering** | Toont wat regels met het document hebben gedaan. | Beheerders, en het documenttype gebruikt een regelfunctie. |
| **Analyseren** | Opent de analyse van het document door de assistent. | De **Validatieassistent** is ingeschakeld. |
| **Verwijderen** | Verwijdert het document na bevestiging. | U mag het verwijderen en het is niet voltooid, geëxporteerd, in een workflow, actief in verwerking of bezig met herstarten. |

Verdere opties verschijnen alleen in bijzondere situaties, zie [Voorwaardelijke opties](#voorwaardelijke-opties).

## Dubbele resultaten weergeven (oranje pictogram)

**Doel:** nagaan of een document al eerder is geïmporteerd of ingevoerd.

Het oranje duplicaatpictogram verschijnt naast het actiemenu van een document met mogelijke duplicaten. De tooltip luidt **Dubbele resultaten weergeven**. Kies het pictogram om het duplicatenpaneel onder de tabel te openen en de gerelateerde documenten te vergelijken. Het pictogram toont alleen informatie en wijzigt geen enkel document.

Hoe DocBits duplicaten herkent, wordt per documenttype ingesteld, zie [Duplicaatdetectie](../../../administration-and-setup/settings/global-settings/document-types/more-settings/duplicate-document-handling.md). Het pictogram is een ander bedieningselement dan het rode uitroepteken achter het menu, dat aangeeft dat het document opnieuw moet worden gestart.

<figure><img src="../../../.gitbook/assets/row-actions-dup-0102-nl.png" alt="Mogelijk dubbel document met bestandsnaam, aantal pagina’s, importdatum en status" width="599"><figcaption><p>Vergelijk het gevonden bestand met het geselecteerde document. Een zoekresultaat alleen bewijst nog niet dat het om een duplicaat gaat.</p></figcaption></figure>

## Valideren

**Doel:** het document controleren en corrigeren.

**Valideren** opent het document in het validatiescherm, precies als het selecteren van de rij. U ziet de optie als u het document mag bewerken en de status het toestaat. Ze wordt niet aangeboden voor documenten die actief in verwerking zijn, in een workflow staan, opnieuw worden gestart, voltooid zijn, een foutstatus hebben of op kwaliteitsbevestiging wachten.

## Toewijzen aan

**Doel:** een document overdragen aan de persoon of het team dat het moet verwerken.

**Toewijzen aan** opent een dialoogvenster. Kies desgewenst eerst een suborganisatie, bepaal of het document naar een **User** (gebruiker) of een **Group** (groep) gaat, selecteer daarna de gebruiker of groep en bevestig. Daarna wordt de lijst vernieuwd.

U ziet de optie als u het document mag bijwerken, het document niet is voltooid, niet in een workflow staat, niet actief in verwerking is of wordt herstart, en de instelling **Toewijzen aan** van uw organisatie het toestaat: **Alleen voor Admin** (alleen beheerders, de standaardwaarde) of **Alle gebruikers**. Zie [Dashboardinstellingen](../../../administration-and-setup/settings/global-settings/dashboard/README.md).

<figure><img src="../../../.gitbook/assets/row-actions-assign-0101-nl.png" alt="Keuze van de suborganisatie en de ontvanger" width="400"><figcaption><p>Kies een gebruiker of een groep. Controleer de ontvanger voordat u de toewijzing opslaat.</p></figcaption></figure>

## Documentstroom

**Doel:** begrijpen welke verwerkingsstappen een document heeft doorlopen en waar het vastzit.

**Documentstroom** is voor elk document beschikbaar en opent de verwerkingsgeschiedenis op een eigen pagina als genummerde kaarten met module, status, duur en logboeken per stap. Zie [Documentstroom](document-flow.md) voor het lezen van de kaarten.

<figure><img src="../../../.gitbook/assets/row-actions-flow-0101-nl.png" alt="Voortgang van de factuur in de documentstroom" width="320"><figcaption><p>Van de 15 stappen zijn er 12 voltooid en staan er 3 in de wacht. De voortgang is dus 80%.</p></figcaption></figure>

## Download

**Doel:** het originele bestand terugkrijgen.

**Download** slaat het originele bestand van het document op. De optie wordt getoond als u het document mag bekijken en het niet actief in verwerking is of wordt herstart. Verdere opties zoals **Download ZugferdPDF**, **Download Peppol** of **Download annotated** verschijnen alleen als het document dat formaat heeft; zie [Voorwaardelijke opties](#voorwaardelijke-opties).

## Previewbestanden downloaden

**Doel:** een elektronisch document (bijvoorbeeld een e-factuur) in leesbare vorm bekijken.

**Previewbestanden downloaden** slaat de leesbare preview-pdf op die DocBits voor een elektronisch document heeft gemaakt. De optie wordt alleen getoond voor documenten met zo'n previewbestand; gescande of gewone pdf-documenten hebben dat normaal gesproken niet.

<figure><img src="../../../.gitbook/assets/row-actions-xml-0102-nl.png" alt="Actiemenu van een XML-factuur met twee downloadopties" width="243"><figcaption><p>Met ‘Download’ slaat u het oorspronkelijke XML-bestand op. Kies ‘Previewbestanden downloaden’ om de factuur als leesbaar pdf-bestand op te slaan.</p></figcaption></figure>

## Opnieuw starten

**Doel:** een document helemaal opnieuw verwerken, bijvoorbeeld nadat u instellingen hebt gewijzigd die de extractie beïnvloeden, of wanneer de verwerking met een fout is geëindigd.

**Opnieuw starten** verwerkt het document opnieuw vanuit het originele bestand. DocBits verwijdert de geëxtraheerde gegevens, de PO-matchingstatus, waarschuwingen, de groepstoewijzing en het exportlogboek van het document en doorloopt de hele verwerking opnieuw. Uw correcties blijven niet behouden.

**Wie ziet het:** beheerders, of andere gebruikers als de instelling **Opnieuw starten** van de organisatie het toestaat (**Alleen voor Admin**, **Alleen Admin en Toegewezen**, **Alle gebruikers**) en zij het document mogen bijwerken. Voor niet-beheerders moet de status **Klaar voor validatie**, een foutstatus of **Exportfout** zijn, of het document is gemarkeerd als opnieuw te starten. Voltooide documenten kunnen niet opnieuw worden gestart.

**Beperkingen:** een document dat al wordt verwerkt, kan niet opnieuw worden gestart, tenzij het is gemarkeerd als opnieuw te starten. Als uw organisatie voltooide documenten vergrendelt, wordt een vergrendeld document geweigerd. Een document dat op kwaliteitsbevestiging wacht, wordt alleen bevestigd en niet opnieuw geëxtraheerd.

{% hint style="warning" %}
Opnieuw starten verwijdert de geëxtraheerde gegevens en uw correcties. Controleer eerst de verwerkingsmeldingen (zie [Documentstroom](document-flow.md)) en gebruik [Werkprocessen opnieuw starten](#werkprocessen-opnieuw-starten) als alleen de workflows opnieuw moeten draaien.
{% endhint %}

## Opnieuw beginnen met pagina's

**Doel:** alleen de eerste pagina's van een zeer lang document verwerken, of alle pagina's van een document dat was afgekapt.

**Opnieuw beginnen met pagina's** doet hetzelfde als **Opnieuw starten**, maar vraagt eerst hoeveel pagina's moeten worden verwerkt. Kies **Alle pagina's** om het hele bestand te verwerken. Kies **Variëren van** voor een deel van het bestand en vul rechts de laatste pagina in. De verwerking begint altijd op pagina 1 en eindigt standaard op pagina 5. Klik op **Opnieuw starten**. Het document wordt opnieuw vanuit het originele bestand verwerkt, met alleen de pagina's tot dat getal. De limiet wordt bij het document opgeslagen, dus latere gewone herstarts behouden haar totdat u **Alle pagina's** kiest. Ongeldige waarden worden geweigerd.

Dezelfde zichtbaarheidsregels als bij **Opnieuw starten** gelden, en de optie is niet beschikbaar zolang een document op kwaliteitsbevestiging wacht. Dezelfde waarschuwing over verwijderde gegevens geldt ook hier.

<figure><img src="../../../.gitbook/assets/row-actions-range-0101-nl.png" alt="Paginabereik beperkt tot de eerste pagina" width="420"><figcaption><p>Het bereik begint altijd op pagina 1. Vul rechts een 1 in om alleen de eerste pagina te verwerken.</p></figcaption></figure>

<figure><img src="../../../.gitbook/assets/row-actions-all-0101-nl.png" alt="Alle pagina’s geselecteerd" width="420"><figcaption><p>Selecteer alle pagina’s om de eerdere limiet bij de volgende herstart op te heffen.</p></figcaption></figure>

## Werkprocessen opnieuw starten

**Doel:** de workflows van een document opnieuw uitvoeren zonder het opnieuw te extraheren.

**Werkprocessen opnieuw starten** laat de vastgelegde gegevens ongewijzigd. De workflows die bij de huidige status van het document horen, worden opnieuw uitgevoerd. Een bevestigingsvenster toont hoeveel documenten het betreft; daarna meldt een bericht hoeveel workflows zijn gestart, overgeslagen of mislukt. Een document telt als mislukt als geen enkele workflow kon draaien, bijvoorbeeld door een wachttijd of een uitvoeringslimiet.

De optie wordt aan beheerders getoond als Workflows zijn ingeschakeld, en alleen voor documenten die op beoordeling of goedkeuring wachten, zijn afgewezen of een foutstatus hebben. Geëxporteerde documenten zijn bewust uitgesloten om dubbel exporteren te voorkomen. De resultaten staan in de [Workflowlogboeken](../../../administration-and-setup/workflow/workflow-logs.md).

Schakel onder **Alle overeenkomende workflows** de workflows uit die je niet opnieuw wilt starten. Controleer het aantal op de knop voordat je bevestigt. Klik op **Annuleren** om het venster te sluiten zonder workflows opnieuw te starten.

<figure><img src="../../../.gitbook/assets/row-actions-bulk-0102-nl.png" alt="Twee geselecteerde workflows voor één factuur, ‘Factuur goedkeuren’ en ‘Betaaltermijn controleren’" width="560"><figcaption><p>In dit voorbeeld geeft de 1 in de vraag aan dat je één document hebt geselecteerd. De 2 op de knop geeft aan hoeveel workflows opnieuw starten.</p></figcaption></figure>

## Documentlogboeken

**Doel:** zien wat er met een document is gebeurd en wie de status heeft gewijzigd.

**Documentlogboeken** opent een venster met de vastgelegde vermeldingen (**Gewijzigd Door/Op**, **Beschrijving**, **Vorige Status**, **Huidige Status**). Zie [Documentlogboeken](README.md#documentlogboeken) in de dashboardhandleiding voor de details van het venster. De optie wordt altijd getoond.

<figure><img src="../../../.gitbook/assets/row-actions-logs-0101-nl.png" alt="Kolomkoppen van het documentlogboek" width="800"><figcaption><p>Vergelijk de laatste twee kolommen om de statuswijziging te zien. Links ziet u wie wat heeft gewijzigd en wanneer.</p></figcaption></figure>

## Workflowlogboeken

**Doel:** nagaan welke workflows voor het document zijn uitgevoerd en met welk resultaat.

**Workflowlogboeken** opent een zijpaneel naast de tabel met de workflow-uitvoeringen van het document; het kan als volledige pagina worden geopend. De optie wordt aan beheerders getoond als Workflows zijn ingeschakeld. Zie [Workflowlogboeken](../../../administration-and-setup/workflow/workflow-logs.md).

<figure><img src="../../../.gitbook/assets/row-actions-logs-0102-nl.png" alt="Geslaagde uitvoering van ‘Factuur goedkeuren’ met datum, tijd en duur" width="635"><figcaption><p>Het groene vinkje geeft aan dat de workflow is geslaagd. Klik op de pijl links van de naam om de details van deze uitvoering te bekijken.</p></figcaption></figure>

## Logboeken van regeluitvoering

**Doel:** uitzoeken waarom een validatie-, transformatie- of lay-outselectieregel afging, een waarde wijzigde of zweeg.

**Logboeken van regeluitvoering** opent het regellogboek van het document in een dialoogvenster op volledig scherm; het document en het documenttype zijn al ingevuld. De weergave is alleen-lezen. De optie wordt aan beheerders getoond als het documenttype Lay-outs beheren, Transformatieregels of Aangepaste validatieregels gebruikt. Zie [Regeluitvoeringslogboeken](../../../administration-and-setup/settings/global-settings/document-types/rule-execution-logs.md).

<figure><img src="../../../.gitbook/assets/row-actions-rules-0101-nl.png" alt="Filters voor de uitvoering van regels" width="508"><figcaption><p>Kies het type regel en controleer of de regel is uitgevoerd en met welk resultaat.</p></figcaption></figure>

## Analyseren

**Doel:** een uitleg krijgen over hoe het document is verwerkt, inclusief tijdsduren.

**Analyseren** opent de analyse van het document door de assistent in een paneel naast de tabel; in smalle vensters ligt het paneel over de tabel. Kiest u **Analyseren** opnieuw voor hetzelfde document, dan start de analyse opnieuw. De optie is beschikbaar als een beheerder de **Validatieassistent** heeft ingeschakeld in de bedrijfsinformatie (sectie Assistants); zie [Bedrijfsinformatie](../../../administration-and-setup/settings/global-settings/company-information/README.md). Dezelfde analyse opent ook vanuit het statusvenster. Zijn er voor het document geen verwerkingstijden vastgelegd, dan meldt het paneel dat.

<figure><img src="../../../.gitbook/assets/row-actions-analysis-0101-nl.png" alt="Verwerkingstijd per fase" width="380"><figcaption><p>De extractie duurde 4,46 seconden. De wachttijden staan apart vermeld. Sommige technische fasen hebben een Engelse naam.</p></figcaption></figure>

## Verwijderen

**Doel:** documenten verwijderen die u niet nodig hebt, zoals testuploads of duplicaten.

**Verwijderen** haalt het document uit het dashboard nadat u de waarschuwing **Waarschuwing: Dit document wordt verwijderd.** hebt bevestigd. U hebt het recht nodig om het document te verwijderen. Documenten die al zijn geëxporteerd of voltooid, en documenten die worden verwerkt (actief, in een workflow, bezig met herstarten), kunnen niet worden verwijderd.

Verwijderen markeert het document als verwijderd (soft delete); zie [Bewaartermijn van documenten](../../../administration-and-setup/settings/document-processing/documents-expiry.md) voor hoe lang verwijderde documenten worden bewaard. Als u meerdere documenten tegelijk verwijdert en sommige niet kunnen worden verwijderd, geeft een bericht de redenen.

<figure><img src="../../../.gitbook/assets/row-actions-delete-0101-nl.png" alt="Waarschuwing vóór het verwijderen" width="518"><figcaption><p>Kies ‘Annuleren’ om het document te behouden.</p></figcaption></figure>

## Voorwaardelijke opties

Deze opties verschijnen alleen in bijzondere situaties.

| Optie | Getoond wanneer | Effect |
| --- | --- | --- |
| **Download ZugferdPDF**, **Download Peppol**, **Download annotated** | De voorwaarden van **Download** gelden en het document heeft dat formaat. | Slaat het bestand in dat formaat op. |
| **Go to export** | Het document heeft een exportresultaat met een adres. | Opent het exportadres in een nieuw browsertabblad. |
| **Restart export** | U mag het document bijwerken en de status is **Exportfout** of het document is gemarkeerd als opnieuw te starten. | Start de export opnieuw. |
| **Opnieuw proberen mislukte export** | Status **Exportfout**. | Herhaalt de export alleen voor de doelen die zijn mislukt. |
| **Return to validation** | U bent beheerder en de organisatie-optie **Terug naar validatie (geëxporteerde documenten)** staat aan. | Zet een geëxporteerd document terug naar validatie. |
| **Unarchive** | Het document is gearchiveerd en u mag het bijwerken. | Haalt het document uit het archief terug. |
| **Export history** | De status is **Exportfout**, **Voltooid** of **Geëxporteerd**. | Toont de exportpogingen van het document. |

Lees eerst de exportfout voordat u een export meerdere keren herhaalt; de oorzaak ligt meestal in de mapping of in het ontvangende systeem.

## Gerelateerde pagina's

* [Dashboard](README.md)
* [Documentstatus](document-status.md)
* [Documentstroom](document-flow.md)
