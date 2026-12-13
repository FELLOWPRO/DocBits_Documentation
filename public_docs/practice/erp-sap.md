# SAP · Configurazione e collaudo

Concordare società, fornitore, codice fiscale IVA e riferimento esterno. Chiedere al team SAP di confermare il riferimento nel mandante di prova.

Confermare interfaccia e campi obbligatori con il team SAP. Il test non presuppone un connettore specifico.

1. **Ambito** — Concordare organizzazione di prova, ruoli e criteri misurabili. Verificare anche un accesso negato con un account ordinario. [Configurazione e collaudo](implementation.md)
2. **Anagrafiche** — Confrontare fornitore e riga ordine con le anagrafiche. Mappare numero, valuta e imposta nei campi di destinazione. [Pianificare l’integrazione API DocBits](../advanced-functions-and-tools/api-integration/README.md)
3. **Mappatura** — `inv-4711` → `PO-45001234` → 3.050,00 EUR · [Pianificare l’integrazione API DocBits](../advanced-functions-and-tools/api-integration/README.md) · [Verificare una fattura in 5 minuti](invoice-check.md)
4. **Test** — Provare un caso corretto e una discrepanza. Annotare valori attesi, effettivi e ID esterno. In caso di errore fermarsi e ripristinare l’ultima configurazione verificata. [Importare ed esportare dati con l’API DocBits](../advanced-functions-and-tools/api-integration/import-and-export.md) · [Diagnosi per sintomo](diagnosis.md)

Confrontare destinazione, ora e ID esterno prima di inviare di nuovo. [Flusso del documento](../end-user-and-partner-section/end-user-section/dashboard/document-flow.md)
