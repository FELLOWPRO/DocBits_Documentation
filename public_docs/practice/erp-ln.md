# Infor LN · Configurazione e collaudo

Verificare società finanziaria e logistica e ID fornitore. Scegliere l’API fatture LN o ION/BOD e controllare il numero in LN.

[Integrazione con Infor LN](../infor-integration-and-configuration/exporting-to-infor/ln/README.md)

1. **Ambito** — Concordare organizzazione di prova, ruoli e criteri misurabili. Verificare anche un accesso negato con un account ordinario. [Configurazione e collaudo](implementation.md)
2. **Anagrafiche** — Confrontare fornitore e riga ordine con le anagrafiche. Mappare numero, valuta e imposta nei campi di destinazione. [LN](../infor-integration-and-configuration/importing-customer-master-data/ln/README.md)
3. **Mappatura** — `inv-4711` → `PO-45001234` → 3.050,00 EUR · [Integrazione con Infor LN](../infor-integration-and-configuration/exporting-to-infor/ln/README.md) · [Verificare una fattura in 5 minuti](invoice-check.md)
4. **Test** — Provare un caso corretto e una discrepanza. Annotare valori attesi, effettivi e ID esterno. In caso di errore fermarsi e ripristinare l’ultima configurazione verificata. [Automazione dei Test delle Fatture con DocBits](../end-user-and-partner-section/partner-section/invoice-automation-testing-with-docbits.md) · [Checklist delle integrazioni LN e CSD](../infor-integration-and-configuration/exporting-to-infor/integration-checklist.md)

Confrontare destinazione, ora e ID esterno prima di inviare di nuovo. [Flusso del documento](../end-user-and-partner-section/end-user-section/dashboard/document-flow.md)
