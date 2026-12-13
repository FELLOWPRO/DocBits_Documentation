# Lay-outbeheer

<figure><img src="../../../../../.gitbook/assets/layout-manager-overview-en.png" alt="Layouts and Selection Rules voor het documenttype Invoice: de tabbladen Layouts en Selection rules, de chip Document Type, de schermtabbladen Field Validation, Approval, Reject en Review, de lay-outkaarten met hun badge Custom en de acties Edit, Clone en Delete, en de knop New layout"><figcaption><em>Afbeelding · Engels</em> — De Layout Manager voor het documenttype Invoice.</figcaption></figure>

De **Layout Manager** bepaalt hoe een documenttype eruitziet voor de mensen die documenten valideren, goedkeuren, afwijzen en beoordelen: welke velden en groepen op het scherm verschijnen, in welke volgorde, en hoe elk veld zich gedraagt. Elk documenttype heeft zijn eigen lay-outs.

De link **Layouts** op de kaart van het documenttype opent altijd deze pagina, **Layouts & Selection Rules**. Lay-outs zijn herbruikbare veldindelingen, onafhankelijk van de herkomst van het document, en [selectieregels](layout-selection-rules.md) bepalen welke lay-out een document krijgt. Als **Manage Layouts** voor het documenttype is uitgeschakeld, beheert de pagina alleen de lay-outs en openen die in de op herkomst gebaseerde builder die wordt beschreven in [Origin Layouts](../../../../setup/document-types/origin-layouts.md).

#### Schermen en lay-outtypen

Validatie, goedkeuring, afwijzen en beoordelen zijn afzonderlijke schermen, en elk ervan heeft eigen lay-outs, eigen regels en een eigen standaardlay-out — een goedkeuringsregel verandert nooit het validatiescherm. Wissel van scherm met de tabbladen **Field Validation**, **Approval**, **Reject** en **Review**.

#### Lay-outkaarten

Op het tabblad **Layouts** is elke lay-out van het gekozen scherm een kaart. Een kaart toont de naam van de lay-out, of deze bij uw organisatie hoort (**Custom**) of de **System default** is, wanneer hij voor het laatst is bewerkt en of een selectieregel erop is gericht (**Not targeted by rules** of **Target of n rules**). **Edit** opent de lay-out in de Layout Builder. **Clone** kopieert hem onder een naam die u kiest; de voorgestelde naam is de naam van de lay-out gevolgd door **(Clone)**, en een naam die al bestaat krijgt een nummer, bijvoorbeeld **(2)**. **Delete** verwijdert een aangepaste lay-out nadat u hebt bevestigd; een lay-out waarnaar een selectieregel nog verwijst, kan niet worden verwijderd totdat u de regel wijzigt of verwijdert. De system default kan alleen worden bekeken (**View** in plaats van **Edit**) en gekloond, niet gewijzigd of verwijderd. **New layout** vraagt om een naam en opent de Layout Builder op de nieuwe, lege lay-out. Waar per type slechts één lay-out mogelijk is (de op herkomst gebaseerde builder), opent DocBits de bestaande lay-out en meldt dat, in plaats van een tweede aan te maken. Het filter boven de kaarten schakelt tussen **All**, **My layouts** en **System**-lay-outs.

#### De Layout Builder

**Edit** opent de [Layout Builder](navigating-the-layout-manager.md):

* **Structure**, **Fields** en **Elements** aan de linkerkant — de lay-out als boomstructuur, elk veld van het documenttype met een teller van de al geplaatste velden, en de groepen en formulierelementen die u naar het canvas sleept.
* Het **canvas** in het midden toont de lay-out zoals de gebruiker hem ziet. **Main layout** en **Table** wisselen tussen de pagina en een regeltabel, **Document** opent het voorbeelddocument ernaast.
* Het paneel **Properties** aan de rechterkant volgt het geselecteerde element; de instellingen zijn gegroepeerd in **Display**, **Behaviour**, **Values & lists** en **Automation**. Groepen en horizontale scheidingslijnen hebben ook **Borders & spacing**, en tabelelementen hebben een sectie **Table**.

**Save** in de kopbalk bewaart de lay-out; daarvoor controleert DocBits de lay-out op problemen zoals een ontbrekende naam, een veld dat tweemaal is gebruikt of een lege groep. Zie [Wijzigingen opslaan en toepassen](save-and-apply-changes.md) voor de controle, ongedaan maken en opnieuw uitvoeren, de JSON-knoppen en de lay-outinstellingen.

#### Welke lay-out een document krijgt

Het tabblad **Selection rules** van elk scherm bevat de regels die de lay-out kiezen, en de rij **FALLBACK** is de standaardlay-out die wordt gebruikt als geen enkele regel past. Regels worden elke keer gecontroleerd wanneer een document wordt geopend, zodat een opgeslagen lay-outwijziging ook geldt voor documenten die eerder zijn verwerkt. Zie [Lay-outselectieregels](layout-selection-rules.md).

#### Goede werkwijze

* Groepeer gerelateerde velden en zet de velden die mensen het eerst nodig hebben bovenaan elke groep.
* Kloon de standaardlay-out en pas de kopie aan in plaats van helemaal opnieuw te beginnen, zodat alle lay-outs dezelfde basisstructuur houden. De system default kan alleen worden bekeken.
* Instellingen voor verplicht, validatie en OCR horen bij het veld, niet bij de lay-out; een lay-out bepaalt alleen wat wordt getoond en waar.
* Open na een wijziging een echt document van het type en controleer het resultaat. Lay-outs voor de schermen validatie, goedkeuring, afwijzen en beoordelen zijn afzonderlijk.

#### Gerelateerde pagina's

* [Navigeren in de Layout Builder](navigating-the-layout-manager.md)
* [Veldeigenschappen configureren](configuring-field-properties.md)
* [De sjabloonvoorvertoning gebruiken](using-the-template-preview.md)
* [Wijzigingen opslaan en toepassen](save-and-apply-changes.md)
* [Lay-outselectieregels](layout-selection-rules.md)
* [Probleemoplossing](troubleshooting.md)
