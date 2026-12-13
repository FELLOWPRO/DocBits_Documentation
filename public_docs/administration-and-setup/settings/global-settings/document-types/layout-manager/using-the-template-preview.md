# De sjabloonvoorvertoning gebruiken

De Layout Builder toont uw lay-out op een canvas en kan ernaast het **voorbeelddocument** tonen waarop de lay-out is gebouwd. Het voorbeelddocument is de testpagina van het sjabloon: u kunt erop controleren waar elk veld en elke groep op een echte pagina staat voordat u iets opslaat.

De voorbeelden gebruiken het documenttype **Invoice** en een van de **Field Validation**-lay-outs ervan. Zie [Navigeren in de Layout Builder](navigating-the-layout-manager.md) voor de weg naar de builder; in het kort:

1. Ga naar **Instellingen → Documentverwerking → Documenttypen**.
2. Zoek **Invoice** en selecteer **Layouts** op de kaart. Dit opent **Layouts & Selection Rules**.
3. Selecteer **Edit** bij de lay-out die u wilt controleren. Om een **System**-lay-out te bekijken, kloont u hem eerst — systeemlay-outs openen alleen-lezen.

De builder heeft drie gebieden: het paneel links met de tabbladen **Structure**, **Fields** en **Elements**, het canvas in het midden en het paneel **Properties** rechts. De kopbalk toont de lay-outnaam samen met de keuzelijsten **Document Type** en **Layout type**.

<figure><img src="../../../../../.gitbook/assets/template-preview-builder-overview-en-20261102.png" alt="De Layout Builder voor een Field Validation-lay-out van Invoice: het linkerpaneel met de tabbladen Structure, Fields en Elements, het canvas in het midden met de tabbladen Main layout en Table en de knop Document, en het paneel Properties rechts."><figcaption><p><em>Afbeelding · Engels</em> — De Layout Builder: structuur en velden links, het lay-outcanvas in het midden, eigenschappen rechts.</p></figcaption></figure>

## Het canvas: Main layout en Table

Boven het canvas staan twee tabbladen:

- **Main layout** — de velden en groepen van de lay-out. Sleep hier velden tussen groepen of wijzig hun volgorde.
- **Table** — het tabelgebied van de lay-out, met **AI Extracted table**, **Extracted table** en **PO Tables**. De schakelaar naast de tabnaam activeert of deactiveert dit gebied.

Als u een veld op het canvas selecteert, opent de instellingen ervan in het paneel **Properties** rechts.

## Het voorbeelddocument tonen

Selecteer **Document** in de tabbalk van het canvas. Het voorbeelddocument opent in een paneel **Document** dat over de kolom Properties schuift:

- Het paneel toont de pagina's van het voorbeelddocument, met de lay-outgebieden erbovenop getekend.
- **Page thumbnails** naast de pagina: één klein plaatje per pagina van het voorbeelddocument. Selecteer een miniatuur om de voorvertoning en de getekende gebieden naar die pagina te schakelen.
- **Zoom in** en **zoom out** in de kop van het paneel maken de pagina groter of kleiner.
- **Close** (de × in de kop van het paneel) verbergt het paneel en toont de kolom Properties weer.

Het voorbeelddocument blijft beschikbaar tijdens het bewerken: rangschik de lay-out op het canvas en controleer het resultaat aan de hand van de echte pagina in het paneel.

### Het voorbeelddocument vervangen

Selecteer **Upload** (de knop met de pijl omhoog) in de kop van het paneel. Het paneel schakelt naar een uploadgebied: sleep een PDF naar **Drag and Drop file(s) here**, of selecteer **Upload** om een bestand te kiezen. DocBits leest de pagina-afbeeldingen uit het geüploade bestand, zodat de voorvertoning altijd een echt document toont.

Houd een typisch document van het type dat u configureert als voorbeeld, zodat wat u ziet overeenkomt met hoe productiedocumenten eruitzien. De uploadknop wordt niet aangeboden bij alleen-lezen **System**-lay-outs.

<figure><img src="../../../../../.gitbook/assets/template-preview-document-upload-en-20261102.png" alt="Het paneel Document van de Layout Builder met het uploadgebied geopend: de paneelkop met de knoppen zoom in, zoom out, upload en sluiten, en een dropzone met het opschrift Drag and Drop file(s) here met een knop Upload."><figcaption><p><em>Afbeelding · Engels</em> — Het voorbeelddocument vervangen in het paneel Document.</p></figcaption></figure>

## Elementen toevoegen en velden aanpassen

- Het tabblad **Elements** toont de **Groups** van de lay-out en het palet **Form Elements** — Text, Label, Check Box, Horizontal Separator, Multi Check Box, Table Of Checkboxes en meer. Sleep een element naar het canvas om het toe te voegen.

<figure><img src="../../../../../.gitbook/assets/template-preview-form-elements-en-20261102.png" alt="Het tabblad Elements van het linkerpaneel van de Layout Builder met de sectie Groups en het palet Form Elements met Text, Label, Check Box, Horizontal Separator, Multi Check Box en Table Of Checkboxes."><figcaption><p><em>Afbeelding · Engels</em> — Het tabblad Elements: de groepen van de lay-out en het palet Form Elements.</p></figcaption></figure>

- Het paneel **Properties** rechts toont de instellingen van het geselecteerde veld in vier secties: **Display**, **Behaviour**, **Values &amp; lists** en **Automation**. De technische veldnaam staat boven deze secties. De beschikbare opties worden beschreven in [Veldeigenschappen configureren](configuring-field-properties.md).

<figure><img src="../../../../../.gitbook/assets/template-preview-field-properties-en-20261102.png" alt="De Layout Builder met het veld Invoice number geselecteerd op het canvas en het paneel Properties rechts met de veldnaam invoice_id en de secties Display, Behaviour, Values en lists en Automation."><figcaption><p><em>Afbeelding · Engels</em> — Het paneel Properties van een geselecteerd veld.</p></figcaption></figure>

## Uw wijzigingen opslaan

Het canvas en het voorbeelddocument tonen de actuele staat van de lay-out — ze slaan zelf niets op. Selecteer **Save** in de bovenbalk wanneer de indeling klopt; tot dan leven uw wijzigingen alleen in de builder. Wat opslaan doet, en hoe een lay-out de documenten bereikt die hem gebruiken, wordt beschreven in [Wijzigingen opslaan en toepassen](save-and-apply-changes.md).
