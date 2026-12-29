# Configurare le proprietà di un campo

Il **Layout Builder** controlla come un campo appare in un layout di documento: la sua etichetta, la sua larghezza e il suo comportamento mentre qualcuno modifica un documento. È distinto dalle [impostazioni dei campi](../fields/configuring-field-properties-1.md) del tipo di documento, dove si configurano valori obbligatori, convalida, OCR e corrispondenza.

Il pannello **Properties** a destra del builder è sempre aperto e segue ciò che selezioni: puoi quindi scorrere il layout e regolare un campo dopo l’altro senza lasciare la schermata.

## Selezionare il campo da modificare

1. Vai a **Settings → Document Types** e seleziona **Layouts** sulla scheda di un tipo di documento.
2. Seleziona **Edit** sul layout che vuoi cambiare. Il Layout Builder si apre sulla scheda **Fields**.
3. Seleziona il campo nell’area di lavoro oppure una riga nella scheda **Structure** o **Fields**. Il campo viene evidenziato nell’area di lavoro e il pannello **Properties** lo mostra: l’etichetta e, subito sotto il titolo, il nome tecnico del campo con un’icona di copia.

<figure><img src="../../../../../.gitbook/assets/layout-builder-field-properties-en-20261102.png" alt="Layout Builder with the Invoice number field selected on the Invoice canvas; the Properties panel on the right shows the label Invoice number, the technical name invoice_id with a copy icon and the Display section with Element Width in Percentage 50 and the presets 25, 33, 50, 66, 75 and 100"><figcaption><p>Il pannello Proprietà mostra il campo selezionato, qui <strong>Invoice number</strong> con il nome tecnico <code>invoice_id</code> (schermata in inglese).</p></figcaption></figure>

Leggi il nome tecnico del campo prima di modificare un’opzione. Due campi possono avere la stessa etichetta, ad esempio due campi chiamati **Delivery date**, e solo il nome tecnico li distingue.

## Le sezioni del pannello Proprietà

Il pannello raggruppa le sue opzioni in sezioni comprimibili. Vengono mostrate solo le sezioni che si applicano all’elemento selezionato: un elemento di testo, ad esempio, non ha la sezione **Behaviour**. Seleziona il titolo di una sezione per aprirla o chiuderla.

<figure><img src="../../../../../.gitbook/assets/layout-builder-properties-display-en-20261102.png" alt="Properties panel of the Invoice number field with the Display section open showing Label, Field Name, Display Label On Left, Element Width in Percentage with the presets 25 to 100 and Is Textarea, and the Behaviour section open showing Readonly, Hidden and Tab index"><figcaption><p><strong>Visualizzazione</strong> e <strong>Comportamento</strong> del campo selezionato (schermata in inglese).</p></figcaption></figure>

| Sezione | Opzioni | Che cosa modifica |
| --- | --- | --- |
| **Display** | **Label**, **Field Name**, **Display Label On Left**, **Element Width in Percentage**, **Is Textarea** | Il testo mostrato per il campo, il nome con cui l’app lo memorizza, la posizione dell’etichetta, la larghezza all’interno della sua riga e se il campo di input occupa più righe. |
| **Behaviour** | **Readonly**, **Hidden**, **Tab index** | Se il campo può essere modificato, se è nascosto in questo layout e la sua posizione quando ci si sposta nel modulo con il tasto Tab. |
| **Values & lists** | **Select AI modeltype**, **Select list of values**, **Field length**, **Banned keywords** | Quale modello AI e quale elenco di valori il campo può usare, il numero massimo di caratteri e le parole che il campo non deve accettare. |
| **Automation** | **Run workflow on change**, **Run script on Change** | Avviano un flusso di lavoro o uno script non appena cambia il valore del campo. Configura prima il flusso di lavoro o lo script. |

**Element Width in Percentage** accetta un numero; i valori predefiniti **25**, **33**, **50**, **66**, **75** e **100** accanto al campo lo impostano con un clic. Un campo a **50** riempie metà della sua riga; due campi a **50** stanno affiancati.

<figure><img src="../../../../../.gitbook/assets/layout-builder-properties-values-automation-en-20261102.png" alt="Properties panel scrolled to the Behaviour, Values & lists and Automation sections: Readonly, Hidden and Tab index, then Select AI modeltype, Select list of values, Field length and Banned keywords, then Run workflow on change and Run script on Change"><figcaption><p><strong>Valori ed elenchi</strong> e <strong>Automazione</strong> per lo stesso campo (schermata in inglese).</p></figcaption></figure>

**Banned keywords** accetta un elenco separato da virgole, ad esempio `_, *`. **Field length** limita il numero di caratteri che il campo accetta.

### Opzioni che dipendono dall’elemento

Alcune opzioni compaiono solo per determinati elementi:

| Elemento | Opzione | Che cosa fa |
| --- | --- | --- |
| Campo con **Display Label On Left** attiva | **Label Width in Percentage** | Quota della riga occupata dall’etichetta, da 3 a 100. |
| Campo di testo | **Enforce list of values** (dopo aver selezionato un elenco di valori) | Vengono accettati solo valori dell’elenco selezionato. |
| Check Box | **Field group**, **Field threshold** | Gruppo e soglia a cui appartiene la casella di controllo. |
| Button | **Select Button Type** | Che cosa fa il pulsante. I pulsanti nei layout di approvazione hanno anche **Select Button Appearance**. |
| Pulsante Save and go back to Dashboard | **Enforce validation** | Convalida il documento prima che il pulsante lo salvi. |
| Horizontal Separator | **Color**, **Size** | Colore e spessore (da 1 a 10) della linea. |
| Extracted Tables | **Column Header Prefix** | Testo anteposto alle intestazioni di colonna. |
| Gruppo | **Is Sticky Group**, **Is Hidden Group**, scorciatoia del gruppo | Un gruppo appiccicoso viene contrassegnato come area fissa della schermata di convalida. Un gruppo nascosto viene escluso, vedi sotto. Con la scorciatoia definisci una combinazione di tasti per il gruppo; se è già in uso, il builder lo segnala e **Shift+K** mostra le scorciatoie esistenti. |
| Gruppo | **Borders & spacing**: **Active Right Border**, **Active Bottom Border** | Quali bordi del gruppo vengono disegnati. |
| Horizontal Separator | **Borders & spacing**: **Space From Top**, **Space From Bottom** | Lo spazio sopra e sotto la linea. |
| Table Of Checkboxes, Extracted Table | Sezione **Table** | Impostazioni della tabella, della riga o della colonna selezionata. |
| Button | **Translation Key** | Traduzione dell’etichetta, vedi [Layout Builder](../../../../setup/document-types/layout-builder.md). |

Se un campo è contrassegnato come nascosto nelle [impostazioni dei campi](../fields/configuring-field-properties-1.md), gli utenti non lo vedono anche se fa parte del layout; il pannello **Properties** lo segnala e offre un pulsante **Make visible**.

## Nascondere un gruppo

Un intero gruppo, ad esempio **Invoice Details**, può essere nascosto nella schermata di convalida. Seleziona il gruppo nell’area di lavoro o nella scheda **Structure** e attiva **Is Hidden Group** nel pannello **Properties**. I nuovi gruppi partono visibili.

Un gruppo nascosto viene escluso solo dalla schermata di convalida. I suoi campi mantengono i valori e vengono comunque convalidati ed esportati.

Per nascondere o mostrare un gruppo per singolo documento, usa invece la funzione di script [`set_group_is_hidden()`](../script/scripting-in-docbits/field-functions.md#set_group_is_hidden). Un’impostazione dello script prevale sull’interruttore per quel documento: uno script può mostrare un gruppo che il layout nasconde, oppure nascondere un gruppo che il layout mostra.

## Salvare la modifica

Ogni modifica compare subito nell’area di lavoro e resta non salvata finché non selezioni **Save** nell’intestazione del builder. Per le altre azioni dell’intestazione, compresa la generazione dei modelli e i modelli predefiniti, vedi [Salvare e applicare le modifiche](save-and-apply-changes.md).

Convalida, OCR, corrispondenza e valori obbligatori non fanno parte di questo pannello. Configurali nelle impostazioni dei campi del tipo di documento, descritte in [Configurazione delle proprietà dei campi](../fields/configuring-field-properties-1.md). Per una panoramica dell’intera schermata vedi [Navigare nel Layout Builder](navigating-the-layout-manager.md).

I nomi tecnici dei campi e i nomi delle origini configurate non vengono tradotti automaticamente. Salva solo le modifiche previste e prova la schermata di convalida risultante con documenti rappresentativi. Per le soglie di convalida e di riconoscimento del tipo di documento vedi [Impostazioni di convalida e punteggio di corrispondenza](../fields/setting-validation-and-match-score.md).
