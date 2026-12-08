# Gids voor het EDI Transformation-bestand

De configuratie **TRANSFORMATION** zet de EDI-invoer om naar de gestructureerde XML die DocBits gebruikt. Het is een **XSLT**-stylesheet. Deze gids is bedoeld voor mensen die een formaat voor elektronische documenten onderhouden; u hebt een representatief EDI-document nodig om een wijziging te controleren.

## De transformation openen

1. Ga naar **Instellingen → Documentverwerking → Documenttypen** en open **E-Doc** bij het documenttype dat u wilt configureren.
2. Klap het formaat **EDI** uit. De stappen worden getoond als pijplijnkaarten. Selecteer de kaart **Transformatie** (type XSLT). De schermafbeeldingen tonen het documenttype **Inkooporder**; de stappen zijn voor andere documenttypen hetzelfde.

<figure><img src="../../../../../../.gitbook/assets/edoc-edi-pipeline-20261207-nl.png" alt="Het EDI-formaat uitgeklapt in het E-Doc-beheer met de kaarten Transformatie, Extractiepaden en Voorbeeld, verbonden door pijlen, en de Structuurbeschrijving eronder, elk met Standaard en het type"><figcaption><p>De drie stappen van het EDI-formaat en de structuurbeschrijving.</p></figcaption></figure>

## Het stylesheet en de versie lezen

De kop toont het formaat en een dropdown met de versies; **Active** markeert de versie die momenteel in gebruik is. Het stylesheet staat in de editor. Het getoonde voorbeeld gebruikt `xsl:value-of` om waarden zoals het ordernummer (`//BEG/BEG03`) en de orderdatum uit de EDI-invoer te kopiëren naar een XML-structuur `PURCHASE_ORDER`, met één `ORDER_LINE` per regelitem `PO1`. Een factuurtransformatie werkt op dezelfde manier, maar levert een factuurstructuur op. Uw document kan andere EDI-paden gebruiken. **Format** rangschikt de bron om te lezen; het activeert geen versie. Als u een Default-stap bewerkt, maakt DocBits eerst een eigen kopie voor uw organisatie.

<figure><img src="../../../../../../.gitbook/assets/edoc-edi-transformation-code-20261207-nl.png" alt="Stap Transformatie van het EDI-formaat op het tabblad Code met de versie-dropdown met v4 Actief, de knop Bewerking, het veld Voorbeelddocument en het XSLT-stylesheet"><figcaption><p>De actieve EDI-transformatie van een inkooporder op het tabblad Code.</p></figcaption></figure>

**Bewerking** (of het potlood in de versie-dropdown) maakt een **concept** voor wijzigingen. Controleer en test het concept voordat u het activeert met het vinkje in de dropdown. Een geactiveerde versie vervangt de eerder actieve versie. Het prullenbakpictogram verwijdert een ongewenst concept; het wordt alleen aangeboden voor inactieve concepten wanneer er meer dan één versie bestaat.

## Testen vóór activering

Selecteer een **Voorbeelddocument**, een van de nieuwste documenten van dit formaat of een geplakt document-ID of een URL, en klik op **Alle stappen uitvoeren**. Controleer de geretourneerde uitvoer aan de hand van het oorspronkelijke document en de verwachte XML-velden.

Na de transformatie gebruikt DocBits [Extraction Paths](edi-extraction-paths-file-guide.md) om XML-waarden aan velden te koppelen. Het [Preview-bestand](edi-preview-file-guide.md) bepaalt de leesbare weergave. Zie de [EDI-videogids](edi-videos.md) voor een walkthrough.

## Documenttype en activering

* Een organisatiespecifiek (Custom) bestand heeft voorrang op de Default voor het gedetecteerde formaat van het elektronische document.
* Controleer welk knooppunt van de getransformeerde XML het documenttype levert (`invoice_type`); het pad hangt af van het formaat. Een weergegeven Preview bewijst niet welk documenttype is opgeslagen.
* **Opslaan** slaat een concept op; activeer het na het testen met het vinkje. Opslaan is uitgeschakeld zolang de XSLT geen goedgevormde XML is.

Voor creditnota's die als factuur worden getoond (typecodes 381/261), zie de [handleiding voor het oplossen van classificatieproblemen](../credit-note-recognized-as-invoice.md).
