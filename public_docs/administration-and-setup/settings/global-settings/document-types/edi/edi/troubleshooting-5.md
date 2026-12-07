---
hidden: true
---

# Problemen oplossen

DocBits ontvangt en leest EDI-berichten; het verstuurt ze niet. Problemen komen dus voort uit een van de vier configuratiebestanden van de [EDI-instellingen](README.md) of uit het bericht zelf. Test met **Voorbeelddocument** en **Alle stappen uitvoeren** met het betreffende document.

| Symptoom | Waarschijnlijke oorzaak | Wat u controleert |
| :--- | :--- | :--- |
| Samenhangende segmenten (bijvoorbeeld naam- en adresregels) worden niet gegroepeerd | De [Structure Descriptor](edi-structure-descriptor-file-guide/README.md) noemt het segment of de lus niet | Open de Structure Descriptor, selecteer het betreffende document als **Voorbeelddocument** en klik op **Alle stappen uitvoeren**. |
| De getransformeerde XML is leeg of mist een waarde | De [Transformation](edi-transformation-file-guide.md) selecteert niet het segment dat de waarde bevat | Vergelijk de XSLT-expressies `select` met de segmenten van uw bericht. |
| Een DocBits-veld of tabel is leeg hoewel de XML de waarde bevat | De XPath in de [Extraction Paths](edi-extraction-paths-file-guide.md) komt niet overeen met de XML-structuur | Kopieer het pad uit de getransformeerde XML van uw eigen document. |
| De leesbare weergave ziet er verkeerd uit, maar de veldwaarden kloppen | Het stylesheet van de [Preview](edi-preview-file-guide.md) | Corrigeer het PREVIEW-bestand. Een correcte preview bewijst niet welk documenttype is opgeslagen. |
| Een wijziging heeft geen effect | De wijziging is nog een concept, of een Custom-versie heeft voorrang op de Default | Controleer welke versie als **Active** is gemarkeerd en de status ervan (Default of Custom). |
| Een creditnota wordt als factuur getoond | De typecode is niet aan het type creditnota gekoppeld | Zie [Elektronische creditnota wordt als factuur herkend](../credit-note-recognized-as-invoice.md). |

Als een veld in de [EDI-mappings](edi-mappings/README.md) als "not mapped yet" is vermeld, heeft de referentie er geen bronelement voor; voeg er een toe in de Transformation en Extraction Paths als uw partner het verstuurt.
