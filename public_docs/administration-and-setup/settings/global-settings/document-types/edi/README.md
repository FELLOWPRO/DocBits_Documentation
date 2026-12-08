# Documenti elettronici e configurazione EDI

{% embed url="https://youtu.be/AxrHNEmmXtg" %}
Tutorial DocBits sulle fatture elettroniche: elaborare XRechnung / ZUGFeRD (Factur-X), convalidare i dati e automatizzare i flussi di lavoro
{% endembed %}

I documenti elettronici come XRechnung, ZUGFeRD/Factur-X, CFDI o FatturaPA arrivano come XML o come PDF ibrido. DocBits legge il file, estrae i dati della fattura e genera un PDF leggibile. Le impostazioni **E-Doc** contengono le regole di ogni formato utilizzato dalla vostra organizzazione.

**Quando serve questa pagina?** Nella maggior parte dei casi le regole predefinite bastano e non è necessario modificare nulla. Aprire l'amministrazione E-Doc quando un campo viene letto dalla posizione sbagliata, un tipo di documento come la nota di credito non viene riconosciuto oppure il cliente richiede una modifica del layout nel PDF leggibile. Modificare le regole è un compito per amministratori che conoscono il formato XML interessato. Le pagine E-Doc mostrano New, Reset all to default e Delete solo agli amministratori; le altre azioni sono visibili a ogni utente che può aprire la pagina, quindi limitare l'accesso alla pagina alle persone autorizzate a modificare le regole.

{% hint style="warning" %}
**Effetto sui documenti in uso:** la versione attiva di una regola si applica a tutti i nuovi documenti elettronici di quel formato nella vostra organizzazione. Testare prima le modifiche su una bozza con un documento di esempio e attivare la bozza solo quando il risultato è corretto. I documenti già elaborati non vengono modificati dall'attivazione di una nuova versione.
{% endhint %}

## Aprire l'amministrazione E-Doc

1. Aprire **Impostazioni → Elaborazione dei documenti → Tipi di Documento**.
2. Selezionare il tipo di documento, ad esempio **Fattura**, e aprire **E-Doc** nel piè di pagina della sua scheda. Il collegamento compare solo per i tipi di documento che supportano i documenti elettronici.

I formati sono raggruppati per paese. Ogni paese mostra la propria bandiera, il nome e quanti formati contiene.

<figure><img src="../../../../../.gitbook/assets/edoc-format-list-it.png" alt="L'amministrazione E-Doc con i formati raggruppati per paese, ogni paese con bandiera, nome e numero di formati"><figcaption><p>I formati sono raggruppati per paese e chiusi all'inizio.</p></figcaption></figure>

Selezionare un paese per aprire i suoi formati. All'interno di un paese la versione più recente viene per prima. I formati combinati come Factur-X / ZUGFeRD si trovano sotto la Germania. Il campo di ricerca cerca contemporaneamente nei nomi dei formati e dei paesi; DocBits memorizza la ricerca per utente e per tipo di documento.

<figure><img src="../../../../../.gitbook/assets/edoc-country-germany-it.png" alt="La Germania aperta nell'amministrazione E-Doc, con i formati tedeschi e il loro numero di passaggi"><figcaption><p>Aprite un paese per vedere i suoi formati.</p></figcaption></figure>

## I formati e i loro passaggi

Ogni formato mostra i propri passaggi come tre schede unite da frecce, nell'ordine in cui DocBits li esegue:

| Passaggio | Cosa fa |
| --- | --- |
| **Trasformazione** | Mappa l'XML in arrivo sull'XML di DocBits. |
| **Percorsi di estrazione** | Definisce quali valori DocBits prende dall'XML trasformato. |
| **Anteprima** | Definisce il layout del PDF leggibile generato da DocBits. |

Gli altri attributi del formato, ad esempio lo Structure Descriptor dei formati EDI, sono elencati sotto le schede. Ogni scheda indica se il passaggio è **Default** o **Custom**, il suo tipo (XSLT o JSON), il numero di versione e la data. Un paese e un formato mostrano un badge **custom** con il numero di passaggi personalizzati che contengono.

<figure><img src="../../../../../.gitbook/assets/edoc-format-pipeline-it.png" alt="Un formato espanso nell'amministrazione E-Doc con le schede Trasformazione, Percorsi di estrazione e Anteprima unite da frecce"><figcaption><p>I tre passaggi di un formato: Trasformazione, Percorsi di estrazione e Anteprima.</p></figcaption></figure>

Selezionare una scheda per aprire quel passaggio. Il menu a tre puntini su una scheda offre queste azioni:

| Azione | Quando | Cosa fa |
| --- | --- | --- |
| **Customize** (nell’interfaccia italiana: **Personalizzazione**) | Passaggio predefinito | Crea una copia propria della vostra organizzazione (versione 1 del passaggio personalizzato) e la apre. Il passaggio predefinito resta invariato. |
| **Edit** | Passaggio personalizzato | Apre il passaggio. |
| **Reset to default** | Passaggio personalizzato | Rimuove il passaggio personalizzato con **tutte le sue versioni**, così torna ad applicarsi quello predefinito. Non può essere annullato. |
| **Delete** | Vista amministratore | Elimina il passaggio personalizzato con tutte le sue versioni. Un passaggio predefinito non può essere eliminato. Non può essere annullato. |

<figure><img src="../../../../../.gitbook/assets/edoc-card-menu-20261207-it.png" alt="Menu a tre puntini della scheda Trasformazione del formato EDI con l’azione Personalizzazione"><figcaption><p>Il menu a tre puntini di un passaggio predefinito offre <strong>Personalizzazione</strong> (nel testo: <strong>Customize</strong>).</p></figcaption></figure>

Sopra le schede, **New** aggiunge un ulteriore attributo per il formato e **Reset all to default** (visibile solo se esistono passaggi personalizzati) rimuove tutti i passaggi personalizzati del formato con tutte le loro versioni. L'interfaccia mostra **New**, **Reset all to default** e **Delete** solo agli amministratori.

## Modificare un passaggio

La pagina di dettaglio ha la stessa struttura per tutti e tre i passaggi:

* L'intestazione mostra il formato e un menu a tendina con le sue versioni, compreso lo stato di ciascuna. Dal menu a tendina si può attivare, modificare o eliminare una versione.
* **Builder**, **Codice** e **Flusso** permettono di passare dall'editor visivo al foglio di stile o al JSON sottostante, e al risultato della pipeline.
* **Documento di esempio** offre i documenti più recenti di questo formato; si può anche incollare un ID o un URL di documento.
* **Esegui tutti i passaggi** esegue trasformazione, estrazione e anteprima per il documento di esempio in un'unica volta. Un'esecuzione è limitata a 5 MB per valore e a 20 esecuzioni al minuto per la vostra organizzazione; attendere un momento se DocBits segnala troppe richieste.
* **Save** (oppure **Ctrl + S**) salva una bozza. Save è disattivato finché l'XML (XSLT) o il JSON non è valido, così gli errori vengono intercettati prima del salvataggio.
* Se si lascia un passaggio con modifiche non salvate, DocBits chiede se annullare, scartare o salvare le modifiche.

<figure><img src="../../../../../.gitbook/assets/edoc-version-dropdown-20261207-it.png" alt="Menu a tendina delle versioni della trasformazione EDI aperto nell’intestazione, con v4 Attivo, v3 Approvato e v2 Approvato con le date, segni di spunta per attivare e matite per modificare"><figcaption><p>Il menu delle versioni elenca ogni versione con il suo stato e offre le azioni per attivare e modificare.</p></figcaption></figure>

Modificare una versione attiva o già utilizzata non la cambia: DocBits crea una copia bozza e apre quella. Un passaggio predefinito non viene mai modificato: la prima modifica crea la copia propria della vostra organizzazione. Una bozza non utilizzata si modifica direttamente. Un passaggio scritto a mano non è ancora un modello del builder: la scheda **Builder** lo segnala e propone **Crea nuova versione e converti**, e la scheda **Codice** mostra la stessa proposta come banner (**Converti in modello del builder**). La conversione crea una nuova versione e l'originale resta disponibile.

<figure><img src="../../../../../.gitbook/assets/edoc-convert-to-builder-20261207-it.png" alt="Scheda Builder del passaggio Anteprima EDI con il messaggio Questo passaggio non è ancora un modello del builder e i pulsanti Mostra codice e Crea nuova versione e converti"><figcaption><p>Un passaggio scritto a mano propone di essere convertito in un modello del builder.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/edoc-transformation-detail-it.png" alt="La pagina di dettaglio di una trasformazione con il menu delle versioni, le schede Builder, Codice e Flusso, il selettore del documento di esempio e il foglio di stile nell'editor di codice"><figcaption><p>La pagina di dettaglio: menu delle versioni nell'intestazione, schede Builder, Codice e Flusso, documento di esempio e il passaggio stesso.</p></figcaption></figure>

### Trasformazione

Il **Builder** mostra l'XML di origine a sinistra, il mapping al centro e l'XML risultante a destra. Selezionate un elemento nell'albero di origine e trascinatelo su un campo, oppure aggiungete un valore di testo fisso.

Un campo può essere composto da più parti, e ogni parte può avere una condizione: **esiste**, **manca**, **uguale a**, **diverso da** o un'espressione XPath libera, unite con **tutti** o **almeno uno**. I tre pannelli si possono ridimensionare, e l'area del risultato ha un elenco **Campi** e la vista **XML**.

<figure><img src="../../../../../.gitbook/assets/edoc-transformation-builder-20261207-it.png" alt="Scheda Builder della trasformazione EDI con l’albero XML sorgente a sinistra, il mapping con le condizioni al centro e il risultato con le viste Campi e XML a destra; nessun documento di esempio selezionato"><figcaption><p>Il builder della trasformazione: XML sorgente, mapping con condizioni e risultato.</p></figcaption></figure>

### Percorsi di estrazione

Il builder dei percorsi di estrazione mostra l'XML di DocBits a sinistra, i campi al centro e il percorso usato da ogni campo a destra. Selezionate un campo e impostate il suo percorso; le voci esistenti, incluse le vecchie voci piatte, continuano a funzionare.

<figure><img src="../../../../../.gitbook/assets/edoc-extraction-paths-builder-it.png" alt="Il builder dei percorsi di estrazione con l'albero XML di DocBits a sinistra, l'elenco dei campi al centro e l'XPath di ogni campo a destra"><figcaption><p>Il builder dei percorsi di estrazione: XML di DocBits, campi e i loro percorsi.</p></figcaption></figure>

### Anteprima

Il builder di anteprima dispone il PDF con blocchi trascinabili e mostra il risultato accanto. Dimensioni della pagina, margini, dimensione del carattere, colori e spaziatura dei blocchi sono impostati per l'intero documento e valgono per ogni blocco.

### Flusso

**Flusso** mostra l'intera pipeline per il documento di esempio scelto: cosa ha prodotto la trasformazione, quali valori hanno trovato i percorsi di estrazione e come l'anteprima li rappresenta. Usatelo per verificare una modifica dall'inizio alla fine senza uscire dalla pagina.

<figure><img src="../../../../../.gitbook/assets/edoc-flow-tab-20261207-it.png" alt="Scheda Flusso della trasformazione EDI con la pipeline XML sorgente, Trasformazione, XML DocBits, Percorsi di estrazione con Campi e tabelle e Anteprima con Documento di anteprima; l’area dei dettagli chiede di scegliere prima un documento di esempio"><figcaption><p>La scheda Flusso mostra l’intera pipeline. Scegli un documento di esempio per vedere i dati in ogni fase.</p></figcaption></figure>

## Regole effettive e attivazione

La vostra organizzazione può avere una propria versione di una regola, che ha la precedenza su quella predefinita per quel formato. Una versione nuova o modificata è una **bozza** finché non viene attivata dal menu a tendina delle versioni nell'intestazione; viene eseguita solo la versione attiva. Per tornare a una versione personalizzata precedente, attivarla di nuovo. Per tornare alla regola standard, usare **Reset to default**, che rimuove anche le versioni personalizzate.

Se una nota di credito elettronica compare come fattura, seguire la [guida alla risoluzione dei problemi di classificazione](credit-note-recognized-as-invoice.md). Tratta l'origine predefinita o specifica dell'organizzazione, i codici di tipo, i percorsi di estrazione e l'attivazione sicura.

## Guide per paese

Per ogni paese, le guide per paese elencano le etichette esatte dei formati, la sintassi XML, le versioni e i componenti di regola disponibili: [Formati eDocs, versioni e guide per paese](supported-electronic-documents/README.md). File di esempio e schermate di esportazione si trovano in [Esempi di fatture elettroniche](e-invoice-examples/README.md).

## Pagine correlate

* [Impostazioni EDI](edi/README.md)
* [Guida al file di trasformazione EDI](edi/edi-transformation-file-guide.md)
* [Documenti elettronici supportati](supported-electronic-documents/README.md)

Le schermate di questa pagina mostrano l'interfaccia in italiano.
