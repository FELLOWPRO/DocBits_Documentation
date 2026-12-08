---
description: Blader door de stamgegevens die DocBits gebruikt om documenten te valideren, doorzoek, importeer en beheer ze, en bepaal hoe lang afgesloten inkooporders worden bewaard.
---

# Stamgegevens opzoeken

Met **Stamgegevens opzoeken** (**Lookup Master Data**) bekijkt en beheert u de referentiegegevens waarmee DocBits uit documenten geëxtraheerde waarden vergelijkt: leveranciers, inkooporders, goederenontvangsten en uw eigen lijsten. Nauwkeurige stamgegevens maken PO-matching, leveranciersvalidatie en het automatisch aanvullen van velden betrouwbaar. U opent de pagina via **Instellingen → Documentverwerking → Stamgegevens opzoeken**. De pagina is alleen beschikbaar voor beheerders.

<figure><img src="../../../.gitbook/assets/site-extra-master-data-overview-nl.png" alt="Stamgegevens opzoeken: gegevensbronnen en leverancierstabel met afgeschermde waarden."><figcaption><p>Stamgegevens opzoeken: gegevensbronnen en leverancierstabel met afgeschermde waarden.</p></figcaption></figure>

Verwante pagina's in hetzelfde menu: [Waardenlijsten](list-of-values.md) en [Regelbeheer](rule-manager/README.md).

## Gegevensbronnen

Het linkerpaneel groepeert uw stamgegevens in vier categorieën. Elke groep bevat één tabel per type stamgegevens.

| Bron | Wat het bevat | Wat u kunt doen |
|------|---------------|-----------------|
| **BOD-invoergegevens** | Gegevens die uw ERP als BOD-berichten verstuurt: Supplier, Supplier Accounts, Purchase Order, Purchase Order Header, Purchase_order_address, Receive Delivery en Receive Delivery Lines. | Bladeren en zoeken. De inhoud wordt gevuld door de BOD-import, zie [Stamgegevens importeren](../../../infor-integration-and-configuration/importing-customer-master-data/README.md). |
| **ERP API-gegevens** | Gegevens van uw eigen API-eindpunten ([Aangepaste stamgegevens](../../../infor-integration-and-configuration/importing-customer-master-data/custom-master-data.md)). | Het tandwielpictogram verschijnt alleen wanneer de module **Custom Master Data** actief is (**Instellingen → Documentverwerking → Module → Document Integration**). Het opent het dialoogvenster **Custom Master Data** met **Create Template** en **Create Endpoint**. |
| **Geïmporteerd** | Tabellen die u zelf als CSV-bestand uploadt. | Klik op **+** om het dialoogvenster **Upload CSV** te openen (zie hieronder). |
| **DocBits-stamgegevens** | Stamgegevens die binnen DocBits worden beheerd, bijvoorbeeld Supplier_item_number_mapping_2 en Customer_item_alias. | Bladeren en zoeken. |

## Gegevenstabel

Wanneer u een tabel selecteert, wordt die rechts geopend. Tabbladen kunnen worden gesloten en met slepen en neerzetten van volgorde worden veranderd.

* **Zoeken op kolom** (**Search by column**) en **Search String** – kies een kolom (de lijst bevat elke kolom van de tabel) en voer de tekst in waarnaar u zoekt. Zo vindt u ook de exacte kolomnamen van een tabel.
* **Kolomkoppen** – sorteer met de pijlen; het kolommenu biedt verdere opties.
* **Paginering** – knoppen voor de eerste, vorige, volgende en laatste pagina.
* **Acties** – menu met vier onderdelen:
  * **Download as CSV** – exporteert de tabel.
  * **Update alias** – kies een tabel (**Select Table**) en voer een **Alias** in, een weergavenaam, zodat gebruikers de tabel herkennen.
  * **Hide Empty Columns** – verbergt kolommen zonder waarden, zodat brede tabellen beter leesbaar zijn.
  * **Update custom column label** – geeft de generieke kolommen (bijvoorbeeld Custom Field 1 / `custom_field_1`) een betekenisvolle kop. Dit wijzigt alleen het getoonde label, niet de gegevens.

## Een CSV-bestand uploaden

Gebruik **+** naast **Geïmporteerd** om uw eigen tabel te laden.

| Veld | Betekenis | Standaard |
|------|-----------|-----------|
| **Data Type** | De tabel waarin de gegevens worden geladen. | – |
| **File** | Het te uploaden CSV-bestand. | – |
| **Delimiter** | Teken dat de kolommen in het bestand scheidt (`;` of `,`). Kies het teken dat uw bestand gebruikt, anders worden de kolommen niet correct gesplitst. | `;` |
| **On Conflict** | Wat er gebeurt als een rij met hetzelfde ID al bestaat. **REPLACE** overschrijft de bestaande rij; **IGNORE** behoudt de bestaande rij en voegt alleen nieuwe toe. | REPLACE |
| **Replace All** | Verwijdert de bestaande gegevens van de tabel vóór de upload, zodat de tabel daarna precies de inhoud van het bestand bevat. Gebruik dit alleen voor volledige vernieuwingen; de oude gegevens kunnen niet worden hersteld. | Uit |
| **Auto Generate Id** | Laat DocBits de rij-ID's aanmaken in plaats van ze uit het bestand te lezen. | Uit |

## Instellingen

Klik linksonder in het gegevensbronnenpaneel op **Instellingen** (tandwielpictogram). Er is geen opslaanknop: elke wijziging wordt direct opgeslagen.

<figure><img src="../../../.gitbook/assets/site-extra-master-data-settings-nl.png" alt="Stamgegevensinstellingen voor leverancierssynchronisatie en het bewaren van inkooporders."><figcaption><p>Stamgegevensinstellingen voor leverancierssynchronisatie en het bewaren van inkooporders.</p></figcaption></figure>

### Leveranciers-BOD

**Allow Multiple Supplier Accounts Sync** – bepaalt wat er gebeurt wanneer een leveranciers-BOD meerdere `<FinancialParty>`-elementen bevat (meestal omdat de leverancier meerdere IBAN's of bankrekeningen heeft).

* **Ingeschakeld**: alle `<FinancialParty>`-vermeldingen worden opgeslagen, zodat meerdere financiële attributen voor de leverancier kunnen worden bewaard.
* **Uitgeschakeld** (standaard): alleen het laatste `<FinancialParty>`-element wordt opgeslagen; eerdere vermeldingen (bijvoorbeeld extra IBAN's) worden genegeerd.

De instelling geldt voor BOD's die na de wijziging worden geïmporteerd. Schakel haar alleen in als u valideert tegen meerdere bankrekeningen per leverancier.

### Assistent voor het verwijderen van inkooporders

**Inkooporder verwijderen na** (**Delete Purchase Order After**) – houdt uw inkooporderdata klein door oude, afgesloten inkooporders automatisch te verwijderen.

* **Opties**: 3 maanden, 6 maanden, 1, 2, 3, 4 of 5 jaar (in sommige versies voor de eerste twee getoond als 90D en 180D).
* **Standaard**: 6 maanden. Dit geldt ook voor organisaties die de instelling nooit hebben gewijzigd.
* **Wat wordt verwijderd**: inkooporders (en hun regels) met de status *closed*, zodra de laatste wijziging van de order ouder is dan de gekozen periode. Open orders worden nooit verwijderd.
* **Wanneer**: de controle wordt elke 12 uur automatisch uitgevoerd.
* **Gevolg**: de verwijdering is definitief; verwijderde orders kunnen niet worden hersteld en zijn niet meer beschikbaar voor PO-matching.

{% hint style="warning" %}
Kies een periode die langer is dan de tijd waarin facturen voor een order nog kunnen binnenkomen. Komt een factuur binnen nadat de afgesloten order is verwijderd, dan kan DocBits de factuur niet aan de order koppelen.
{% endhint %}

## Videotutorials

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/master-data-lists-admin/v1/nl.mp4" %}
Bronnen voor stamgegevens, waardelijsten en stamgegevensinstellingen in DocBits
{% endembed %}

{% embed url="https://youtu.be/hn_bkeUMxJg" %}
Videotutorial Stamgegevens opzoeken
{% endembed %}
