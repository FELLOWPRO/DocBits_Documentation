# Infor M3 · Configurazione e collaudo

Per ION verificare punto di connessione e divisione di destinazione. Per l’API confrontare la prima riga rifiutata con la mappatura e la risposta M3.

[M3](../infor-integration-and-configuration/exporting-to-infor/m3/README.md)

1. **Ambito** — Concordare organizzazione di prova, ruoli e criteri misurabili. Verificare anche un accesso negato con un account ordinario. [Configurazione e collaudo](implementation.md)
2. **Anagrafiche** — Confrontare fornitore e riga ordine con le anagrafiche. Mappare numero, valuta e imposta nei campi di destinazione. [M3](../infor-integration-and-configuration/importing-customer-master-data/m3/README.md)
3. **Mappatura** — `inv-4711` → `PO-45001234` → 3.050,00 EUR · [M3](../infor-integration-and-configuration/exporting-to-infor/m3/README.md) · [Verificare una fattura in 5 minuti](invoice-check.md)
4. **Test** — Provare un caso corretto e una discrepanza. Annotare valori attesi, effettivi e ID esterno. In caso di errore fermarsi e ripristinare l’ultima configurazione verificata. [Automazione dei Test delle Fatture con DocBits](../end-user-and-partner-section/partner-section/invoice-automation-testing-with-docbits.md) · [Guida diagnostica all'esportazione dell'API M3](../overview-and-basics/faq/infor-m3-m3-integration/m3-api-export-diagnostic-guide.md)

Confrontare destinazione, ora e ID esterno prima di inviare di nuovo. [Flusso del documento](../end-user-and-partner-section/end-user-section/dashboard/document-flow.md)
