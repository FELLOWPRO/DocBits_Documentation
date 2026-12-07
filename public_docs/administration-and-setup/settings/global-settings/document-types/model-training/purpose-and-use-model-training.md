# Scopo e utilizzo: addestramento del modello

L’addestramento del modello migliora il modo in cui DocBits riconosce i tuoi documenti. Fornisci documenti PDF di esempio di un tipo di documento, avvii l’addestramento e DocBits li usa per decidere, per i nuovi documenti, a quale tipo di documento e a quale origine appartengono.

## Quando addestrare

* Nuovi fornitori o layout vengono classificati con il tipo di documento sbagliato.
* Hai aggiunto un tipo di documento e vuoi che DocBits lo riconosca automaticamente.
* Molti documenti di un tipo richiedono la correzione manuale del tipo.

L’addestramento non serve per ogni modifica. Valori di campo mancanti o errati si risolvono con le [impostazioni dei campi](../fields/README.md), gli [script](../script/README.md) o la configurazione di tabelle ed estrazione, non con l’addestramento del modello.

## Che cosa cambia e a che cosa fare attenzione

* DocBits riaddestra automaticamente anche ogni ora, anche a partire da documenti esportati e corretti manualmente. Selezionare **Addestra il modello** fa solo entrare in vigore una modifica prima.
* L’addestramento cambia il modello dell’intera organizzazione, non solo di un tipo di documento, e vale solo per i nuovi documenti. I documenti già classificati non vengono modificati. Non esistono ripristino né cronologia delle versioni del modello.
* Dopo l’addestramento, i nuovi documenti vengono classificati con il modello aggiornato. Verifica poi alcuni documenti dei tuoi tipi di documento principali, perché un modello modificato può cambiare anche il riconoscimento di altri documenti.
* In un ambiente cliente, esegui e prova le modifiche in un’organizzazione di test prima di addestrare in produzione.

Passi successivi: [Importare documenti di esempio](import-data-model-training.md), [Gestire i dati di addestramento](manage-training-data.md), [Testare il modello](testing-the-model.md).
