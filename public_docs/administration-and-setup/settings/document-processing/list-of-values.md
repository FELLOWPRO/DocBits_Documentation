# Elenchi di valori

## Panoramica

Un elenco di valori fornisce opzioni predefinite per un campo, ad esempio tipi di fattura o valute. Ogni voce ha un **Valore** memorizzato e può avere **Sinonimi** ed **Etichette** tradotte. Usa gli elenchi quando configuri i menu a discesa nei [Campi](../global-settings/document-types/fields/README.md) e la validazione dei campi.

Elenchi e voci possono essere limitati a una sotto-organizzazione. Le traduzioni controllano l'etichetta mostrata per una lingua; il valore sottostante resta lo stesso. Se per la lingua dell'utente non è disponibile alcuna etichetta, viene usato come alternativa il valore sottostante.

## Come accedere

Apri **Impostazioni → Elaborazione documenti** (gruppo **Elaborazione documenti** della barra laterale), espandi **Lookup Master Data** e seleziona **Elenchi di valori**.

Usa **Cerca negli elenchi** nel pannello di sinistra per trovare un elenco, poi selezionane il nome. Le sue voci compaiono a destra. Un numero accanto al nome dell'elenco indica quante voci sono state caricate. L'icona della cartella con una stella identifica un elenco definito dal sistema.

<figure><img src="../../../.gitbook/assets/s150-list_of_values_1-it.png" alt="Vista degli elenchi di valori con i nomi configurati nascosti."><figcaption><p>Vista degli elenchi di valori con i nomi configurati nascosti.</p></figcaption></figure>

<figure><img src="../../../.gitbook/assets/dbdc-36-selected-system-list-it-20261031.png" alt="L’elenco di sistema selezionato apre la tabella delle voci. A-Z e Z-A ordinano i valori; Aggiungi riga apre il modulo."><figcaption><p>L’elenco di sistema selezionato apre la tabella delle voci. A-Z e Z-A ordinano i valori; Aggiungi riga apre il modulo.</p></figcaption></figure>

## Come aggiungere o eliminare un elenco

### Creare un nuovo elenco di valori

1. Seleziona **Nuovo** sopra i nomi degli elenchi nel pannello di sinistra.
2. Inserisci un **Nome**.
3. Facoltativamente, seleziona le **Sotto-organizzazioni** per limitare l'ambito dell'elenco.
4. Seleziona **Salva** per crearlo. Chiudi la finestra con **X** per uscire senza creare un elenco.

<figure><img src="../../../.gitbook/assets/dbdc-36-new-list-it-20261031.png" alt="Nuovo apre la finestra vuota Crea nuovo elenco con Nome, Sotto-organizzazioni, X e Salva. Questa vista non mostra un elenco salvato."><figcaption><p>Nuovo apre la finestra vuota Crea nuovo elenco con Nome, Sotto-organizzazioni, X e Salva. Questa vista non mostra un elenco salvato.</p></figcaption></figure>

### Come eliminare un elenco

Per un elenco creato dalla tua organizzazione, apri il menu a tre punti accanto al nome e seleziona **Elimina**. Una finestra di conferma chiede se rimuoverlo. Conferma solo l'elenco previsto. Gli elenchi definiti dal sistema non hanno il menu di eliminazione.

## Come aggiungere, modificare o rimuovere valori di un elenco esistente

### Aggiungere valori manualmente

1. Seleziona l'elenco nel pannello di sinistra.
2. Seleziona **Aggiungi riga** sopra la tabella. Il modulo **Creare valori** si apre sotto la tabella.
3. Inserisci il **Valore** memorizzato e, se necessario, la sua **Sotto-organizzazione**.
4. Facoltativamente aggiungi dei **Sinonimi**. Premi **Invio** dopo ciascuno perché diventi un chip.
5. In **Traduzioni**, seleziona una **Lingua** e inserisci un'**Etichetta** non vuota. Una nuova voce richiede almeno una traduzione completa.
6. Seleziona **Salva** per memorizzare la voce, oppure **Annulla** per chiudere il modulo senza salvarla.

<figure><img src="../../../.gitbook/assets/dbdc-36-add-row-it-20261031.png" alt="Aggiungi riga apre Creare valori sotto la tabella: Valore, Sotto-organizzazione, Sinonimi, Lingua, Etichetta e Aggiungi traduzione. Salva crea la voce; Annulla abbandona la bozza non salvata."><figcaption><p>Aggiungi riga apre Creare valori sotto la tabella: Valore, Sotto-organizzazione, Sinonimi, Lingua, Etichetta e Aggiungi traduzione. Salva crea la voce; Annulla abbandona la bozza non salvata.</p></figcaption></figure>

### Modificare i valori esistenti

Seleziona una riga per aprire il suo modulo di modifica sotto la tabella, oppure usa **Modifica** nel menu **Azioni** della riga. Aggiorna i campi modificabili e salva il modulo. **Annulla** scarta la modifica non salvata. I campi protetti restano di sola lettura; anche il Valore memorizzato può essere bloccato quando esistono già traduzioni.

Il menu della riga offre anche **Duplica**. Per duplicare più voci, seleziona le loro caselle e usa il controllo di copia sopra la tabella. La duplicazione crea voci aggiuntive.

### Eliminare i valori

Per una voce creata dalla tua organizzazione, il menu **Azioni** della riga include **Elimina**. Questa azione rimuove la voce, quindi sceglila solo per una voce che intendi rimuovere. Le voci definite dal sistema non offrono questa azione.

## Aggiungere traduzioni ai tuoi valori

Nel modulo della voce scegli la **Lingua** e inserisci la sua **Etichetta**. Seleziona **Aggiungi traduzione** per un'altra lingua e un'altra etichetta. Completa o rimuovi le righe di traduzione vuote aggiuntive prima di salvare. Quando è presente una riga di traduzione rimovibile, il suo cestino rimuove quella traduzione dal modulo; salva il modulo per memorizzare la modifica.

## Elenchi e righe definiti dal sistema

Gli elenchi di sistema sono contrassegnati da un'icona di cartella con una stella e non possono essere eliminati. Possono contenere voci aggiuntive create dalla tua organizzazione.

Le voci definite dal sistema e le traduzioni ereditate hanno campi protetti. Usa i controlli modificabili per le voci e le traduzioni della tua organizzazione. L'assenza dell'azione Elimina identifica una voce protetta; un elenco di sistema può contenere sia voci protette sia voci create dall'organizzazione.

## Video tutorial: dati anagrafici ed elenchi di valori

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/master-data-lists-admin/v1/it.mp4" %}
Fonti dei dati anagrafici, elenchi di valori e impostazioni dei dati master in DocBits
{% endembed %}

Il video mostra le fonti dei dati anagrafici, gli elenchi di valori e le impostazioni dei dati master di un tipo di documento.
