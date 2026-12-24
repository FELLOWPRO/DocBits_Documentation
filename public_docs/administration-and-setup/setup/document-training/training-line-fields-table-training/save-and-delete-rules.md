# Salvare ed Eliminare Regole

Una volta completato l'addestramento o la correzione di una tabella, è importante **salvare le regole** in modo che DocBits possa applicarle automaticamente ai documenti futuri con lo stesso layout.

### Salvare le regole

Dopo aver definito tutte le colonne e le correzioni:

1. Fare clic sul pulsante **Salva le regole** sotto la tabella.
2. Un contatore delle regole conferma quante regole di estrazione sono state salvate.

In questo modo DocBits utilizzerà automaticamente il layout addestrato la prossima volta che riceve un documento simile.

**Salva** applica le modifiche al documento aperto, mentre **Salva le regole** memorizza la struttura della tabella per i documenti futuri con lo stesso layout. Come definire e mappare le colonne è descritto in [Definizione Tabelle e Colonne](defining-tables-and-columns.md).

<figure><img src="../../../../.gitbook/assets/a-training-line-fields-table-training-save-and-delete-rules-save-rules-it-20261009.png" alt="Schermata di estrazione della tabella in modalità di allenamento con i pulsanti Salva, Salva le regole ed Eliminare le regole e un contatore delle regole pari a 3."><figcaption><p>Il pulsante Salva le regole memorizza le regole; il contatore indica quante regole esistono.</p></figcaption></figure>

### Eliminare le regole

È possibile rimuovere le regole salvate usando il pulsante **Eliminare le regole** se sono state configurate in modo errato o se il layout del documento è cambiato in modo significativo.

<mark style="color:red;">**Avviso**</mark>: l'eliminazione delle regole riguarda tutti i documenti con lo stesso layout, compresi quelli di altri fornitori che DocBits assegna a questo layout. Sarà necessario **addestrare di nuovo l'estrazione della tabella da zero**.

<figure><img src="../../../../.gitbook/assets/a-training-line-fields-table-training-save-and-delete-rules-delete-rules-it-20261009.png" alt="Finestra di conferma mostrata dopo il clic su Eliminare le regole."><figcaption><p>L'eliminazione delle regole deve essere confermata.</p></figcaption></figure>

Come avviare la **Modalità di allenamento** e riaddestrare l'estrazione della tabella è descritto in [Campi di addestramento Linee/Tabella di addestramento](README.md); come migliorare l'estrazione è descritto in [Strutturazione e Miglioramento dell'Estrazione delle Tabelle in DocBits](improving-table-extraction-with-regex.md).
