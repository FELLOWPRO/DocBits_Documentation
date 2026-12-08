# Navigeren in de Lay-outbeheerder

Gebruik de **Lay-outbeheerder** om de groepen en velden te rangschikken die gebruikers op een document zien. De voorbeelden gebruiken het documenttype **Factuur**. De schermafbeeldingen tonen de Nederlandse interface.

## De Factuur-indeling openen

1. Ga naar **Instellingen → Documentverwerking → Documenttypen**.
2. Zoek **Factuur** en selecteer **Indelingen** in de rij met koppelingen onder de naam.
3. Selecteer in de lijst met indelingen **Edit** bij de indeling waaraan u wilt werken. De Lay-outbeheerder opent voor dat documenttype. Een indeling **System default** toont **View** in plaats van **Edit** en opent alleen-lezen.

De koppeling **Indelingen** opent altijd **Layouts & Selection Rules**. Is **Manage Layouts** voor het documenttype uitgeschakeld, dan openen de indelingen in plaats daarvan in de op herkomst gebaseerde builder; zie [Origin Layouts](../../../../setup/document-types/origin-layouts.md). Als u een builderadres zonder indeling opent, brengt DocBits u terug naar de lijst: een indeling wordt alleen aangemaakt wanneer u **New layout** selecteert.

<figure><img src="../../../../../.gitbook/assets/layout-builder-document-types-nl.png" alt="Lijst met documenttypen met de kaart Factuur en de koppeling Indelingen"><figcaption>Open **Indelingen** via de kaart Factuur.</figcaption></figure>

Bovenaan ziet u de naam van de indeling met een potloodpictogram om hem te hernoemen (een indeling heeft een naam nodig om te worden opgeslagen), het **Documenttype** en het **Indelingstype** van de indeling.

Kies een ander **Documenttype** of **Indelingstype** om naar een indeling van dat type te schakelen. Heeft uw organisatie precies één indeling van het doeltype, dan opent die. Zijn het er meer, dan vraagt DocBits u er één te kiezen (**Kies een lay-out**).

<figure><img src="../../../../../.gitbook/assets/layout-builder-choose-layout-20261207-nl.png" alt="Dialoog Kies een lay-out voor Factuur – Goedkeuring met de bestaande lay-outs en hun bewerkingsdatum"><figcaption><p>Het dialoogvenster <strong>Kies een lay-out</strong> verschijnt wanneer er meerdere lay-outs van het doeltype bestaan.</p></figcaption></figure> Is er nog geen, dan wordt u gevraagd of u er een wilt aanmaken: **Copy default** kopieert de standaardindeling van het systeem, **Create empty** begint met een lege indeling. De nieuwe indeling is genoemd naar het documenttype en het indelingstype. Niet-opgeslagen wijzigingen worden eerst gecontroleerd, zie [Wijzigingen opslaan en toepassen](save-and-apply-changes.md).

## Werken met de drie tabs van het paneel

Het paneel links heeft drie tabs: **Structuur**, **Velden** en **Elementen**. De Lay-outbeheerder opent op **Velden**.

**Structuur** toont de indeling als een boom, in dezelfde volgorde als de groepen en velden op het document staan. Klap een groep open met het pijltje om de velden erin te zien. Het zoekveld filtert de boom, en als u een regel selecteert, wordt hetzelfde element op het canvas geselecteerd.

<figure><img src="../../../../../.gitbook/assets/layout-builder-structure-tab-nl.png" alt="Lay-outbeheerder met de tab Structuur open: de bom van groepen uitgeklapt tot Delivery Details met supplier_id geselecteerd, de Factuur-indeling op het canvas en het paneel Eigenschappen rechts"><figcaption>De boom Structuur, het canvas en het paneel Eigenschappen.</figcaption></figure>

**Velden** toont elk veld dat het documenttype aanbiedt, opgedeeld in groepen. De teller naast een groepsnaam laat zien hoeveel velden van die groep al geplaatst zijn, bijvoorbeeld **4/14**. Elk veld dat al in de indeling staat, heeft een groen vinkje. De drie knoppen onder het zoekveld filteren de lijst: het lijstpictogram toont alle velden, het cirkelpictogram alleen de velden die nog niet in de indeling staan en het oogpictogram alleen de verborgen velden.

<figure><img src="../../../../../.gitbook/assets/layout-builder-fields-tab-nl.png" alt="Tab Velden van de Lay-outbeheerder met de drie filterpictogrammen onder het zoekveld, de groep Factuurgegevens uitgeklapt met de teller 4/14 en de velden die al geplaatst zijn, grijs en met een vinkje"><figcaption>Filter de velden en herken geplaatste velden aan het vinkje.</figcaption></figure>

Naast elk label toont de lijst de technische veldnaam in grijs (ingekort als hij lang is; houd de aanwijzer boven het veld om hem volledig te zien). Het paneel **Eigenschappen** toont hem ook, en het veld zelf configureert u in de [instellingen van Velden](../fields/configuring-field-properties-1.md).

**Elementen** bevat de blokken die u naar het canvas sleept: **Groepen** met de groepen van deze indeling, en **Formulierelementen**. De formulierelementen hangen af van het scherm:

- Indelingen **Field Validation**: Text, Label, Check Box, Horizontal Separator, Multi Check Box, Table Of Checkboxes, Button, Extracted Tables, Invoice Buttons, Vertex Panel, QR Code Fields en Sub Group.
- Indelingen **Approval**, **Reject** en **Review**: een ander palet met PO Tables, Quote Compare Lines, Auto Accounting, Document Approver, Second Approver, Notes en Button.

<figure><img src="../../../../../.gitbook/assets/layout-builder-elements-tab-nl.png" alt="Tab Elementen van de Lay-outbeheerder met de sectie Groepen en de groepen van de Factuur-indeling, en de sectie Formulierelementen met twaalf elementen"><figcaption>De paletten Groepen en Formulierelementen.</figcaption></figure>

## Elementen plaatsen en rangschikken

- Sleep een veld uit **Velden**, of een element uit **Elementen**, naar de groep waar het moet staan. Velden die al geplaatst zijn, hebben een vinkje in de tab **Velden**.
- Sleep een veld binnen een groep of naar een andere groep om de volgorde te wijzigen.
- De **+** boven het canvas voegt een lege groep toe; het JSON-pictogram ernaast maakt een groep op basis van een JSON-definitie.
- In de kop van een groep kunt u de naam wijzigen in **Groepstitel**, de JSON kopiëren, de groep omlaag of omhoog verplaatsen of verwijderen. Met de sleepgreep rechts in de kop verplaatst u de groep.
- Selecteer een veld op het canvas om het rechts in het paneel **Eigenschappen** te openen. De kleine werkbalk onder het geselecteerde veld haalt het veld uit de indeling.

## Het paneel Eigenschappen

Het paneel rechts staat altijd open en volgt het element dat u hebt geselecteerd. De instellingen zijn verdeeld over **Weergave**, **Gedrag**, **Waarden en lijsten** en **Automatisering**, plus **Borders & spacing** voor groepen en horizontale scheidingslijnen en **Tabel** voor tabelelementen; alleen de secties die voor het geselecteerde element gelden, worden getoond. **Weergave** bevat het label, de veldnaam en de **Elementbreedte in percentage**, die u kiest uit de waarden 25, 33, 50, 66, 75 en 100 procent. Zie [Veldeigenschappen in de Lay-outbeheerder configureren](configuring-field-properties.md) voor de afzonderlijke opties.

Instellingen voor validatie, OCR en matching horen bij het veld zelf en niet bij de indeling: die configureert u in de aparte [instellingen van Velden](../fields/configuring-field-properties-1.md).

## Voorbeeld bekijken en opslaan

Het canvas toont de indeling zoals die op het document komt te staan. Met de tabs **Hoofdlay-out** en **Tabel** schakelt u tussen de pagina en een regeltabel, en met **Document** opent u het voorbeelddocument naast het canvas. Zie [Het sjabloonvoorbeeld gebruiken](using-the-template-preview.md).

Selecteer **Opslaan** in de balk bovenaan als u klaar bent (of druk op **Ctrl+S**). Zie [Wijzigingen opslaan en toepassen](save-and-apply-changes.md) voor de controle vóór het opslaan, ongedaan maken en opnieuw uitvoeren, de JSON-knoppen, de indelingsinstellingen en, voor de op herkomst gebaseerde builder, standaardsjablonen en het toepassen van een indeling op herkomsten.
