# Gestore dei layout

<figure><img src="../../../../../.gitbook/assets/layout-manager-overview-en.png" alt="Layouts e regole di selezione per il tipo di documento Invoice: le schede Layouts e Selection rules, il chip Document Type, le schede di schermata Field Validation, Approval, Reject e Review, le schede dei layout con il badge Custom e le azioni Edit, Clone e Delete e il pulsante New layout"><figcaption>Il Gestore dei layout per il tipo di documento Invoice (schermata in inglese).</figcaption></figure>

Il **Layout Manager** stabilisce come un tipo di documento appare a chi convalida, approva, rifiuta e rivede i documenti: quali campi e gruppi compaiono sullo schermo, in quale ordine e come si comporta ogni campo. Ogni tipo di documento ha i propri layout.

Il collegamento **Layouts** sulla scheda del tipo di documento apre sempre questa pagina, **Layouts & Selection Rules**. I layout sono disposizioni di campi riutilizzabili, indipendenti dall’origine del documento, e le [regole di selezione](layout-selection-rules.md) decidono quale layout riceve un documento. Se **Manage Layouts** è disattivato per il tipo di documento, la pagina gestisce soltanto i layout, che si aprono nel builder basato sull’origine descritto in [Layout per origine](../../../../setup/document-types/origin-layouts.md).

#### Schermate e tipi di layout

Convalida, approvazione, rifiuto e revisione sono schermate distinte, e ognuna ha i propri layout, le proprie regole e il proprio layout predefinito: una regola di approvazione non modifica mai la schermata di convalida. Cambia schermata con le schede **Field Validation**, **Approval**, **Reject** e **Review**.

#### Schede di layout

Nella scheda **Layouts** ogni layout della schermata selezionata è una scheda. Una scheda mostra il nome del layout, se appartiene alla tua organizzazione (**Custom**) o è quello **System default**, quando è stato modificato l’ultima volta e se una regola di selezione lo prende di mira (**Not targeted by rules** oppure **Target of n rules**). **Edit** apre il layout nel Layout Builder. **Clone** lo copia con un nome scelto da te; il nome proposto è il nome del layout seguito da **(Clone)** e, se il nome è già in uso, riceve un numero, ad esempio **(2)**. **Delete** rimuove un layout personalizzato dopo la tua conferma; un layout a cui una regola di selezione punta ancora non può essere eliminato finché non modifichi o rimuovi la regola. Il layout System default può solo essere visualizzato (**View** al posto di **Edit**) e clonato, non modificato né eliminato. **New layout** chiede un nome e apre il Layout Builder sul nuovo layout vuoto. Dove è possibile un solo layout per tipo (il builder basato sull’origine), DocBits apre il layout esistente e te lo comunica, invece di crearne un secondo. Il filtro sopra le schede alterna tra i layout **All**, **My layouts** e **System**.

#### Il Layout Builder

**Edit** apre il [Layout Builder](navigating-the-layout-manager.md):

* **Struttura**, **Campi** ed **Elementi** a sinistra: il layout come albero, ogni campo del tipo di documento con un contatore dei campi già inseriti, e i gruppi e gli elementi di modulo che puoi trascinare sull’area di lavoro.
* L’**area di lavoro** al centro mostra il layout come lo vede l’utente. **Layout principale** e **Tabella** alternano la pagina e una tabella delle righe, **Documento** apre accanto il documento di esempio.
* Il pannello **Proprietà** a destra segue l’elemento selezionato, con le sue impostazioni raggruppate in **Visualizzazione**, **Comportamento**, **Valori ed elenchi** e **Automazione**. Anche gruppi e separatori orizzontali hanno **Bordi e spaziatura** e gli elementi di tabella hanno una sezione **Tabella**.

**Salva** nell’intestazione memorizza il layout; prima, DocBits verifica che il layout non presenti problemi, come un nome mancante, un campo usato due volte o un gruppo vuoto. Per la verifica, annulla e ripristina, i pulsanti JSON e le impostazioni del layout vedi [Salvare e applicare le modifiche](save-and-apply-changes.md).

#### Quale layout riceve un documento

La scheda **Selection rules** di ogni schermata contiene le regole che scelgono il layout, e la riga **FALLBACK** è il layout predefinito usato quando nessuna regola corrisponde. Le regole vengono verificate ogni volta che un documento viene aperto, quindi una modifica salvata a un layout vale anche per i documenti elaborati in precedenza. Vedi [Regole di selezione del layout](layout-selection-rules.md).

#### Buone pratiche

* Raggruppa i campi correlati e metti in cima a ogni gruppo i campi di cui le persone hanno bisogno per primi.
* Clona il layout standard e modifica la copia invece di partire da zero, in modo che tutti i layout mantengano la stessa struttura di base. Il layout System default può solo essere visualizzato.
* Le impostazioni di obbligatorietà, convalida e OCR appartengono al campo, non al layout; un layout decide soltanto che cosa viene mostrato e dove.
* Dopo una modifica, apri un documento reale di quel tipo e controlla il risultato. I layout per le schermate di convalida, approvazione, rifiuto e revisione sono separati.

#### Pagine correlate

* [Navigare nel Layout Builder](navigating-the-layout-manager.md)
* [Configurare le proprietà dei campi](configuring-field-properties.md)
* [Usare l’anteprima del modello](using-the-template-preview.md)
* [Salvare e applicare le modifiche](save-and-apply-changes.md)
* [Regole di selezione del layout](layout-selection-rules.md)
* [Risoluzione dei problemi](troubleshooting.md)
