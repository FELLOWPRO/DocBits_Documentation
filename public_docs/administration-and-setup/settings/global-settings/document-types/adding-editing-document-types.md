# Documenttypen toevoegen/bewerken

Beheerders kunnen een aangepast documenttype maken of de instellingen van een bestaand type wijzigen. Open **Instellingen → Documentverwerking → Documenttypen** (zijbalkgroep **Documentverwerking**). De pagina maakt onderscheid tussen de ingebouwde **Standaarddocumenttypen** en **Aangepaste documenttypen**.

<figure><img src="../../../../.gitbook/assets/doctypes-activation-20261207-nl.png" alt="De pagina Documenttypen: de sectie Standaarddocumenttypen met de kaart Factuur, met de schakelaars Activeren en Extraction, het tandwiel Meer instellingen en de koppelingen Indelingen, Velden, Tabellen, Validatieregels, Transformatieregels, Scripts, Modeltraining, E-Doc, Document-subtypen en Logboeken; de andere kaarten tonen minder koppelingen."><figcaption><p>Open via de kaart van een documenttype de instelling die u wilt wijzigen. De kaart Factuur biedt de meeste koppelingen, omdat voor dit type validatie- en transformatieregels zijn ingeschakeld.</p></figcaption></figure>

## Een aangepast documenttype maken

1. Scroll naar **Aangepaste documenttypen** en selecteer **+ Nieuw**. De standaardtypen die door DocBits worden geleverd, kunnen niet worden verwijderd; maak een aangepast type aan voor een nieuwe categorie.
2. In **Creëren** voert u een duidelijke **Naam** in. Selecteer **Tabel beschikbaar** als dit documenttype tabellen met regels nodig heeft. Kies **Auto** voor modeltraining met voorbeelddocumenten of **Regex** voor herkenning op basis van patronen. De **Beschrijving** en de keuze tussen **Auto** en **Regex** sturen alleen de stappen van de wizard; de beschrijving wordt niet bij het documenttype opgeslagen.
3. Selecteer **Volgende** om het documenttype aan te maken en de configuratie voort te zetten. **Volgende slaat het nieuwe type vanaf dit moment op**; het is niet slechts een voorbeeldweergave. Voer geen testnaam in binnen een productieorganisatie.
4. Voor **Auto** uploadt u minimaal **10 voorbeelddocumenten** voordat u doorgaat. Voor **Regex** maakt u minimaal **twee patronen** aan. Deze vereisten komen uit de huidige aanmaakstroom. Zie [Modeltraining](model-training/README.md) voor trainingsdetails.
5. Onder **Velden en groepen** maakt u de benodigde groepen (tabblad **Groepen**) en ten minste één veld (tabblad **Velden**) aan. Als **Tabel beschikbaar** is geselecteerd, gaat u verder naar de tabelstap (tabbladen **Tabellen** en **Kolommen**) en configureert u de tabel. Selecteer **Finish** wanneer de vereiste configuratie is voltooid.
6. Zet **Activeren** aan op de kaart van het nieuwe type. **Een nieuw documenttype is standaard inactief**; het verwerkt geen documenten totdat u het activeert. Als u de wizard verlaat vóór **Finish**, blijft het reeds opgeslagen type in een onvolledige, inactieve toestand in de lijst staan.

### Naamregels

* De naam is verplicht en mag letters, cijfers, spaties, koppeltekens en underscores bevatten.
* DocBits zet spaties om in underscores en de naam in hoofdletters; de **Titel** blijft zoals u die hebt getypt.
* De naam moet uniek zijn en mag niet overeenkomen met een standaarddocumenttype (bijvoorbeeld orderbevestiging) of met een van uw eigen typen.
* De naam kan na het aanmaken niet meer worden gewijzigd. Om een andere naam te gebruiken, maakt u een nieuw type aan.

<figure><img src="../../../../.gitbook/assets/dbdc180-custom-new-nl.png" alt="Sectie Aangepaste documenttypen met de knop Nieuw"><figcaption><p>Met de knop Nieuw start u de wizard voor het maken van een aangepast documenttype.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/doctypes-create-wizard-20261207-nl.png" alt="De pagina Nieuw documenttype maken met de stappen Creëren, Uploaden en Velden en groepen, de velden Naam en Beschrijving, het selectievakje Tabel beschikbaar, de knoppen Auto en Regex en Volgende"><figcaption><p>Kies het type en de herkenningsmethode voordat u op Volgende selecteert.</p></figcaption></figure>

## Een bestaand documenttype bewerken

Zoek de kaart van het type onder **Standaarddocumenttypen** of **Aangepaste documenttypen**. De besturingselementen op elke kaart hebben verschillende functies:

| Besturingselement | Wat het doet |
| --- | --- |
| **Activeren** | Schakelt de verwerking van dit documenttype in of uit. Controleer de huidige status voordat u dit wijzigt. |
| **Extraction** | Wisselt tussen de extractiemodi **Flex** en **Fix**; het activeert of deactiveert het documenttype niet. Beweeg de muis over de schakelaar om de huidige modus te zien. Dit kan alleen voor aangepaste documenttypen worden gewijzigd; voor standaardtypen wijst DocBits de wijziging met een foutmelding af. |
| **Instellingen** (tandwiel) | Opent **Meer instellingen** voor dit documenttype. |
| **Indelingen** | Opent de validatie-indeling. Zie [Navigeren in de Lay-outbouwer](layout-manager/navigating-the-layout-manager.md). |
| **Velden** | Opent de veldconfiguratie. Zie [Velden toevoegen en bewerken](fields/adding-and-editing-fields.md). |
| **Tabellen** | Opent de tabelkolommen van dit documenttype. |
| **Validatieregels** | Opent de [aangepaste validatieregels](custom-validation-rules.md) van dit documenttype. Wordt getoond wanneer de regelbeheerder beschikbaar is. |
| **Transformatieregels** | Opent de [transformatieregels](transformation-rules/) van dit documenttype. Wordt getoond wanneer de regelbeheerder beschikbaar is. |
| **Scripts** | Opent verwerkingsscripts wanneer die functie beschikbaar is. |
| **Modeltraining** | Opent trainingsgegevens en modelopties. |
| **E-Doc** | Opent de instellingen voor elektronische documenten wanneer beschikbaar. Zie [e-docs](edi/README.md). |
| **Document-subtypen** | Opent de subtypinstellingen; zie [Document Sub Types](document-sub-types.md) (Document-subtypen). |
| **Logboeken** | Opent de [Uitvoeringslogboeken van regels](rule-execution-logs.md) van dit documenttype, één regel per geëvalueerde regel. Wordt getoond wanneer Manage Layouts, Aangepaste validatieregels of Transformatieregels is ingeschakeld. |

**Indelingen**, **Velden**, **Tabellen**, **Modeltraining** en **Document-subtypen** worden altijd getoond; de overige koppelingen hangen af van de ingeschakelde functies van de organisatie. Open de betreffende sectie, voer de beoogde wijziging daar door en controleer een voorbeelddocument in de validatieweergave voordat u het bijgewerkte type in de normale verwerking gebruikt.

## Een aangepast documenttype verwijderen

Aangepaste typen tonen een prullenbakpictogram op hun kaart; standaardtypen niet. Nadat u **Are you sure?** met **Verwijderen** hebt bevestigd, wordt het type verwijderd samen met zijn veldgroepen, velden, veldvalidatieregels, tabellen en tabelkolommen. Bestaande documenten worden niet gewijzigd en in de interface is er geen ongedaanmaking. Zie [Documenttypen](README.md#een-aangepast-documenttype-verwijderen).
