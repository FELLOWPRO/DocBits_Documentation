# Risoluzione dei problemi

Problemi tipici dei campi e come trovare l’impostazione che ne è all’origine. Tutte le impostazioni si trovano nella pagina **Impostazioni del campo**: **Impostazioni → Elaborazione dei documenti → Tipi di Documento**, quindi **Campi** sulla scheda del tipo di documento.

| Sintomo | Che cosa controllare |
| --- | --- |
| Un campo resta vuoto dopo l’estrazione | Nella riga del campo controlla **Utilizzare l’IA**. **No** significa che l’estrazione con IA non compila il campo; **Predefinito** mantiene il comportamento integrato del campo. |
| Un documento non può essere validato e un campo è contrassegnato come obbligatorio | Il campo è **Obbligatorio** e non ha un valore. Compila il campo oppure disattiva **Obbligatorio** per il tipo di documento se il valore non è sempre presente. |
| Un campo mostra «richiede validazione» | **Convalida forzata** è attiva per il campo. Un utente deve confermare il valore nella schermata di validazione. Disattivala solo se il valore non richiede un controllo manuale. |
| Un campo mostra un messaggio di bassa affidabilità o di punteggio di corrispondenza basso | L’affidabilità del riconoscimento è inferiore alla soglia **OCR**, oppure la corrispondenza è inferiore alla soglia **Punteggio di corrispondenza** del campo (o dei cursori predefiniti in alto). Controlla il valore; abbassa la soglia solo se gli avvisi non sono utili. |
| Un campo non può essere modificato | **Solo lettura** è attivo per il campo. |
| Un campo non viene mostrato | **Nascosto** è attivo per il campo. Attivando Nascosto si disattivano anche Obbligatorio e Convalida forzata. |
| Una modifica non ha effetto | Non hai fatto clic su **Salva le impostazioni**, oppure hai modificato un altro tipo di documento. Le impostazioni vengono salvate per ogni tipo di documento. |
| Molti campi sono cambiati contemporaneamente | La casella nell’intestazione di una colonna attiva o disattiva quella colonna per tutti i campi del tipo di documento. Controlla le righe prima di salvare, oppure tieni presente che **Ripristinare le impostazioni predefinite** reimposta subito tutte le impostazioni dei campi del tipo di documento, senza conferma. I cursori OCR e Punteggio di corrispondenza sovrascrivono il valore di ogni riga. |

Per il significato di ogni colonna vedi [Campi](README.md) e [Impostazioni di convalida e punteggio di corrispondenza](setting-validation-and-match-score.md).
