# Lay-outeditor

Gebruik de Lay-outbouwer om de velden en besturingselementen te ordenen die mensen zien wanneer zij een document valideren of goedkeuren. Een lay-out hoort bij één documenttype en één lay-outtype (Field Validation, Approval, Reject of Review), dus controleer die boven aan de pagina voordat u opslaat. Welke lay-out een document krijgt, wordt bepaald door [selectieregels](../../settings/global-settings/document-types/layout-manager/layout-selection-rules.md); alleen wanneer **Manage Layouts** voor het documenttype is uitgeschakeld, bepaalt de oorsprong van het document dit, zie [Lay-outs per oorsprong](origin-layouts.md).

{% embed url="https://youtu.be/-m45XGiIeig" %}
DocBits Layout Builder Tutorial: Create Custom Document Layouts for Faster, Cleaner Validation
{% endembed %}

## De lay-out openen

1. Open **Settings → Document Processing → Document Types**.
2. Zoek het documenttype en selecteer **Layouts** op de kaart ervan. Dit opent **Layouts & Selection Rules**, de lijst met lay-outs. Open voor een document-subtype de lay-outs vanuit het subtype.
3. Selecteer **Edit** bij een lay-out, of **New layout** om een nieuwe te beginnen. Een **System default**-lay-out opent alleen-lezen (**View**).
4. Controleer de kop. Deze toont de naam van de lay-out met een potlood om haar te hernoemen, gevolgd door **Document Type** (bijvoorbeeld **Invoice**) en **Layout type** (bijvoorbeeld **Field Validation**). Elke selector opent een lijst; een andere vermelding kiezen laadt een lay-out van dat type, of biedt aan er een te maken. Wanneer **Manage Layouts** is uitgeschakeld, is de linkerselector in plaats van de naam van de lay-out de **origin**, zie [Lay-outs per oorsprong](origin-layouts.md). Is de Layout Builder niet beschikbaar, dan moet een beheerder de module mogelijk voor uw organisatie inschakelen.

<figure><img src="https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/layout-builder-overview.png" alt="De Layout Builder voor een factuur in DocBits, met de selectors in de kop, de tabbladen Structure, Fields en Elements, het canvas en het paneel Properties rechts"><figcaption><p>De Layout Builder: de kop, de elementlijsten links, het canvas in het midden en het paneel Properties rechts.</p></figcaption></figure>

## Werken met de kop

* **Document Type** en **Layout type** wisselen tussen lay-outs. Heeft het doeltype meerdere van uw lay-outs, dan kiest u er een; heeft het er geen, dan kunt u **Copy default** of **Create empty** gebruiken.
* Naast **Save** toont DocBits **Unsaved changes**, of wanneer de lay-out voor het laatst is opgeslagen. **Save** is grijs zolang er niets is gewijzigd; **Ctrl+S** (**Cmd+S** op een Mac) slaat ook op. Voor het opslaan controleert DocBits de lay-out en vermeldt problemen zoals een ontbrekende naam, een tweemaal gebruikt veld of een lege groep.
* Pictogramknoppen naast **Save**: **Undo** en **Redo**, **Edit JSON** (**View JSON** bij een alleen-lezen lay-out), **Copy JSON** en **Layout settings**. **Auto generate template** verschijnt bij Field Validation-lay-outs en vervangt de indeling, dus controleer het resultaat voordat u opslaat. **Edit JSON** is bedoeld voor geavanceerde configuratie en mag alleen worden gebruikt wanneer u de sjabloonindeling begrijpt.
* Wanneer **Manage Layouts** uit staat, worden ook **Apply Default layout to Origins** en **Use default template** getoond. Ze vervangen lay-outs, dus controleer eerst het geselecteerde documenttype en de lay-out.
* Verlaat u de pagina met niet-opgeslagen wijzigingen, dan vraagt DocBits **Discard changes?**.

Alle acties in de kop worden uitgelegd in [Wijzigingen opslaan en toepassen](../../settings/global-settings/document-types/layout-manager/save-and-apply-changes.md).

## Onderdelen vinden: Structure, Fields, Elements

De linkerkant heeft drie tabbladen:

| Tab | Waarvoor |
| --- | --- |
| **Structure** | De lay-out als een boom bekijken. Groepen en hun velden staan in de volgorde waarin ze op het canvas verschijnen, met het aantal geplaatste en beschikbare velden. |
| **Fields** | Alle velden die voor het documenttype zijn geconfigureerd, gegroepeerd per veldgroep en standaard ingeklapt. De filter wisselt tussen **All**, **Unused** en **Hidden** velden, en de technische veldnaam staat in grijs naast het veldlabel. |
| **Elements** | Presentatie- en interactiebesturingselementen zoals Text, Label, Check Box, scheidingslijnen, tabellen, knoppen en subgroepen. Approval-, Reject- en Review-lay-outs hebben een eigen set, bijvoorbeeld Document Approver, Second Approver en Notes. |

<figure><img src="https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/layout-builder-structure.png" alt="Het tabblad Structure van de Layout Builder met de groepen Invoice details, Payment details, Purchase Order en Delivery Details uitgeklapt naar hun velden"><figcaption><p>Het tabblad Structure toont de opgebouwde lay-out als een boom van groepen en velden.</p></figcaption></figure>

Selecteer een item om het toe te voegen, of sleep het naar het canvas. Een groepstitel vertelt de persoon die het document valideert wat in die sectie thuishoort. Maak of hernoem herbruikbare documentvelden eerst in [Document Types](README.md).

## Op het canvas werken

* **Main layout** toont de lay-out van het document zelf. **Table** toont de tabellay-out voor factuurregels.
* **Document** opent of sluit het voorbeelddocument naast het canvas, zodat u de lay-out met een echt document kunt vergelijken.
* Groepen worden als kaarten getekend; de velden in een groep kunnen in rijen worden gerangschikt en verschillende breedtes krijgen.

## De eigenschappen van een element wijzigen

Selecteer een element of een groep op het canvas. **Properties** rechts is altijd zichtbaar en is in secties ingedeeld:

* **Display** – label, veldnaam, labelpositie en elementbreedte.
* **Behaviour** – alleen-lezen, verborgen en tabindex.
* **Values & lists** – de waarden die voor het element worden aangeboden.
* **Automation** – regels die het element vullen of wijzigen.
* **Borders & spacing** – randen van een groep en de ruimte rond een horizontale scheidingslijn.
* **Table** – instellingen van tabelelementen.

Kies voor de breedte een van de presets (25, 33, 50, 66, 75 of 100 procent) in plaats van een waarde te typen; controleer het resultaat op het canvas. Welke secties en opties verschijnen, hangt af van het geselecteerde element. Zie [Veldeigenschappen configureren](../../settings/global-settings/document-types/layout-manager/configuring-field-properties.md) voor meer informatie.

## Knoplabels vertalen

Knoppen zoals **Save Rules**, **Auto Accounting**, **PO Match**, **Export**, **Export Without Validation** en **Reject** halen hun label uit een vertaalsleutel. De viewer toont het label in de taal van de persoon die de lay-out opent. Heeft de sleutel geen tekst voor die taal, dan toont DocBits het label dat in de lay-out is opgeslagen.

* Een losse knop heeft een veld **Translation Key** in **Properties**.
* **Invoice Buttons** groepeert meerdere knoppen. Stel de sleutel voor één onderliggende knop in, of stel één sleutel per kind in de lijst op het paneel van de groep in.

Lay-outs die vóór deze wijziging zijn gebouwd, behouden hun labels: DocBits vult daarvoor de standaardsleutel van elk knoptype in. Lay-outs die met een sleutel worden opgeslagen, behouden die sleutel, ook na een herlading.

## Save and go back to Dashboard

Een knop van het type **Save and go back to Dashboard** bewaart de documentwaarden zoals **Save** en opent daarna het Dashboard. Het type past bij lay-outs waarin een beoordelaar een reeks documenten achter elkaar afwerkt.

* Voeg een knopelement op het canvas toe en kies het type in de **Properties** ervan.
* Mislukt het opslaan, dan blijft de knop op het validatiescherm staan en opent het Dashboard niet, zodat het probleem eerst kan worden verholpen.
* Het label wordt bepaald zoals het label van elke andere knop; zie *Knoplabels vertalen* hierboven.

## Controleren en opslaan

Orden de groepen en velden, controleer de lay-out op het canvas en gebruik **Save** in de kop wanneer het resultaat klopt. Een opgeslagen lay-out geldt voor elk document dat de selectieregels eraan toewijzen, ook voor eerder verwerkte documenten, zodra die opnieuw worden geopend. Zie [Lay-outs per oorsprong](origin-layouts.md) voor lay-outs per oorsprong.
