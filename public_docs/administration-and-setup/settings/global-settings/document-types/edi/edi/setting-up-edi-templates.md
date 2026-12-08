---
hidden: true
---

# EDI-attributen configureren

Een EDI-sjabloon in DocBits bestaat uit maximaal vier bestanden voor één E-Doc-formaat van een documenttype. U beheert ze allemaal onder **Instellingen → Documentverwerking → Documenttypen → E-Doc**: open de formaatgroep (bijvoorbeeld **EDI**) en elk bestand wordt getoond als kaart met de chips **Default** of **Custom**, het type (JSON of XSLT), de versie en de datum.

<figure><img src="../../../../../../.gitbook/assets/edoc-edi-pipeline-20261207-nl.png" alt="Het EDI-formaat uitgeklapt in het E-Doc-beheer met de kaarten Transformatie, Extractiepaden en Voorbeeld, verbonden door pijlen, en de Structuurbeschrijving eronder, elk met Standaard en het type"><figcaption><p>De drie stappen van het EDI-formaat en de structuurbeschrijving.</p></figcaption></figure>

Klik op een kaart om de editor te openen. De detailpagina toont een dropdown **Version** in de kop (de gebruikte versie is gemarkeerd als **Active**), de kiezer **Voorbeelddocument**, **Alle stappen uitvoeren**, de editor en **Opslaan**. In de codeweergave kunt u de code opnieuw laten inspringen met **Format**. Het bewerken van een Default-bestand maakt eerst een eigen kopie voor uw organisatie als concept; activeer een versie via de versie-dropdown om die live te zetten.

| Bestand | Type | Doel | Details |
| :--- | :--- | :--- | :--- |
| Structure Descriptor | JSON | Groepeert herhalende EDI-segmenten; DocBits maakt daarna tussenliggende XML. | [Gids](edi-structure-descriptor-file-guide/README.md) |
| Transformation | XSLT | Zet de tussenliggende XML om naar de gestructureerde XML die DocBits gebruikt. Het is geen directe JSON-naar-XML-bewerking. | [Gids](edi-transformation-file-guide.md) |
| Extraction Paths | JSON | XPath-expressies die de resulterende XML aan DocBits-velden en tabelkolommen koppelen. | [Gids](edi-extraction-paths-file-guide.md) |
| Preview | XSLT | Leesbare weergave van het document; apart geconfigureerd. | [Gids](edi-preview-file-guide.md) |

<figure><img src="../../../../../../.gitbook/assets/edoc-edi-transformation-code-20261207-nl.png" alt="Stap Transformatie van het EDI-formaat op het tabblad Code met de versie-dropdown met v4 Actief, de knop Bewerking, het veld Voorbeelddocument en het XSLT-stylesheet"><figcaption><p>De editor Transformatie (XSLT) met de versie-dropdown in de kop.</p></figcaption></figure>

<figure><img src="../../../../../../.gitbook/assets/edoc-edi-extraction-code-20261207-nl.png" alt="Stap Extractiepaden van het EDI-formaat op het tabblad Code met de JSON-mapping van velden en tabellen"><figcaption><p>De editor Extractiepaden (JSON) met veld- en tabelpaden.</p></figcaption></figure>

## Testen vóór activering

Open het sjabloon dat u wilt controleren, kies een **Voorbeelddocument** en klik op **Alle stappen uitvoeren**. Het resultaat toont de uitvoer van de geselecteerde versie, zodat u die met een representatief bericht kunt controleren. Test velden, rijen en bedragen met echte voorbeelden en valideer een concept vóór activering. Zie het [overzicht van de EDI-instellingen](README.md) voor het volledige beeld.
