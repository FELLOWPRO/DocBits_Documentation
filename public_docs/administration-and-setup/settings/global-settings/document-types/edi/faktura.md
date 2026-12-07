# FatturaPA: een attribuut op factuurregels tonen

FatturaPA is het Italiaanse elektronische factuurformaat (zie de [gids voor Italië](supported-electronic-documents/italy.md) voor de ondersteunde formaten). Deze pagina legt uit waar u een regelattribuut, zoals een bestelnummer, kunt controleren voordat u de mapping of het factuurvoorbeeld wijzigt. Gebruik haar wanneer een waarde uit de XML ontbreekt in de factuurtabel van het validatiescherm, of wanneer ze wel wordt geëxtraheerd maar niet in het factuurvoorbeeld verschijnt. **Voeg geen tweede `PURCHASE_ORDER`-kolom toe zonder eerst de actieve mapping te controleren:** de standaardmapping bevat er al een.

## De drie FatturaPA-bestanden vinden

Open **Instellingen → Documentverwerking → Documenttypen → Invoice → E-Doc** en klap **FATTURAPA** uit. De huidige lijst bevat drie verschillende bestanden:

* **TRANSFORMATION (XSLT)** leest de bron-XML van FatturaPA en produceert de genormaliseerde factuurgegevens.
* **PREVIEW (XSLT)** bouwt het visuele HTML/PDF-factuurvoorbeeld op uit die gegevens.
* **EXTRACTION PATHS (JSON)** koppelt de genormaliseerde waarden aan DocBits-velden en tabelkolommen.

<figure><img src="../../../../../.gitbook/assets/dbdc-629-fatturapa-list-nl.png" alt="E-Doc-instellingen met FATTURAPA met de bestanden Transformation, Preview en Extraction Paths"><figcaption><p>De FATTURAPA-bestandenlijst in de E-Doc-instellingen.</p></figcaption></figure>

## De geëxtraheerde regelwaarde controleren

Open **EXTRACTION PATHS (JSON)**. Zoek in de actieve versie de array `tables` en de bijbehorende `columns`. De standaardversie bevat al `{"name": "PURCHASE_ORDER", "path": "PURCHASE_ORDER"}`. Controleer de waarde in een echte testfactuur voordat u deze bewerkt. Als u een ander attribuut nodig hebt, bepaal dan de waarde ervan in de genormaliseerde gegevens en voeg vervolgens in een conceptversie een afzonderlijke kolomnaam met het bijbehorende pad toe.

<figure><img src="../../../../../.gitbook/assets/dbdc-629-fatturapa-json-nl.png" alt="EXTRACTION PATHS (JSON) van FATTURAPA met actieve versie en een bestaande PURCHASE_ORDER-tabelkolom"><figcaption><p>De actieve JSON-extractiemapping bevat al een kolom voor het bestelnummer.</p></figcaption></figure>

## De transformatie of het voorbeeld alleen wijzigen wanneer nodig

Als de genormaliseerde waarde ontbreekt, inspecteer dan **TRANSFORMATION (XSLT)** en het bron-XML-pad dat deze zou moeten produceren. Een wijziging hier beïnvloedt de gegevens die door latere mapping- en voorbeeldstappen worden gebruikt. Als de waarde correct wordt geëxtraheerd maar ontbreekt in de visuele factuur, inspecteer dan **PREVIEW (XSLT)** en de betreffende tabelrij in dat template. De twee XSLT-bestanden hebben verschillende doelen.

<figure><img src="../../../../../.gitbook/assets/dbdc-629-fatturapa-transformation-nl.png" alt="Actieve FATTURAPA Transformation XSLT die genormaliseerde INVOICE-gegevens produceert"><figcaption><p>Transformation leest de bron-XML en bouwt genormaliseerde factuurvelden.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/dbdc-629-fatturapa-preview-nl.png" alt="Actieve FATTURAPA Preview XSLT met HTML-uitvoer en factuurtabelstijlen"><figcaption><p>Preview bepaalt de visuele factuuruitvoer.</p></figcaption></figure>

Gebruik het potlood op een versiekaart om een wijziging voor te bereiden. Controleer het concept en gebruik **Voorvertoning** met een representatieve FatturaPA-factuur voordat u deze activeert. Het activeren van een concept wijzigt de uitvoer voor alle toekomstige FatturaPA-facturen van uw organisatie; test dus eerst.

Ga er niet van uit dat alle elektronische documenten een vast land van herkomst hebben. Controleer het land, de valuta en het getalformaat van de factuur aan de hand van het brondocument en de configuratie van uw organisatie.
