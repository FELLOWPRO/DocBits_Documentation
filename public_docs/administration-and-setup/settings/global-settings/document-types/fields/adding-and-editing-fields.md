# Velden toevoegen en bewerken

Voeg een veld toe wanneer een documenttype een waarde nodig heeft die DocBits standaard niet extraheert, bijvoorbeeld een klantspecifieke referentie of een toeslag. Een nieuw veld verschijnt in de veldlijst van het documenttype, waar u de eigenschappen ervan instelt. Het veld wordt aangemaakt zodra u de dialoog opslaat.

## Een veld toevoegen

1. Open **Instellingen → Documentverwerking → Documenttypen** en kies **Fields** op de kaart van het documenttype.
2. Klik in de groep waartoe het veld behoort (bijvoorbeeld *Invoice details*) op **Create field**. De dialoog **Document field details** opent.
3. Vul de dialoog in:

<figure><img src="../../../../../.gitbook/assets/field_basic_configuration_form-20261207.png" alt="Dialoog Document field details met Name, Title en Select field type" width="375"><figcaption><p>De dialoog Document field details.</p></figcaption></figure>

| Invoer | Betekenis |
| --- | --- |
| **Name** | Technische naam van het veld. Deze moet met een letter beginnen en mag alleen letters, cijfers en underscores bevatten (geen spaties of andere speciale tekens), maximaal 64 tekens, en moet uniek zijn. **Ze kan niet worden gewijzigd nadat het veld is aangemaakt.** |
| **Title** | De naam die gebruikers in de interface zien. |
| **Select field type** | Het gegevenstype, bijvoorbeeld String, Number, Amount, Date, Boolean, Currency, Dropdown, LOV, Barcode, User dropdown of Group dropdown. **Het kan niet worden gewijzigd nadat het veld is aangemaakt.** |
| **Select List of Values** | Vereist voor het type **Dropdown**: de lijst die de keuzes levert. |
| **Barcode** en **Barcode Pattern** | Voor het type **Barcode**: het barcodetype en het te lezen patroon. Het patroon is verplicht. |
| **Enable charges element** | Optioneel. Koppelt het veld aan een kostenelement, zodat het bedrag als toeslag wordt doorgegeven. Wanneer aangevinkt, is **Please select costing mapping** vereist. Zie [Nieuwe velden met toeslagen](new-fields-with-charges.md). |

De types **User dropdown** en **Group dropdown** worden opgeslagen als tekstvelden die gebruikers of gebruikersgroepen ter selectie aanbieden.

4. Klik op **Save**. Het veld wordt direct aangemaakt en verschijnt in zijn groep; voor het aanmaken zelf hebt u **Save Settings** niet nodig. **Back** sluit de dialoog zonder het veld aan te maken. Als het veld niet kan worden aangemaakt, meldt de dialoog dat de veldnaam al bestaat; controleer de bovenstaande naamregels.

## De eigenschappen van een veld instellen

De eigenschappen van een veld, zoals **Required**, **Read Only**, **Hidden**, **Force Validation**, **Use AI** en de drempels **OCR** en **Match Score**, maken geen deel uit van de dialoog. U stelt ze in de rij van het veld in de veldlijst in. Zie [Veldeigenschappen configureren](configuring-field-properties-1.md) en [Validatie en Match Score instellen](setting-validation-and-match-score.md).

## Een veld bewerken

Voor een bestaand veld is er geen bewerkingsdialoog. De naam die gebruikers zien, is een invoerveld in de cel **Fields** van de rij; wijzig die daar en klik op **Save Settings**. De technische naam en het gegevenstype kunnen niet worden gewijzigd. Heeft een veld de verkeerde naam of het verkeerde type, maak dan een nieuw veld aan en gebruik het oude niet meer; velden die u zelf hebt aangemaakt, kunt u met het prullenbakpictogram in de rij verwijderen nadat u **Are you sure?** hebt bevestigd (standaardvelden zijn vergrendeld). Controleer lay-outs en regels die een veld gebruiken voordat u het verwijdert.

## Groepen

**Create new group** in de paginakop vraagt om een **Name** (zonder spaties) en een **Title** en maakt de groep direct aan. Een groep die u zelf hebt gemaakt, kunt u met het prullenbakpictogram in de groepskop verwijderen; standaardgroepen niet. Om velden tussen groepen te verplaatsen, vinkt u ze aan in de eerste kolom en kiest u **Reassign Field Group**.

Meer over de veldlijst en het zoeken staat in [Velden](README.md).
