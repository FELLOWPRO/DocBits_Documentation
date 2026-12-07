# Leverancier Algemene Instellingen

<figure><img src="../../../.gitbook/assets/prior-t012-nl.png" alt="Pagina Supplier General Settings"><figcaption><p>Pagina Supplier General Settings. Van boven naar beneden: General (extra uitnodigingsvelden, Status, Vendor ID Grouping), Upload Logo, Policy and Privacy Statement en Supplier Registration Reference Documents.</p></figcaption></figure>

### Overzicht

De pagina **Supplier General Settings** configureert hoe het leveranciersportaal er voor uw leveranciers uitziet en zich gedraagt. Open haar via **Settings → Supplier Settings → Supplier General Settings**. Ze is beschikbaar voor beheerders. Ze bevat zes secties:

* **General** — drie modules die de onboardingworkflow van leveranciers vormgeven:
  * **Supplier Portal Additional Invitation Fields**: voeg extra velden toe aan het registratieformulier voor leveranciers.
  * **Status**: definieer de workflowstatussen die een leverancier kan doorlopen en wie elk ervan mag goedkeuren.
  * **Vendor ID Grouping**: groepeer meerdere leveranciers-ID's zodat ze als één leverancier worden behandeld.
* **Upload Logo** — het bedrijfslogo dat in het leveranciersportaal en in uitnodigingsmails wordt getoond.
* **Policy and Privacy Statement** — uw beleids- en privacyverklaring voor het leveranciersportaal, getoond als pdf.
* **Supplier Registration Reference Documents** — referentiedocumenten die leveranciers tijdens de registratie kunnen bekijken.

De secties zijn pas zinvol zodra de module **Supplier Portal** is ingeschakeld; zie [Leveranciersportaal](../../setup/supplier-portal/README.md) voor het activeren ervan.

### Supplier Portal Additional Invitation Fields

Standaard registreren leveranciers zich met de standaardvelden van de leveranciersindeling. Met deze sectie kunt u tijdens de registratie aanvullend velden uit uw leveranciersstamgegevens opvragen (bijvoorbeeld **VAT ID**, **Website**, **IBAN** of **Contact Person**).

1. Schakel de schakelaar **Supplier Portal Additional Invitation Fields** in.
2. Selecteer in de keuzelijst **Fields** die verschijnt een of meer velden. De lijst bevat de velden die voor het stamgegevenstype leverancier zijn gedefinieerd; is ze leeg, dan zijn de velden voor leveranciersstamgegevens in uw organisatie nog niet ingesteld.
3. De selectie wordt automatisch opgeslagen. Uitgenodigde leveranciers zien de geselecteerde velden nu in het registratieformulier.

### Status

De sectie **Status** definieert de workflow die een leveranciersregistratie doorloopt. Het linkerpaneel toont alle statussen op volgorde; het rechterpaneel configureert de status die u selecteert. Voor het verschil tussen activerings-, uitnodigings-, registratie- en goedkeuringsstatussen, zie [Leveranciersportaal — Toegang en status begrijpen](../../setup/supplier-portal/README.md#toegang-en-status-begrijpen).

* **Statussen herschikken**: sleep een status aan de greep links ervan. De nieuwe volgorde wordt automatisch opgeslagen.
* **Een status selecteren**: klik op een status in de lijst om die in het paneel **Configure Status** te laden. Ingebouwde statussen zijn vergrendeld: hun naam en goedkeuringsinstellingen kunnen niet worden gewijzigd en ze kunnen niet worden verwijderd.
* **Status Name**: typ een naam om een nieuwe aangepaste status te maken (wanneer er geen is geselecteerd), of hernoem de geselecteerde aangepaste status.
* **Approval Status**: schakel **Mark this as a status that requires approval** in als een leverancier deze status pas na een expliciete goedkeuring mag verlaten. De status krijgt dan een badge *Approval* in de lijst.
* **Who Can Approve**: zodra een status goedkeuring vereist, kiest u welke rollen deze mogen goedkeuren — **Admin User**, de **Referrer** (de gebruiker die de leverancier heeft uitgenodigd), de **Assignee** en een willekeurig aantal **User Groups**.
* **Save Changes** slaat de geselecteerde status op; **Reset** wist het formulier.
* **Een aangepaste status verwijderen**: klik op het prullenbakpictogram ernaast en bevestig. Ingebouwde statussen kunnen niet worden verwijderd.

### Vendor ID Grouping

Gebruik **Vendor ID Grouping** wanneer dezelfde leverancier in uw systeem onder meerdere leveranciers-ID's voorkomt (bijvoorbeeld na een fusie of over meerdere vestigingen). Alle ID's in één groep worden in het leveranciersportaal als één leverancier behandeld.

1. Voer in het invoerveld de leveranciers-ID's in, gescheiden door komma's (bijvoorbeeld `1001, 1002`).
2. Klik op **Create new group**. Elke groep heeft minimaal twee ID's nodig; anders wordt een waarschuwing getoond en wordt er geen groep gemaakt.
3. Elke groep verschijnt als een rij met ID-chips met het label **GROUP 1**, **GROUP 2**, enzovoort. Wijzigingen worden automatisch opgeslagen.
4. **Een groep bewerken**: klik op de rij, pas de door komma's gescheiden lijst aan en klik op **Save** (of **Cancel** om te verwerpen).
5. **Een groep verwijderen**: klik op het prullenbakpictogram aan het einde van de rij.

### Upload Logo

Het logo identificeert uw bedrijf in het leveranciersportaal en in uitnodigingsmails, zodat leveranciers herkennen dat het portaal van u is.

1. Selecteer in de sectie **Upload Logo** het bestandsveld en kies een afbeeldingsbestand op uw computer.
2. Naast het veld wordt een voorbeeld van de afbeelding getoond.
3. Selecteer **Save** om het logo toe te passen. Als u **Save** selecteert zonder een afbeelding te kiezen, vraagt DocBits u eerst een afbeelding te uploaden.

Gebruik een afbeelding met een transparante of witte achtergrond die ook klein leesbaar is en controleer het resultaat na het opslaan in het leveranciersportaal. De pagina vermeldt geen vereiste afbeeldingsafmeting of bestandsgrootte; wordt een logo geweigerd of ziet het er verkeerd uit, probeer dan een kleiner bestand in een gangbaar afbeeldingsformaat zoals PNG of JPEG.

### Policy and Privacy Statement

Deze sectie toont de beleids- en privacyverklaring die bij uw leveranciersportaal hoort, zodat leveranciers kunnen zien hoe met hun gegevens wordt omgegaan. Het document wordt als pdf-voorbeeld weergegeven. Is er nog geen verklaring geüpload, dan meldt de sectie dat.

1. Upload in de sectie **Policy and Privacy Statement** het document.
2. Controleer het getoonde voorbeeld.

Laat het document door uw juridische afdeling beoordelen voordat u het uploadt en houd het actueel wanneer uw beleid verandert.

### Supplier Registration Reference Documents

Deze sectie bevat documenten die leveranciers tijdens de registratie ondersteunen — bijvoorbeeld een btw-registratieformulier of een sjabloon voor een handelsvergunning. Geüploade documenten staan in een tabel met de kolommen **Name** en **File Type**.

* **Upload**: klik op **Upload** en kies het bestand. Het verschijnt in de tabel zodra de upload klaar is.
* **Preview**: klik op het oogpictogram naast een documentnaam om het document in een voorbeeldvenster te openen.
* **Copy link**: gebruik de kopieeractie in de kolom **Actions** om een koppeling naar het document naar het klembord te kopiëren, bijvoorbeeld om die in uw eigen instructies op te nemen.
* **Delete**: gebruik de verwijderactie in de kolom **Actions** en bevestig de melding.
