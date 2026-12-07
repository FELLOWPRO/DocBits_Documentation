# Buone pratiche

* **Usa campioni rappresentativi.** Importa più documenti per ogni layout e fornitore che elabori, non molte copie dello stesso. Assicurati che ogni campione appartenga davvero al tipo di documento che addestri.
* **Importa solo file PDF** e seleziona nel caricatore l’**Importo e formato della data** corrispondente. Vedi [Importare documenti di esempio](import-data-model-training.md).
* **Tieni separati i documenti di test.** Non testare mai con documenti usati per l’addestramento. Vedi [Testare il modello](testing-the-model.md).
* **Controlla dopo ogni addestramento.** Esegui **Classificazione del test** con documenti dei tuoi tipi di documento principali, non solo di quello per cui hai addestrato.
* **Ripulisci l’elenco.** Elimina i campioni errati o non più rappresentativi (Delete non può essere annullato) e addestra di nuovo. Vedi [Gestire i dati di addestramento](manage-training-data.md).
* **Addestra prima in un’organizzazione di test** quando lavori per un ambiente cliente, e addestra in produzione solo dopo che i risultati sono buoni.
