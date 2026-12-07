# Gids voor het EDI Extraction Paths-bestand

De configuratie **Extraction Paths** vertelt DocBits waar de documentwaarden in een gestructureerd EDI/XML-document staan. Ze koppelt documentvelden en tabelkolommen aan XPath-expressies. Wijzig deze configuratie alleen als u formaten voor elektronische documenten voor uw organisatie beheert.

## De extraction paths openen

1. Ga naar **Instellingen → Documentverwerking → Documenttypen**.
2. Open **E-Doc** bij het documenttype dat u wilt configureren. De schermafbeeldingen hieronder tonen een **Inkooporder**; de stappen zijn voor andere documenttypen hetzelfde.
3. Klap het formaat **EDI** uit en selecteer de kaart **Extraction paths** (type JSON).

<figure><img src="../../../../../../.gitbook/assets/site-all-edi-list-nl.png" alt="Oudere weergave van de EDI-lijst met Extraction Paths gemarkeerd als JSON"><figcaption>EDI heeft aparte stappen Transformation, Preview en Extraction Paths (oudere weergave).</figcaption></figure>

Als u een ander EDI-onderdeel moet wijzigen, gebruikt u de bijbehorende gids [Transformation](edi-transformation-file-guide.md) of [Preview](edi-preview-file-guide.md).

## De mapping lezen

De kop van de detailpagina toont het formaat en een versie-dropdown; de badge **Active** geeft de versie aan die momenteel in gebruik is. De JSON-mapping staat in de editor. **Format** rangschikt de JSON om te lezen; het activeert geen versie.

<figure><img src="../../../../../../.gitbook/assets/site-all-edi-extraction-paths-nl.png" alt="Detail van Extraction Paths met de actieve versie, de JSON-editor en de knop Format"><figcaption>De actieve EDI-mapping van een inkooporder.</figcaption></figure>

De JSON bestaat uit twee hoofdonderdelen:

* `fields` koppelt een DocBits-veld zoals `invoice_id` aan de XPath van de waarde in de XML.
* `tables` identificeert een herhalende rij met `row_path` en koppelt elke tabelkolom met zijn `name` en `path`.

De getoonde inkoopordermapping bevat bijvoorbeeld `"order_number": "//PURCHASE_ORDER/PURCHASE_ORDER_NUMBER/text()"`. De tabel `order_table` gebruikt `"row_path": "//PURCHASE_ORDER/ORDER_LINES/ORDER_LINE"`, en elk kolompad (bijvoorbeeld `ITEM_NUMBER/text()`) is relatief ten opzichte van een rij. Uw XML-structuur en DocBits-veldnamen kunnen afwijken; kopieer paden uit uw eigen voorbeelddocument in plaats van uit dit voorbeeld.

## Een wijziging maken en controleren

**Bewerken** (of het potlood in de versie-dropdown) maakt een **concept**. Voer uw JSON-wijzigingen in dat concept door. **Opslaan** is uitgeschakeld zolang de JSON ongeldig is. Controleer de veldnamen en paden aan de hand van uw XML voordat u het concept activeert. Het vinkje van het concept in de dropdown activeert die versie; het activeren van een nieuwe versie vervangt de eerder actieve versie. Gebruik het prullenbakpictogram alleen om een ongewenst concept te verwijderen.

Selecteer een **Voorbeelddocument** en klik op **Alle stappen uitvoeren**. Vergelijk de geretourneerde waarden met het brondocument.

<figure><img src="../../../../../../.gitbook/assets/site-all-edi-preview-nl.png" alt="Oudere weergave van het testpaneel van Extraction Paths met een invoerveld voor het document-ID en de knop Test"><figcaption>Test de geselecteerde mapping met een echt EDI-voorbeelddocument voordat u een concept activeert (oudere weergave).</figcaption></figure>

Staat uw eigen document niet in de lijst met voorbeelden? Plak het document-ID of de URL ervan in **Voorbeelddocument**; open het geüploade document in DocBits om het ID te kopiëren. Voor achtergrond bij deze bestanden, zie de [EDI-instellingen](README.md) en de [EDI-videogids](edi-videos.md).

## Effectieve regels en activering

Als een elektronische creditnota als Invoice verschijnt, volg dan de [handleiding voor het oplossen van classificatieproblemen](../credit-note-recognized-as-invoice.md). Deze behandelt de effectieve aangepaste of standaardbron, typecodes, Extraction Paths en veilige activering.
