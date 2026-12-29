# Impostazioni di Convalida e Punteggio della Partita

**Convalida forzata**, **OCR** e **Punteggio di corrispondenza** stabiliscono quando il valore di un campo richiede l’attenzione di una persona. Sono impostazioni separate e possono essere definite per ogni campo di un tipo di documento.

Apri **Impostazioni → Elaborazione dei documenti → Tipi di Documento**, seleziona **Campi** sulla scheda del tipo di documento e usa **Ricerca per nome** per trovare un campo, ad esempio `invoice_id` (mostrato come **Numero di fattura**). Fai clic su **Salva le impostazioni** dopo ogni modifica.

<figure><img src="../../../../../.gitbook/assets/fields-search-filtered-20261207-it.png" alt="Impostazioni del campo filtrate per invoice_id: una sola riga, Numero di fattura, con le soglie OCR e Punteggio di corrispondenza"><figcaption><p>Convalida forzata, OCR e Punteggio di corrispondenza sono colonne separate nella riga del campo.</p></figcaption></figure>

## Convalida forzata

Quando **Convalida forzata** è attiva, un utente deve confermare il valore del campo nella schermata di validazione. Fino ad allora il campo viene segnalato come «richiede validazione» e il documento non è pronto. Usala per valori in cui un errore costa caro, come importi o coordinate bancarie.

* È distinta da **Obbligatorio**. **Obbligatorio** verifica soltanto che il campo abbia un valore; contrassegnare un campo come obbligatorio non attiva la Convalida forzata.
* La casella è bloccata per i campi **Nascosti**; attivando **Nascosto** si disattiva anche la Convalida forzata.
* Non crea una regola di confronto né un’espressione regolare. I controlli personalizzati si configurano separatamente, vedi [Regole di validazione personalizzate](../custom-validation-rules.md).

## Soglia OCR

Il valore **OCR** è l’affidabilità minima di riconoscimento (da 0 a 100) richiesta a un valore. Se l’affidabilità di un valore estratto è inferiore e nessuno ha ancora confermato il campo, DocBits segna il campo con un messaggio di «bassa affidabilità», in modo che un utente lo controlli.

## Soglia del punteggio di corrispondenza

Il valore **Punteggio di corrispondenza** è il punteggio minimo di corrispondenza (da 0 a 100) richiesto a un valore. Se il punteggio di un valore estratto è inferiore e nessuno ha ancora confermato il campo, DocBits segna il campo con un messaggio di «punteggio di corrispondenza basso».

## Valori predefiniti e valori per campo

* Ogni riga di campo ha propri valori **OCR** e **PUNTEGGIO DI CORRISPONDENZA**, impostato a 50 se non modificato. I cursori in alto scrivono il loro valore in tutte le righe contemporaneamente e sostituiscono i valori per campo.
* Un valore in una riga di campo vale solo per quel campo; non esiste ereditarietà dai cursori.
* Una soglia più alta produce più avvisi e più controlli manuali; una soglia più bassa ne produce meno. Parti dai valori predefiniti e modifica una soglia solo per i campi che causano regolarmente valori errati o avvisi superflui.
* **Ripristinare le impostazioni predefinite** reimposta tutte le impostazioni dei campi del tipo di documento (non solo le soglie), subito e senza conferma. Usalo solo se vuoi scartare tutte le tue impostazioni.

Un campo viene controllato in quest’ordine: **Obbligatorio** (valore mancante), poi **Convalida forzata**, poi le soglie OCR e Punteggio di corrispondenza.

Per le altre colonne vedi [Campi](README.md) e [Configurazione delle proprietà dei campi](configuring-field-properties-1.md).

**Quando è affidabile una corrispondenza?** · [Diagnosi](../../../../../practice/50-cases.md#set-6)
