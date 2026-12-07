# Addestramento del modello

La pagina stessa si intitola **Train Model**. Solo gli amministratori possono aprirla.

<figure><img src="../../../../../.gitbook/assets/model-training-page-en-20261010.png" alt="Pagina Train Model del tipo di documento Invoice con le metriche dei campioni, Import, Train model, Test classification e l’elenco dei documenti di addestramento"><figcaption><p>La pagina Train Model mostra le metriche dei campioni, le azioni Import, Train model e Test classification e l’elenco dei documenti di addestramento (schermata in inglese).</p></figcaption></figure>

## Panoramica

L’addestramento del modello insegna a DocBits a riconoscere i tuoi documenti. Gli amministratori importano documenti PDF di esempio, avviano l’addestramento e verificano poi con nuovi documenti se DocBits assegna il tipo di documento e l’origine corretti. Vedi [Scopo e utilizzo](purpose-and-use-model-training.md) per capire quando l’addestramento vale la pena.

La pagina è una pagina unica: non ha schede, né cronologia dell’addestramento, né pannello di stato.

Apri la pagina in **Impostazioni → Document Processing → Tipi di documento** e seleziona **Model Training** sulla scheda del tipo di documento.

## Funzioni e opzioni principali

1. **Panoramica delle metriche** (sopra l’elenco):
   * **Campione**: numero di documenti di esempio importati nell’elenco sottostante.
   * **Esportato**: numero di documenti elaborati dalla tua organizzazione che DocBits ha raccolto automaticamente come esempi di addestramento (ad esempio documenti di questo tipo esportati o corretti manualmente). Viene mostrato solo se il valore è superiore a zero.
   * **Company Σ**: tutti gli esempi di addestramento di questo tipo di documento nella tua organizzazione: i campioni importati più quelli raccolti automaticamente. Viene mostrato solo se il valore è superiore a zero.
   * **Overall Σ**: lo stesso conteggio per questo tipo di documento in tutte le organizzazioni della piattaforma. È un contatore valido per l’intera piattaforma, non un conteggio dei tuoi documenti. Viene mostrato solo se il valore è superiore a zero.
2. **Opzioni di addestramento e di test**:
   * **Importazione** (Import): aggiunge documenti di esempio all’elenco di addestramento. Sono accettati solo file PDF. Vedi [Importare documenti di esempio per l’addestramento del modello](import-data-model-training.md).
   * **Addestra il modello** (Train model): avvia l’addestramento del modello di classificazione dell’intera organizzazione, non solo di questo tipo di documento. Usa i campioni importati e gli esempi di addestramento che DocBits ha raccolto automaticamente. L’addestramento viene eseguito in background e può richiedere diversi minuti. DocBits mostra un messaggio all’avvio e controlla l’avanzamento circa ogni 10 secondi; dopo 30 minuti la pagina segnala che l’addestramento è ancora in corso, ma questo prosegue sul server. Se l’addestramento non riesce, compare un messaggio di errore.
   * **Classificazione del test** (Test classification): verifica quale tipo di documento e quale origine DocBits assegna a un documento PDF che carichi. Vedi [Testare il modello](testing-the-model.md).
3. **Elenco dei documenti di addestramento**:
   * **Nome** (Name): nome file di ogni documento di addestramento importato.
   * **Azioni** (Actions, il menu a tre puntini in ogni riga): **Delete** rimuove subito quel documento dall’elenco, senza conferma, e non può essere annullato. Vedi [Gestire i dati di addestramento](manage-training-data.md).

## Requisiti e limiti

* Solo gli amministratori possono aprire la pagina.
* **Addestra il modello** e **Classificazione del test** sono sempre disponibili; non esiste un numero minimo di documenti importati. I risultati sono significativi solo con un numero sufficiente di campioni vari.
* Un documento già presente nell’elenco non può essere importato di nuovo.
* L’addestramento riguarda l’intera organizzazione e vale solo per i **nuovi** documenti. I documenti già classificati non vengono classificati di nuovo.
* Non esiste il ripristino: un nuovo addestramento sostituisce il modello precedente e non ci sono versioni del modello a cui tornare. Se i risultati peggiorano, correggi l’elenco di addestramento e addestra di nuovo.
* DocBits riaddestra automaticamente anche ogni ora, anche a partire da documenti esportati e corretti manualmente, quindi il modello cambia anche se non selezioni **Addestra il modello**. Selezionare il pulsante fa solo entrare in vigore la modifica prima.
* Importazione e addestramento cambiano il modo in cui DocBits riconosce i nuovi documenti. Dopo ogni addestramento verifica l’effetto con **Classificazione del test** e con alcuni documenti reali.

## Problemi comuni

| Problema | Cosa fare |
| --- | --- |
| L’importazione viene rifiutata come «invalid file type» | Si possono importare solo file PDF. Converti prima gli altri formati. |
| L’importazione viene rifiutata come «already uploaded» | Il documento è già nell’elenco di addestramento. Scegli altri documenti. |
| Il messaggio indica che l’addestramento è ancora in corso | L’addestramento prosegue in background. Attendi qualche minuto, poi esegui **Classificazione del test**. |
| La classificazione del test mostra **Failed** | Il tipo di documento trovato non corrisponde a questo tipo di documento. Il risultato mostra solo il badge **Failed**, senza il tipo trovato né i punteggi. Importa più campioni e più vari di questo tipo, addestra di nuovo e ripeti il test. Vedi [Buone pratiche](best-practices.md). |
