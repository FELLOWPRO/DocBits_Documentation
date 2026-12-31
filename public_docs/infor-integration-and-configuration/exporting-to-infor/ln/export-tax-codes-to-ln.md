# Belastingcodes exporteren naar LN

## **Overzicht:**

\
Deze handleiding leidt u door het instelproces om ervoor te zorgen dat belastingcodes correct vanuit DocBits naar LN worden geëxporteerd.

## **Enkele belastingcodes**

### **Stap 1: Lijst met waarden instellen**

1.  Ga naar **Instellingen → Documentverwerking → Lijst met waarden**.

    <figure><img src="../../../.gitbook/assets/site-extra-list-of-values-nl.png" alt="Waardenlijsten in DocBits; de namen van organisatiespecifieke lijsten zijn afgeschermd."><figcaption><p>Waardenlijsten in DocBits; de namen van organisatiespecifieke lijsten zijn afgeschermd.</p></figcaption></figure>
2.  Klik op **Nieuw**.

    <figure><img src="../../../.gitbook/assets/taxcodes-2-20261207-nl.png" alt="Overzicht van de waardenlijsten met de knop Nieuw boven de lijsten"><figcaption><p>Klik op Nieuw om een waardenlijst voor belastinglanden of belastingcodes te maken.</p></figcaption></figure>
3.  Maak een lijst met de naam `Tax_Country` en klik op **Opslaan**.

    <figure><img src="../../../.gitbook/assets/taxcodes-3-20261207-nl.png" alt="Nieuwe waardenlijst met de naam Tax_Country" width="375"><figcaption><p>Voer Tax_Country in en klik op Opslaan. In deze lijst komen de landcodes uit LN.</p></figcaption></figure>
4.  Maak de volgende drie extra lijsten aan:

    * `Tax_Code_Full`
    * `Tax_Code_Reduced`
    * `Tax_Code_Free`

    <div align="left"><figure><img src="../../../.gitbook/assets/taxcodes-28-20261207-nl.png" alt="Nieuwe waardenlijst met de naam Tax_Code_Full"><figcaption><p>Gebruik Tax_Code_Full voor belastingcodes voor het normale tarief.</p></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-29-20261207-nl.png" alt="Nieuwe waardenlijst met de naam Tax_Code_Reduced"><figcaption><p>Gebruik Tax_Code_Reduced voor belastingcodes voor het verlaagde tarief.</p></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-30-20261207-nl.png" alt="Nieuwe waardenlijst met de naam Tax_Code_Free"><figcaption><p>Gebruik Tax_Code_Free voor belastingcodes voor vrijstellingen.</p></figcaption></figure></div>
5.  Klik op een van de nieuw aangemaakte lijsten om deze te openen. Druk vervolgens op de knop **Add Row** om een nieuwe rij toe te voegen.

    <figure><img src="../../../.gitbook/assets/taxcode-4-20261207.png" alt="List of Values page with the Tax Country list selected and the Add Row button at the top right"><figcaption></figcaption></figure>
6.  Neem de waarden over uit **LN** en klik op **Opslaan**.

    * Als u meerdere waarden hebt, klikt u op **Add Row** voor elke extra waarde.

    <div align="left"><figure><img src="../../../.gitbook/assets/taxcodes-5-20261207-nl.png" alt="Invoervenster voor een nieuwe waarde met DE als landcode"><figcaption><p>Neem de code over uit LN. In dit voorbeeld is DE de landcode voor Duitsland.</p></figcaption></figure> <figure><img src="../../../.gitbook/assets/site-extra-list-value-new-nl.png" alt="Formulier voor een nieuwe waarde met suborganisatie, synoniemen en vertalingen. Er is geen waarde ingevoerd of opgeslagen; de taalkeuze betreft de vertaling van de waarde."><figcaption><p>Formulier voor een nieuwe waarde met suborganisatie, synoniemen en vertalingen. Er is geen waarde ingevoerd of opgeslagen; de taalkeuze betreft de vertaling van de waarde.</p></figcaption></figure></div>

    * **Opmerking** U vindt de belastingcodes in LN onder: **Common** → **Taxation** → **Master Data** → **Tax Codes** → **Tax Codes by Country**

    <figure><img src="../../../.gitbook/assets/TaxCodes_LN.png" alt="LN Tax Codes by Country screen for country AT listing tax codes such as 000, 001 and 002"><figcaption></figcaption></figure>

### **Stap 2: Velden toevoegen in DocBits**

1.  Ga naar **Instellingen → Documentverwerking → Documenttypen**.

    <figure><img src="../../../.gitbook/assets/site-extra-document-types-nl.png" alt="Documenttypen: selecteer de velden voor het betreffende type. Er zijn geen schakelaars gewijzigd."><figcaption><p>Documenttypen: selecteer de velden voor het betreffende type. Er zijn geen schakelaars gewijzigd.</p></figcaption></figure>
2.  Open het tabblad **Velden** van het documenttype waaraan u de velden wilt toevoegen.

    <figure><img src="../../../.gitbook/assets/taxcodes-7-20261207-nl.png" alt="Tabblad Velden van het documenttype Factuur"><figcaption><p>Open Velden om de velden voor de belastinglanden en belastingcodes toe te voegen.</p></figcaption></figure>
3.  Maak onder **Tax Rates & Amounts** zes nieuwe velden aan, als volgt:

    <figure><img src="../../../.gitbook/assets/taxcodes-8-20261207-nl.png" alt="Veldinstellingen van het documenttype met de zoekfunctie boven de lijst"><figcaption><p>Zoek op naam om te controleren of een veld al bestaat voordat u het toevoegt.</p></figcaption></figure>

<table data-header-hidden><thead><tr><th width="306"></th><th width="139"></th><th width="119"></th><th></th></tr></thead><tbody><tr><td><strong>Name</strong></td><td><strong>Title</strong></td><td><strong>Field Type</strong></td><td><strong>List of Values</strong></td></tr><tr><td><code>tax_country</code></td><td>Tax Country</td><td>Dropdown</td><td>Tax_Country</td></tr><tr><td><code>tax_country_2</code></td><td>Tax Country Reduced</td><td>Dropdown</td><td>Tax_Country</td></tr><tr><td><code>tax_country_3</code></td><td>Tax Country Free</td><td>Dropdown</td><td>Tax_Country</td></tr><tr><td><code>tax_code_without_country</code></td><td>Tax Code</td><td>Dropdown</td><td>Tax_Code_Full</td></tr><tr><td><code>tax_code_without_country_2</code></td><td>Tax Code Reduced</td><td>Dropdown</td><td>Tax_Code_Reduced</td></tr><tr><td><code>tax_code_without_country_3</code></td><td>Tax Code Free</td><td>Dropdown</td><td>Tax_Code_Free</td></tr></tbody></table>

<div><figure><img src="../../../.gitbook/assets/taxcodes-10-20261207.png" alt="Document field details dialog for tax_country, a Dropdown field using the Tax_Country list"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-11-20261207.png" alt="Document field details dialog for tax_country_2, a Dropdown field using the Tax_Country list"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-12-20261207.png" alt="Document field details dialog for tax_country_3, a Dropdown field using the Tax_Country list"><figcaption></figcaption></figure></div>

<div><figure><img src="../../../.gitbook/assets/taxcodes-13-20261207.png" alt="Document field details dialog for tax_code_without_country, a Dropdown using the Tax_Code_Full list"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-14-20261207.png" alt="Document field details dialog for tax_code_without_country_2, a Dropdown using the Tax_Code_Reduced list"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/TaxCodes_15 (1).png" alt="Document field details dialog for tax_code_without_country_3, a Dropdown using the Tax_Code_Free list"><figcaption></figcaption></figure></div>

4.  Klik na het opslaan van elk veld op **Save Settings** om de wijzigingen toe te passen.

    <figure><img src="../../../.gitbook/assets/TaxCodes_20 (2).png" alt="Fields page listing the six new tax country and tax code fields with Save Settings highlighted"><figcaption></figcaption></figure>

### **Stap 3: Lay-out bewerken**

1.  Ga naar **Instellingen → Documentverwerking → Documenttypen**.

    <figure><img src="../../../.gitbook/assets/site-extra-document-types-nl.png" alt="Documenttypen: selecteer de velden voor het betreffende type. Er zijn geen schakelaars gewijzigd."><figcaption><p>Documenttypen: selecteer de velden voor het betreffende type. Er zijn geen schakelaars gewijzigd.</p></figcaption></figure>
2.  Open het tabblad **Indelingen** voor het documenttype dat u wilt bewerken.

    <figure><img src="../../../.gitbook/assets/taxcodes-19-20261207-nl.png" alt="Tabblad Indelingen van het documenttype Factuur"><figcaption><p>Open Indelingen om te bepalen waar de belastingvelden op het validatiescherm staan.</p></figcaption></figure>
3.  Selecteer de juiste **Document Origin** waarvoor u de belastingcodes wilt toepassen

    <figure><img src="../../../.gitbook/assets/TaxCodes_26.png" alt="Layout Builder with the document origin dropdown open, listing Default, Deutsch, United States and other origins"><figcaption></figcaption></figure>
4.  Scroll omlaag naar de sectie **Tax Details**.

    <figure><img src="../../../.gitbook/assets/taxcodes-21-20261207.png" alt="Layout Builder showing the Tax Details group with net amount, tax amount and tax rate fields"><figcaption></figcaption></figure>
5. Klap het keuzemenu **Form Elements** open.
6.  Gebruik in de sectie **Tax Details** de **Horizontal Separator Tool**. Sleep deze tussen de subsecties binnen de belastingsectie om ze duidelijk van elkaar te scheiden en verwarring te beperken.

    <figure><img src="../../../.gitbook/assets/TaxCodes_22 (1).png" alt="Layout Builder with the Horizontal Separator form element being dragged between the Tax Details sub-sections"><figcaption></figcaption></figure>
7. Klap het keuzemenu **Form Fields** open.
8.  Zoek naar **Tax Country** en sleep het veld naar het bijbehorende gebied.

    <figure><img src="../../../.gitbook/assets/TaxCodes_23 (2).png" alt="Layout Builder with the Tax Country, Tax Country Reduced and Tax Country Free fields dragged into the Tax Details group"><figcaption></figcaption></figure>
9.  Zoek naar **Tax Code** en sleep het veld naar het overeenkomstige gebied.

    <figure><img src="../../../.gitbook/assets/TaxCodes_24 (1).png" alt="Layout Builder with the Tax Code, Tax Code Reduced and Tax Code Free fields dragged into the Tax Details group"><figcaption></figcaption></figure>
10. Sla het sjabloon op.

    <figure><img src="../../../.gitbook/assets/TaxCodes_25.png" alt="Layout Builder with Tax Country and Tax Code fields placed in each section and the Save button highlighted"><figcaption></figcaption></figure>

### Stap 4: Controleren of alles werkt

Nadat u een nieuw document in DocBits hebt geüpload met de juiste documentinstellingen geselecteerd, kunt u nu de belastingcodes selecteren die u in stap 1 aan de lijsten hebt toegevoegd.

<figure><img src="../../../.gitbook/assets/TaxCodes_31.png" alt="Field Validation screen with the Tax Code dropdown open, showing the values 510 and 800"><figcaption></figcaption></figure>

## Meerdere belastingcodes

### **Stap 1: Lijst met waarden instellen**

1.  Ga naar **Instellingen → Documentverwerking → Lijst met waarden**.

    <figure><img src="../../../.gitbook/assets/site-extra-list-of-values-nl.png" alt="Waardenlijsten in DocBits; de namen van organisatiespecifieke lijsten zijn afgeschermd."><figcaption><p>Waardenlijsten in DocBits; de namen van organisatiespecifieke lijsten zijn afgeschermd.</p></figcaption></figure>
2.  Klik op **Nieuw**.

    <figure><img src="../../../.gitbook/assets/taxcodes-2-20261207-nl.png" alt="Overzicht van de waardenlijsten met de knop Nieuw boven de lijsten"><figcaption><p>Klik op Nieuw om een waardenlijst voor belastinglanden of belastingcodes te maken.</p></figcaption></figure>
3.  Maak een lijst met de naam `Tax_Country` en klik op **Opslaan**.

    <figure><img src="../../../.gitbook/assets/taxcodes-3-20261207-nl.png" alt="Nieuwe waardenlijst met de naam Tax_Country" width="375"><figcaption><p>Voer Tax_Country in en klik op Opslaan. In deze lijst komen de landcodes uit LN.</p></figcaption></figure>
4.  Maak de volgende drie extra lijsten aan:

    * `Tax_Code_Full`
    * `Tax_Code_Reduced`
    * `Tax_Code_Free`

    <div align="left"><figure><img src="../../../.gitbook/assets/taxcodes-28-20261207-nl.png" alt="Nieuwe waardenlijst met de naam Tax_Code_Full"><figcaption><p>Gebruik Tax_Code_Full voor belastingcodes voor het normale tarief.</p></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-29-20261207-nl.png" alt="Nieuwe waardenlijst met de naam Tax_Code_Reduced"><figcaption><p>Gebruik Tax_Code_Reduced voor belastingcodes voor het verlaagde tarief.</p></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-30-20261207-nl.png" alt="Nieuwe waardenlijst met de naam Tax_Code_Free"><figcaption><p>Gebruik Tax_Code_Free voor belastingcodes voor vrijstellingen.</p></figcaption></figure></div>
5.  Klik op een van de nieuw aangemaakte lijsten om deze te openen. Druk vervolgens op de knop **Add Row** om een nieuwe rij toe te voegen.

    <figure><img src="../../../.gitbook/assets/taxcode-4-20261207.png" alt="List of Values page with the Tax Country list selected and the Add Row button at the top right"><figcaption></figcaption></figure>
6.  Neem de waarden over uit **LN** en klik op **Opslaan**.

    * Als u meerdere waarden hebt, klikt u op **Add Row** voor elke extra waarde.

    <div align="left"><figure><img src="../../../.gitbook/assets/taxcodes-5-20261207-nl.png" alt="Invoervenster voor een nieuwe waarde met DE als landcode"><figcaption><p>Neem de code over uit LN. In dit voorbeeld is DE de landcode voor Duitsland.</p></figcaption></figure> <figure><img src="../../../.gitbook/assets/site-extra-list-value-new-nl.png" alt="Formulier voor een nieuwe waarde met suborganisatie, synoniemen en vertalingen. Er is geen waarde ingevoerd of opgeslagen; de taalkeuze betreft de vertaling van de waarde."><figcaption><p>Formulier voor een nieuwe waarde met suborganisatie, synoniemen en vertalingen. Er is geen waarde ingevoerd of opgeslagen; de taalkeuze betreft de vertaling van de waarde.</p></figcaption></figure></div>

    * **Opmerking** U vindt de belastingcodes in LN onder: **Common** → **Taxation** → **Master Data** → **Tax Codes** → **Tax Codes by Country**

    <figure><img src="../../../.gitbook/assets/TaxCodes_LN.png" alt="LN Tax Codes by Country screen for country AT listing tax codes such as 000, 001 and 002"><figcaption></figcaption></figure>

### **Stap 2: Velden toevoegen in DocBits**

1.  Ga naar **Instellingen → Documentverwerking → Documenttypen**.

    <figure><img src="../../../.gitbook/assets/site-extra-document-types-nl.png" alt="Documenttypen: selecteer de velden voor het betreffende type. Er zijn geen schakelaars gewijzigd."><figcaption><p>Documenttypen: selecteer de velden voor het betreffende type. Er zijn geen schakelaars gewijzigd.</p></figcaption></figure>
2.  Open het tabblad **Velden** van het documenttype waaraan u de velden wilt toevoegen.

    <figure><img src="../../../.gitbook/assets/taxcodes-7-20261207-nl.png" alt="Tabblad Velden van het documenttype Factuur"><figcaption><p>Open Velden om de velden voor de belastinglanden en belastingcodes toe te voegen.</p></figcaption></figure>
3.  Maak onder **Tax Rates & Amounts** zes nieuwe velden aan, als volgt:

    <figure><img src="../../../.gitbook/assets/taxcodes-8-20261207-nl.png" alt="Veldinstellingen van het documenttype met de zoekfunctie boven de lijst"><figcaption><p>Zoek op naam om te controleren of een veld al bestaat voordat u het toevoegt.</p></figcaption></figure>

<table data-header-hidden><thead><tr><th width="306"></th><th width="139"></th><th width="119"></th><th></th></tr></thead><tbody><tr><td><strong>Name</strong></td><td><strong>Title</strong></td><td><strong>Field Type</strong></td><td><strong>Value</strong></td></tr><tr><td><code>tax_country</code></td><td>Tax Country</td><td>Dropdown</td><td>Tax_Country</td></tr><tr><td><code>tax_country_2</code></td><td>Tax Country Reduced</td><td>Dropdown</td><td>Tax_Country</td></tr><tr><td><code>tax_country_3</code></td><td>Tax Country Free</td><td>Dropdown</td><td>Tax_Country</td></tr><tr><td><code>tax_code_without_country</code></td><td>Tax Code</td><td>Dropdown</td><td>Tax_Code_Full</td></tr><tr><td><code>tax_code_without_country_2</code></td><td>Tax Code Reduced</td><td>Dropdown</td><td>Tax_Code_Reduced</td></tr><tr><td><code>tax_code_without_country_3</code></td><td>Tax Code Free</td><td>Dropdown</td><td>Tax_Code_Free</td></tr></tbody></table>

<div><figure><img src="../../../.gitbook/assets/taxcodes-10-20261207.png" alt="Document field details dialog for tax_country, a Dropdown field using the Tax_Country list"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-11-20261207.png" alt="Document field details dialog for tax_country_2, a Dropdown field using the Tax_Country list"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-12-20261207.png" alt="Document field details dialog for tax_country_3, a Dropdown field using the Tax_Country list"><figcaption></figcaption></figure></div>

<div><figure><img src="../../../.gitbook/assets/taxcodes-13-20261207.png" alt="Document field details dialog for tax_code_without_country, a Dropdown using the Tax_Code_Full list"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-14-20261207.png" alt="Document field details dialog for tax_code_without_country_2, a Dropdown using the Tax_Code_Reduced list"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/TaxCodes_15 (1).png" alt="Document field details dialog for tax_code_without_country_3, a Dropdown using the Tax_Code_Free list"><figcaption></figcaption></figure></div>

4.  Klik na het opslaan van elk veld op **Save Settings** om de wijzigingen toe te passen.

    <figure><img src="../../../.gitbook/assets/TaxCodes_20 (2).png" alt="Fields page listing the six new tax country and tax code fields with Save Settings highlighted"><figcaption></figcaption></figure>

### **Stap 3: Lay-out bewerken**

1.  Ga naar **Instellingen → Documentverwerking → Documenttypen**.

    <figure><img src="../../../.gitbook/assets/site-extra-document-types-nl.png" alt="Documenttypen: selecteer de velden voor het betreffende type. Er zijn geen schakelaars gewijzigd."><figcaption><p>Documenttypen: selecteer de velden voor het betreffende type. Er zijn geen schakelaars gewijzigd.</p></figcaption></figure>
2.  Open het tabblad **Indelingen** voor het documenttype dat u wilt bewerken.

    <figure><img src="../../../.gitbook/assets/taxcodes-19-20261207-nl.png" alt="Tabblad Indelingen van het documenttype Factuur"><figcaption><p>Open Indelingen om te bepalen waar de belastingvelden op het validatiescherm staan.</p></figcaption></figure>
3.  Selecteer de juiste **Document Origin** waarvoor u de belastingcodes wilt toepassen

    <figure><img src="../../../.gitbook/assets/TaxCodes_26.png" alt="Layout Builder with the document origin dropdown open, listing Default, Deutsch, United States and other origins"><figcaption></figcaption></figure>
4.  Scroll omlaag naar de sectie **Tax Details**.

    <figure><img src="../../../.gitbook/assets/taxcodes-21-20261207.png" alt="Layout Builder showing the Tax Details group with net amount, tax amount and tax rate fields"><figcaption></figcaption></figure>
5. Klap het keuzemenu **Form Elements** open.
6.  Gebruik in de sectie Tax Details de tool **Sub Group**. Sleep deze naast een bestaand veld.

    <figure><img src="../../../.gitbook/assets/TaxCodesMulti_1.png" alt="Layout Builder with the Sub Group form element being dragged into the Tax Details group"><figcaption></figcaption></figure>
7.  Om uw subgroep een naam te geven, klikt u op de subgroep en voert u de gewenste naam in het veld **Label** in.

    <div><figure><img src="../../../.gitbook/assets/TaxCodesMulti_2.png" alt="Layout Builder showing an empty Sub Group inside the Tax Details group"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/TaxCodesMulti_3.png" alt="Layout Builder properties panel with the Label field of the sub group highlighted"><figcaption></figcaption></figure></div>
8.  Sleep de velden die bij deze groep horen naar het veld **Sub Group**.

    <figure><img src="../../../.gitbook/assets/TaxCodeMulti_4.png" alt="Layout Builder with the tax fields being dragged into the sub group named RATE 1"><figcaption></figcaption></figure>
9. Klap het keuzemenu **Fields** open.
10. Zoek naar **Tax** en sleep de betreffende velden, zoals **Tax Country** en **Tax Code**, naar de bijbehorende subgroep.

    <figure><img src="../../../.gitbook/assets/TaxCodeMulti_5.png" alt="Layout Builder with the Tax Country and Tax Code fields being dragged into the RATE 1 sub group"><figcaption></figcaption></figure>
11. Herhaal stap 5 tot en met 10 2 keer om de volgende situatie te bereiken:

    <figure><img src="../../../.gitbook/assets/TaxCodeMulti_6.png" alt="Layout Builder with the RATE 1, REDUCED RATE and FREE RATE sub groups, each with tax country and tax code fields"><figcaption></figcaption></figure>
12. Sla het sjabloon op.

    <figure><img src="../../../.gitbook/assets/TaxCodeMulti_7.png" alt="Layout Builder with the three tax rate sub groups complete and the Save button highlighted"><figcaption></figcaption></figure>

### Stap 4: Controleren of alles werkt en de resulterende wijzigingen

Nadat u een nieuw document in DocBits hebt geüpload met de juiste documentinstellingen geselecteerd, kunt u de belastingcodes selecteren die u in stap 1 hebt toegevoegd en meerdere belastingcodes toevoegen die in stap 3 zijn geconfigureerd.

* Het document begint met drie afzonderlijke secties: één voor bedragen met volledig tarief (Tax Full), één voor bedragen met verlaagd tarief (Tax Reduced) en één voor belastingvrije bedragen (Tax Free).
* Door op de plusknop in een sectie te klikken, maakt u een duplicaat, zodat u meerdere regels tegen het geselecteerde belastingtarief kunt invoeren.

<figure><img src="../../../.gitbook/assets/TaxCodeMulti_8.png" alt="Field Validation screen with the VAT &amp; Amounts rate sections and the plus button to duplicate RATE 1 highlighted"><figcaption></figcaption></figure>

* Secties kunnen worden verwijderd door op de verwijderknop te klikken.

<figure><img src="../../../.gitbook/assets/TaxCodeMulti_9.png" alt="Field Validation screen with a duplicated RATE 2 section and its minus button highlighted for removal"><figcaption></figcaption></figure>

* De totaalbedragen worden berekend als de som van alle secties
* De validatie van het totaalbedrag wordt aangepast op basis van alle belastingsecties
* Scripts voor nieuwe secties kunnen pas worden toegepast nadat de velden aan de weergave zijn toegevoegd.

### Opmerking voor LN:

In **LN** wordt USt Position ingevuld op basis van het positienummer uit het keuzemenu Tax Code/Tax Country. Alleen het positienummer wordt naar de export gestuurd.

<figure><img src="../../../.gitbook/assets/TaxCodesLN_2.png" alt="LN Cost Lines by External Invoice table showing one cost line with ledger account and amount"><figcaption></figcaption></figure>

<figure><img src="../../../.gitbook/assets/TaxCodesLN_3.png" alt="LN Tax Lines by External Invoice table showing tax line 1 with country DEU, tax code 500 and tax amounts"><figcaption></figcaption></figure>

#### **Export Mapping**

Om de Tax Line aan de Cost Line te koppelen:

1. Voeg `TaxLine` toe aan de lijst **InvoiceCostFields**.
2. Voeg de volgende vermelding toe, volgens onderstaand voorbeeld:\
   `ICF_TaxLine = TF_position`

<figure><img src="../../../.gitbook/assets/TaxCodeMulti_10.png" alt="Export mapping configuration with TaxLine added to InvoiceCostFields and the entry ICF_TaxLine=TF_position highlighted"><figcaption></figcaption></figure>

**Gerelateerde handleidingen** · [Integratie met Infor LN](README.md) · [Exporteren naar Infor](../README.md)
