# Regelbeheer

Regelbeheer (**Rule Management**) bepaalt wat DocBits doet wanneer een factuur niet overeenkomt met de bijbehorende inkooporder (PO): bijvoorbeeld wanneer hoeveelheid, eenheidsprijs, extra kosten of belasting afwijken. Een regelset beschrijft per soort afwijking of de factuurwaarden worden geaccepteerd, of in plaats daarvan de PO-waarden worden gebruikt, en hoe een resterend verschil in de export wordt doorgegeven (bijvoorbeeld als regelkosten of als debet-/creditnota).

Gebruik het wanneer u naar een ERP exporteert en uw proces een gedefinieerde afhandeling van PO-afwijkingen vereist. Regelsets worden bewerkt door beheerders, meestal samen met degene die verantwoordelijk is voor de mapping van de ERP-export. Een regelset is een TOML-bestand: het kan worden gekozen als mappingbestand van een M3-export (zie [Exporteren](../export/README.md), optie **Select TOML**) en stuurt dus ook wat naar het ERP wordt verzonden.

## Waar vindt u het

**Instellingen** → **Documentverwerking** → **Stamgegevens opzoeken** → **Regelbeheer** (naast **Lijst met waarden**). Als het item niet zichtbaar is, kan een beheerder onder **Instellingen** → **Module** controleren of de module Rule Management is ingeschakeld.

<figure><img src="../../../../.gitbook/assets/s150-rule_management-nl.png" alt="Lijst van Rule Management met de knop New; namen van regelsets zijn afgeschermd"><figcaption><p>Lijst van Rule Management. Geconfigureerde namen zijn in dit voorbeeld afgeschermd.</p></figcaption></figure>

## De lijst met regelsets

| Kolom | Betekenis |
| --- | --- |
| **Naam** | Naam van de regelset. Items met een oranje label **Standaard** zijn sjablonen die met DocBits worden meegeleverd. |
| **Beschrijving** | Korte samenvatting van wat de regelset afhandelt. |
| **Laatst gewijzigd door** | Gebruiker die de regelset het laatst heeft gewijzigd. |
| **Laatst gewijzigd op** | Tijdstip van de laatste wijziging. |
| **Acties** | Het rijmenu (drie puntjes) biedt **Bewerking**, **Duplicaat** en **Verwijderen**. **Verwijderen** wordt voor **Standaard**-rijen niet aangeboden. |

**Naam** en **Beschrijving** kunnen worden gesorteerd en gefilterd; de lijst toont 25 rijen per pagina.

Klik op **Nieuw** om een regelset aan te maken. Een nieuwe regelset begint met het standaardsjabloon wanneer dat beschikbaar is; de **Naam** is verplicht voordat u kunt opslaan. Klik op een rij (of kies **Bewerking**) om de editor te openen.

<figure><img src="../../../../.gitbook/assets/rule-management-row-menu-20261207-nl.png" alt="De lijst van Regelbeheer met het geopende rijmenu met Bewerking, Duplicaat en Verwijderen"><figcaption><p>Het rijmenu met Bewerking, Duplicaat en Verwijderen.</p></figcaption></figure>

{% hint style="info" %}
**Standaard**-sjablonen zijn alleen-lezen: ze openen als "Sjabloon bekijken", hun regelselectievakjes en **Opslaan** zijn uitgeschakeld en ze kunnen niet worden verwijderd. Om er een aan te passen, dupliceert u het. De kopie krijgt het achtervoegsel "(Copy)" en kan vrij worden bewerkt.
{% endhint %}

## De editor

<figure><img src="../../../../.gitbook/assets/rule-editor-default-20261207-nl.png" alt="Regeleditor met de velden Naam en Beschrijving, een rij Regel toevoegen met een keuzelijst Sectie, de regeltabel met de kolommen Actief, Naam, Sectie en Acties en het TOML-bestand rechts"><figcaption><p>Regeleditor: de regels links, het onderliggende TOML-bestand rechts.</p></figcaption></figure>

* **Naam** en **Beschrijving** identificeren de regelset in de lijst.
* **Regel toevoegen**: voer een regelnaam in, kies de **Sectie** waarop de regel van toepassing is (**Kostenlijnen**, **Belastinglijnen**, **Positielijnen**, **Lijnkosten** of **Koptekstkosten**) en klik op **Regel toevoegen**. De sectie **Positielijnen** wordt in de regeltabel als **Ontvangstregels** getoond.
* De regeltabel toont elke regel met het selectievakje **Actief**, de **Naam** en de **Sectie**, plus een menu **Acties** (drie puntjes) waarmee u de regel kunt verwijderen. Regels die niet actief zijn, worden niet toegepast.
* Klik op een regel om die te selecteren. De knop **Regel toevoegen** verandert dan in **Regel bijwerken** (met **Annuleren**) en de panelen **Criteria** en **Acties** voor die regel openen (zie hieronder).
* Het paneel **TOML-bestand** toont de volledige configuratie van de regelset als tekst. Regels die u toevoegt, worden erin geschreven; gevorderde gebruikers kunnen het bestand rechtstreeks bewerken.
* **Opslaan** slaat de regelset op.
* **Test Export Json** opent een testpaneel: voer een **Document id** in en klik op **Test**. Het toont de export-JSON die het document op dit moment oplevert met de exportconfiguratie die voor het documenttype is opgeslagen. Regelwijzigingen verschijnen daar pas nadat het TOML-bestand is opgeslagen en in de exportinstellingen is toegewezen (**Select TOML**); niet-opgeslagen wijzigingen in de editor worden niet gebruikt. De knop werkt ook voor **Standaard**-sjablonen, zodat u de export-JSON ervan kunt bekijken voordat u er een dupliceert.

<figure><img src="../../../../.gitbook/assets/rule-editor-test-20261207-nl.png" alt="Het testpaneel naast het TOML-bestand met het veld Document id en de knop Test"><figcaption><p>Het testpaneel van Test Export Json.</p></figcaption></figure>

Test met een document dat de afwijking vertegenwoordigt die u configureert voordat u in productie op een gewijzigde regelset vertrouwt.

## Hoe regels zijn opgebouwd

Elke regel bestaat uit voorwaarden en acties, die u bewerkt in de panelen **Criteria** en **Acties** nadat u een regel hebt geselecteerd.

* **Criteria** bepalen wanneer de regel van toepassing is. Kies de te vergelijken waarde (bijvoorbeeld hoeveelheid, eenheidsprijs of toeslag per eenheid), het **Vergelijkingstype** (bijvoorbeeld **Verschil**) en de **Vergelijkingsoperator** (bijvoorbeeld **Gelijkwaardig** of **Buitentolerantie**) en voer daarna de **Waarde** in. De keuze goedgekeurd / afgewezen (kolom **Goedgekeurd**) wordt alleen bij een operator buiten tolerantie aangeboden. Met **Criteria toevoegen** voegt u het criterium toe. Afzonderlijke criteria kunnen uit de criteriatabel worden verwijderd.
<figure><img src="../../../../.gitbook/assets/rule-editor-criteria-20261207-nl.png" alt="De panelen Criteria en Acties van een geselecteerde regel onder de regeltabel"><figcaption><p>De panelen Criteria en Acties van een geselecteerde regel.</p></figcaption></figure>

* **Acties** geven aan wat er gebeurt wanneer de criteria overeenkomen: kies het **Actietype** (de ontvangstregel, kostenregel, headertoeslag, regeltoeslag of belastingregel gebruiken, of de overeenkomstige debetnota- of creditnotaregel aanmaken; bij een creditnota ook de belastingregel). Afhankelijk van de actie kunt u waarden instellen zoals hoeveelheid, eenheidsprijs, bedrag, kostenelement, volgnummer, grootboekrekening, boekingstekst en **Dimension 1** tot **Dimension 7**, en eventueel **Voorwaarde-expressie toevoegen** inschakelen om de actie verder te beperken.

Het TOML-bestand bevat ook een metadatablok (versie, revisie, auteur, beschrijving, aanmaak- en wijzigingstijd) en een exportconfiguratie die DocBits-velden koppelt aan de velden van de export (header, belastingregels, orderheadertoeslagen, ontvangstregels, orderregeltoeslagen, kostenregels, debetnota en creditnota). Wijzig de exportconfiguratie alleen samen met de mensen die de ERP-export beheren.

## Voorbeelden

De [TransactionConfig Pro Template](transactionconfig-pro-template/README.md) doorloopt 18 illustratieve gevallen (hoeveelheid, eenheidsprijs, toeslagen en belasting, telkens binnen of buiten tolerantie, goedgekeurd of afgewezen) met uitgewerkte cijfers.

## Risico's

* Regelsets beïnvloeden de resultaten van PO-matching en wat naar het ERP wordt geëxporteerd. Een onjuiste regel kan leiden tot verkeerde bedragen of documenten in het doelsysteem.
* Of een verschil een debetnota, creditnota, regeltoeslag of niets wordt, hangt af van de regelset en de exportmapping. Bevestig de beoogde boekhoudkundige verwerking met uw financiële afdeling.
* Het verwijderen van een regelset (of van één regel) werkt onmiddellijk; er is geen bevestigingsvraag. Dupliceer de regelset eerst als u haar mogelijk opnieuw nodig hebt.
