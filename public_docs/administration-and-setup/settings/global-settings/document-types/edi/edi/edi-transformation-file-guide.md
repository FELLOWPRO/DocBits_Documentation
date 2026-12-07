# Gids voor het EDI Transformation-bestand

De configuratie **TRANSFORMATION** zet de EDI-invoer om naar de gestructureerde XML die DocBits gebruikt. Het is een **XSLT**-stylesheet. Deze gids is bedoeld voor mensen die een formaat voor elektronische documenten onderhouden; u hebt een representatief EDI-document nodig om een wijziging te controleren.

## De transformation openen

1. Ga naar **Instellingen → Documentverwerking → Documenttypen** en open **E-Doc** bij het documenttype dat u wilt configureren.
2. Klap het formaat **EDI** uit. De stappen worden getoond als pijplijnkaarten. Selecteer de kaart **Transformation** (type XSLT). De schermafbeeldingen tonen het documenttype **Inkooporder**; de stappen zijn voor andere documenttypen hetzelfde.

<figure><img src="../../../../../../.gitbook/assets/dbdc-139-edi-transformation-list-en.png" alt="Oudere weergave van de lijst met EDI-formaten met TRANSFORMATION XSLT boven PREVIEW en EXTRACTION PATHS"><figcaption>Kies de stap Transformation van het EDI-formaat (oudere weergave, Engelstalige interface).</figcaption></figure>

## Het stylesheet en de versie lezen

De kop toont het formaat en een dropdown met de versies; **Active** markeert de versie die momenteel in gebruik is. Het stylesheet staat in de editor. Het getoonde voorbeeld gebruikt `xsl:value-of` om waarden zoals het ordernummer (`//BEG/BEG03`) en de orderdatum uit de EDI-invoer te kopiëren naar een XML-structuur `PURCHASE_ORDER`, met één `ORDER_LINE` per regelitem `PO1`. Een factuurtransformatie werkt op dezelfde manier, maar levert een factuurstructuur op. Uw document kan andere EDI-paden gebruiken. **Format** rangschikt de bron om te lezen; het activeert geen versie. Als u een Default-stap bewerkt, maakt DocBits eerst een eigen kopie voor uw organisatie.

<figure><img src="../../../../../../.gitbook/assets/dbdc-139-edi-transformation-detail-en.png" alt="XSLT-editor van TRANSFORMATION met de actieve versie en de mapping van de inkooporder"><figcaption>De actieve EDI-transformatie van een inkooporder (Engelstalige interface).</figcaption></figure>

**Bewerken** (of het potlood in de versie-dropdown) maakt een **concept** voor wijzigingen. Controleer en test het concept voordat u het activeert met het vinkje in de dropdown. Een geactiveerde versie vervangt de eerder actieve versie. Het prullenbakpictogram verwijdert een ongewenst concept; het wordt alleen aangeboden voor inactieve concepten wanneer er meer dan één versie bestaat.

## Testen vóór activering

Selecteer een **Voorbeelddocument**, een van de nieuwste documenten van dit formaat of een geplakt document-ID of een URL, en klik op **Alle stappen uitvoeren**. Controleer de geretourneerde uitvoer aan de hand van het oorspronkelijke document en de verwachte XML-velden.

<figure><img src="../../../../../../.gitbook/assets/dbdc-139-edi-transformation-panel-en.png" alt="Oudere weergave van het testpaneel van de transformatie met een invoerveld Document ID en de knop Test"><figcaption>Test de geselecteerde transformatie met een representatief EDI-document (oudere weergave, Engelstalige interface).</figcaption></figure>

Na de transformatie gebruikt DocBits [Extraction Paths](edi-extraction-paths-file-guide.md) om XML-waarden aan velden te koppelen. Het [Preview-bestand](edi-preview-file-guide.md) bepaalt de leesbare weergave. Zie de [EDI-videogids](edi-videos.md) voor een walkthrough.

## Documenttype en activering

* Een organisatiespecifiek (Custom) bestand heeft voorrang op de Default voor het gedetecteerde formaat van het elektronische document.
* Controleer welk knooppunt van de getransformeerde XML het documenttype levert (`invoice_type`); het pad hangt af van het formaat. Een weergegeven Preview bewijst niet welk documenttype is opgeslagen.
* **Opslaan** slaat een concept op; activeer het na het testen met het vinkje. Opslaan is uitgeschakeld zolang de XSLT geen goedgevormde XML is.

Voor creditnota's die als factuur worden getoond (typecodes 381/261), zie de [handleiding voor het oplossen van classificatieproblemen](../credit-note-recognized-as-invoice.md).
