# Primo e adiacente

Questo criterio è pensato per le catene di approvazione basate su un centro di costo e un richiedente. Restituisce due risultati: il risultato della prima regola le cui condizioni sono vere e il risultato di una seconda regola collegata alla prima tramite il **richiedente** (requisitioner).

Come funziona:

1. Le regole vengono controllate dall'alto verso il basso. La prima regola le cui condizioni sono tutte vere fornisce il primo risultato, in genere un utente.
2. DocBits cerca poi una regola con una condizione sul campo **requisitioner** il cui valore è l'utente restituito dalla prima regola e le cui altre condizioni sono anch'esse vere. Il suo risultato diventa il secondo risultato, ad esempio il successivo approvatore della catena.
3. Se nel passaggio 1 nessuna regola corrisponde, l'albero decisionale segnala che non sono state trovate condizioni corrispondenti per centro di costo e utente.

Poiché il criterio dipende dai campi **requisitioner** e centro di costo, usalo solo per alberi di questo tipo con catena di approvatori. Per tutte le altre decisioni usa [Primo](first-policy.md), [Ordine della regola](rule-order-policy.md) o un altro criterio.

Per ottenere la prima corrispondenza e semplicemente la regola direttamente sotto di essa, usa invece il criterio **First & Next**.
