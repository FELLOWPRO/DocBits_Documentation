---
description: Consultare, cercare, importare e gestire i dati anagrafici che DocBits usa per convalidare i documenti e stabilire per quanto tempo vengono conservati gli ordini di acquisto chiusi.
---

# Ricerca di dati anagrafici

**Ricerca di dati anagrafici** (in inglese **Lookup Master Data**) è il punto in cui visualizzi e gestisci i dati di riferimento con cui DocBits confronta i valori estratti dai documenti: fornitori, ordini di acquisto, entrate merci e i tuoi elenchi. Dati anagrafici accurati rendono affidabili il PO matching, la convalida dei fornitori e il completamento automatico dei campi. Aprila da **Impostazioni → Elaborazione Documenti → Ricerca di dati anagrafici** (gruppo **Elaborazione Documenti** della barra laterale). La pagina è disponibile solo agli amministratori.

<figure><img src="../../../.gitbook/assets/master-data-overview-20261207-it.png" alt="Pagina Ricerca di dati anagrafici con i gruppi Dati di ingresso BOD, Dati API ERP, Importato e Dati anagrafici DocBits a sinistra e la tabella Fornitore con ricerca, Azioni e paginazione a destra"><figcaption><p>La pagina <strong>Ricerca di dati anagrafici</strong>: i quattro gruppi di dati a sinistra (<strong>Dati di ingresso BOD</strong> espanso) e la tabella selezionata a destra.</p></figcaption></figure>

Pagine correlate nello stesso menu: [Elenchi di valori](list-of-values.md) e [Gestione delle regole](rule-manager/README.md).

## Origini dati

Il pannello di sinistra raggruppa i dati anagrafici in quattro categorie. Ogni gruppo contiene una tabella per ciascun tipo di dato anagrafico.

| Origine | Contenuto | Cosa puoi fare |
|---------|-----------|----------------|
| **Dati di ingresso BOD** | Dati ricevuti dal tuo ERP come messaggi BOD: Supplier, Supplier Accounts, Purchase Order, Purchase Order Header, Purchase_order_address, Receive Delivery e Receive Delivery Lines. | Consultare e cercare. Il contenuto viene popolato dall'importazione BOD, vedi [Importare i dati anagrafici](../../../infor-integration-and-configuration/importing-customer-master-data/README.md). |
| **Dati API ERP** | Dati provenienti dai tuoi endpoint API ([Dati anagrafici personalizzati](../../../infor-integration-and-configuration/importing-customer-master-data/custom-master-data.md)). | L'icona dell'ingranaggio compare solo quando il modulo **Custom Master Data** è attivo (**Impostazioni → Elaborazione Documenti → Modulo → Document Integration**). Apre la finestra **Dati anagrafici personalizzati** con **Crea modello** e **Creare un punto finale**. |
| **Importato** | Tabelle che carichi tu stesso come file CSV. | Fai clic su **+** per aprire la finestra **Caricare CSV** (vedi sotto). |
| **Dati anagrafici DocBits** | Dati anagrafici gestiti all'interno di DocBits, ad esempio Supplier_item_number_mapping_2 e Customer_item_alias. | Consultare e cercare. |

## Tabella dati

Selezionando una tabella, questa si apre a destra. Le schede possono essere chiuse e riordinate con il trascinamento.

* **Ricerca per colonna** e **Ricerca Stringa**: scegli una colonna (l'elenco contiene tutte le colonne della tabella) e inserisci il testo da cercare. In questo modo trovi anche i nomi esatti delle colonne di una tabella.
* **Intestazioni di colonna**: ordina con le frecce; il menu della colonna offre altre opzioni.
* **Paginazione**: controlli per la prima pagina, la precedente, la successiva e l'ultima.
* **Azioni**: menu con quattro voci:
  * **Scarica come CSV**: esporta la tabella.
  * **Aggiornamento dell'alias**: scegli una tabella (**Select Table**) e inserisci un **Alias**, un nome visualizzato, in modo che gli utenti riconoscano la tabella.
  * **Nascondere le colonne vuote**: nasconde le colonne senza valori, rendendo più leggibili le tabelle larghe.
  * **Aggiorna l'etichetta della colonna personalizzata**: assegna un titolo significativo alle colonne generiche (ad esempio Custom Field 1 / `custom_field_1`). Cambia solo l'etichetta visualizzata, non i dati.

<figure><img src="../../../.gitbook/assets/master-data-actions-menu-20261207-it.png" alt="Menu Azioni di una tabella con Scarica come CSV, Aggiornamento dell'alias, Nascondere le colonne vuote e Aggiorna l'etichetta della colonna personalizzata"><figcaption><p>Il menu <strong>Azioni</strong> di una tabella.</p></figcaption></figure>

## Caricare un file CSV

Usa **+** accanto a **Importato** per caricare una tua tabella.

<figure><img src="../../../.gitbook/assets/master-data-upload-csv-20261207-it.png" alt="Finestra Caricare CSV con Tipo di dati, File, Delimitatore, Sul conflitto, Sostituire tutti e Generazione automatica dell'ID"><figcaption><p>La finestra <strong>Caricare CSV</strong> con i valori predefiniti: delimitatore <code>;</code> e <strong>Sul conflitto</strong> REPLACE.</p></figcaption></figure>

| Campo | Significato | Predefinito |
|-------|-------------|-------------|
| **Tipo di dati** | La tabella in cui vengono caricati i dati. | – |
| **File** | Il file CSV da caricare. | – |
| **Delimitatore** | Carattere che separa le colonne nel file (`;` o `,`). Scegli quello usato dal tuo file, altrimenti le colonne non vengono suddivise correttamente. | `;` |
| **Sul conflitto** | Cosa accade quando esiste già una riga con lo stesso ID. **REPLACE** sovrascrive la riga esistente; **IGNORE** mantiene la riga esistente e aggiunge solo quelle nuove. | REPLACE |
| **Sostituire tutti** | Elimina i dati esistenti della tabella prima del caricamento, così che dopo la tabella contenga esattamente il contenuto del file. Usalo solo per aggiornamenti completi; i vecchi dati non possono essere ripristinati. | Disattivato |
| **Generazione automatica dell'ID** | Fa creare a DocBits gli ID delle righe invece di leggerli dal file. | Disattivato |

## Impostazioni

Fai clic su **Impostazioni** (icona dell'ingranaggio) in basso a sinistra nel pannello delle origini dati. Non c'è alcun pulsante di salvataggio: ogni modifica viene salvata immediatamente.

<figure><img src="../../../.gitbook/assets/master-data-settings-20261207-it.png" alt="Scheda Impostazioni con l'interruttore BOD del fornitore e l'Assistente per l'eliminazione dell'ordine di acquisto con l'elenco Elimina ordine di acquisto dopo aperto"><figcaption><p>La scheda <strong>Impostazioni</strong> con l'elenco <strong>Elimina ordine di acquisto dopo</strong> aperto. Non è stato selezionato nulla.</p></figcaption></figure>

### BOD del fornitore

**Consenti la sincronizzazione di più account fornitore**: controlla cosa accade quando un BOD del fornitore contiene più elementi `<FinancialParty>` (tipicamente perché il fornitore ha più IBAN o conti bancari).

* **Attivato**: tutte le voci `<FinancialParty>` vengono salvate, così per il fornitore possono essere memorizzati più attributi finanziari.
* **Disattivato** (predefinito): viene salvato solo l'ultimo elemento `<FinancialParty>`; quelli precedenti (ad esempio IBAN aggiuntivi) vengono ignorati.

L'impostazione si applica ai BOD importati dopo la modifica. Attivala solo se esegui la convalida rispetto a più conti bancari per fornitore.

### Assistente per l'eliminazione dell'ordine di acquisto

**Elimina ordine di acquisto dopo**: mantiene contenuti i dati degli ordini di acquisto rimuovendo automaticamente i vecchi ordini chiusi.

* **Opzioni**: 3 mesi, 6 mesi, 1, 2, 3, 4 o 5 anni (nell'interfaccia attuale l'elenco mostra **90D**, **180D**, **1 anno**, **2 anni**, **3 anni**, **4 anni** e **5 anni**).
* **Predefinito**: 6 mesi. Vale anche per le organizzazioni che non hanno mai modificato l'impostazione.
* **Cosa viene eliminato**: gli ordini di acquisto (e le relative righe) con stato *chiuso*, quando l'ultima modifica all'ordine è più vecchia del periodo selezionato. Gli ordini aperti non vengono mai eliminati.
* **Quando**: il controllo viene eseguito automaticamente ogni 12 ore.
* **Effetto**: l'eliminazione è definitiva; gli ordini eliminati non possono essere ripristinati e non sono più disponibili per il PO matching.

{% hint style="warning" %}
Scegli un periodo più lungo del tempo entro cui possono ancora arrivare fatture per un ordine. Se una fattura arriva dopo l'eliminazione del relativo ordine chiuso, DocBits non può abbinarla all'ordine.
{% endhint %}

## Video tutorial

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/master-data-lists-admin/v1/it.mp4" %}
Fonti dei dati anagrafici, elenchi di valori e impostazioni dei dati anagrafici in DocBits
{% endembed %}

{% embed url="https://youtu.be/hn_bkeUMxJg" %}
Video tutorial su Ricerca di dati anagrafici
{% endembed %}
