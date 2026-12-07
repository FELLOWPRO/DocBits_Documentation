# XRechnung-configuratie

{% embed url="https://youtu.be/AxrHNEmmXtg" %}
DocBits E-factuur-tutorial: proces XRechnung / ZUGFeRD (Factur-X), gegevens valideren en workflows automatiseren
{% endembed %}

XRechnung wordt net als de andere elektronische documentformaten geconfigureerd. Wijzig deze bestanden alleen als u de elektronische documentformaten van uw organisatie beheert; u hebt beheerdersrechten nodig.

## Waar vindt u het

**Instellingen → Documentverwerking → Documenttypen**, open **E-Doc** bij het documenttype (meestal Invoice) en klap het XRechnung-formaat uit. Het formaat toont zijn configuratiebestanden met Status (Default of Custom), Type, Versie en de datum van de laatste wijziging. Bestanden openen, bewerken en testen werkt hetzelfde als bij EDI; zie de [EDI-instellingen](../edi/README.md).

## De drie bestanden

| Bestand | Type | Wat het doet |
| :--- | :--- | :--- |
| Transformation | XSLT | Zet de XML van de binnenkomende XRechnung om in de gestructureerde XML waarmee DocBits werkt. Het leest waarden met expressies zoals `<xsl:value-of select="//INVOICE/INVOICE_ID/text()" />`. Zie de [Transformation-gids](../edi/edi-transformation-file-guide.md). |
| Extraction Paths | JSON | XPath-expressies die waarden van die XML toewijzen aan DocBits-velden en tabelkolommen, bijvoorbeeld `"invoice_id": "//INVOICE/INVOICE_ID/text()"`. Om een veld toe te voegen, voegt u er een pad voor toe. Zie de [Extraction Paths-gids](../edi/edi-extraction-paths-file-guide.md). |
| Preview | XSLT | Bepaalt de leesbare weergave van het document. Zie de [Preview-gids](../edi/edi-preview-file-guide.md) en het [Standaardvoorbeeld](standard-preview.md). |

Een waarde moet eerst door de Transformation worden aangeleverd voordat een Extraction Path haar kan oppakken: om een extra waarde zoals een klantreferentie te extraheren, voegt u die toe in de Transformation en voegt u daarna het pad toe in de Extraction Paths.

## Wijzigen en testen

Actieve versies kunnen niet rechtstreeks worden bewerkt. Maak een concept met het potloodpictogram, wijzig het, test het met **Sample document** en **Run all steps** met een geüploade XRechnung en activeer het daarna met het vinkje. Het activeren van een versie vervangt de eerder actieve versie; eerdere versies blijven in de versielijst staan.

## Documenttype en creditnota's

Een organisatiespecifiek (Custom) bestand gaat voor op het Default-bestand voor het herkende formaat. Controleer welk knooppunt van de getransformeerde XML het documenttype (`invoice_type`) levert. Voor creditnota's (codes 381/261) die als factuur worden getoond, zie [Elektronische creditnota wordt herkend als factuur](../credit-note-recognized-as-invoice.md). De veldmapping wordt beschreven op de pagina [CII-veldmapping](xrechnung-3-0.md).
