# AI Model

## Overzicht

Met de instelling **AI Model** bepaalt u welk AI-model standaard wordt gebruikt voor **veldextractie** en **tabelextractie** tijdens de documentverwerking.\
De modelkeuze beïnvloedt de extractiekwaliteit, de verwerkingstijd en de tokenkosten. De kosten hangen af van uw abonnementsvoorwaarden.

## Zo opent u het

1.  Ga naar **Settings** → **Document Processing** → **Classification and Extraction** → **General**

    <figure><img src="https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/site-complete-global-ai-model-options-en.png" alt="Het gedeelte Extraction van de instellingen voor Classification and Extraction met het geopende menu AI Model"><figcaption><p><em>Afbeelding · Engels</em> — Het menu <strong>AI Model</strong> in de extractie-instellingen.</p></figcaption></figure>
2.  Vouw **Extraction** uit en zoek de instelling **AI Model**.



## AI-modelopties

Het huidige menu biedt **Full**, **Fast**, **Nexus**, **Nexus Flash**, **Auto** en **Auto Nexus**. Dit zijn namen van productniveaus, geen namen van providermodellen. Beschikbare opties, onderliggende modellen en tokenkosten kunnen veranderen; raadpleeg uw abonnementsvoorwaarden voor de actuele kosten.

| Optie | Wanneer te gebruiken |
| --- | --- |
| **Full** | Complexe lay-outs waarbij de extractiekwaliteit het zwaarst weegt; controleer verwerkingstijd en kosten. |
| **Fast** | Dagelijkse documenten waarbij snelheid telt; de naam is geen garantie voor elk document. |
| **Nexus** | Alternatief niveau; vergelijk het met dezelfde documentselectie voordat u wisselt. |
| **Nexus Flash** | Snellere variant van het Nexus-niveau; controleer zowel kwaliteit als latentie op uw lay-outs. |
| **Auto** | DocBits kiest automatisch een niveau; controleer de resultaten en kosten. |
| **Auto Nexus** | Automatische keuze binnen de Nexus-niveaus; controleer de resultaten en kosten. |

De exacte selectieregels van de automatische opties worden hier niet beschreven. Laat vóór een modelwissel dezelfde steekproef van representatieve documenten met elke kandidaat verwerken.

Als het huidige extractiesjabloon geen override heeft, valt de modelinstelling terug op de configuratie van de organisatie. Een niet-ingestelde leveranciersspecifieke waarde betekent niet automatisch Fast. Vergelijk een vaste steekproef voordat u van model wisselt; een modelwissel alleen garandeert geen veldvalidatie, PO-afstemming, goedkeuring of succesvolle export.



## Tabel met AI-modeltoewijzing

Het **validatiescherm** biedt een ingang voor een leveranciersspecifiek model. De override wordt opgeslagen voor de organisatie en het huidige extractiesjabloon (`tfidf_id`); het werkt niet zonder meer elk sjabloon of historisch document van dezelfde leverancier bij.\
\
Zie voor meer informatie de bijbehorende documentatie [hier](../../../../end-user-and-partner-section/end-user-section/validation-screen/supplier-specific-ai-model-for-field-and-table-extraction.md).

De toewijzingstabel vat sjabloongerelateerde extractievoorkeuren samen. De kolommen verschillen per productversie; gebruik de huidige koppen om leverancierskoppeling, model, extractieopties en auditinformatie te bekijken:

* **Supplier ID** – De unieke identificatie van de leverancier
* **AI Model** – Het niveau dat voor dit sjabloonitem is ingesteld
* **Use Structured Extraction (AI)**, indien aanwezig – De voorkeur voor gestructureerde extractie van dit item
* **E-Text** – Geeft aan of de functie E-Text is ingeschakeld
* **Created By / Modified By / Created On / Modified On** – Wie het item heeft ingesteld en wanneer
* **Action** – Bevat de optie om het item te verwijderen



### Item verwijderen – sjabloonoverrides verwijderen

Voordat een beheerder een item verwijdert, moet hij het bijbehorende extractiesjabloon en alle voorkeuren daarin vaststellen. Verwijderen kan meerdere overrides van het sjabloon weghalen, niet alleen de modelinstelling:

1.  Klik in de kolom **Action** naast het leveranciersitem op de drie puntjes en kies **Delete**.


2.  Er verschijnt een bevestigingsdialoog — bevestig dat u het item wilt verwijderen.



Na het verwijderen leest de verdere verwerking de geldende organisatieconfiguratie en terugvalwaarden voor dit sjabloon. Andere sjablonen van dezelfde leverancier kunnen eigen overrides behouden. Verwijderen verwerkt historische documenten niet automatisch opnieuw.

## Instellingen en overrides

Structured Output is een aparte instelling, los van het modelniveau. Wijzig die onder **More options** bij het document; bevestigen slaat de override op en start dat document opnieuw. De indicatoren in de instellingenlijst zijn alleen-lezen. Het verwijderen van een voorkeursitem kan meerdere overrides tegelijk weghalen. Zie [Structured Output voor tabellen](../../../../end-user-and-partner-section/end-user-section/ai-table/structured-output.md).
