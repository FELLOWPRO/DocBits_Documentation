# Gestire i dati di addestramento

L’elenco di addestramento nella pagina [Addestramento del modello](README.md) mostra, per nome file, i documenti di esempio importati per il tipo di documento. Gli esempi di addestramento che DocBits raccoglie automaticamente dai documenti elaborati non sono elencati qui; vengono soltanto conteggiati in **Esportato** e **Company Σ**. Puoi aggiungere documenti e rimuoverli di nuovo.

## Aggiungere documenti

Usa **Importazione** per aggiungere documenti PDF, vedi [Importare documenti di esempio per l’addestramento del modello](import-data-model-training.md). Un documento già presente nell’elenco non può essere aggiunto due volte.

## Rimuovere documenti

1. Apri **Impostazioni → Document Processing → Tipi di documento** e seleziona **Model Training** sulla scheda del tipo di documento.
2. Nella riga del documento apri il menu a tre puntini sotto **Azioni** e scegli **Delete**.

Rimuovi i documenti non rappresentativi, appartenenti a un altro tipo di documento o importati per errore. **Delete** ha effetto immediato, non chiede conferma e non può essere annullato.

Non è possibile modificare un documento di addestramento, le sue etichette o i suoi metadati. Per correggere un campione, eliminalo e importa il file corretto.

## Dopo le modifiche

Seleziona di nuovo **Addestra il modello** affinché il modello usi l’elenco modificato, poi verifica il risultato con la [Classificazione del test](testing-the-model.md).
