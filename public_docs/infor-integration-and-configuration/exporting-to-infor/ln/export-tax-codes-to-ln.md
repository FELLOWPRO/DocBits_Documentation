# Esporta Codici d’imposta in LN

## **Panoramica:**

\
Questa guida ti accompagna passo per passo nella configurazione per assicurare che i codici d’imposta vengano esportati correttamente da DocBits a LN.

## **Codici d’imposta Singoli**

### **Passo 1: Configura Elenco di Valori**

1.  Vai su **Impostazioni → Elaborazione documenti → Elenco di valori**.

    <figure><img src="../../../.gitbook/assets/site-extra-list-of-values-it.png" alt="Elenchi di valori in DocBits; i nomi degli elenchi specifici dell’organizzazione sono nascosti."><figcaption><p>Elenchi di valori in DocBits; i nomi degli elenchi specifici dell’organizzazione sono nascosti.</p></figcaption></figure>
2.  Clicca su **Nuovo**.

    <figure><img src="../../../.gitbook/assets/taxcodes-2-20261207-it.png" alt="Pulsante Nuovo sopra gli elenchi di valori"><figcaption><p>Seleziona «Nuovo» per creare un elenco di valori.</p></figcaption></figure>
3.  Crea un elenco con il nome `Tax_Country` e clicca su **Salva**.

    <figure><img src="../../../.gitbook/assets/taxcodes-3-20261207-it.png" alt="Finestra Crea nuovo elenco con il nome Tax_Country" width="375"><figcaption><p>Crea l’elenco Tax_Country per i codici dei paesi utilizzati in LN.</p></figcaption></figure>
4.  Crea i seguenti tre elenchi aggiuntivi:

    * `Tax_Code_Full`
    * `Tax_Code_Reduced`
    * `Tax_Code_Free`

    <div align="left"><figure><img src="../../../.gitbook/assets/taxcodes-28-20261207-it.png" alt="Creazione dell’elenco Tax_Code_Full"><figcaption><p>Inserisci in Tax_Code_Full i codici d’imposta ad aliquota ordinaria.</p></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-29-20261207-it.png" alt="Creazione dell’elenco Tax_Code_Reduced"><figcaption><p>Crea Tax_Code_Reduced per i codici d’imposta ad aliquota ridotta.</p></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-30-20261207-it.png" alt="Creazione dell’elenco Tax_Code_Free"><figcaption><p>Crea Tax_Code_Free per i codici di esenzione.</p></figcaption></figure></div>
5.  Clicca su uno degli elenchi appena creati per aprirlo. Poi premi il pulsante **Add Row** per aggiungere una nuova riga.

    <figure><img src="../../../.gitbook/assets/taxcode-4-20261207.png" alt="List of Values page with the Tax Country list selected and the Add Row button at the top right"><figcaption></figcaption></figure>
6.  Inserisci i valori usati in **LN**, poi seleziona **Salva**.

    * Se hai più valori, clicca di nuovo su **Add Row** per ogni valore aggiuntivo.

    <div align="left"><figure><img src="../../../.gitbook/assets/taxcodes-5-20261207-it.png" alt="Finestra di creazione dei valori con il codice DE nel campo Valore"><figcaption><p>Inserisci il codice del paese come appare in LN. In questo esempio, DE indica la Germania.</p></figcaption></figure> <figure><img src="../../../.gitbook/assets/site-extra-list-value-new-it.png" alt="Modulo per un nuovo valore: sotto-organizzazione, sinonimi e traduzioni. Non è stato inserito né salvato alcun valore; la scelta della lingua riguarda la traduzione del valore."><figcaption><p>Modulo per un nuovo valore: sotto-organizzazione, sinonimi e traduzioni. Non è stato inserito né salvato alcun valore; la scelta della lingua riguarda la traduzione del valore.</p></figcaption></figure></div>

    * **NOTE:** Puoi trovare i Codici d’imposta in LN sotto: **Common** → **Taxation** → **Master Data** → **Tax Codes** → **Tax Codes by Country**

    <figure><img src="../../../.gitbook/assets/TaxCodes_LN.png" alt="LN Tax Codes by Country screen for country AT listing tax codes such as 000, 001 and 002"><figcaption></figcaption></figure>

### **Passo 2: Aggiungi Campi in DocBits**

1.  Vai su **Impostazioni → Elaborazione documenti → Tipi di documento**.

    <figure><img src="../../../.gitbook/assets/site-extra-document-types-en.png" alt="Document types: select the fields for the relevant type. No switches were changed."><figcaption><p>Tipi di documento: seleziona i campi per il tipo interessato. Nessun interruttore è stato modificato.</p></figcaption></figure>
2.  Apri la scheda **Campi** del tipo di documento da modificare.

    <figure><img src="../../../.gitbook/assets/taxcodes-7-20261207-it.png" alt="Scheda Campi del tipo di documento Fattura"><figcaption><p>Apri «Campi» per configurare i dati fiscali della fattura.</p></figcaption></figure>
3.  Sotto **Tax Rates & Amounts**, crea sei nuovi campi come segue:

    <figure><img src="../../../.gitbook/assets/taxcodes-8-20261207-it.png" alt="Elenco dei campi fiscali del tipo di documento Fattura"><figcaption><p>Controlla quali campi sono già presenti prima di aggiungere quelli mancanti.</p></figcaption></figure>

<table data-header-hidden><thead><tr><th width="306"></th><th width="139"></th><th width="119"></th><th></th></tr></thead><tbody><tr><td><strong>Name</strong></td><td><strong>Title</strong></td><td><strong>Field Type</strong></td><td><strong>List of Values</strong></td></tr><tr><td><code>tax_country</code></td><td>Tax Country</td><td>Dropdown</td><td>Tax_Country</td></tr><tr><td><code>tax_country_2</code></td><td>Tax Country Reduced</td><td>Dropdown</td><td>Tax_Country</td></tr><tr><td><code>tax_country_3</code></td><td>Tax Country Free</td><td>Dropdown</td><td>Tax_Country</td></tr><tr><td><code>tax_code_without_country</code></td><td>Tax Code</td><td>Dropdown</td><td>Tax_Code_Full</td></tr><tr><td><code>tax_code_without_country_2</code></td><td>Tax Code Reduced</td><td>Dropdown</td><td>Tax_Code_Reduced</td></tr><tr><td><code>tax_code_without_country_3</code></td><td>Tax Code Free</td><td>Dropdown</td><td>Tax_Code_Free</td></tr></tbody></table>

<div><figure><img src="../../../.gitbook/assets/taxcodes-10-20261207-it.png" alt="Campo tax_country collegato all’elenco Tax_Country"><figcaption><p>Seleziona Tax_Country per scegliere il paese di imposizione per l’aliquota ordinaria.</p></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-11-20261207-it.png" alt="Campo tax_country_2 collegato all’elenco Tax_Country"><figcaption><p>Usa lo stesso elenco di paesi per l’aliquota ridotta.</p></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-12-20261207-it.png" alt="Campo tax_country_3 collegato all’elenco Tax_Country"><figcaption><p>Usa Tax_Country anche per le operazioni esenti.</p></figcaption></figure></div>

<div><figure><img src="../../../.gitbook/assets/taxcodes-13-20261207-it.png" alt="Campo tax_code_without_country collegato all’elenco Tax_Code_Full"><figcaption><p>Seleziona Tax_Code_Full per i codici d’imposta ad aliquota ordinaria.</p></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-14-20261207-it.png" alt="Campo tax_code_without_country_2 collegato all’elenco Tax_Code_Reduced"><figcaption><p>Seleziona Tax_Code_Reduced per i codici d’imposta ad aliquota ridotta.</p></figcaption></figure> <figure><img src="../../../.gitbook/assets/TaxCodes_15 (1).png" alt="Document field details dialog for tax_code_without_country_3, a Dropdown using the Tax_Code_Free list"><figcaption></figcaption></figure></div>

4.  Dopo aver salvato ogni campo, clicca su **Save Settings** per applicare le modifiche.

    <figure><img src="../../../.gitbook/assets/TaxCodes_20 (2).png" alt="Fields page listing the six new tax country and tax code fields with Save Settings highlighted"><figcaption></figcaption></figure>

### **Passo 3: Modifica Layout**

1.  Vai su **Impostazioni → Elaborazione documenti → Tipi di documento**.

    <figure><img src="../../../.gitbook/assets/site-extra-document-types-en.png" alt="Document types: select the fields for the relevant type. No switches were changed."><figcaption><p>Document types: select the fields for the relevant type. No switches were changed.</p></figcaption></figure>
2.  Apri la scheda **Layout** del tipo di documento da modificare.

    <figure><img src="../../../.gitbook/assets/taxcodes-19-20261207-it.png" alt="Scheda Layout del tipo di documento Fattura"><figcaption><p>Apri «Layout» per modificare la disposizione dei campi relativi alle imposte.</p></figcaption></figure>
3.  Seleziona la **Document Origin** appropriata per la quale desideri applicare i Codici d’imposta

    <figure><img src="../../../.gitbook/assets/TaxCodes_26.png" alt="Layout Builder with the document origin dropdown open, listing Default, Deutsch, United States and other origins"><figcaption></figcaption></figure>
4.  Scorri verso il basso fino alla sezione **Tax Details**.

    <figure><img src="../../../.gitbook/assets/taxcodes-21-20261207.png" alt="Layout Builder showing the Tax Details group with net amount, tax amount and tax rate fields"><figcaption></figcaption></figure>
5. Espandi il menu a discesa **Form Elements**.
6.  Nella sezione **Tax Details**, usa lo strumento **Horizontal Separator Tool**. Trascinalo e rilascialo tra le sottosezioni della sezione fiscale per separarle chiaramente e ridurre la confusione.

    <figure><img src="../../../.gitbook/assets/TaxCodes_22 (1).png" alt="Layout Builder with the Horizontal Separator form element being dragged between the Tax Details sub-sections"><figcaption></figcaption></figure>
7. Espandi il menu a discesa **Form Fields**.
8.  Cerca **Tax Country** e trascina e rilascia il campo nella sua area rispettiva.

    <figure><img src="../../../.gitbook/assets/TaxCodes_23 (2).png" alt="Layout Builder with the Tax Country, Tax Country Reduced and Tax Country Free fields dragged into the Tax Details group"><figcaption></figcaption></figure>
9.  Cerca **Tax Code** e trascina e rilascia il campo nella sua area corrispondente.

    <figure><img src="../../../.gitbook/assets/TaxCodes_24 (1).png" alt="Layout Builder with the Tax Code, Tax Code Reduced and Tax Code Free fields dragged into the Tax Details group"><figcaption></figcaption></figure>
10. Salva il modello.

    <figure><img src="../../../.gitbook/assets/TaxCodes_25.png" alt="Layout Builder with Tax Country and Tax Code fields placed in each section and the Save button highlighted"><figcaption></figcaption></figure>

### Passo 4: Verifica che Tutto Funzioni

Dopo aver caricato un nuovo documento in DocBits con le impostazioni di documento corrette selezionate, ora dovresti essere in grado di selezionare i codici d’imposta che hai aggiunto agli elenchi nel Passo 1.

<figure><img src="../../../.gitbook/assets/TaxCodes_31.png" alt="Field Validation screen with the Tax Code dropdown open, showing the values 510 and 800"><figcaption></figcaption></figure>

## Codice d’imposta Multiplo

### **Passo 1: Configura Elenco di Valori**

1.  Vai su **Impostazioni → Elaborazione documenti → Elenco di valori**.

    <figure><img src="../../../.gitbook/assets/site-extra-list-of-values-it.png" alt="Elenchi di valori in DocBits; i nomi degli elenchi specifici dell’organizzazione sono nascosti."><figcaption><p>Elenchi di valori in DocBits; i nomi degli elenchi specifici dell’organizzazione sono nascosti.</p></figcaption></figure>
2.  Clicca su **Nuovo**.

    <figure><img src="../../../.gitbook/assets/taxcodes-2-20261207-it.png" alt="Pulsante Nuovo sopra gli elenchi di valori"><figcaption><p>Seleziona «Nuovo» per creare un elenco di valori.</p></figcaption></figure>
3.  Crea un elenco con il nome `Tax_Country` e clicca su **Salva**.

    <figure><img src="../../../.gitbook/assets/taxcodes-3-20261207-it.png" alt="Finestra Crea nuovo elenco con il nome Tax_Country" width="375"><figcaption><p>Crea l’elenco Tax_Country per i codici dei paesi utilizzati in LN.</p></figcaption></figure>
4.  Crea i seguenti tre elenchi aggiuntivi:

    * `Tax_Code_Full`
    * `Tax_Code_Reduced`
    * `Tax_Code_Free`

    <div align="left"><figure><img src="../../../.gitbook/assets/taxcodes-28-20261207-it.png" alt="Creazione dell’elenco Tax_Code_Full"><figcaption><p>Inserisci in Tax_Code_Full i codici d’imposta ad aliquota ordinaria.</p></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-29-20261207-it.png" alt="Creazione dell’elenco Tax_Code_Reduced"><figcaption><p>Crea Tax_Code_Reduced per i codici d’imposta ad aliquota ridotta.</p></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-30-20261207-it.png" alt="Creazione dell’elenco Tax_Code_Free"><figcaption><p>Crea Tax_Code_Free per i codici di esenzione.</p></figcaption></figure></div>
5.  Clicca su uno degli elenchi appena creati per aprirlo. Poi premi il pulsante **Add Row** per aggiungere una nuova riga.

    <figure><img src="../../../.gitbook/assets/taxcode-4-20261207.png" alt="List of Values page with the Tax Country list selected and the Add Row button at the top right"><figcaption></figcaption></figure>
6.  Inserisci i valori usati in **LN**, poi seleziona **Salva**.

    * Se hai più valori, clicca di nuovo su **Add Row** per ogni valore aggiuntivo.

    <div align="left"><figure><img src="../../../.gitbook/assets/taxcodes-5-20261207-it.png" alt="Finestra di creazione dei valori con il codice DE nel campo Valore"><figcaption><p>Inserisci il codice del paese come appare in LN. In questo esempio, DE indica la Germania.</p></figcaption></figure> <figure><img src="../../../.gitbook/assets/site-extra-list-value-new-it.png" alt="Modulo per un nuovo valore: sotto-organizzazione, sinonimi e traduzioni. Non è stato inserito né salvato alcun valore; la scelta della lingua riguarda la traduzione del valore."><figcaption><p>Modulo per un nuovo valore: sotto-organizzazione, sinonimi e traduzioni. Non è stato inserito né salvato alcun valore; la scelta della lingua riguarda la traduzione del valore.</p></figcaption></figure></div>

    * **NOTE:** Puoi trovare i Codici d’imposta in LN sotto: **Common** → **Taxation** → **Master Data** → **Tax Codes** → **Tax Codes by Country**

    <figure><img src="../../../.gitbook/assets/TaxCodes_LN.png" alt="LN Tax Codes by Country screen for country AT listing tax codes such as 000, 001 and 002"><figcaption></figcaption></figure>

### **Passo 2: Aggiungi Campi in DocBits**

1.  Vai su **Impostazioni → Elaborazione documenti → Tipi di documento**.

    <figure><img src="../../../.gitbook/assets/site-extra-document-types-en.png" alt="Document types: select the fields for the relevant type. No switches were changed."><figcaption><p>Tipi di documento: seleziona i campi per il tipo interessato. Nessun interruttore è stato modificato.</p></figcaption></figure>
2.  Apri la scheda **Campi** del tipo di documento da modificare.

    <figure><img src="../../../.gitbook/assets/taxcodes-7-20261207-it.png" alt="Scheda Campi del tipo di documento Fattura"><figcaption><p>Apri «Campi» per configurare i dati fiscali della fattura.</p></figcaption></figure>
3.  Sotto **Tax Rates & Amounts**, crea sei nuovi campi come segue:

    <figure><img src="../../../.gitbook/assets/taxcodes-8-20261207-it.png" alt="Elenco dei campi fiscali del tipo di documento Fattura"><figcaption><p>Controlla quali campi sono già presenti prima di aggiungere quelli mancanti.</p></figcaption></figure>

<table data-header-hidden><thead><tr><th width="306"></th><th width="139"></th><th width="119"></th><th></th></tr></thead><tbody><tr><td><strong>Name</strong></td><td><strong>Title</strong></td><td><strong>Field Type</strong></td><td><strong>Value</strong></td></tr><tr><td><code>tax_country</code></td><td>Tax Country</td><td>Dropdown</td><td>Tax_Country</td></tr><tr><td><code>tax_country_2</code></td><td>Tax Country Reduced</td><td>Dropdown</td><td>Tax_Country</td></tr><tr><td><code>tax_country_3</code></td><td>Tax Country Free</td><td>Dropdown</td><td>Tax_Country</td></tr><tr><td><code>tax_code_without_country</code></td><td>Tax Code</td><td>Dropdown</td><td>Tax_Code_Full</td></tr><tr><td><code>tax_code_without_country_2</code></td><td>Tax Code Reduced</td><td>Dropdown</td><td>Tax_Code_Reduced</td></tr><tr><td><code>tax_code_without_country_3</code></td><td>Tax Code Free</td><td>Dropdown</td><td>Tax_Code_Free</td></tr></tbody></table>

<div><figure><img src="../../../.gitbook/assets/taxcodes-10-20261207-it.png" alt="Campo tax_country collegato all’elenco Tax_Country"><figcaption><p>Seleziona Tax_Country per scegliere il paese di imposizione per l’aliquota ordinaria.</p></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-11-20261207-it.png" alt="Campo tax_country_2 collegato all’elenco Tax_Country"><figcaption><p>Usa lo stesso elenco di paesi per l’aliquota ridotta.</p></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-12-20261207-it.png" alt="Campo tax_country_3 collegato all’elenco Tax_Country"><figcaption><p>Usa Tax_Country anche per le operazioni esenti.</p></figcaption></figure></div>

<div><figure><img src="../../../.gitbook/assets/taxcodes-13-20261207-it.png" alt="Campo tax_code_without_country collegato all’elenco Tax_Code_Full"><figcaption><p>Seleziona Tax_Code_Full per i codici d’imposta ad aliquota ordinaria.</p></figcaption></figure> <figure><img src="../../../.gitbook/assets/taxcodes-14-20261207-it.png" alt="Campo tax_code_without_country_2 collegato all’elenco Tax_Code_Reduced"><figcaption><p>Seleziona Tax_Code_Reduced per i codici d’imposta ad aliquota ridotta.</p></figcaption></figure> <figure><img src="../../../.gitbook/assets/TaxCodes_15 (1).png" alt="Document field details dialog for tax_code_without_country_3, a Dropdown using the Tax_Code_Free list"><figcaption></figcaption></figure></div>

4.  Dopo aver salvato ogni campo, clicca su **Save Settings** per applicare le modifiche.

    <figure><img src="../../../.gitbook/assets/TaxCodes_20 (2).png" alt="Fields page listing the six new tax country and tax code fields with Save Settings highlighted"><figcaption></figcaption></figure>

### **Passo 3: Modifica Layout**

1.  Vai su **Impostazioni → Elaborazione documenti → Tipi di documento**.

    <figure><img src="../../../.gitbook/assets/site-extra-document-types-en.png" alt="Document types: select the fields for the relevant type. No switches were changed."><figcaption><p>Document types: select the fields for the relevant type. No switches were changed.</p></figcaption></figure>
2.  Apri la scheda **Layout** del tipo di documento da modificare.

    <figure><img src="../../../.gitbook/assets/taxcodes-19-20261207-it.png" alt="Scheda Layout del tipo di documento Fattura"><figcaption><p>Apri «Layout» per modificare la disposizione dei campi relativi alle imposte.</p></figcaption></figure>
3.  Seleziona la **Document Origin** appropriata per la quale desideri applicare i Codici d’imposta

    <figure><img src="../../../.gitbook/assets/TaxCodes_26.png" alt="Layout Builder with the document origin dropdown open, listing Default, Deutsch, United States and other origins"><figcaption></figcaption></figure>
4.  Scorri verso il basso fino alla sezione **Tax Details**.

    <figure><img src="../../../.gitbook/assets/taxcodes-21-20261207.png" alt="Layout Builder showing the Tax Details group with net amount, tax amount and tax rate fields"><figcaption></figcaption></figure>
5. Espandi il menu a discesa **Form Elements**.
6.  Nella sezione Tax Details usa lo strumento **Sub Group**. Trascinalo e rilascialo accanto a un campo esistente.

    <figure><img src="../../../.gitbook/assets/TaxCodesMulti_1.png" alt="Layout Builder with the Sub Group form element being dragged into the Tax Details group"><figcaption></figcaption></figure>
7.  Per nominare il sottogruppo, clicca sul sottogruppo e inserisci il nome desiderato nel campo **Label**.

    <div><figure><img src="../../../.gitbook/assets/TaxCodesMulti_2.png" alt="Layout Builder showing an empty Sub Group inside the Tax Details group"><figcaption></figcaption></figure> <figure><img src="../../../.gitbook/assets/TaxCodesMulti_3.png" alt="Layout Builder properties panel with the Label field of the sub group highlighted"><figcaption></figcaption></figure></div>
8.  Trascina e rilascia i campi che corrispondono a questo gruppo nel campo **Sub Group**.

    <figure><img src="../../../.gitbook/assets/TaxCodeMulti_4.png" alt="Layout Builder with the tax fields being dragged into the sub group named RATE 1"><figcaption></figcaption></figure>
9. Espandi il menu a discesa **Fields**.
10. Cerca **Tax** e trascina e rilascia i rispettivi campi, come **Tax Country** e **Tax Code**, nel sottogruppo corrispondente.

    <figure><img src="../../../.gitbook/assets/TaxCodeMulti_5.png" alt="Layout Builder with the Tax Country and Tax Code fields being dragged into the RATE 1 sub group"><figcaption></figcaption></figure>
11. Ripeti i passaggi da 5 a 10 2 volte per raggiungere lo stato seguente:

    <figure><img src="../../../.gitbook/assets/TaxCodeMulti_6.png" alt="Layout Builder with the RATE 1, REDUCED RATE and FREE RATE sub groups, each with tax country and tax code fields"><figcaption></figcaption></figure>
12. Salva il modello.

    <figure><img src="../../../.gitbook/assets/TaxCodeMulti_7.png" alt="Layout Builder with the three tax rate sub groups complete and the Save button highlighted"><figcaption></figcaption></figure>

### Passo 4: Verifica che Tutto Funzioni e le modifiche risultanti

Dopo aver caricato un nuovo documento in DocBits con le impostazioni di documento corrette selezionate, potrai selezionare i codici d’imposta che hai aggiunto nel Passo 1 e aggiungere più codici d’imposta configurati nel Passo 3.

* Il documento inizierà con tre sezioni distinte: una per gli importi fiscali completi, una per gli importi fiscali ridotti e una per gli importi fiscali esenti.
* Cliccando il pulsante più all’interno di una sezione verrà creato un duplicato, consentendo più invii all’aliquota fiscale selezionata.

<figure><img src="../../../.gitbook/assets/TaxCodeMulti_8.png" alt="Field Validation screen with the VAT &amp; Amounts rate sections and the plus button to duplicate RATE 1 highlighted"><figcaption></figcaption></figure>

* Le sezioni possono essere eliminate cliccando sul pulsante di rimozione.

<figure><img src="../../../.gitbook/assets/TaxCodeMulti_9.png" alt="Field Validation screen with a duplicated RATE 2 section and its minus button highlighted for removal"><figcaption></figcaption></figure>

* Gli importi totali saranno calcolati come somma di tutte le sezioni
* La validazione dell’importo totale sarà modificata in base a tutte le sezioni fiscali
* Gli script per le nuove sezioni possono essere applicati solo dopo che i campi sono stati aggiunti alla vista.

### Nota per LN:

In **LN** la posizione USt sarà compilata in base al numero di posizione dal menu a discesa Tax Code/Tax Country. Solo il numero di posizione sarà inviato all’esportazione.

<figure><img src="../../../.gitbook/assets/TaxCodesLN_2.png" alt="LN Cost Lines by External Invoice table showing one cost line with ledger account and amount"><figcaption></figcaption></figure>

<figure><img src="../../../.gitbook/assets/TaxCodesLN_3.png" alt="LN Tax Lines by External Invoice table showing tax line 1 with country DEU, tax code 500 and tax amounts"><figcaption></figcaption></figure>

#### **Mappatura Esportazione**

Per collegare la Linea Fiscale con la Linea di Costo:

1. Aggiungi `TaxLine` all’elenco **InvoiceCostFields**.
2. Aggiungi la seguente voce, seguendo l’esempio qui sotto:\
   `ICF_TaxLine = TF_position`

<figure><img src="../../../.gitbook/assets/TaxCodeMulti_10.png" alt="Export mapping configuration with TaxLine added to InvoiceCostFields and the entry ICF_TaxLine=TF_position highlighted"><figcaption></figcaption></figure>

**Guide correlate** · [Integrazione con Infor LN](README.md) · [Esportazione verso Infor](../README.md)
