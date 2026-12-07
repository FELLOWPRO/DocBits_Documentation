# Configurare le proprietà di un campo

Il **Layout Builder** controlla come un campo appare in un layout di documento: la sua etichetta, la sua larghezza e il suo comportamento mentre qualcuno modifica un documento. È distinto dalle [impostazioni dei campi](../fields/configuring-field-properties-1.md) del tipo di documento, dove si configurano valori obbligatori, convalida, OCR e corrispondenza.

Il pannello **Proprietà** a destra del builder è sempre aperto e segue ciò che selezioni: puoi quindi scorrere il layout e regolare un campo dopo l’altro senza lasciare la schermata.

## Selezionare il campo da modificare

1. Vai a **Impostazioni → Tipi di Documento** e seleziona **Layout** sulla scheda di un tipo di documento.
2. Seleziona **Modifica** sul layout che vuoi cambiare. Il Layout Builder si apre sulla scheda **Campi**.
3. Seleziona il campo nell’area di lavoro oppure una riga nella scheda **Struttura** o **Campi**. Il campo viene evidenziato nell’area di lavoro e il pannello **Proprietà** lo mostra: l’etichetta e, subito sotto il titolo, il nome tecnico del campo con un’icona di copia.

<figure><img src="../../../../../.gitbook/assets/layout-builder-field-properties-en-20261102.png" alt="Layout Builder con il campo Invoice number selezionato nell’area di lavoro Invoice; il pannello Proprietà a destra mostra l’etichetta Invoice number, il nome tecnico invoice_id con un’icona di copia e la sezione Visualizzazione con Larghezza dell’elemento in percentuale 50 e i valori predefiniti 25, 33, 50, 66, 75 e 100"><figcaption><p>Il pannello Proprietà mostra il campo selezionato, qui <strong>Invoice number</strong> con il nome tecnico <code>invoice_id</code> (schermata in inglese).</p></figcaption></figure>

Leggi il nome tecnico del campo prima di modificare un’opzione. Due campi possono avere la stessa etichetta, ad esempio due campi chiamati **Delivery date**, e solo il nome tecnico li distingue.

## Le sezioni del pannello Proprietà

Il pannello raggruppa le sue opzioni in sezioni comprimibili. Vengono mostrate solo le sezioni che si applicano all’elemento selezionato: un elemento di testo, ad esempio, non ha la sezione **Comportamento**. Seleziona il titolo di una sezione per aprirla o chiuderla.

<figure><img src="../../../../../.gitbook/assets/layout-builder-properties-display-en-20261102.png" alt="Pannello Proprietà del campo Invoice number con la sezione Visualizzazione aperta (Etichetta, Nome campo, Etichetta di visualizzazione a sinistra, Larghezza dell’elemento in percentuale con i valori da 25 a 100 ed È una textarea) e la sezione Comportamento aperta (Solo lettura, Nascosto e Indice delle schede)"><figcaption><p><strong>Visualizzazione</strong> e <strong>Comportamento</strong> del campo selezionato (schermata in inglese).</p></figcaption></figure>

| Sezione | Opzioni | Che cosa modifica |
| --- | --- | --- |
| **Visualizzazione** | **Etichetta**, **Nome campo**, **Etichetta di visualizzazione a sinistra**, **Larghezza dell’elemento in percentuale**, **È una textarea** | Il testo mostrato per il campo, il nome con cui l’app lo memorizza, la posizione dell’etichetta, la larghezza all’interno della sua riga e se il campo di input occupa più righe. |
| **Comportamento** | **Solo lettura**, **Nascosto**, **Indice delle schede** | Se il campo può essere modificato, se è nascosto in questo layout e la sua posizione quando ci si sposta nel modulo con il tasto Tab. |
| **Valori ed elenchi** | **Selezionare il tipo di modello AI**, **Selezionare un elenco di valori**, **Lunghezza del campo**, **Parole chiave vietate** | Quale modello AI e quale elenco di valori il campo può usare, il numero massimo di caratteri e le parole che il campo non deve accettare. |
| **Automazione** | **Eseguire il flusso di lavoro sulla modifica**, **Eseguire lo script su Change** | Avviano un flusso di lavoro o uno script non appena cambia il valore del campo. Configura prima il flusso di lavoro o lo script. |

**Larghezza dell’elemento in percentuale** accetta un numero; i valori predefiniti **25**, **33**, **50**, **66**, **75** e **100** accanto al campo lo impostano con un clic. Un campo a **50** riempie metà della sua riga; due campi a **50** stanno affiancati.

<figure><img src="../../../../../.gitbook/assets/layout-builder-properties-values-automation-en-20261102.png" alt="Pannello Proprietà scorso fino alle sezioni Comportamento, Valori ed elenchi e Automazione: Solo lettura, Nascosto e Indice delle schede, poi Selezionare il tipo di modello AI, Selezionare un elenco di valori, Lunghezza del campo e Parole chiave vietate, poi Eseguire il flusso di lavoro sulla modifica ed Eseguire lo script su Change"><figcaption><p><strong>Valori ed elenchi</strong> e <strong>Automazione</strong> per lo stesso campo (schermata in inglese).</p></figcaption></figure>

**Parole chiave vietate** accetta un elenco separato da virgole, ad esempio `_, *`. **Lunghezza del campo** limita il numero di caratteri che il campo accetta.

### Opzioni che dipendono dall’elemento

Alcune opzioni compaiono solo per determinati elementi:

| Elemento | Opzione | Che cosa fa |
| --- | --- | --- |
| Campo con **Etichetta di visualizzazione a sinistra** attiva | **Larghezza dell’etichetta in percentuale** | Quota della riga occupata dall’etichetta, da 3 a 100. |
| Campo di testo | **Applicare l’elenco dei valori** (dopo aver selezionato un elenco di valori) | Vengono accettati solo valori dell’elenco selezionato. |
| Check Box | **Field group**, **Soglia di campo** | Gruppo e soglia a cui appartiene la casella di controllo. |
| Button | **Seleziona il tipo di pulsante** | Che cosa fa il pulsante. I pulsanti nei layout di approvazione hanno anche **Seleziona aspetto del pulsante**. |
| Pulsante Save and go back to Dashboard | **Enforce validation** | Convalida il documento prima che il pulsante lo salvi. |
| Horizontal Separator | **Color**, **Size** | Colore e spessore (da 1 a 10) della linea. |
| Extracted Tables | **Prefisso dell’intestazione di colonna** | Testo anteposto alle intestazioni di colonna. |
| Gruppo | **È un gruppo appiccicoso**, **Is Hidden Group**, scorciatoia del gruppo | Un gruppo appiccicoso viene contrassegnato come area fissa della schermata di convalida. Un gruppo nascosto viene escluso, vedi sotto. Con la scorciatoia definisci una combinazione di tasti per il gruppo; se è già in uso, il builder lo segnala e **Shift+K** mostra le scorciatoie esistenti. |
| Gruppo | **Bordi e spaziatura**: **Bordo destro attivo**, **Bordo inferiore attivo** | Quali bordi del gruppo vengono disegnati. |
| Horizontal Separator | **Bordi e spaziatura**: **Spazio dall’alto**, **Spazio dal basso** | Lo spazio sopra e sotto la linea. |
| Table Of Checkboxes, Extracted Table | Sezione **Tabella** | Impostazioni della tabella, della riga o della colonna selezionata. |
| Button | **Translation Key** | Traduzione dell’etichetta, vedi [Layout Builder](../../../../setup/document-types/layout-builder.md). |

Se un campo è contrassegnato come nascosto nelle [impostazioni dei campi](../fields/configuring-field-properties-1.md), gli utenti non lo vedono anche se fa parte del layout; il pannello **Proprietà** lo segnala e offre un pulsante **Rendere visibile**.

## Nascondere un gruppo

Un intero gruppo, ad esempio **Invoice Details**, può essere nascosto nella schermata di convalida. Seleziona il gruppo nell’area di lavoro o nella scheda **Struttura** e attiva **Is Hidden Group** nel pannello **Proprietà**. I nuovi gruppi partono visibili.

Un gruppo nascosto viene escluso solo dalla schermata di convalida. I suoi campi mantengono i valori e vengono comunque convalidati ed esportati.

Per nascondere o mostrare un gruppo per singolo documento, usa invece la funzione di script [`set_group_is_hidden()`](../script/scripting-in-docbits/field-functions.md#set_group_is_hidden). Un’impostazione dello script prevale sull’interruttore per quel documento: uno script può mostrare un gruppo che il layout nasconde, oppure nascondere un gruppo che il layout mostra.

## Salvare la modifica

Ogni modifica compare subito nell’area di lavoro e resta non salvata finché non selezioni **Salva** nell’intestazione del builder. Per le altre azioni dell’intestazione, compresa la generazione dei modelli e i modelli predefiniti, vedi [Salvare e applicare le modifiche](save-and-apply-changes.md).

Convalida, OCR, corrispondenza e valori obbligatori non fanno parte di questo pannello. Configurali nelle impostazioni dei campi del tipo di documento, descritte in [Configurazione delle proprietà dei campi](../fields/configuring-field-properties-1.md). Per una panoramica dell’intera schermata vedi [Navigare nel Layout Builder](navigating-the-layout-manager.md).

I nomi tecnici dei campi e i nomi delle origini configurate non vengono tradotti automaticamente. Salva solo le modifiche previste e prova la schermata di convalida risultante con documenti rappresentativi. Per le soglie di convalida e di riconoscimento del tipo di documento vedi [Impostazioni di convalida e punteggio di corrispondenza](../fields/setting-validation-and-match-score.md).
