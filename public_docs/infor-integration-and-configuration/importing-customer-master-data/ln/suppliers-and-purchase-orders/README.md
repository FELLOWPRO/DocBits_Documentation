# Fornitori e ordini di acquisto

## **Punto di connessione**

Dovrai creare il connection point DocBits API per poter creare successivamente il data flow.

Per prima cosa, in InforOS, vai su ION Desk → Connect → Connection Points

![Navigazione di ION Desk con il gruppo Connect espanso e le voci Data Flows, API Flows, Mappings, Connection Points e File Templates](https://lh7-us.googleusercontent.com/852EogukgFvteFTdg6_a6MPLaBUUqDw1J4x4H2q9BMjaVzZIGlpASC_fImhvAxe-nPBvIvOPFTI0oG8D3RlkAHiFDbLsVrsjaJMD1B5otXyIzPDkvoJvrj-JvMEHao73jgcZ5aKLAP4fCpkP7XV08JE)

Una volta qui, dovrai creare un nuovo connection point.

![Pagina Connection Points di ION Desk con il gruppo Connect aperto nella navigazione e il percorso Home e Connection Points](https://lh7-us.googleusercontent.com/eh1NyUDTS0k-59ePv89PjZpfh5IT0iyFPoV5M9xmo3fmai-Iz0ptQFXgI9onZM-sTICHii32MkAw22AhZZAT5iKs_Hjw3_NDT49XG_KRONAvyK4OuL-bX667F9UGr-juckRmcE2hATOkSQ5x8QlugxU)

**Seleziona API**

Assegna al connection point un nome e una descrizione che ne indichino la natura e l'ambiente. Nella scheda Connection, importa il service account che hai creato per l'ambiente con cui stai lavorando.

![Finestra API Connection Point DocBits-DEV-Demo-Import con le schede Usage, Connection e Documents, il nome DocBits-DEV-Demo-Import, la voce di autenticazione DocBits-DEV-Demo-Import Service Account e il Logical ID infor.api.docbits-dev-demo-import](https://lh7-us.googleusercontent.com/WZKJSckXWzztmEHmySnz6oDSbgFDvPmxku48HCiDJn7O1vTUcpUBYnwDHMT_Ja8aSGd8sFm-YQQYzyn5DnYLw77PQeFwTxcOV6C9aPWHyj2VofevH4S6ciyduIUy5YaNvmuNV6WgVJKOZ89_6oJjuq0)

Quindi passa alla scheda Documents. Dovrai aggiungere al connection point i seguenti BOD.

![Scheda Documents del punto di connessione con le righe Ack-SupplierInvoice, Sync.PurchaseOrder e Sync.ReceiveDelivery, ciascuna con la direzione In e il BOD omonimo](https://lh7-us.googleusercontent.com/3Q4XIpxXLixaDqXhh7CRKPl0yUwBce34CqLfw0BGS1UFXsvFIaxD6XelEgbnwfYFUCa5En-C1oAZR74C4lQ15as_M7JIQ20Nf9ZVmrVK8zCGuLS2YtphX4bgQ5uOwS2-MJLLZvsflDC31XLrTZzTKCg)

* Ack-SupplierInvoice

Questo BOD serve a segnalare a DocBits che si è verificato un errore all'interno di Infor. La configurazione di questi due BOD dovrebbe essere simile alla seguente (con API Call Name diverso per ciascuno)

![Configurazione del BOD con le schede Input Document, ION API, Request Parameters, Request Body e Settings e l'API Call Name Ack-SupplierInvoice](https://lh7-us.googleusercontent.com/vmcVsltij144O3NeysAS2YduFNds98X_VJOpn6v356vAZI3v10SO8-ZMBd7zWyBUJKR9-UMQgGcT2U34HdGgpQ8rhtbFxsmuhgwJ_K6qXbtu04AP67G8jrNwkdj32LCgAhy_m4tnFQJApQehnfX8w5Y)

* Sync.PurchaseOrder

La configurazione di questo BOD dovrebbe essere simile alla seguente

![Configurazione del BOD con le schede Input Document, ION API, Request Parameters, Request Body e Settings e i campi API Call Name Sync.PurchaseOrder, Product DocBits-DEV e l'operazione POST CustomerApi/DocBits-DEV/prod/import/purchase_order_bod](https://lh7-us.googleusercontent.com/LPmOwFuzOnYNjwcKDfpI2S-IYJPKhjHYy4xKSUtB7EXSmPGfnG1lDfR-q6fdk4Uh9QBr-PIWjkpW3clbq31z8BP4_CGgoryKguS4GhR44gCG8xt6FJxRvqV-1i5Ul_3-wFjmiroYcchb5Ou5wBA0DF0)

* Sync.ReceiveDelivery

La configurazione di questo BOD dovrebbe essere simile alla seguente

![Configurazione del BOD con le schede Input Document, ION API, Request Parameters, Request Body e Settings e l'API Call Name Sync.ReceiveDelivery](https://lh7-us.googleusercontent.com/75TPWASsqnzrWdeoyHZ4T23Zm5DbctQLOZKVe4N05ni32ecs0kZmBAihWnr7j0J7TisLvF2lncmUbEGGF9dKz8glVcRe7pmCvmEx8TMTesh0zGeewNpveNIsQqw-gkHvcITTF4a067MhoMgY8Jp6Prc)

Una volta configurati questi BOD, puoi salvare il connection point premendo l'icona situata a destra del pulsante Indietro.

## **Flusso di dati**

Il data flow avrà un aspetto simile al seguente

![Flusso di dati in ION Desk con un nodo del punto di connessione DocBits a sinistra e il nodo End a destra](https://lh7-us.googleusercontent.com/yhSunSyXrzx2Q0VIulIa6b989LxG36g5-kyYXGwniU0okKb3cJWDe65GYhpOfkHWTYJR4xdT85Us2Ba7tHhoJsE51I-g-82ZQ2bRM5zkgF5VmaRSno8M5bfhMCbUAw4-xx5oEudkqZWYoeIUUYhJPDU)

(Il motivo per cui sono presenti più DocBits API è che ogni connessione rappresenta un ambiente diverso; a seconda del numero di ambienti, il tuo data flow potrebbe quindi differire leggermente)

Ai fini di questa spiegazione useremo l'esempio di quattro ambienti separati.

### **LN**

L'inizio del data flow è costituito dalla tua applicazione LN

### **API DocBits**

Qui aggiungerai un'applicazione e selezionerai le DocBits API create in precedenza

### **File**

La configurazione dovrebbe apparire come segue

![Dettaglio del flusso di dati con il nodo DocBits DocBits-DEV-P, i marcatori Start e Ende e un secondo nodo DocBits al centro, e il pannello Dokumente con Sync.PurchaseOrder, Sync.ReceiveDelivery, Sync.RemitToPartyMaster e Sync.SupplierPartyMaster](https://lh7-us.googleusercontent.com/OEG6wQFd9LT6J_Ttcsdj7GgM2bTxrS-dpO2EbcVx4vGH1NLtZyaRTbYnr4-SDIWL2hk1zeVGr3bjuebNmwAMEx0S0U7xmNGztp-8HVjRLYyc-3lbQBL8lDU_TahhNxBugX_Bnu3QjZsKHX0Pafae-zU)

## **Attivazione dei BOD in LN**

Una volta completati tutti i passaggi precedenti, dovrai accedere a Infor LN e attivare i BOD affinché i vari dati anagrafici necessari per fornitori e ordini di acquisto arrivino in DocBits.

![Pagina iniziale di Infor LN con il pannello dei preferiti a sinistra e i riquadri per ordini, fatture e ordini di magazzino](https://lh7-us.googleusercontent.com/b6IsSx-x5Ri0cfYU9TTpgipqsoCkDPTxXdKoMBPaumyaopp-NRAJhoNnBfksnVVdz9Y26M0KlfdcKP4S1n_PjcTYKIu3MbVMQIfuIaTYYAL2ctyYsp29mEOrVh2TxmLPkUofeqJQ8nvBQbTOwj0-V0Y)

### **PurchaseOrder**

Dal menu precedente, nella scheda del menu a sinistra, seleziona Common → BOD-Messaging → Publish BODs → Publish Order Management Transactional Data

Seleziona la scheda PurchaseOrder e spunta la casella.

![Finestra Publish Order Management Transactional Data con i pulsanti PROCESS, CLOSE, SELECT ALL e CLEAR ALL, la scheda PurchaseOrder selezionata e l'albero a sinistra con BOD Messaging e Publish BODs espansi](https://lh7-us.googleusercontent.com/UJlicSuDjbEVtr_pzOeqkP8kkiBJIdAgzPK46FlhubqIIHiaJRYp27B__08e9IcNHdcctrBeBfZ6vFPQI3Xf3duL6R2Hu-iaL9dY7hANmy8ukiL61CTxcel0jd_66GAySp3dC1ptYKBaqLqaP1TwJco)

### **Fornitori**

Dalla homepage di LN, nella scheda del menu a sinistra, vai su Common → BOD-Messaging → Publish BODs → Publish Logistics Master Data

Seleziona la scheda PartyMaster e spunta la casella Supplier → Buy-from oppure SupplierPartyMaster.

![Finestra Publish Logistic Master Data con i pulsanti PROCESS, CLOSE, SELECT ALL e CLEAR ALL, la scheda PartyMaster selezionata e la griglia con le colonne Supplier, Buy-from PartyMaster, Pay-to PartyMaster, Pay-from PartyMaster e Remit-to PartyMaster](https://lh7-us.googleusercontent.com/KY_cFaUegEZmqAlcsBLVOTaxKOkkBkMeaQUbv996H946oOa-jvxB3lDqrkWV-17elt0mZDGews6Lr_6ojbFXtReDnV1PmqzwLXfE-IX5fKJr2IeJkAdnf1R9Sk5WYoxOLGolgo2MPQ3SNeoPnQ-ysy0)

### **Attivazione dei BOD**

Dopo aver selezionato per la pubblicazione tutti i BOD corretti, seleziona la scheda Options.

Devono essere selezionate le seguenti opzioni.

![Finestra Publish Logistic Master Data con il selettore Mode, la sezione Selection Range con la società 0051 e la sezione BOD Messaging Settings](https://lh7-us.googleusercontent.com/7KpYALL1XL0pqWLRCPFng8-WT8IWI4o9lEtrp2zAN5bOBnYdz-6EHfAPc_StaY9raJTWbfrksra9UUxyQAQdtg4nOZggpHox3AV3C_cL9xhDAdHV4n79yyCfbyGH2NmS30fQGfsLTe_4_tXKy54nI8U)

Fatto questo, premi il pulsante PROCESS e i BOD verranno attivati. Sullo schermo apparirà un messaggio che ti avvisa dell'avvenuta attivazione dei BOD.

![Finestra Publish Logistic Master Data con le caselle Show Verb, Logical IDxs, Use ProcessSync Verb e Logging nella sezione BOD Messaging Settings e i pulsanti PROCESS, CLOSE, SELECT ALL e CLEAR ALL](https://lh7-us.googleusercontent.com/BPX5vIBHIFv641srJPwW-19Dx1N1T2QnadGwVMQu-6pBZUxnUdOjdY1olMqorIyN_oeTBqz_1knMoYsSxEA-_NtGVx_j9dBixvOfic8rKJDT91tYqwSSLNpk8YkMW8ndelpH9_fzrTZUCMs_vnoxbvM)

Se l'operazione è riuscita, le tabelle Fornitori e Ordini di acquisto dovrebbero ora essere disponibili in Impostazioni → Master Data Lookup.

\\

**Guide correlate** · [LN](../README.md) · [Mappature dei campi](../../field-mappings.md)
