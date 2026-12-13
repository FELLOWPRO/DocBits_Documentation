# Guida al file Structure Descriptor EDI

## 1. Panoramica

Il **file Structure Descriptor** è un file **JSON** che definisce come i segmenti EDI ripetuti (ad esempio `N1`–`N4`) vengono raggruppati nell'output strutturato. È il primo passaggio dell'elaborazione EDI:

* **Analisi accurata** dei segmenti correlati come unità singole.
* **Output coerente** per la [Transformation](../edi-transformation-file-guide.md) e i sistemi a valle.

_Per un esempio completo con i dettagli dei segmenti, vedi_ [_Esempio di Structure Descriptor_](edi-structure-descriptor.md)_._

## 2. Accesso e modifica di base

#### **Accedere al file**

1. Vai su **Impostazioni → Elaborazione dei documenti → Tipi di Documento** e apri **E-Doc** per il tipo di documento che vuoi configurare (ad esempio _Purchase Order_). Questi file vengono normalmente gestiti dagli amministratori.

    <figure><img src="../../../../../../../.gitbook/assets/dbdc-139-edi-sd-list-en.png" alt="Vista precedente della pagina E-Doc con il formato EDI espanso e la riga STRUCTURE DESCRIPTOR JSON elencata sopra TRANSFORMATION, PREVIEW ed EXTRACTION PATHS"><figcaption><em>Immagine · inglese</em> — Apri E-Doc per il tuo tipo di documento; il formato EDI elenca i suoi file di configurazione.</figcaption></figure>

2. Espandi il formato **EDI**. I suoi passaggi sono mostrati come schede della pipeline e lo Structure Descriptor è elencato con gli altri attributi del formato.
3. Seleziona lo **Structure Descriptor** (tipo JSON) per aprirlo.

#### **Gestione delle bozze**

Il menu a tendina **Version** nell'intestazione elenca le versioni del file. La versione contrassegnata come **Active** è quella utilizzata da DocBits.

* **Creare una bozza**: fai clic su **Edit** (oppure sulla matita ✏️ nel menu a tendina) per iniziare a modificare. Il file attivo non può essere modificato direttamente.
* **Eliminare le bozze**: usa l'icona del cestino 🗑️ per rimuovere le bozze inattive non utilizzate.
* **Attivare le modifiche**: fai clic sul segno di spunta ✅ di una bozza per approvare e pubblicare le modifiche.
* **Save** è disattivato finché il JSON non è valido.
  * <mark style="color:red;">**Nota**</mark>: l'attivazione di una nuova versione **disattiva automaticamente** quella precedente.

<figure><img src="../../../../../../../.gitbook/assets/dbdc-139-edi-sd-detail-en.png" alt="Vista precedente dell'editor JSON dello Structure Descriptor con l'elenco delle versioni a sinistra, con la versione 1 contrassegnata come Active e un'icona a matita per creare una bozza"><figcaption><em>Immagine · inglese</em> — Il file Structure Descriptor con il suo elenco di versioni; la matita crea una bozza che puoi modificare.</figcaption></figure>

## 3. Testare con un documento di esempio (output analizzato)

Il selettore **Sample document** e **Run all steps** consentono di testare come un file EDI caricato viene analizzato con lo Structure Descriptor attualmente mostrato, prima di attivare qualsiasi modifica.

#### Utilizzo

* Carica un file EDI tramite il normale processo di caricamento.
* Apri il file **Structure Descriptor** come descritto sopra.
* In **Sample document**, scegli il file caricato dall'elenco degli ultimi documenti oppure incolla il suo ID o URL.

    <div align="left"><figure><img src="../../../../../../../.gitbook/assets/dbdc-139-edi-sd-preview-en.png" alt="Vista precedente della pagina dello Structure Descriptor con il pannello di test aperto, che mostra il campo Document Id e il pulsante Test" width="560"><figcaption><em>Immagine · inglese</em> — Il pannello di test nella vista precedente; oggi si sceglie un Sample document e si fa clic su Run all steps.</figcaption></figure></div>

* Fai clic su **Run all steps**.
* L'**output strutturato** risultante viene mostrato accanto all'editor.

Questo è particolarmente utile per il debug delle mappature e per convalidare i raggruppamenti strutturali in tempo reale. È necessario un documento EDI rappresentativo del tuo formato; il risultato mostrato dipende dal file caricato.

## 4. Guida video

Una guida video per questo tipo di file è disponibile nella [pagina dei video.](../edi-videos.md)\
Usala per seguire la configurazione, la modifica e l'anteprima.

**Rischio:** l'attivazione di una bozza sostituisce immediatamente la versione attiva per i nuovi documenti EDI. Convalida le modifiche in una bozza con **Run all steps** prima di attivare.
