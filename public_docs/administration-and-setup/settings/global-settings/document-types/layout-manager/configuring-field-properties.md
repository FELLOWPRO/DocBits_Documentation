# Veldeigenschappen configureren

De **Layout Builder** bepaalt hoe een veld op een documentlay-out verschijnt: het label, hoe breed het is en hoe het zich gedraagt terwijl iemand een document bewerkt. Dit staat los van de [Fields-instellingen](../fields/configuring-field-properties-1.md) van het documenttype, waar u verplichte waarden, validatie, OCR en matching configureert.

Het paneel **Properties** rechts van de builder is altijd geopend en volgt wat u selecteert, zodat u de lay-out kunt doorlopen en het ene veld na het andere kunt aanpassen zonder het scherm te verlaten.

## Selecteer het veld dat u wilt wijzigen

1. Ga naar **Instellingen → Documenttypen** en selecteer **Layouts** op de kaart van een documenttype.
2. Selecteer **Edit** bij de lay-out die u wilt wijzigen. De Layout Builder opent op het tabblad **Fields**.
3. Selecteer het veld op het canvas, of een rij op het tabblad **Structure** of **Fields**. Het veld wordt op het canvas gemarkeerd en het paneel **Properties** toont het: het label en direct onder de kop de technische veldnaam met een kopieerpictogram.

<figure><img src="../../../../../.gitbook/assets/layout-builder-field-properties-en-20261102.png" alt="Layout Builder met het veld Invoice number geselecteerd op het canvas Invoice; het paneel Properties rechts toont het label Invoice number, de technische naam invoice_id met een kopieerpictogram en de sectie Display met Element Width in Percentage 50 en de voorinstellingen 25, 33, 50, 66, 75 en 100"><figcaption><p><em>Afbeelding · Engels</em> — Het paneel Properties toont het geselecteerde veld, hier <strong>Invoice number</strong> met de technische naam <code>invoice_id</code>.</p></figcaption></figure>

Lees de technische veldnaam voordat u een optie wijzigt. Twee velden kunnen hetzelfde label dragen, bijvoorbeeld twee velden met de naam **Delivery date**, en alleen de technische naam maakt het onderscheid.

## De secties van het paneel Properties

Het paneel groepeert zijn opties in inklapbare secties. Alleen de secties die voor het geselecteerde element gelden, worden getoond — een tekstelement heeft bijvoorbeeld geen sectie **Behaviour**. Selecteer een sectiekop om die te openen of te sluiten.

<figure><img src="../../../../../.gitbook/assets/layout-builder-properties-display-en-20261102.png" alt="Paneel Properties van het veld Invoice number met de sectie Display geopend met Label, Field Name, Display Label On Left, Element Width in Percentage met de voorinstellingen 25 tot 100 en Is Textarea, en de sectie Behaviour geopend met Readonly, Hidden en Tab index"><figcaption><p><em>Afbeelding · Engels</em> — <strong>Display</strong> en <strong>Behaviour</strong> van het geselecteerde veld.</p></figcaption></figure>

| Sectie | Opties | Wat het wijzigt |
| --- | --- | --- |
| **Display** | **Label**, **Field Name**, **Display Label On Left**, **Element Width in Percentage**, **Is Textarea** | De tekst die voor het veld wordt getoond, de naam die de app ervoor opslaat, de plaats van het label, de breedte binnen de rij en of het invoerveld meerdere regels beslaat. |
| **Behaviour** | **Readonly**, **Hidden**, **Tab index** | Of het veld kan worden bewerkt, of het in deze lay-out verborgen is en de positie ervan wanneer iemand met de Tab-toets door het formulier gaat. |
| **Values & lists** | **Select AI modeltype**, **Select list of values**, **Field length**, **Banned keywords** | Welk AI-model en welke waardelijst het veld mag gebruiken, het maximale aantal tekens en de woorden die het veld niet mag accepteren. |
| **Automation** | **Run workflow on change**, **Run script on Change** | Start een workflow of een script zodra de waarde van het veld verandert. Configureer de workflow of het script eerst. |

**Element Width in Percentage** neemt een getal; de voorinstellingen **25**, **33**, **50**, **66**, **75** en **100** ernaast stellen het met één klik in. Een veld op **50** vult de helft van zijn rij; twee velden op **50** passen naast elkaar.

<figure><img src="../../../../../.gitbook/assets/layout-builder-properties-values-automation-en-20261102.png" alt="Paneel Properties gescrold naar de secties Behaviour, Values & lists en Automation: Readonly, Hidden en Tab index, daarna Select AI modeltype, Select list of values, Field length en Banned keywords, daarna Run workflow on change en Run script on Change"><figcaption><p><em>Afbeelding · Engels</em> — <strong>Values & lists</strong> en <strong>Automation</strong> voor hetzelfde veld.</p></figcaption></figure>

**Banned keywords** accepteert een door komma's gescheiden lijst, bijvoorbeeld `_, *`. **Field length** beperkt hoeveel tekens het veld accepteert.

### Opties die van het element afhangen

Sommige opties verschijnen alleen voor bepaalde elementen:

| Element | Optie | Wat het doet |
| --- | --- | --- |
| Veld met **Display Label On Left** ingeschakeld | **Label Width in Percentage** | Aandeel van de rij dat het label inneemt, van 3 tot 100. |
| Tekstveld | **Enforce list of values** (nadat u een waardelijst hebt geselecteerd) | Alleen waarden uit de geselecteerde lijst worden geaccepteerd. |
| Check Box | **Field group**, **Field threshold** | Groep en drempel waartoe het selectievakje behoort. |
| Button | **Select Button Type** | Wat de knop doet. Knoppen in goedkeuringslay-outs hebben ook **Select Button Appearance**. |
| Knop Save and go back to Dashboard | **Enforce validation** | Valideert het document voordat de knop het opslaat. |
| Horizontal Separator | **Color**, **Size** | Kleur en dikte (1 tot 10) van de lijn. |
| Extracted Tables | **Column Header Prefix** | Tekst die voor de kolomkoppen wordt geplaatst. |
| Group | **Is Sticky Group**, **Is Hidden Group**, groepssneltoets | Een sticky groep wordt als vast gebied van het validatiescherm gemarkeerd. Een verborgen groep wordt weggelaten, zie hieronder. Met de sneltoets definieert u een toetscombinatie voor de groep; is die al in gebruik, dan meldt de builder dat en toont **Shift+K** de bestaande sneltoetsen. |
| Group | **Borders & spacing**: **Active Right Border**, **Active Bottom Border** | Welke randen van de groep worden getekend. |
| Horizontal Separator | **Borders & spacing**: **Space From Top**, **Space From Bottom** | De ruimte boven en onder de lijn. |
| Table Of Checkboxes, Extracted Table | Sectie **Table** | Instellingen van de geselecteerde tabel, rij of kolom. |
| Button | **Translation Key** | Vertaling van het label, zie [Layout Builder](../../../../setup/document-types/layout-builder.md). |

Als een veld in de [Fields-instellingen](../fields/configuring-field-properties-1.md) als verborgen is gemarkeerd, zien gebruikers het niet, ook niet als het deel uitmaakt van de lay-out; het paneel **Properties** meldt dat en biedt een knop **Make visible**.

## Een groep verbergen

Een hele groep, bijvoorbeeld **Invoice Details**, kan op het validatiescherm worden verborgen. Selecteer de groep op het canvas of op het tabblad **Structure** en schakel **Is Hidden Group** in het paneel **Properties** in. Nieuwe groepen zijn standaard zichtbaar.

Een verborgen groep wordt alleen uit het validatiescherm weggelaten. De velden ervan behouden hun waarden en worden nog steeds gevalideerd en geëxporteerd.

Om een groep per document te verbergen of te tonen, gebruikt u de scriptfunctie [`set_group_is_hidden()`](../script/scripting-in-docbits/field-functions.md). Een scriptinstelling overschrijft de schakelaar voor dat document: een script kan een groep tonen die de lay-out verbergt, of een groep verbergen die de lay-out toont.

## De wijziging opslaan

Elke wijziging is direct op het canvas zichtbaar en blijft onopgeslagen totdat u **Save** in de kopbalk van de builder selecteert. Zie [Wijzigingen opslaan en toepassen](save-and-apply-changes.md) voor de overige acties in de kopbalk, waaronder het genereren van sjablonen en standaardsjablonen.

Validatie, OCR, matching en verplichte waarden maken geen deel uit van dit paneel. Configureer ze in de Fields-instellingen van het documenttype, beschreven in [Veldeigenschappen configureren](../fields/configuring-field-properties-1.md). Voor een rondleiding door het hele scherm, zie [Navigeren in de Layout Builder](navigating-the-layout-manager.md).

Technische veldnamen en geconfigureerde herkomstnamen worden niet automatisch vertaald. Sla alleen bedoelde wijzigingen op en test het resulterende validatiescherm met representatieve documenten. Voor validatie- en herkenningsdrempels van het documenttype, zie [Validatie en Match Score instellen](../fields/setting-validation-and-match-score.md).
