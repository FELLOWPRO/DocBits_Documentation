# Gestore dei layout

<figure><img src="../../../../../.gitbook/assets/layout-manager-overview-en.png" alt="Layouts and Selection Rules for the Invoice document type: the Layouts and Selection rules tabs with their counts, the Document Type chip, the Field Validation, Approval, Reject and Review screen tabs, the layout cards with their Custom badge and Edit, Clone and Delete actions, and the New layout button"><figcaption>Il Gestore dei layout per il tipo di documento Invoice.</figcaption></figure>

Il **Layout Manager** stabilisce come un tipo di documento appare a chi convalida, approva, rifiuta e rivede i documenti: quali campi e gruppi compaiono sullo schermo, in quale ordine e come si comporta ogni campo. Ogni tipo di documento ha i propri layout.

La pagina si apre come **Layouts & Selection Rules**: i layout sono disposizioni di campi riutilizzabili, indipendenti dall’origine del documento, e le regole decidono quale layout riceve un documento.

#### Schermate e tipi di layout

Convalida, approvazione, rifiuto e revisione sono schermate distinte, e ognuna ha i propri layout, le proprie regole e il proprio layout predefinito: una regola di approvazione non modifica mai la schermata di convalida. Cambia schermata con le schede **Field Validation**, **Approval**, **Reject** e **Review**.

#### Schede di layout

Nella scheda **Layouts** ogni layout della schermata selezionata è una scheda. Una scheda mostra il nome del layout, se appartiene alla tua organizzazione (**Custom**) o è quello **System default**, quando è stato modificato l’ultima volta e se una regola di selezione lo prende di mira. **Edit** apre il layout nel Layout Builder, **Clone** lo copia con un nome scelto da te e **Delete** lo rimuove: il layout **System default** può solo essere visualizzato, non modificato né eliminato. **New layout** chiede un nome e apre il Layout Builder sul nuovo layout vuoto. Il filtro sopra le schede alterna tra **All**, **My layouts** e i layout **System**.

#### Il Layout Builder

**Edit** apre il [Layout Builder](navigating-the-layout-manager.md):

* **Structure**, **Fields** e **Elements** a sinistra: il layout come albero, ogni campo del tipo di documento con un contatore dei campi già inseriti, e i gruppi e gli elementi di modulo che puoi trascinare sull’area di lavoro.
* L’**area di lavoro** al centro mostra il layout come lo vede l’utente. **Main layout** e **Table** alternano la pagina e una tabella delle righe, **Document** apre accanto il documento di esempio.
* Il pannello **Properties** a destra segue l’elemento selezionato, con le sue impostazioni raggruppate in **Display**, **Behaviour**, **Values & lists** e **Automation**. Anche gruppi e separatori orizzontali hanno **Borders & spacing**.

**Save** nell’intestazione memorizza il layout. Per le altre azioni dell’intestazione vedi [Salvare e applicare le modifiche](save-and-apply-changes.md).

#### Quale layout riceve un documento

La scheda **Selection rules** di ogni schermata contiene le regole che scelgono il layout, e la riga **FALLBACK** è il layout predefinito usato quando nessuna regola corrisponde. Vedi [Regole di selezione del layout](layout-selection-rules.md).

#### Pagine correlate

* [Scopo e utilizzo](purpose-and-use.md)
* [Navigare nel Layout Builder](navigating-the-layout-manager.md)
* [Configurare le proprietà dei campi](configuring-field-properties.md)
* [Usare l’anteprima del modello](using-the-template-preview.md)
* [Salvare e applicare le modifiche](save-and-apply-changes.md)
* [Regole di selezione del layout](layout-selection-rules.md)
* [Buone pratiche](best-practices.md)
* [Risoluzione dei problemi](troubleshooting.md)
