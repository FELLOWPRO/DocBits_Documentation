# Scegliere da dove proviene una connessione

Un grafo della conoscenza può ricavare le sue connessioni da diversi tipi di fonti. A volte un tipo deve essere l'unica verità. Esempio: gli **ordini** devono provenire solo dalla tabella degli ordini che il tuo reparto acquisti esporta, non da una frase in un'e-mail o da una fattura che cita un numero d'ordine. Puoi comunicarlo all'assistente per tipo di connessione o per tipo di elemento.

{% hint style="info" %}
Tutti gli esempi di questa pagina usano **dati dimostrativi inventati**. Non sono dati di clienti né una promessa di risultati con i tuoi documenti.
{% endhint %}

## Le quattro fonti

| Fonte | Che cos'è |
| --- | --- |
| **Documents** | File che hai caricato: PDF, Word, testo, Markdown, foto lette come testo |
| **DocBits documents** | Documenti copiati nella base di conoscenza da DocBits (importazione o importazione automatica) |
| **Tables** | File Excel e CSV (xlsx, xls, csv) |
| **Wiki** | Pagine di una base di conoscenza wiki |

## Impostare una regola per un tipo di connessione

1. Apri la scheda **Graph** e poi la verifica (**N suggestions to review** o **Manage connection types**).
2. Fai clic su un tipo di connessione in **To review** o **Approved**.
3. Sotto **Where may this connection come from?** fai clic sulle fonti da cui questo tipo può essere ricavato. Una fonte scelta è evidenziata.
4. Fai clic su **Save source**.

Se tutte e quattro le fonti sono selezionate, il tipo **non ha restrizioni**. Per salvare serve almeno una fonte. Una riga sotto il nome del tipo, ad esempio **Only Tables**, mostra che è impostata una regola. Dopo il salvataggio una riga verde indica il tipo e offre **Undo**.

<figure><img src="../../.gitbook/assets/ka-source-badges-en.png" alt="Un tipo di connessione con la nota Only Tables e connessioni di esempio, ciascuna con un badge Document o Table e il nome del file"><figcaption><p>Ogni connessione di esempio mostra dove è stata trovata: un badge Document o Table e il nome del file. Il tipo riporta la nota Only Tables. Lo screenshot mostra l'interfaccia in inglese.</p></figcaption></figure>

## La regola vale per le nuove connessioni

{% hint style="warning" %}
Una regola si applica alle connessioni trovate **dopo** averla salvata. Le connessioni già esistenti restano come sono. Nello screenshot il primo esempio, trovato in un documento, è precedente alla regola. Per applicare una regola ai documenti esistenti, elaborali di nuovo.
{% endhint %}

Le connessioni trovate in una fonte che la regola non consente **non vengono salvate**. Anche gli elementi che erano usati solo da una connessione di questo tipo vengono esclusi. Una regola viene mantenuta quando modifichi le impostazioni della base di conoscenza e segue il tipo se lo rinomini.

## Una regola per un tipo di elemento

A volte è più semplice dirlo per un intero **tipo di elemento**, ad esempio «Ordine», che per ogni tipo di connessione.

1. Nella verifica apri la sezione **Source by kind of entry** (pulsante **Show**).
2. Scrivi il tipo, ad esempio **Ordine**.
3. Scegli le fonti e fai clic su **Save rule**.

Da quel momento all'assistente viene chiesto di indicare il tipo di ogni elemento che trova. Gli elementi di quel tipo che provengono da una fonte non consentita dalla regola, e le connessioni che li riguardano, vengono scartati. Per modificare una regola, fai clic sul suo nome nell'elenco, cambia le fonti e salva di nuovo. **Remove** elimina la regola. Si possono salvare fino a 30 regole per tipo di elemento.

{% hint style="warning" %}
Il tipo viene indicato dal modello linguistico. Può omettere un tipo o indicarlo in modo diverso, quindi la regola non intercetta ogni elemento. Controlla il risultato dopo la lettura di nuovi documenti. Una regola su un tipo di connessione è più affidabile di una regola su un tipo di elemento.
{% endhint %}

## Esempio pratico: ordini solo dalla tabella

Gli acquisti esportano **Orders.csv** con le colonne numero d'ordine, fornitore, articolo e quantità. Fatture ed e-mail citano ordini in frasi come «L'ordine PO-7781 è stato effettuato presso Mueller GmbH».

1. Apri la verifica e il tipo di connessione **placed with**. In un documento tedesco l'assistente potrebbe chiamarlo «bestellt bei».
2. Scegli solo **Tables** e fai clic su **Save source**.
3. Leggi i documenti (nuovi, oppure elabora di nuovo quelli esistenti).

Nel nostro test con dati inventati, tutte e tre le connessioni di questo tipo trovate in seguito provenivano dalla tabella **Orders.csv**. La stessa frase nelle fatture e nelle e-mail non ha prodotto alcuna connessione di questo tipo. Ogni connessione di esempio mostra il badge **Table** e il nome del file, così puoi verificarlo.

## Domande frequenti

| Domanda | Risposta |
| --- | --- |
| Ho salvato una regola, ma le vecchie connessioni sono ancora lì. | Una regola si applica alle nuove connessioni. Elabora di nuovo i documenti per applicarla. |
| Voglio togliere una restrizione. | Scegli tutte le fonti e salva. |
| Dove vedo da dove proviene una connessione? | Nella verifica. Ogni connessione di esempio mostra la sua fonte come badge, con il nome del file. |
| Dopo una regola mancano elementi nell'immagine del grafo? | Gli elementi trovati solo tramite connessioni scartate dalla regola non vengono salvati. Tutti gli altri restano. |

Vedi anche [Verificare i tipi di connessione](review-connection-types.md).
