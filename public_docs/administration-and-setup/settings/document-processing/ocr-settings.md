# Impostazioni OCR

## Panoramica

L'OCR (Optical Character Recognition, riconoscimento ottico dei caratteri) trasforma le pagine scansionate in testo. Queste impostazioni controllano con quale rigore DocBits verifica la qualità della scansione, se legge il testo già incorporato in un PDF, quale versione OCR usa e come vengono estratti i campi di intestazione e le tabelle. Valgono per l'intera organizzazione e sono usate dagli amministratori quando i documenti vengono letti male o i risultati dell'estrazione cambiano dopo un aggiornamento OCR. Le modifiche riguardano i documenti elaborati in seguito.

## Quale impostazione per quale problema?

| Problema osservato | Impostazione da controllare | Cosa cambia | Rischio o effetto collaterale |
| --- | --- | --- | --- |
| Scansioni scadenti vengono elaborate e producono valori errati | Soglia **OCR Quality** e gestione della bassa qualità | I documenti sotto soglia vengono elaborati comunque, attendono la tua conferma o si fermano con un errore | Una soglia alta con **Throw Error** blocca del tutto i documenti interessati; non vengono elaborati ulteriormente |
| Scansioni inclinate vengono lette male | **Use DESKEW if available** | Raddrizza le pagine scansionate prima della lettura | Cambia il modo in cui le scansioni vengono lette, quindi i risultati di documenti riscansionati o rielaborati possono differire leggermente |
| I PDF digitali sono lenti o letti diversamente da come ci si aspetta | **Use E-Text if Available** | Le pagine con testo incorporato usano quel testo; le altre vengono lette con OCR | Disattivarlo invia ogni pagina all'OCR, che è più lento e può cambiare i valori |
| Colonne o importi delle tabelle sono errati | **Use AI Data for Tables if Available** | Le celle delle tabelle dei documenti letti con OCR vengono riempite con il testo riconosciuto dall'IA | Il contenuto delle tabelle può cambiare per i documenti letti con OCR; non vale per i documenti letti dal testo incorporato |
| Campi di intestazione mancanti o errati | **Use Rules Extraction** e **Use AI Extraction** | Quali metodi trovano i campi di intestazione, nell'ordine prima le regole, poi l'IA | Disattivarne uno rimuove quel metodo dall'estrazione dell'intestazione |
| Le regole di estrazione esistenti non corrispondono più dopo un aggiornamento OCR, oppure configuri una nuova organizzazione | **AI OCR Version** (**Nexus** o **Nexus Classic**) | Come viene suddiviso in elementi un testo come `D-64372`; vedi la spiegazione in [Impostazioni OCR generali](#impostazioni-ocr-generali) | Cambiare versione può modificare i valori dei documenti elaborati in seguito |

{% embed url="https://youtu.be/5XqEP-5fq6M" %}
DocBits OCR e testo elettronico spiegato: impostazioni, qualità ed estrazione dell'intestazione
{% endembed %}

## Come accedere alle impostazioni OCR

Per accedere alle impostazioni OCR:

*   Passare a: **Impostazioni** → **Elaborazione documenti** → **Impostazioni OCR**

    <figure><img src="../../../.gitbook/assets/settings-ocr-nav-20261207-it.png" alt="Barra laterale delle impostazioni con il gruppo Elaborazione documenti aperto e Impostazioni OCR evidenziato"><figcaption><p>Impostazioni OCR nel gruppo Elaborazione documenti della barra laterale delle impostazioni.</p></figcaption></figure>

## Qualità OCR

In questa sezione è possibile impostare la qualità minima del documento richiesta per l'elaborazione OCR regolando il cursore della qualità. Spostare il dispositivo di scorrimento a sinistra o a destra per diminuire o aumentare rispettivamente la soglia di qualità.

Se un documento non soddisfa il livello di qualità definito, DocBits consente tre modalità di gestione:

* **Elaborazione anche sotto soglia**\
  Il documento verrà elaborato indipendentemente dalla sua qualità. Le scansioni scadenti possono quindi produrre valori errati.
* **Eseguire nuovamente dopo la conferma**\
  **DocBits** farà una pausa e ti chiederà di confermare se procedere con l'elaborazione.
* **Interruzione con errore**\
  L'elaborazione del documento verrà interrotta completamente (da usare con cautela: i documenti interessati non vengono elaborati ulteriormente) e verrà visualizzato un messaggio di errore che indica che il documento non ha raggiunto la soglia di qualità richiesta.

<figure><img src="../../../.gitbook/assets/ocr-quality-20261207-it.png" alt="Soglia minima di qualità OCR e comportamento per i documenti sotto soglia."><figcaption>Soglia minima di qualità OCR e comportamento per i documenti sotto soglia.</figcaption></figure>

## Impostazioni OCR generali

<figure><img src="../../../.gitbook/assets/ocr-general-20261207-it.png" alt="Impostazioni OCR generali con gli interruttori Use E-Text if available e Use DESKEW if available e l'elenco AI OCR Version"><figcaption><p>Le impostazioni OCR generali: E-Text, DESKEW e AI OCR Version.</p></figcaption></figure>

* **Utilizzare il testo elettronico, se disponibile**\
  Il testo elettronico (e-text) è il testo già incorporato nei PDF creati digitalmente («born-digital»). Se abilitato, **DocBits** controlla ogni pagina: le pagine che contengono testo incorporato usano questo testo invece dell'OCR, mentre le pagine scansionate o basate su immagini vengono comunque lette con OCR. Di solito è più veloce, perché il testo digitale non deve essere riconosciuto. Se il testo incorporato di un PDF non è utilizzabile (ad esempio caratteri illeggibili), DocBits legge invece il documento con OCR. Questa impostazione è attiva per impostazione predefinita. Disattivarla invia ogni pagina all'OCR.
* **Utilizzare DESKEW se disponibile**\
  Questa opzione corregge automaticamente l'allineamento dei documenti scansionati. Il raddrizzamento delle immagini inclinate può migliorare la precisione OCR. Riguarda solo le pagine scansionate e può cambiare leggermente il modo in cui vengono lette.
*   **Versione AI OCR**\
    Stabilisce quale versione del riconoscimento del testo con IA di DocBits legge i tuoi documenti. Oltre alle versioni numerate (**1\_2**, **2\_0**, **2\_1**) puoi scegliere **Nexus** o **Nexus Classic**.

    * **Nexus** è la nuova versione di OCR. Legge il testo così com’è stampato. Un numero di documento come `D-64372` viene riconosciuto come un unico elemento.
    * **Nexus Classic** legge gli stessi documenti, ma tratta la punteggiatura, come i trattini, come elementi separati: `D-64372` diventa quindi `D - 64372`.

    **Quale scegliere?** Usa **Nexus** per le nuove configurazioni. Se hai già regole di estrazione create con una versione OCR precedente, seleziona **Nexus Classic**. Le regole esistenti continueranno a funzionare esattamente come prima e non dovrai ricrearle.

    Puoi anche cambiare versione se i risultati non sono quelli attesi o mentre analizzi la qualità dell’OCR. Passa il cursore sull’icona della guida accanto a **Versione AI OCR** per vedere una breve spiegazione nell’applicazione. Cambiare versione vale per i documenti elaborati in seguito e può modificare i valori trovati dalle regole di estrazione.

<figure><img src="../../../.gitbook/assets/ocr-version-nexus-it.png" alt="Impostazioni generali OCR con l’elenco della versione AI OCR aperto: 1_2, 2_0, 2_1, Nexus e Nexus Classic"><figcaption><p>Impostazioni generali OCR con l’elenco della versione AI OCR aperto: 1_2, 2_0, 2_1, Nexus e Nexus Classic</p></figcaption></figure>

## Impostazioni OCR per le tabelle

* **Utilizzare i dati AI per le tabelle, se disponibili**\
  Se abilitato, il contenuto delle celle delle tabelle (colonne e importi) viene preso dal riconoscimento del testo con IA del documento invece che dal testo trovato dal rilevamento delle tabelle. Vale per i documenti che DocBits ha letto con OCR, come le scansioni. Per i documenti il cui testo è stato letto dall'E-Text incorporato, DocBits continua a usare il testo incorporato per le tabelle. L'impostazione è attiva per impostazione predefinita. Se i valori delle tabelle sulle scansioni sembrano errati, confronta il risultato con l'impostazione attivata e disattivata su alcuni documenti tipici.

<figure><img src="../../../.gitbook/assets/ocr-tables-20261207-it.png" alt="Opzione OCR per utilizzare i dati AI nelle tabelle, se disponibili."><figcaption>Opzione OCR per utilizzare i dati AI nelle tabelle, se disponibili.</figcaption></figure>

## Impostazioni OCR per i campi di intestazione

* **Estrazione basata su regole**\
  DocBits applicherà le regole di estrazione predefinite per identificare i campi di intestazione. Disattivala solo se non vuoi che le regole addestrate decidano i valori.
* **Utilizzare l’estrazione AI**\
  DocBits utilizzerà AI per rilevare ed estrarre automaticamente i campi di intestazione. Disattivala solo se i valori IA non devono essere usati per i campi di intestazione.

Se entrambe le opzioni sono abilitate, DocBits esegue l'estrazione in quest'ordine: **Estrazione basata su regole → Estrazione AI**.

{% hint style="info" %}
Per ottenere risultati ottimali e un comportamento coerente, abilita entrambe le opzioni. DocBits usa quindi insieme metodi basati su regole e su IA durante l'estrazione dell'intestazione.
{% endhint %}

<figure><img src="../../../.gitbook/assets/ocr-header-20261207-it.png" alt="Opzioni di estrazione dei campi di intestazione mediante regole e AI."><figcaption>Opzioni di estrazione dei campi di intestazione mediante regole e AI.</figcaption></figure>

## Extraction Insights

In fondo alla pagina delle impostazioni OCR, la sezione **Extraction Insights** contiene un solo interruttore, **Show extraction insights panel**. È disattivato per impostazione predefinita e vale per l'intera organizzazione.

Quando lo attivi, la pagina di validazione dei campi mostra un'icona in più (tooltip **Show extraction insights**) che apre il pannello **Extraction insights**. Il pannello spiega come è stato estratto ciascun campo del documento aperto, così gli utenti vedono perché DocBits ha scelto un valore:

* **Extraction method**: un'etichetta su ogni campo indica come è stato trovato il valore: **Trained rule**, **AI extracted**, **Calculated** (calcolato dalla ricerca del fornitore) o **From e-invoice** (letto direttamente dall'XML di un documento elettronico).
* **Confidence**: ogni campo mostra un livello di confidenza da **Low confidence** e **Worth checking** fino a **Likely correct**, **Confident** e **Highly confident**. Usa **Sort by → Needs attention** per elencare per primi i campi che meritano un secondo sguardo.
* **Technical details**: **Show technical details** mostra la regola corrispondente, il suo punteggio e i componenti alla base (**Label match**, **Context pattern**, **Coordinates**, **Final confidence**), la cronologia di addestramento e le regole candidate concorrenti.
* **Filter and sort**: scrivi in **Filter fields…** per restringere l'elenco e ordina per ordine del documento, nome del campo, necessità di attenzione o massima confidenza.
* **Refresh**: ricarica gli insight del documento corrente.
* **Clean up duplicates**: compare quando i campi hanno più di una regola. Dopo la tua conferma, DocBits mantiene la regola vincente di ogni campo ed elimina i duplicati. Un amministratore può ripristinare le regole eliminate.

Se un documento non ha ancora dati di estrazione, il pannello mostra **No extraction data available**.

{% hint style="info" %}
Il pannello spiega solo un'estrazione già avvenuta. Attivarlo o disattivarlo non cambia il modo in cui i documenti vengono elaborati.
{% endhint %}

Il limite al numero di pagine sottoposte a OCR non fa parte di questa pagina. È l'impostazione **Pages to process** in [Classificazione ed estrazione](classification-and-extraction/README.md#document-processing).
