---
description: Consultare, cercare, importare e gestire i dati anagrafici che DocBits usa per convalidare i documenti e stabilire per quanto tempo vengono conservati gli ordini di acquisto chiusi.
---

# Ricerca di dati anagrafici

**Ricerca di dati anagrafici** (in inglese **Lookup Master Data**) è il punto in cui visualizzi e gestisci i dati di riferimento con cui DocBits confronta i valori estratti dai documenti: fornitori, ordini di acquisto, entrate merci e i tuoi elenchi. Dati anagrafici accurati rendono affidabili il PO matching, la convalida dei fornitori e il completamento automatico dei campi. Aprila da **Impostazioni → Elaborazione Documenti → Ricerca di dati anagrafici** (gruppo **Elaborazione Documenti** della barra laterale). La pagina è disponibile solo agli amministratori.

<figure><img src="../../../.gitbook/assets/site-extra-master-data-overview-it.png" alt="Ricerca di dati anagrafici: sorgenti e tabella dei fornitori, con i valori nascosti."><figcaption><p>Ricerca di dati anagrafici: sorgenti e tabella dei fornitori, con i valori nascosti.</p></figcaption></figure>

Pagine correlate nello stesso menu: [Elenchi di valori](list-of-values.md) e [Gestione delle regole](rule-manager/README.md).

## Origini dati

Il pannello di sinistra raggruppa i dati anagrafici in quattro categorie. Ogni gruppo contiene una tabella per ciascun tipo di dato anagrafico.

| Origine | Contenuto | Cosa puoi fare |
|---------|-----------|----------------|
| **Dati di ingresso BOD** | Dati ricevuti dal tuo ERP come messaggi BOD: Supplier, Supplier Accounts, Purchase Order, Purchase Order Header, Purchase_order_address, Receive Delivery e Receive Delivery Lines. | Consultare e cercare. Il contenuto viene popolato dall'importazione BOD, vedi [Importare i dati anagrafici](../../../infor-integration-and-configuration/importing-customer-master-data/README.md). |
| **Dati API ERP** | Dati provenienti dai tuoi endpoint API ([Dati anagrafici personalizzati](../../../infor-integration-and-configuration/importing-customer-master-data/custom-master-data.md)). | L'icona dell'ingranaggio compare solo quando il modulo **Custom Master Data** è attivo (**Impostazioni → Elaborazione Documenti → Modulo → Document Integration**). Apre la finestra **Custom Master Data** con **Create Template** e **Create Endpoint**. |
| **Importato** | Tabelle che carichi tu stesso come file CSV. | Fai clic su **+** per aprire la finestra **Upload CSV** (vedi sotto). |
| **Dati anagrafici DocBits** | Dati anagrafici gestiti all'interno di DocBits, ad esempio Supplier_item_number_mapping_2 e Customer_item_alias. | Consultare e cercare. |

## Tabella dati

Selezionando una tabella, questa si apre a destra. Le schede possono essere chiuse e riordinate con il trascinamento.

* **Ricerca per colonna** e **Search String**: scegli una colonna (l'elenco contiene tutte le colonne della tabella) e inserisci il testo da cercare. In questo modo trovi anche i nomi esatti delle colonne di una tabella.
* **Intestazioni di colonna**: ordina con le frecce; il menu della colonna offre altre opzioni.
* **Paginazione**: controlli per la prima pagina, la precedente, la successiva e l'ultima.
* **Azioni**: menu con quattro voci:
  * **Download as CSV**: esporta la tabella.
  * **Update alias**: scegli una tabella (**Select Table**) e inserisci un **Alias**, un nome visualizzato, in modo che gli utenti riconoscano la tabella.
  * **Hide Empty Columns**: nasconde le colonne senza valori, rendendo più leggibili le tabelle larghe.
  * **Update custom column label**: assegna un titolo significativo alle colonne generiche (ad esempio Custom Field 1 / `custom_field_1`). Cambia solo l'etichetta visualizzata, non i dati.

## Caricare un file CSV

Usa **+** accanto a **Importato** per caricare una tua tabella.

| Campo | Significato | Predefinito |
|-------|-------------|-------------|
| **Data Type** | La tabella in cui vengono caricati i dati. | – |
| **File** | Il file CSV da caricare. | – |
| **Delimiter** | Carattere che separa le colonne nel file (`;` o `,`). Scegli quello usato dal tuo file, altrimenti le colonne non vengono suddivise correttamente. | `;` |
| **On Conflict** | Cosa accade quando esiste già una riga con lo stesso ID. **REPLACE** sovrascrive la riga esistente; **IGNORE** mantiene la riga esistente e aggiunge solo quelle nuove. | REPLACE |
| **Replace All** | Elimina i dati esistenti della tabella prima del caricamento, così che dopo la tabella contenga esattamente il contenuto del file. Usalo solo per aggiornamenti completi; i vecchi dati non possono essere ripristinati. | Disattivato |
| **Auto Generate Id** | Fa creare a DocBits gli ID delle righe invece di leggerli dal file. | Disattivato |

## Impostazioni

Fai clic su **Settings** (icona dell'ingranaggio) in basso a sinistra nel pannello delle origini dati. Non c'è alcun pulsante di salvataggio: ogni modifica viene salvata immediatamente.

<figure><img src="../../../.gitbook/assets/site-extra-master-data-settings-it.png" alt="Impostazioni di sincronizzazione dei fornitori e di conservazione degli ordini di acquisto."><figcaption><p>Impostazioni di sincronizzazione dei fornitori e di conservazione degli ordini di acquisto.</p></figcaption></figure>

### BOD del fornitore

**Consenti sincronizzazione di più account fornitore**: controlla cosa accade quando un BOD del fornitore contiene più elementi `<FinancialParty>` (tipicamente perché il fornitore ha più IBAN o conti bancari).

* **Attivato**: tutte le voci `<FinancialParty>` vengono salvate, così per il fornitore possono essere memorizzati più attributi finanziari.
* **Disattivato** (predefinito): viene salvato solo l'ultimo elemento `<FinancialParty>`; quelli precedenti (ad esempio IBAN aggiuntivi) vengono ignorati.

L'impostazione si applica ai BOD importati dopo la modifica. Attivala solo se esegui la convalida rispetto a più conti bancari per fornitore.

### Assistente per l'eliminazione degli ordini di acquisto

**Elimina ordine di acquisto dopo**: mantiene contenuti i dati degli ordini di acquisto rimuovendo automaticamente i vecchi ordini chiusi.

* **Opzioni**: 3 mesi, 6 mesi, 1, 2, 3, 4 o 5 anni (in alcune versioni i primi due sono mostrati come 90D e 180D).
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
