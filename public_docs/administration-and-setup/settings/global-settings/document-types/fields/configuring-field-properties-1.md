# Configurazione delle proprietà dei campi

Apri **Impostazioni → Elaborazione dei documenti → Tipi di Documento** e seleziona **Campi** sulla scheda del tipo di documento. Le immagini mostrano i campi della Fattura nell’interfaccia italiana; gli identificatori tecnici come `invoice_id` restano invariati. Una modifica vale solo per questo tipo di documento.

<figure><img src="../../../../../.gitbook/assets/s150-dbdc155-field-properties-overview-it.png" alt="Proprietà dei campi: obbligatorio, sola lettura, nascosto e convalida forzata. L’etichetta Punteggio della partita indica Match Score. L’etichetta CONVALIDA DELLA FORZA indica la convalida forzata."><figcaption><p>Proprietà dei campi: obbligatorio, sola lettura, nascosto e convalida forzata. L’etichetta Punteggio della partita indica Match Score. L’etichetta CONVALIDA DELLA FORZA indica la convalida forzata.</p></figcaption></figure>

## Trovare un campo e modificarne le proprietà

1. In **Ricerca per nome** inserisci il nome o l’etichetta del campo. Questo filtra l’elenco, ma non modifica il campo.
2. Trova la riga del campo. Ad esempio, **Numero di fattura** ha il nome tecnico `invoice_id`.
3. Regola i controlli di quella riga, quindi seleziona **Salva le impostazioni**. Lo stesso pulsante di salvataggio è disponibile sopra e sotto la tabella.

<figure><img src="../../../../../.gitbook/assets/s150-dbdc155-field-properties-filtered-it.png" alt="Campi filtrati per invoice_id con soglie OCR e Match Score. L’etichetta Punteggio della partita indica Match Score. L’etichetta CONVALIDA DELLA FORZA indica la convalida forzata."><figcaption><p>Campi filtrati per invoice_id con soglie OCR e Match Score. L’etichetta Punteggio della partita indica Match Score. L’etichetta CONVALIDA DELLA FORZA indica la convalida forzata.</p></figcaption></figure>

| Controllo | A cosa serve |
| --- | --- |
| **Obbligatorio** | Contrassegna le informazioni che devono essere presenti per la convalida. Dopo aver modificato questa impostazione, controlla il risultato della convalida del documento. |
| **Solo lettura** | Mostra un campo senza consentire agli utenti di modificarne il valore. Non blocca le altre caselle della riga. |
| **Nascosto** | Mantiene il campo fuori dalla normale visualizzazione del documento. Attivandolo si disattivano anche **Obbligatorio** e **Convalida forzata** e le due caselle vengono bloccate. |
| **Convalida forzata** | Richiede un controllo esplicito del campo. Non crea regole di confronto né espressioni regolari; configura separatamente le regole di validazione personalizzate. |
| **Counts as correction** | Se disattivato, la modifica del valore di questo campo non viene conteggiata come correzione manuale nel tasso touchless. |
| **Utilizzare l’IA** | **Predefinito** mantiene il comportamento integrato del campo, **Sì** richiede l’estrazione con IA per questo campo e **No** la disattiva, in modo che il campo non venga compilato dall’IA. La riga indica se l’estrazione è richiesta. |
| **OCR** | Inserisci la soglia di affidabilità OCR del campo. È un numero, non un interruttore on/off né un’impostazione della lingua. Una nuova riga parte da 50. |
| **Punteggio di corrispondenza** | Inserisci la soglia di corrispondenza del campo. È un numero, non un interruttore on/off. Una nuova riga parte da 50. |

I cursori **OCR** e **Punteggio di corrispondenza** in **Impostazioni di riconoscimento** applicano il proprio valore a ogni riga dell’elenco dei campi, sostituendo qualsiasi valore per campo. Le caselle di controllo direttamente sotto i titoli delle colonne applicano **Obbligatorio**, **Solo lettura**, **Nascosto** o **Convalida forzata** all’intero elenco. Controlla le righe interessate prima di selezionare **Salva le impostazioni**.

{% hint style="warning" %}
**Ripristinare le impostazioni predefinite** reimposta subito tutte le impostazioni dei campi del tipo di documento (Obbligatorio, Solo lettura, Nascosto, Convalida forzata, soglie, nomi visualizzati, Utilizzare l’IA e Counts as correction), senza conferma e senza **Salva le impostazioni**. I campi e i gruppi che hai creato vengono mantenuti. Usalo solo se intendi sostituire tutte le tue modifiche.
{% endhint %}

## Combinare le proprietà

**Nascosto** e **Obbligatorio** si escludono a vicenda: attivando **Nascosto** si disattivano **Obbligatorio** e **Convalida forzata** per la riga. **Solo lettura** può essere combinato con **Obbligatorio**; assicurati che un campo di questo tipo venga compilato dall’estrazione o da uno script, altrimenti gli utenti non possono completare il documento.

## Altri controlli in questa vista

- **Creare un nuovo gruppo** e **Creare un campo** aggiungono un gruppo o un campo. Vedi [Aggiungere e modificare i campi](adding-and-editing-fields.md).
- **Impostazioni dei dati master** apre la [configurazione dei dati anagrafici](master-data-settings.md).
- Le caselle di controllo all’estrema sinistra selezionano i campi. Il menu adiacente offre **Riassegnare il gruppo di campo** per i campi selezionati.
- L’icona **info** mostra le informazioni sul campo. L’icona del cestino elimina un campo creato da te dopo una conferma ed è bloccata per i campi standard. L’icona di traduzione apre **Aggiorna la chiave di traduzione** per l’etichetta del campo.
- Per un sottotipo, la pagina ha una seconda scheda che porta il nome del tipo di documento principale e termina con **Fields (ReadOnly)**, che mostra i campi del tipo di documento principale.

Per maggiori informazioni su convalida e corrispondenza, vedi [Impostazioni di convalida e punteggio di corrispondenza](setting-validation-and-match-score.md).
