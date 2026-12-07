---
hidden: true
---

# EDI-attributen configureren

Een EDI-sjabloon in DocBits bestaat uit maximaal vier bestanden voor één E-Doc-formaat van een documenttype. U beheert ze allemaal onder **Instellingen → Documentverwerking → Documenttypen → E-Doc**: open de formaatgroep (bijvoorbeeld **EDI**) en elk bestand wordt getoond als kaart met de chips **Default** of **Custom**, het type (JSON of XSLT), de versie en de datum.

<figure><img src="../../../../../../.gitbook/assets/setting-up-edi-templates-list-en-20261010.png" alt="Oudere weergave van de E-Doc-instellingenpagina met de vier EDI-sjabloonbestanden voor het documenttype PURCHASE_ORDER: Structure Descriptor, Transformation, Preview en Extraction Paths"><figcaption><p>De EDI-sjabloonbestanden van een documenttype op de E-Doc-instellingenpagina (Engelstalige interface).</p></figcaption></figure>

Klik op een kaart om de editor te openen. De detailpagina toont een dropdown **Version** in de kop (de gebruikte versie is gemarkeerd als **Active**), de kiezer **Voorbeelddocument**, **Alle stappen uitvoeren**, de editor en **Opslaan**. In de codeweergave kunt u de code opnieuw laten inspringen met **Format**. Het bewerken van een Default-bestand maakt eerst een eigen kopie voor uw organisatie als concept; activeer een versie via de versie-dropdown om die live te zetten.

| Bestand | Type | Doel | Details |
| :--- | :--- | :--- | :--- |
| Structure Descriptor | JSON | Groepeert herhalende EDI-segmenten; DocBits maakt daarna tussenliggende XML. | [Gids](edi-structure-descriptor-file-guide/README.md) |
| Transformation | XSLT | Zet de tussenliggende XML om naar de gestructureerde XML die DocBits gebruikt. Het is geen directe JSON-naar-XML-bewerking. | [Gids](edi-transformation-file-guide.md) |
| Extraction Paths | JSON | XPath-expressies die de resulterende XML aan DocBits-velden en tabelkolommen koppelen. | [Gids](edi-extraction-paths-file-guide.md) |
| Preview | XSLT | Leesbare weergave van het document; apart geconfigureerd. | [Gids](edi-preview-file-guide.md) |

<figure><img src="../../../../../../.gitbook/assets/setting-up-edi-templates-transformation-en-20261010.png" alt="De sjablooneditor Transformation voor het EDI-formaat van het documenttype PURCHASE_ORDER, met de versielijst met een badge Active, de XSLT-code-editor en de knoppen Format en Save"><figcaption><p>De editor Transformation (XSLT) met de versielijst links (Engelstalige interface).</p></figcaption></figure>

<figure><img src="../../../../../../.gitbook/assets/setting-up-edi-templates-extraction-paths-en-20261010.png" alt="De sjablooneditor Extraction Paths voor het EDI-formaat van het documenttype PURCHASE_ORDER, met het JSON-bestand met veld- en tabelpaden"><figcaption><p>De editor Extraction Paths (JSON) met veld- en tabelpaden (Engelstalige interface).</p></figcaption></figure>

## Testen vóór activering

Open het sjabloon dat u wilt controleren, kies een **Voorbeelddocument** en klik op **Alle stappen uitvoeren**. Het resultaat toont de uitvoer van de geselecteerde versie, zodat u die met een representatief bericht kunt controleren. Test velden, rijen en bedragen met echte voorbeelden en valideer een concept vóór activering. Zie het [overzicht van de EDI-instellingen](README.md) voor het volledige beeld.
