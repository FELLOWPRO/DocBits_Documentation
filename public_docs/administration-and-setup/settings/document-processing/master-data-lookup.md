---
description: Blader door de stamgegevens die DocBits gebruikt om documenten te valideren, doorzoek, importeer en beheer ze, en bepaal hoe lang afgesloten inkooporders worden bewaard.
---

# Stamgegevens opzoeken

Met **Stamgegevens opzoeken** (**Lookup Master Data**) bekijkt en beheert u de referentiegegevens waarmee DocBits uit documenten geëxtraheerde waarden vergelijkt: leveranciers, inkooporders, goederenontvangsten en uw eigen lijsten. Nauwkeurige stamgegevens maken PO-matching, leveranciersvalidatie en het automatisch aanvullen van velden betrouwbaar. U opent de pagina via **Instellingen → Documentverwerking → Stamgegevens opzoeken**. De pagina is alleen beschikbaar voor beheerders.

<figure><img src="../../../.gitbook/assets/master-data-overview-20261207-nl.png" alt="Pagina Stamgegevens opzoeken met de groepen BOD-invoergegevens, ERP API-gegevens, Geïmporteerd en DocBits-stamgegevens links en de tabel Leverancier met zoekveld, Acties en paginering rechts"><figcaption><p>De pagina <strong>Stamgegevens opzoeken</strong>: de vier gegevensgroepen links (<strong>BOD-invoergegevens</strong> uitgevouwen) en de geselecteerde tabel rechts.</p></figcaption></figure>

Verwante pagina's in hetzelfde menu: [Waardenlijsten](list-of-values.md) en [Regelbeheer](rule-manager/README.md).

## Gegevensbronnen

Het linkerpaneel groepeert uw stamgegevens in vier categorieën. Elke groep bevat één tabel per type stamgegevens.

| Bron | Wat het bevat | Wat u kunt doen |
|------|---------------|-----------------|
| **BOD-invoergegevens** | Gegevens die uw ERP als BOD-berichten verstuurt: Leverancier, Leveranciersrekeningen, Inkooporder, Koptekst Van Inkooporder, Purchase_order_address, Ontvangstlevering en Ontvangstleveringslijnen. | Bladeren en zoeken. De inhoud wordt gevuld door de BOD-import, zie [Stamgegevens importeren](../../../infor-integration-and-configuration/importing-customer-master-data/README.md). |
| **ERP API-gegevens** | Gegevens van uw eigen API-eindpunten ([Aangepaste stamgegevens](../../../infor-integration-and-configuration/importing-customer-master-data/custom-master-data.md)). | Het tandwielpictogram verschijnt alleen wanneer de module **Custom Master Data** actief is (**Instellingen → Documentverwerking → Module → Document Integration**). Het opent het dialoogvenster **Aangepaste stamgegevens** met **Sjabloon maken** en **Eindpunt maken**. |
| **Geïmporteerd** | Tabellen die u zelf als CSV-bestand uploadt. | Klik op **+** om het dialoogvenster **CSV uploaden** te openen (zie hieronder). |
| **DocBits-stamgegevens** | Stamgegevens die binnen DocBits worden beheerd, bijvoorbeeld Supplier_item_number_mapping_2 en Customer_item_alias. | Bladeren en zoeken. |

## Gegevenstabel

Wanneer u een tabel selecteert, wordt die rechts geopend. Tabbladen kunnen worden gesloten en met slepen en neerzetten van volgorde worden veranderd.

* **Zoeken op kolom** en **Zoekopdracht Tekenreeks** – kies een kolom (de lijst bevat elke kolom van de tabel) en voer de tekst in waarnaar u zoekt. Zo vindt u ook de exacte kolomnamen van een tabel.
* **Kolomkoppen** – sorteer met de pijlen; het kolommenu biedt verdere opties.
* **Paginering** – knoppen voor de eerste, vorige, volgende en laatste pagina.
* **Acties** – menu met vier onderdelen:
  * **Downloaden als CSV** – exporteert de tabel.
  * **Alias bijwerken** – kies een tabel (**Select Table**) en voer een **Alias** in, een weergavenaam, zodat gebruikers de tabel herkennen.
  * **Lege kolommen verbergen** – verbergt kolommen zonder waarden, zodat brede tabellen beter leesbaar zijn.
  * **Aangepast kolomlabel bijwerken** – geeft de generieke kolommen (bijvoorbeeld Custom Field 1 / `custom_field_1`) een betekenisvolle kop. Dit wijzigt alleen het getoonde label, niet de gegevens.

<figure><img src="../../../.gitbook/assets/master-data-actions-menu-20261207-nl.png" alt="Menu Acties van een stamgegevenstabel met Downloaden als CSV, Alias bijwerken, Lege kolommen verbergen en Aangepast kolomlabel bijwerken"><figcaption><p>Het menu <strong>Acties</strong> van een tabel.</p></figcaption></figure>

## Een CSV-bestand uploaden

Gebruik **+** naast **Geïmporteerd** om uw eigen tabel te laden.

<figure><img src="../../../.gitbook/assets/master-data-upload-csv-20261207-nl.png" alt="Dialoogvenster CSV uploaden met Gegevenstype, Bestand, scheidingsteken, Over Conflict, Alles vervangen en Automatisch ID genereren"><figcaption><p>Het dialoogvenster <strong>CSV uploaden</strong> met de standaardwaarden: scheidingsteken <code>;</code> en <strong>Over Conflict</strong> REPLACE.</p></figcaption></figure>

| Veld | Betekenis | Standaard |
|------|-----------|-----------|
| **Gegevenstype** | De tabel waarin de gegevens worden geladen. | – |
| **Bestand** | Het te uploaden CSV-bestand. | – |
| **scheidingsteken** | Teken dat de kolommen in het bestand scheidt (`;` of `,`). Kies het teken dat uw bestand gebruikt, anders worden de kolommen niet correct gesplitst. | `;` |
| **Over Conflict** | Wat er gebeurt als een rij met hetzelfde ID al bestaat. **REPLACE** overschrijft de bestaande rij; **IGNORE** behoudt de bestaande rij en voegt alleen nieuwe toe. | REPLACE |
| **Alles vervangen** | Verwijdert de bestaande gegevens van de tabel vóór de upload, zodat de tabel daarna precies de inhoud van het bestand bevat. Gebruik dit alleen voor volledige vernieuwingen; de oude gegevens kunnen niet worden hersteld. | Uit |
| **Automatisch ID genereren** | Laat DocBits de rij-ID's aanmaken in plaats van ze uit het bestand te lezen. | Uit |

## Instellingen

Klik linksonder in het gegevensbronnenpaneel op **Instellingen** (tandwielpictogram). Er is geen opslaanknop: elke wijziging wordt direct opgeslagen.

<figure><img src="../../../.gitbook/assets/master-data-settings-20261207-nl.png" alt="Tabblad Instellingen met de schakelaar Synchronisatie van meerdere leveranciersaccounts toestaan en de Assistent voor het verwijderen van inkooporders met de geopende lijst Inkooporder verwijderen na"><figcaption><p>Het tabblad <strong>Instellingen</strong> met de lijst <strong>Inkooporder verwijderen na</strong> geopend. Er is niets geselecteerd.</p></figcaption></figure>

### Leveranciers-BOD

**Synchronisatie van meerdere leveranciersaccounts toestaan** – bepaalt wat er gebeurt wanneer een leveranciers-BOD meerdere `<FinancialParty>`-elementen bevat (meestal omdat de leverancier meerdere IBAN's of bankrekeningen heeft).

* **Ingeschakeld**: alle `<FinancialParty>`-vermeldingen worden opgeslagen, zodat meerdere financiële attributen voor de leverancier kunnen worden bewaard.
* **Uitgeschakeld** (standaard): alleen het laatste `<FinancialParty>`-element wordt opgeslagen; eerdere vermeldingen (bijvoorbeeld extra IBAN's) worden genegeerd.

De instelling geldt voor BOD's die na de wijziging worden geïmporteerd. Schakel haar alleen in als u valideert tegen meerdere bankrekeningen per leverancier.

### Assistent voor het verwijderen van inkooporders

**Inkooporder verwijderen na** – houdt uw inkooporderdata klein door oude, afgesloten inkooporders automatisch te verwijderen.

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
