# Regelbeheer

Regelbeheer (**Rule Management**) bepaalt wat DocBits doet wanneer een factuur niet overeenkomt met de bijbehorende inkooporder (PO): bijvoorbeeld wanneer hoeveelheid, eenheidsprijs, extra kosten of belasting afwijken. Een regelset beschrijft per soort afwijking of de factuurwaarden worden geaccepteerd, of in plaats daarvan de PO-waarden worden gebruikt, en hoe een resterend verschil in de export wordt doorgegeven (bijvoorbeeld als regelkosten of als debet-/creditnota).

Gebruik het wanneer u naar een ERP exporteert en uw proces een gedefinieerde afhandeling van PO-afwijkingen vereist. Regelsets worden bewerkt door beheerders, meestal samen met degene die verantwoordelijk is voor de mapping van de ERP-export. Een regelset is een TOML-bestand: het kan worden gekozen als mappingbestand van een M3-export (zie [Exporteren](../export.md), optie **Select TOML**) en stuurt dus ook wat naar het ERP wordt verzonden.

## Waar vindt u het

**Instellingen** → **Documentverwerking** → **Stamgegevens opzoeken** → **Regelbeheer** (naast **Waardenlijsten**). Als het item niet zichtbaar is, kan een beheerder onder **Instellingen** → **Module** controleren of de module Rule Management is ingeschakeld.

<figure><img src="../../../../.gitbook/assets/s150-rule_management-nl.png" alt="Lijst van Rule Management met de knop New; namen van regelsets zijn afgeschermd"><figcaption><p>Lijst van Rule Management. Geconfigureerde namen zijn in dit voorbeeld afgeschermd.</p></figcaption></figure>

## De lijst met regelsets

| Kolom | Betekenis |
| --- | --- |
| **Name** | Naam van de regelset. Items met een oranje label **Default** zijn sjablonen die met DocBits worden meegeleverd. |
| **Description** | Korte samenvatting van wat de regelset afhandelt. |
| **Last Modified By** | Gebruiker die de regelset het laatst heeft gewijzigd. |
| **Last Modified At** | Tijdstip van de laatste wijziging. |
| **Actions** | Het rijmenu (drie puntjes) biedt **Edit**, **Duplicate** en **Delete**. **Delete** wordt voor **Default**-rijen niet aangeboden. |

**Name** en **Description** kunnen worden gesorteerd en gefilterd; de lijst toont 25 rijen per pagina.

Klik op **Nieuw** om een regelset aan te maken. Een nieuwe regelset begint met het standaardsjabloon wanneer dat beschikbaar is; de **Name** is verplicht voordat u kunt opslaan. Klik op een rij (of kies **Edit**) om de editor te openen.

{% hint style="info" %}
**Default**-sjablonen zijn alleen-lezen: ze openen als "View Template", hun regelselectievakjes, **Save** en **Test Export Json** zijn uitgeschakeld en ze kunnen niet worden verwijderd. Om er een aan te passen, dupliceert u het. De kopie krijgt het achtervoegsel "(Copy)" en kan vrij worden bewerkt.
{% endhint %}

## De editor

<figure><img src="../../../../.gitbook/assets/s150-rule_detailed_editing-nl.png" alt="Regeleditor met de velden Name en Description, een rij Add Rule met een keuzelijst Section, de regeltabel met de kolommen Active, Name en Section en het TOML-bestand rechts"><figcaption><p>Regeleditor: de regels links, het onderliggende TOML-bestand rechts.</p></figcaption></figure>

* **Name** en **Description** identificeren de regelset in de lijst.
* **Add Rule**: voer een regelnaam in, kies de **Section** waarop de regel van toepassing is (**Cost Lines**, **Tax Lines**, **Position Lines**, **Line Charges** of **Header Charges**) en klik op **Add Rule**. De sectie **Position Lines** wordt in de regeltabel als **Receipt Lines** getoond.
* De regeltabel toont elke regel met het selectievakje **Active**, de **Name** en de **Section**, plus een menu **Actions** (drie puntjes) met **Delete** voor de regel. Regels die niet actief zijn, worden niet toegepast.
* Klik op een regel om die te selecteren. De knop **Add Rule** verandert dan in **Update Rule** (met **Cancel**) en de panelen **Criteria** en **Actions** voor die regel openen (zie hieronder).
* Het paneel **TOML-File** toont de volledige configuratie van de regelset als tekst. Regels die u toevoegt, worden erin geschreven; gevorderde gebruikers kunnen het bestand rechtstreeks bewerken.
* **Save** slaat de regelset op.
* **Test Export Json** opent een testpaneel: voer een **Document id** in en klik op **Test**. Het toont de export-JSON die het document op dit moment oplevert met de exportconfiguratie die voor het documenttype is opgeslagen. Regelwijzigingen verschijnen daar pas nadat het TOML-bestand is opgeslagen en in de exportinstellingen is toegewezen (**Select TOML**); niet-opgeslagen wijzigingen in de editor worden niet gebruikt. De knop is voor **Default**-sjablonen uitgeschakeld.

Test met een document dat de afwijking vertegenwoordigt die u configureert voordat u in productie op een gewijzigde regelset vertrouwt.

## Hoe regels zijn opgebouwd

Elke regel bestaat uit voorwaarden en acties, die u bewerkt in de panelen **Criteria** en **Actions** nadat u een regel hebt geselecteerd.

* **Criteria** bepalen wanneer de regel van toepassing is. Kies de te vergelijken waarde (bijvoorbeeld hoeveelheid, eenheidsprijs of toeslag per eenheid), het **Comparison Type** (**Difference** of **Value**) en de **Comparison Operator** (**Equal**, **Greater than**, **Greater than or equal**, **Less than**, **Less than or equal**, **Within tolerance**, **Outside tolerance**) en voer daarna de **Value** in. De keuze **Approved** / **Rejected** wordt alleen bij **Outside tolerance** aangeboden. Afzonderlijke criteria kunnen uit de criteriatabel worden verwijderd.
* **Actions** geven aan wat er gebeurt wanneer de criteria overeenkomen: kies het **Action Type** (de ontvangstregel, kostenregel, headertoeslag, regeltoeslag of belastingregel gebruiken, of de overeenkomstige debetnota- of creditnotaregel aanmaken; bij een creditnota ook de belastingregel). Afhankelijk van de actie kunt u waarden instellen zoals hoeveelheid, eenheidsprijs, bedrag, kostenelement, volgnummer, grootboekrekening, boekingstekst en **Dimension 1** tot **Dimension 7**, en eventueel **Add condition expression** inschakelen om de actie verder te beperken.

Het TOML-bestand bevat ook een metadatablok (versie, revisie, auteur, beschrijving, aanmaak- en wijzigingstijd) en een exportconfiguratie die DocBits-velden koppelt aan de velden van de export (header, belastingregels, orderheadertoeslagen, ontvangstregels, orderregeltoeslagen, kostenregels, debetnota en creditnota). Wijzig de exportconfiguratie alleen samen met de mensen die de ERP-export beheren.

## Voorbeelden

De [TransactionConfig Pro Template](transactionconfig-pro-template/README.md) doorloopt 18 illustratieve gevallen (hoeveelheid, eenheidsprijs, toeslagen en belasting, telkens binnen of buiten tolerantie, goedgekeurd of afgewezen) met uitgewerkte cijfers.

## Risico's

* Regelsets beïnvloeden de resultaten van PO-matching en wat naar het ERP wordt geëxporteerd. Een onjuiste regel kan leiden tot verkeerde bedragen of documenten in het doelsysteem.
* Of een verschil een debetnota, creditnota, regeltoeslag of niets wordt, hangt af van de regelset en de exportmapping. Bevestig de beoogde boekhoudkundige verwerking met uw financiële afdeling.
* Het verwijderen van een regelset (of van één regel) werkt onmiddellijk; er is geen bevestigingsvraag. Dupliceer de regelset eerst als u haar mogelijk opnieuw nodig hebt.
