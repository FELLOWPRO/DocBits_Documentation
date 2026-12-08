# Salvare e applicare le modifiche

Le modifiche apportate nel Layout Builder non hanno effetto finché non vengono salvate. Il salvataggio memorizza il layout per il tipo di documento, in modo che i nuovi documenti lo utilizzino.

## Salvare le modifiche

Dopo aver modificato il layout, seleziona **Salva** nell’intestazione in alto a destra, oppure premi **Ctrl+S** (**Cmd+S** su Mac).

<figure><img src="../../../../../.gitbook/assets/layout-builder-header-saved-20261207-it.png" alt="Intestazione del Layout Builder con il nome del layout, Tipo di documento e Tipo di layout a sinistra e le icone delle azioni sul layout con il pulsante Salva disattivato a destra"><figcaption><p>Il pulsante <strong>Salva</strong> si trova in alto a destra nel Layout Builder. Finché il layout non è stato modificato è disattivato.</p></figcaption></figure>

Mentre lavori, l’intestazione mostra lo stato delle modifiche:

- **Salva** è disattivato (grigio) finché il layout non è stato modificato: non c’è nulla da memorizzare.
- **Modifiche non salvate** compare non appena modifichi il layout, anche solo rinominandolo. **Salva** è allora disponibile.

<figure><img src="../../../../../.gitbook/assets/layout-builder-header-unsaved-20261207-it.png" alt="Intestazione del Layout Builder con l’indicazione Modifiche non salvate accanto alle icone delle azioni e il pulsante Salva attivo"><figcaption><p>L’indicazione <strong>Modifiche non salvate</strong> compare finché il layout non è stato salvato.</p></figcaption></figure>

Dopo un salvataggio riuscito, l’indicazione viene sostituita dall’orario dell’ultimo salvataggio.

Un layout **System default** non può essere modificato. La sua intestazione mostra «This is a system default layout and cannot be edited.» e non ha il pulsante **Salva**. [Clona](README.md) il layout nella scheda **Layouts** e modifica la copia.

### La verifica prima del salvataggio

Prima che un layout venga memorizzato, DocBits lo verifica. Se qualcosa non va, una finestra di dialogo elenca ogni problema e, selezionando una voce, si passa all’elemento nell’area di lavoro:

- il layout **non ha un nome** (ogni layout ne ha bisogno: rinominalo con la matita accanto al nome),
- un **campo è usato due volte** nel layout,
- un **gruppo è vuoto**,
- un campo del layout **non esiste più** nelle [impostazioni dei campi](../fields/configuring-field-properties-1.md) del tipo di documento, ad esempio perché è stato rinominato.

Per l’ultimo caso la finestra offre **Remove missing fields** e **Remove missing fields (and save)**. Entrambe tolgono dal layout gli elementi interessati; puoi poi inserire di nuovo il campo con il suo nuovo nome. Correggi gli altri problemi nell’area di lavoro e seleziona di nuovo **Salva**. Anche i layout con un nome di campo usato due volte vengono rifiutati, con un messaggio che indica il campo.

### Uscire con modifiche non salvate

Se esci dal Layout Builder con modifiche non salvate, DocBits chiede **Scartare le modifiche?**. Seleziona **Annulla** per restare e salvare, oppure **OK** per uscire senza salvare. La stessa domanda compare quando cambi il tipo di documento, il tipo di layout o, nel builder basato sull’origine, l’origine. Se chiudi la scheda del browser, ti avvisa il browser stesso.

<figure><img src="../../../../../.gitbook/assets/layout-builder-save-leave-prompt-it.png" alt="Finestra di dialogo che chiede di confermare l’uscita dal Layout Builder con modifiche non salvate"><figcaption>Conferma mostrata quando si esce con modifiche non salvate.</figcaption></figure>

## Altre azioni dell’intestazione

Le altre azioni sul layout sono pulsanti a icona separati accanto a **Salva**; passa il mouse su un’icona per vederne il nome:

- **Disfare** e **Rifare**: tornano indietro e avanti tra le tue modifiche nel builder. **Ctrl+Z** disfa, **Ctrl+Shift+Z** (oppure **Ctrl+Y**) rifà; su Mac usa **Cmd** al posto di **Ctrl**. All’interno di un campo di testo vale l’annullamento del browser.
- **Modifica JSON** (su un layout in sola lettura: **View JSON**): mostra o modifica la definizione grezza del layout in formato JSON. Usala solo se conosci il formato del layout.
- **Copiare JSON**: copia la definizione del layout negli appunti.
- **Impostazioni di layout**: apre le impostazioni generali del layout, vedi sotto.
- **Generazione automatica del modello**: crea un layout automaticamente a partire dai campi del tipo di documento. Disponibile solo nei layout Field Validation.
- **Apply Default layout to Origins** e **Use default template**: compaiono solo quando **Manage Layouts** è disattivato per il tipo di documento (il builder basato sull’origine, vedi [Layout per origine](../../../../setup/document-types/origin-layouts.md)). **Apply Default layout to Origins** copia il layout predefinito nei layout delle origini che selezioni; **Use default template** riporta il layout corrente a quello predefinito dopo la tua conferma. Entrambe sostituiscono la disposizione che vedi: controlla prima il tipo di documento e il layout, oppure clona prima il layout.

{% hint style="warning" %}
**Generazione automatica del modello** e **Use default template** sostituiscono la disposizione nel builder. Controlla il risultato prima di selezionare **Salva**.
{% endhint %}


### Impostazioni di layout

**Impostazioni di layout** apre una piccola finestra con caselle di controllo per l’intero layout:

- **Mostra indice schede**: mostra il numero dell’indice di tabulazione sui campi nel builder, così puoi controllare l’ordine di tabulazione. È un aiuto visivo per la modifica.
- **Genera automaticamente l’indice delle schede**: gli indici di tabulazione vengono assegnati automaticamente ai campi di input, in ordine sequenziale.
- **Disattivare l’estrazione**: nasconde il riquadro grigio di conferma dell’estrazione nella schermata di convalida dei campi.
- **Tempo di convalida del contatore**: mostra un contatore del tempo impiegato nella vista di convalida.

<figure><img src="../../../../../.gitbook/assets/layout-builder-settings-dialog-20261207-it.png" alt="Finestra Impostazioni di layout con le quattro caselle Mostra indice schede, Genera automaticamente l’indice delle schede, Disattivare l’estrazione e Tempo di convalida del contatore"><figcaption><p>La finestra <strong>Impostazioni di layout</strong>.</p></figcaption></figure>

Ricorda di selezionare **Salva** dopo aver cambiato un’impostazione.

## Applicare le modifiche

Un layout non viene copiato su un documento. DocBits sceglie il layout di un documento ogni volta che il documento viene aperto, e di nuovo dopo il salvataggio, verificando le [regole di selezione](layout-selection-rules.md) rispetto ai valori correnti del documento:

- Una volta salvato, il layout aggiornato viene usato da ogni documento a cui le regole lo assegnano, sia nuovo sia già elaborato.
- Per cambiare quale layout riceve un documento, modifica le regole di selezione, non il layout.

## Testare le modifiche

Dopo il salvataggio, apri un documento di quel tipo di documento e verifica che i campi e i gruppi compaiano come previsto. Se manca qualcosa, torna nel Layout Builder, correggi il layout e salva di nuovo.
