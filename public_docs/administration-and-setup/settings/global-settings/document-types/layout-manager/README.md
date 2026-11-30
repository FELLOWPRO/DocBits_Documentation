# Lay-outbeheer

<figure><img src="../../../../../.gitbook/assets/layout-manager-overview-en.png" alt="Layouts and Selection Rules for the Invoice document type: the Layouts and Selection rules tabs with their counts, the Document Type chip, the Field Validation, Approval, Reject and Review screen tabs, the layout cards with their Custom badge and Edit, Clone and Delete actions, and the New layout button"><figcaption>De Layout Manager voor het documenttype Invoice.</figcaption></figure>

De **Layout Manager** bepaalt hoe een documenttype eruitziet voor de mensen die documenten valideren, goedkeuren, afwijzen en beoordelen: welke velden en groepen op het scherm verschijnen, in welke volgorde, en hoe elk veld zich gedraagt. Elk documenttype heeft zijn eigen lay-outs.

De pagina opent als **Layouts & Selection Rules**: lay-outs zijn herbruikbare veldindelingen, onafhankelijk van de herkomst van het document, en regels bepalen welke lay-out een document krijgt.

#### Schermen en lay-outtypen

Validatie, goedkeuring, afwijzen en beoordelen zijn afzonderlijke schermen, en elk ervan heeft eigen lay-outs, eigen regels en een eigen standaardlay-out — een goedkeuringsregel verandert nooit het validatiescherm. Wissel van scherm met de tabbladen **Field Validation**, **Approval**, **Reject** en **Review**.

#### Lay-outkaarten

Op het tabblad **Layouts** is elke lay-out van het gekozen scherm een kaart. Een kaart toont de naam van de lay-out, of deze bij uw organisatie hoort (**Custom**) of de **System default** is, wanneer hij voor het laatst is bewerkt en of een selectieregel erop is gericht. **Edit** opent de lay-out in de Layout Builder, **Clone** kopieert hem onder een naam die u kiest en **Delete** verwijdert hem — de system default kan alleen worden bekeken, niet gewijzigd of verwijderd. **New layout** vraagt om een naam en opent de Layout Builder op de nieuwe, lege lay-out. Het filter boven de kaarten schakelt tussen **All**, **My layouts** en **System**-lay-outs.

#### De Layout Builder

**Edit** opent de [Layout Builder](navigating-the-layout-manager.md):

* **Structure**, **Fields** en **Elements** aan de linkerkant — de lay-out als boomstructuur, elk veld van het documenttype met een teller van de al geplaatste velden, en de groepen en formulierelementen die u naar het canvas sleept.
* Het **canvas** in het midden toont de lay-out zoals de gebruiker hem ziet. **Main layout** en **Table** wisselen tussen de pagina en een regeltabel, **Document** opent het voorbeelddocument ernaast.
* Het paneel **Properties** aan de rechterkant volgt het geselecteerde element; de instellingen zijn gegroepeerd in **Display**, **Behaviour**, **Values & lists** en **Automation**. Groepen en horizontale scheidingslijnen hebben ook **Borders & spacing**.

**Save** in de kopbalk bewaart de lay-out. Zie [Wijzigingen opslaan en toepassen](save-and-apply-changes.md) voor de overige acties in de kopbalk.

#### Welke lay-out een document krijgt

Het tabblad **Selection rules** van elk scherm bevat de regels die de lay-out kiezen, en de rij **FALLBACK** is de standaardlay-out die wordt gebruikt als geen enkele regel past. Zie [Lay-outselectieregels](layout-selection-rules.md).

#### Gerelateerde pagina's

* [Doel en gebruik](purpose-and-use.md)
* [Navigeren in de Layout Builder](navigating-the-layout-manager.md)
* [Veldeigenschappen configureren](configuring-field-properties.md)
* [De sjabloonvoorvertoning gebruiken](using-the-template-preview.md)
* [Wijzigingen opslaan en toepassen](save-and-apply-changes.md)
* [Lay-outselectieregels](layout-selection-rules.md)
* [Best practices](best-practices.md)
* [Probleemoplossing](troubleshooting.md)
