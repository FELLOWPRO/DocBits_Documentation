# Altre impostazioni

## Panoramica

**Altre impostazioni** contiene le opzioni che appartengono a un singolo tipo di documento, ad esempio la fattura. Un'impostazione che attivi qui si applica solo a quel tipo di documento. La pagina è composta da schede comprimibili, una per ogni argomento. Apri una scheda per vedere le sue impostazioni.

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-overview-20261207-it.png" alt="La pagina Altre impostazioni del tipo di documento Fattura con undici schede compresse: Ordine di acquisto, Gestisci i layout, Regole di convalida personalizzate, Regole di trasformazione, Approvazione e rifiuto, Verifica fiscale Vertex, Validazione della fattura elettronica, Estrazione della tabella, Validazione dell’importo totale, Impostazioni di esportazione e Rilevamento dei duplicati"><figcaption><p>Le schede della pagina Altre impostazioni per la fattura, tutte compresse.</p></figcaption></figure>

## Come accedere

1. Naviga su **Impostazioni** → **Document Processing** → **Tipi di Documento**.
2. Sulla scheda del tipo di documento, seleziona l’**icona a ingranaggio** (**Altre impostazioni**).

La breadcrumb in cima alla pagina mostra il percorso verso **Altre impostazioni**. Le schede che vedi dipendono dal tipo di documento: **Verifica fiscale Vertex** e **Validazione della fattura elettronica** compaiono solo per la fattura (Invoice), **Convalida dell’importo totale** per Invoice, Order Confirmation, Credit Note e Customer Orders, e gli interruttori aggiuntivi di **Rilevamento dei duplicati** solo per la fattura. I collegamenti **Gestisci le regole di convalida** e **Gestire le regole di trasformazione** compaiono solo quando il rispettivo interruttore è attivo. L'Assistente Impostazioni sul lato destro della pagina spiega le impostazioni della scheda aperta.

| Scheda | Cosa imposti qui |
| ------ | ---------------- |
| Ordine di acquisto | Corrispondenza PO, tolleranze, esportazione delle righe PO, numeri di articolo del fornitore |
| Gestisci i layout | Interruttore per la panoramica Gestisci i layout |
| Regole di convalida personalizzate | Le tue regole di convalida per questo tipo di documento |
| Regole di trasformazione | Regole che leggono un valore, lo modificano in più passaggi e lo riscrivono |
| Approvazione e rifiuto | Flusso di approvazione e moduli di revisione e di rifiuto |
| [Verifica fiscale Vertex](vertex-tax-verification.md) | Progetta il modulo per la verifica fiscale Vertex |
| Validazione della fattura elettronica | Convalida delle fatture XRechnung, ZUGFeRD e Factur-X |
| Estrazione della tabella | Salta la convalida delle tabelle estratte |
| [Convalida dell’importo totale](total-amount-validation.md) | Tolleranza per il controllo dell’importo totale |
| Impostazioni di esportazione | Più configurazioni di esportazione, formato PDF, esportazione alternativa |
| Rilevamento dei duplicati | Rileva e blocca i documenti duplicati |

## Ordine di acquisto

La scheda **Ordine di acquisto** (**Corrispondenza e convalida degli ordini di acquisto**) controlla come i documenti di questo tipo vengono abbinati agli ordini di acquisto.

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-po-card-20261207-it.png" alt="La scheda Ordine di acquisto aperta con gli interruttori Ordine di acquisto, Lato server di corrispondenza PO con Configurare le regole di corrispondenza degli ordini di acquisto, Tabella PO nel generatore di layout, Controllo automatico degli aggiornamenti dell’OP, Solo righe PO abbinabili e le impostazioni di tolleranza sotto"><figcaption><p>La scheda Ordine di acquisto con le sue opzioni.</p></figcaption></figure>

* [**Ordine di acquisto**](purchase-order/purchase-order.md): Attiva o disattiva se il documento deve essere elaborato nello schermo di corrispondenza degli ordini di acquisto. Puoi anche specificare su quale quantità si basa la corrispondenza.
* [**Lato server di corrispondenza PO**](purchase-order/purchase-order-matching-rules.md): Esegue la corrispondenza con il set di regole configurabile. **Configurare le regole di corrispondenza degli ordini di acquisto** apre la [pagina delle regole](purchase-order/purchase-order-matching-rules.md).
* [**Tabella PO nel generatore di layout**](purchase-order/po-table-in-layout-builder.md): Abilita l'inclusione di tabelle degli ordini di acquisto nel generatore di layout per layout di documenti personalizzati.
* [**Controllo automatico degli aggiornamenti dell'OP**](purchase-order/auto-check-for-po-updates.md): Mostra un indicatore visivo nello schermo di corrispondenza degli ordini di acquisto quando un ordine di acquisto è stato aggiornato, invitando gli utenti a ricaricare.
* **Aggiornamento automatico dei dati PO**: Aggiorna automaticamente i dati PO quando sono disponibili nuovi dati. Questo interruttore appartiene a **Controllo automatico degli aggiornamenti dell'OP**.
* [**Stato della linea PO consumata**](purchase-order/consumed-po-line-status.md): Applica un codice colore alle righe degli ordini di acquisto nello schermo di corrispondenza.
* [**Calcolo del prezzo unitario dell'OP**](purchase-order/calculate-po-unit-price.md): Calcola il prezzo unitario dell'OP utilizzando l'importo netto e la quantità, invece di estrarlo.
* [**Solo righe PO abbinabili**](purchase-order/purchase-order.md): Carica solo le righe dell’ordine di acquisto che possono ancora essere abbinate. Gli utenti possono mostrare tutte le righe nella schermata di corrispondenza PO. L’interruttore compare quando **Ordine di acquisto** e **Lato server di corrispondenza PO** sono attivi e non ha effetto mentre **Esportazione di righe PO non corrispondenti** o **Consenti il pagamento anticipato prima del ricevimento merci** è attivo, perché queste richiedono tutte le righe dell’ordine di acquisto.
* [**Consenti il pagamento anticipato prima del ricevimento merci**](purchase-order/purchase-order.md#pagamento-anticipato-prima-del-ricevimento-merci): Abbina una fattura alla quantità ordinata invece che a quella ricevuta. Compare solo per la fattura, con **Ordine di acquisto** attivo e la quantità abbinata **Quantità ricevuta**.
* [**Esporta la quantità nell’unità di misura di base**](purchase-order/export-quantity-in-base-unit-of-measure.md): Converte la quantità esportata e il prezzo unitario delle righe abbinate nell’unità di misura di base della riga dell’ordine di acquisto.
* [**Esportazione di righe PO non corrispondenti**](purchase-order/export-not-matched-po-lines.md): Quando disabilitata, vengono esportate solo le righe abbinate. Quando abilitata, tutte le righe degli ordini di acquisto vengono esportate, anche se non sono abbinate.
* **Ignorare le linee già abbinate**: Salta le righe che sono già state abbinate durante un nuovo processo di corrispondenza.
* [**Aggiorna lo stato dell'ordine di acquisto del documento**](purchase-order/update-document-purchase-order-status.md): Aggiorna la colonna Stato PO sulla dashboard ogni volta che lo stato dell'ordine di acquisto cambia.
* [**Consenti esportazione automatica per linee di ordine di acquisto non abbinabili**, **Corrispondenza automatica ed esportazione visibili a** e **Utilizzare l'importo netto delle linee per il totale corrispondente visibile a**](purchase-order/auto-match-and-export-options.md): Decidono chi vede le scorciatoie Auto Match & Export e quali documenti possono essere esportati automaticamente.

### Vedere le regole di corrispondenza come diagramma

DocBits può disegnare come diagramma di flusso l’insieme di regole di corrispondenza PO attivo, così puoi vedere in quale ordine le regole vengono tentate e dove si interrompe la corrispondenza. Attiva **Lato server di corrispondenza PO**, fai clic su **Configurare le regole di corrispondenza degli ordini di acquisto** e poi su **Insieme di regole rappresentato come un diagramma**. Il diagramma, i suoi stadi e un esempio svolto sono descritti nella pagina [Regole di Corrispondenza degli Ordini di Acquisto](purchase-order/purchase-order-matching-rules.md#insieme-di-regole-rappresentato-come-un-diagramma). Per il percorso seguito da un singolo documento vedi [Diagnosi dell’abbinamento ordini](../../../../analytics-dashboard/touchless-intelligence/touchless-po-matching-diagnosis.md).

### Impostazione della tolleranza PO

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-po-tolerance-it.png" alt="Il blocco Impostazione della tolleranza PO con la tolleranza per quantità e prezzo unitario"><figcaption><p>Tolleranza per quantità e prezzo unitario.</p></figcaption></figure>

L'[**Impostazione della tolleranza PO**](purchase-order/purchase-order-tolerance-settings-additional-purchase-order-tolerance.md) è un interruttore. Quando è attivo, puoi impostare livelli di tolleranza per quantità e prezzo unitario, in modo che piccole discrepanze non vengano segnalate come non corrispondenti. Per ogni valore scegli l'importo e l'unità, ovvero un **Valore** assoluto oppure una percentuale (**%**). Una percentuale deve essere compresa tra 1 e 100. Il blocco contiene anche l'[**Impostazione della tolleranza PO aggiuntiva**](purchase-order/purchase-order-tolerance-settings-additional-purchase-order-tolerance.md#impostazione-per-configurare-le-ulteriori-impostazioni-di-tolleranza-per-gli-ordini-di-acquisto) per spedizione, spese e tasse, e gli [**Stati di disabilitazione dell'OP**](purchase-order/purchase-order-disable-statuses.md).

{% hint style="info" %}
Quando l’interruttore **Impostazione della tolleranza PO** è attivo, le tolleranze di prezzo unitario e quantità provengono da queste impostazioni del tipo di documento e non dal set di regole. Il diagramma delle regole nella [pagina delle regole di corrispondenza PO](purchase-order/purchase-order-matching-rules.md) mostra una nota quando questo accade.
{% endhint %}

### Numero di articolo del fornitore Mappa

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-po-supplier-item-map-it.png" alt="La tabella Numero di articolo del fornitore Mappa"><figcaption><p>Il Numero di articolo del fornitore Mappa.</p></figcaption></figure>

Il [**Numero di articolo del fornitore Mappa**](purchase-order/supplier-item-number-map-admin-documentation.md) associa i numeri di articolo del fornitore ai tuoi numeri di articolo interni, in modo che le righe corrispondano anche quando il fornitore usa i propri numeri. Cerca per colonna per trovare una voce.

## Gestisci i layout, Regole di convalida personalizzate e Regole di trasformazione

Tre schede si trovano direttamente sotto la scheda Ordine di acquisto:

* **Gestisci i layout** attiva la panoramica Gestisci i layout per questo tipo di documento. Vedi il [Layout Manager](../layout-manager/README.md).
* **Regole di convalida personalizzate** attiva le tue regole di convalida. **Gestisci le regole di convalida** le apre. Vedi [Regole di convalida personalizzate](../custom-validation-rules.md).
* **Regole di trasformazione** attiva le regole di trasformazione. **Gestire le regole di trasformazione** le apre. Vedi [Regole di trasformazione](../transformation-rules/).

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-rule-toggles-it.png" alt="Le schede Gestisci i layout, Regole di convalida personalizzate e Regole di trasformazione"><figcaption><p>Le tre schede con i loro interruttori.</p></figcaption></figure>

## Approvazione e rifiuto

La scheda **Approvazione e rifiuto** contiene il flusso di approvazione e i moduli che gli utenti vedono quando rivedono o rifiutano un documento.

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-approval-20261207-it.png" alt="La scheda Approvazione e rifiuto aperta con Approvare prima dell’esportazione attivo e le opzioni Approvare prima dell’esportazione V2, Seconda approvazione, Timbro di approvazione, Storia dell’approvazione, Modulo di revisione del progetto e Progetta il modulo di rifiuto"><figcaption><p>La scheda Approvazione e rifiuto con Approvare prima dell'esportazione attivo.</p></figcaption></figure>

* **Approvare prima dell'esportazione**: I documenti devono essere approvati prima di poter essere esportati; fino ad allora attendono un revisore. **Modulo di approvazione del progetto** apre il **Costruttore di layout** per la schermata di approvazione. Assicurati che esistano revisori e permessi prima di attivarlo.
* **Approvare prima dell'esportazione V2**: Attiva l'Approvazione V2, che supporta l'uso di campi dinamici al posto di quelli statici. Compare solo mentre **Approvare prima dell'esportazione** è attivo.
* **Seconda approvazione**: Aggiunge un ulteriore livello di approvazione.
* [**Timbro di approvazione**](approval/approval-stamp.md): Aggiunge un timbro al documento quando viene approvato.
* [**Storia dell'approvazione**](approval/approval-history.md): Mostra la storia dell'approvazione nella schermata di approvazione e nella convalida dei campi.
* **Modulo di revisione del progetto**: Configura il layout del modulo di revisione con il **Costruttore di layout**.
* **Progetta il modulo di rifiuto**: Configura il layout del modulo di rifiuto con il **Costruttore di layout**.

Per il **Costruttore di layout** vedi il [Layout Manager](../layout-manager/README.md).

## Verifica fiscale Vertex

Per il tipo di documento Fattura, espandi la scheda **Verifica fiscale Vertex** e usa **Verifica fiscale del vertice di progettazione** per aprire il Costruttore di layout del modulo di verifica. Il modulo definisce i campi mostrati accanto al confronto tra l'imposta del fornitore e l'imposta Vertex.

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-vertex-tax-verification-it.png" alt="Scheda Verifica fiscale Vertex per il tipo di documento Fattura con il suo collegamento di progettazione"><figcaption><p>Scheda Verifica fiscale Vertex nelle Altre impostazioni della fattura, con il collegamento di progettazione.</p></figcaption></figure>

L'interruttore **Vertex Tax Integration** si trova in **Settings → Third-party integrations → Vertex Tax** (la scheda **Vertex Tax Integration** in **Settings → Module → Order & Finance** rimanda soltanto lì). Vedi [Verifica fiscale Vertex](vertex-tax-verification.md) per la configurazione dell'integrazione, il trigger **Before Export** o **Before Approval**, le impostazioni di tolleranza e la schermata del risultato della verifica.

## Validazione della fattura elettronica

La scheda **Validazione della fattura elettronica** attiva la convalida delle fatture elettroniche in arrivo e ti permette di decidere se il fornitore viene informato quando una fattura viene rifiutata. Usala quando ricevi fatture elettroniche e vuoi intercettare subito quelle non valide; informare il fornitore è facoltativo, quindi verifica che i tuoi fornitori debbano ricevere tali messaggi prima di attivarlo. Vedi [Validazione della fattura elettronica](../../../document-processing/e-documents/validation-rules/).

## Estrazione della tabella

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-table-extraction-it.png" alt="La scheda Estrazione della tabella"><figcaption><p>La scheda Estrazione della tabella.</p></figcaption></figure>

* **Saltare la convalida della tabella**: Salta la convalida standard dei dati della tabella. Con l’interruttore attivo la tabella viene comunque controllata, ma il risultato è sempre considerato valido, quindi le righe di tabella estratte non vengono mai segnalate come non valide. DocBits non diventa più veloce per questo motivo. Saltare la convalida riduce la protezione contro righe estratte in modo errato: usala solo per tipi di documento il cui contenuto tabellare viene controllato altrove.

## Convalida dell’importo totale

La scheda **Convalida dell’importo totale** stabilisce con quale rigore l’importo totale calcolato di un documento viene confrontato con quello estratto: una corrispondenza esatta oppure una tolleranza come importo o percentuale. La scheda è mostrata per Invoice, Order Confirmation, Credit Note e Customer Orders. Vedi [Convalida dell’importo totale](total-amount-validation.md).

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-total-amount-20261207-it.png" alt="La scheda Validazione dell’importo totale aperta con l’interruttore Concedere una tolleranza per l’importo totale attivo e i campi Differenza massima e Unità"><figcaption><p>La scheda Validazione dell'importo totale con la tolleranza attivata.</p></figcaption></figure>

## Impostazioni di esportazione

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-export-20261207-it.png" alt="La scheda Impostazioni di esportazione aperta con Esportazione multipla, Esporta formato PDF con l’elenco Formato del file di esportazione ed Esportazione alternativa"><figcaption><p>La scheda Impostazioni di esportazione.</p></figcaption></figure>

* **Esportazione multipla**: Consente più di una configurazione di esportazione per il tipo di documento. È disattivata per impostazione predefinita; senza di essa, una seconda configurazione di esportazione per lo stesso tipo di documento viene rifiutata. Usala con cautela: più configurazioni che esportano verso lo stesso ERP possono causare registrazioni doppie.
* **Esporta formato PDF**: **Formato del file di esportazione** imposta il formato PDF utilizzato quando si esportano i documenti, ad esempio **Documento originale**.
* [**Esportazione alternativa**](purchase-order/alternate-export.md): Imposta un'esportazione alternativa per uno stato del documento scelto. Scegli lo **Stato** e la **Configurazione dell'esportazione** che viene eseguita per quello stato, quindi attiva l'impostazione.

## Rilevamento dei duplicati

<figure><img src="../../../../../.gitbook/assets/doc-type-settings-duplicate-detection-it.png" alt="La scheda Rilevamento dei duplicati"><figcaption><p>La scheda Rilevamento dei duplicati.</p></figcaption></figure>

La scheda contiene **Rilevamento di documenti doppi** con i campi che decidono cosa conta come duplicato e l'intervallo in cui i documenti vengono confrontati, oltre alle opzioni **Rilevamento di fatture doppie**, **Blocca l'esportazione di documenti duplicati** e **Ignora la linea Tax Free**. Tutte e tre portano l'etichetta **Raccomandato**. **Ignora la linea Tax Free** è attiva per impostazione predefinita. Vedi [Rilevamento dei duplicati](duplicate-document-handling.md) per sapere come viene gestito un documento segnalato.
