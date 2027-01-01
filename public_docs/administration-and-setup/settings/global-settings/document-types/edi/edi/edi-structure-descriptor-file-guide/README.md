# Guida al file Structure Descriptor EDI

## 1. Panoramica

Il **file Structure Descriptor** è un file **JSON** che definisce come i segmenti EDI ripetuti (ad esempio `N1`–`N4`) vengono raggruppati nell'output strutturato. È il primo passaggio dell'elaborazione EDI:

* **Analisi accurata** dei segmenti correlati come unità singole.
* **Output coerente** per la [Transformation](../edi-transformation-file-guide.md) e i sistemi a valle.

_Per un esempio completo con i dettagli dei segmenti, vedi_ [_Esempio di Structure Descriptor_](edi-structure-descriptor.md)_._

## 2. Accesso e modifica di base

#### **Accedere al file**

1. Nelle impostazioni apri l’elenco dei tipi di documento. Cerca l’ordine di acquisto (`PURCHASE_ORDER`) e apri **E-Doc**.

    <figure><img src="../../../../../../../.gitbook/assets/edi-structure-list-20270101-it.png" alt="Configurazione EDI di un ordine di acquisto con la scheda JSON sotto le tre fasi"><figcaption><p>Il descrittore si trova in basso a sinistra, sotto la trasformazione.</p></figcaption></figure>

2. Espandi **Internazionale e altro**, poi **EDI**.
3. Sotto le tre fasi di elaborazione, apri la scheda JSON **Descrittore di struttura**. Nell’editor corrisponde alla quarta scheda.

#### **Gestione delle bozze**

Apri l’elenco delle versioni in alto facendo clic su **v1** in questo esempio. DocBits usa la versione con lo stato **Attivo**.

* Seleziona **Modifica** per creare una bozza. La versione attiva rimane invariata.
* **Eliminare le bozze**: usa l'icona del cestino 🗑️ per rimuovere le bozze inattive non utilizzate.
* **Attivare le modifiche**: fai clic sul segno di spunta ✅ di una bozza per approvare e pubblicare le modifiche.
* **Save** è disattivato finché il JSON non è valido.
  * <mark style="color:red;">**Nota**</mark>: l'attivazione di una nuova versione **disattiva automaticamente** quella precedente.

<figure><img src="../../../../../../../.gitbook/assets/edi-structure-detail-20270101-it.png" alt="Editor JSON con la versione attiva v1 e i campi del gruppo N1"><figcaption><p>Nell’esempio N1, N2, N3, N4 e PER appartengono allo stesso gruppo.</p></figcaption></figure>

## 3. Testare con un documento di esempio (output analizzato)

Prima di attivare le modifiche, verifica come DocBits raggruppa i segmenti dell’ordine.

#### Utilizzo

1. In **Documento di esempio** scegli l’ordine di esempio `Beispielbestellung EDI` (`edi_purchase_order.edi`). Per usare i tuoi dati, carica un file EDI dello stesso tipo e selezionalo qui.
2. Fai clic su **Esegui tutti i passaggi** e attendi il completamento dell’elaborazione.
3. Apri **Flusso** e seleziona **XML sorgente** all’estrema sinistra.

<figure><img src="../../../../../../../.gitbook/assets/edi-structure-preview-20270101-it.png" alt="Flusso con il nodo XML sorgente selezionato e le prime righe del file EDI analizzato sotto il diagramma"><figcaption><p>L’XML sorgente mostra i gruppi prima della trasformazione. L’XML di DocBits mostra il risultato della trasformazione.</p></figcaption></figure>

Cerca `N1` nell’XML sorgente. Se sono presenti più indirizzi, verifica che i segmenti `N2`, `N3` e `N4` siano associati all’indirizzo corretto.

## 4. Guida video

Una guida video per questo tipo di file è disponibile nella [pagina dei video.](../edi-videos.md)\
Usala per seguire la configurazione, la modifica e l'anteprima.

**Rischio:** l'attivazione di una bozza sostituisce immediatamente la versione attiva per i nuovi documenti EDI. Convalida le modifiche in una bozza con **Esegui tutti i passaggi** prima di attivare.
