# Navigare nel Layout Builder

Usa il **Layout Builder** per disporre i gruppi e i campi che gli utenti vedono in un documento. Gli esempi usano il tipo di documento **Invoice**. Le schermate di questa pagina mostrano l’interfaccia in italiano.

## Aprire il layout della fattura

1. Vai su **Impostazioni → Tipi di documento**.
2. Trova **Invoice** e seleziona **Layout** nella riga di collegamenti sotto il suo nome.
3. Nell’elenco dei layout seleziona **Modifica** sul layout su cui vuoi lavorare. Il Layout Builder si apre per quel tipo di documento. Un layout **System default** mostra **View** al posto di **Modifica** e si apre in sola lettura.

Il collegamento **Layout** apre sempre **Layout e regole di selezione**. Se **Manage Layouts** è disattivato per il tipo di documento, i layout si aprono invece nel builder basato sull’origine; vedi [Layout per origine](../../../../setup/document-types/origin-layouts.md). Se apri l’indirizzo di un builder senza un layout, DocBits ti riporta all’elenco: un layout viene creato solo quando selezioni **New layout**.

<figure><img src="../../../../../.gitbook/assets/layout-builder-document-types-it.png" alt="Pagina Tipi di documento predefiniti con la scheda Invoice, il badge Standard, gli interruttori Attiva ed Estrazione e i collegamenti Layout, Campi, Tabelle, Regole di convalida, Regole di trasformazione, Script, Addestramento del modello, E-Doc, Sottotipi di documento e Log"><figcaption><p>Seleziona <strong>Layout</strong> sulla scheda Invoice.</p></figcaption></figure>

L’intestazione del builder mostra il nome del layout con l’icona di una matita per rinominarlo (un layout ha bisogno di un nome per essere salvato), il **Tipo di documento** e il **Tipo di layout** del layout.

Scegli un altro **Tipo di documento** o **Tipo di layout** per passare a un layout di quel tipo. Se la tua organizzazione ha esattamente un layout del tipo di destinazione, questo si apre. Se ne ha diversi, DocBits ti chiede di sceglierne uno (**Scegli un layout**). Se non ne ha ancora nessuno, ti viene chiesto se crearlo: **Copy default** copia il layout predefinito del sistema, **Create empty** parte da un layout vuoto. Il nuovo layout prende il nome dal tipo di documento e dal tipo di layout. Le modifiche non salvate vengono controllate prima, vedi [Salvare e applicare le modifiche](save-and-apply-changes.md).

<figure><img src="../../../../../.gitbook/assets/layout-builder-choose-layout-20261207-it.png" alt="Finestra Scegli un layout per Fattura – Approvazione con l’elenco dei layout esistenti e la data dell’ultima modifica"><figcaption><p>La finestra <strong>Scegli un layout</strong> compare quando esistono più layout del tipo di destinazione.</p></figcaption></figure>

## Lavorare con le tre schede del pannello

Il pannello a sinistra ha tre schede: **Struttura**, **Campi** ed **Elementi**. Il builder si apre su **Campi**.

**Struttura** presenta il layout come un albero, nello stesso ordine in cui i gruppi e i campi compaiono nel documento. Espandi un gruppo con la freccetta per vedere i campi che contiene. La casella di ricerca filtra l’albero e, selezionando una riga, viene selezionato lo stesso elemento nell’area di lavoro.

<figure><img src="../../../../../.gitbook/assets/layout-builder-structure-tab-it.png" alt="Layout Builder con la scheda Struttura aperta: l’albero con INVOICE DETAIL e il gruppo Delivery Details espanso, che elenca Supplier ID, Supplier Name, Supplier VAT, Supplier IBAN, Bank Id e Address, il layout della fattura nell’area di lavoro e il pannello Proprietà a destra"><figcaption>L’albero della struttura accanto all’area di lavoro.</figcaption></figure>

**Campi** elenca tutti i campi che il tipo di documento offre, raggruppati per gruppo. Il contatore accanto al nome di un gruppo indica quanti dei suoi campi sono già inseriti, per esempio **4/14**. Ogni campo già presente nel layout ha un segno di spunta verde. I tre pulsanti sotto la casella di ricerca filtrano l’elenco: l’icona a elenco mostra tutti i campi, l’icona a cerchio solo quelli non ancora presenti nel layout e l’icona a occhio solo quelli nascosti.

<figure><img src="../../../../../.gitbook/assets/layout-builder-fields-tab-it.png" alt="Layout Builder sulla scheda Campi: la casella di ricerca, le icone di filtro Tutti, Inutilizzato e Nascosto, il gruppo Invoice details espanso con il contatore 4/14 e i suoi campi, ciascuno con un segno di spunta verde, e il pannello Proprietà del campo Supplier ID selezionato"><figcaption>Filtra i campi e trascina nell’area di lavoro quelli che ti servono.</figcaption></figure>

Accanto a ogni etichetta l’elenco mostra in grigio il nome tecnico del campo (abbreviato se lungo; passa il mouse sul campo per vederlo per intero). Lo mostra anche il pannello **Proprietà**, e puoi configurare il campo stesso nelle [impostazioni dei campi](../fields/configuring-field-properties-1.md).

**Elementi** contiene i blocchi da trascinare nell’area di lavoro: **Gruppi**, con i gruppi di questo layout, ed **Elementi di forma**. Gli elementi di forma dipendono dalla schermata:

- Layout **Field Validation**: Text, Label, Check Box, Horizontal Separator, Multi Check Box, Table Of Checkboxes, Button, Extracted Tables, Invoice Buttons, Vertex Panel, QR Code Fields e Sub Group.
- Layout **Approval**, **Reject** e **Review**: una tavolozza diversa con PO Tables, Quote Compare Lines, Auto Accounting, Document Approver, Second Approver, Notes e Button.

I nomi degli elementi di forma restano in inglese nel prodotto.

<figure><img src="../../../../../.gitbook/assets/layout-builder-elements-tab-it.png" alt="Layout Builder sulla scheda Elementi con la sezione Gruppi che elenca gli otto gruppi della fattura e la sezione Elementi di forma che elenca dodici elementi da Text a Sub Group"><figcaption>Le tavolozze <strong>Gruppi</strong> ed <strong>Elementi di forma</strong>.</figcaption></figure>

## Inserire e disporre gli elementi

- Trascina un campo da **Campi**, oppure un elemento da **Elementi**, nel gruppo in cui deve comparire. I campi già inseriti hanno un segno di spunta nella scheda **Campi**.
- Trascina un campo all’interno di un gruppo o da un gruppo all’altro per riordinarlo.
- Il pulsante **+** sopra l’area di lavoro crea un gruppo vuoto; il pulsante JSON accanto crea un gruppo a partire da una definizione JSON.
- Nell’intestazione di un gruppo puoi rinominarlo in **Titolo del gruppo**, copiarne il JSON, spostarlo in basso o in alto oppure eliminarlo. Usa la maniglia a destra dell’intestazione per trascinare il gruppo.
- Seleziona un campo nell’area di lavoro per aprirlo nel pannello **Proprietà** a destra. La piccola barra degli strumenti che compare sotto il campo selezionato lo rimuove dal layout.

## Il pannello Proprietà

Il pannello a destra è sempre aperto e segue l’elemento selezionato. Le sue impostazioni sono raggruppate in **Visualizzazione**, **Comportamento**, **Valori ed elenchi** e **Automazione**, più **Bordi e spaziatura** per gruppi e separatori orizzontali e **Tabella** per gli elementi di tabella; vengono mostrate solo le sezioni che si applicano all’elemento selezionato. **Visualizzazione** contiene l’etichetta, il nome del campo e la **Larghezza dell’elemento in percentuale**, che imposti con i valori predefiniti 25, 33, 50, 66, 75 e 100. Per le singole opzioni vedi [Configurare le proprietà di un campo](configuring-field-properties.md).

Le impostazioni di convalida, OCR e corrispondenza appartengono al campo stesso, non al layout: configurale nelle [impostazioni dei campi](../fields/configuring-field-properties-1.md) separate.

## Anteprima e salvataggio

L’area di lavoro mostra il layout come apparirà nel documento. Usa le schede **Layout principale** e **Tabella** per passare dalla pagina a una tabella delle righe; **Documento** apre il documento di esempio accanto all’area di lavoro. Vedi [Usare l’anteprima del modello](using-the-template-preview.md).

Quando hai finito, seleziona **Salva** nell’intestazione (oppure premi **Ctrl+S**). Per la verifica prima del salvataggio, annulla e ripristina, i pulsanti JSON, le impostazioni del layout e, per il builder basato sull’origine, i modelli predefiniti e l’applicazione di un layout alle origini, vedi [Salvare e applicare le modifiche](save-and-apply-changes.md).
