# Test degli script

Uno script modifica automaticamente i dati dei documenti. Uno script difettoso può scrivere valori errati in ogni documento di un tipo di documento, quindi testa ogni script prima che venga eseguito su documenti reali. Questo è particolarmente importante negli ambienti dei clienti come sandbox, demo e produzione.

L'editor degli script non ha un pulsante **Test**. Si testa uno script elaborando documenti reali o di prova, come descritto di seguito.

## Come testare uno script

1. **Lavora prima in un'organizzazione di test o in un ambiente di sviluppo.** Non provare un nuovo script in produzione.
2. **Mantieni lo script inattivo durante il test.** Crea lo script o una bozza della versione modificata e lascialo inattivo, oppure disattivalo. Vedi [Attivare e gestire gli script](script-activation-and-management.md): una versione pubblicata è di sola lettura, quindi le modifiche si fanno in una bozza che viene resa attiva solo quando è pronta.
3. **Scegli documenti rappresentativi.** Includi un documento normale, documenti con valori mancanti e un documento con valori insoliti come altre valute o date.
4. **Attiva lo script ed elabora i documenti.** Caricali oppure riavvia documenti di prova esistenti, così che lo script venga eseguito al suo trigger.
5. **Controlla il risultato.** Confronta i valori dei campi con quelli che ti aspetti. Nella schermata di validazione di un documento il log degli script elenca gli script eseguiti (nome, trigger, stato, ultima esecuzione e tempo impiegato), così puoi vedere se il tuo script è stato eseguito e se è fallito.
6. **Correggi e ripeti.** Modifica la bozza, salvala ed elabora di nuovo gli stessi documenti finché il risultato non è corretto.
7. **Rilascia.** Rendi attiva la versione testata nell'ambiente di destinazione e controlla i primi documenti reali.

## Errori tipici

* Un **Trigger On** o un **Execution order** sbagliato: lo script viene eseguito troppo presto o troppo tardi, oppure dopo un altro script che ne sovrascrive il risultato. L'Execution order ordina solo gli script con lo stesso trigger.
* Un nome di campo scritto male: `get_field_value` restituisce allora il valore predefinito e `set_field_value` crea un nuovo campo invece di compilare quello esistente. Controlla i nomi tecnici dei campi nella pagina [Campi](../fields/README.md).
* Uno script che funziona su un documento ma fallisce su documenti con un valore vuoto: testa sempre con valori vuoti.

Se lo script fallisce o non mostra alcun effetto, controlla prima lo stato nel log degli script, poi il codice. L'[Assistente AI](script-ai-assistant.md) può aiutare a spiegare un errore.
