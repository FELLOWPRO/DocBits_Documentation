# Verificare i tipi di connessione

Quando il Knowledge Assistant legge i tuoi documenti, può costruire un **grafo della conoscenza**: gli elementi che trova (aziende, fatture, ordini, contratti) e le **connessioni** tra di essi, ad esempio «il fornitore emette la fattura». Il genere di una connessione, qui «emette», si chiama **tipo di connessione**.

Con **Find new connection types automatically** attivato, l'assistente propone anche tipi di connessione che nessuno aveva indicato in anticipo. Una proposta non cambia nulla finché non decidi: le sue connessioni restano **nascoste** e non vengono usate nella ricerca e nella chat. Approvi, modifichi o rifiuti ogni tipo e puoi annullare le tue decisioni.

{% hint style="info" %}
Tutti gli esempi di questa pagina usano **dati dimostrativi inventati**: aziende, numeri di documento e ordini fittizi. Non sono dati di clienti.
{% endhint %}

## Attivarla

1. Apri la base di conoscenza e scegli le sue **impostazioni** (il simbolo dell'ingranaggio accanto alle schede **Documents** e **Graph**).
2. Apri **Knowledge Graph** e attiva **Find new connection types automatically**.

L'impostazione si applica ai documenti letti **da ora in poi**. Quando è disattivata, le connessioni vengono acquisite senza verifica, come prima. Le connessioni già esistenti non vengono modificate dall'attivazione.

## Aprire la verifica

Ti serve il diritto di **modificare** la base di conoscenza. Apri la scheda **Graph**. Accanto alla riga «Showing all … entities» un pulsante mostra **N suggestions to review**. Se non c'è nulla in sospeso, riporta **Manage connection types**, così puoi comunque consultare i tipi approvati e rifiutati.

<figure><img src="../../.gitbook/assets/ka-ontology-review-list-en.png" alt="Scheda Graph di una base di conoscenza con il pannello Review connection types a destra: schede To review, Approved e Rejected, e un elenco di tipi di connessione proposti con il numero di connessioni e un esempio ciascuno"><figcaption><p>Il pannello Review connection types accanto al grafo. Ogni tipo mostra quante connessioni ha e un esempio. Lo screenshot mostra l'interfaccia in inglese.</p></figcaption></figure>

## Tre elenchi

| Elenco | Che cosa contiene | Che cosa significa per la ricerca e la chat |
| --- | --- | --- |
| **To review** | Tipi trovati dall'assistente su cui nessuno ha ancora deciso | Le loro connessioni restano nascoste finché non decidi |
| **Approved** | Tipi che hai approvato e tipi già indicati nelle impostazioni della base di conoscenza | Visibili ovunque |
| **Rejected** | Tipi che hai rifiutato | Nascosti. Non vengono riproposti finché non li ripristini |

Ogni scheda mostra il proprio numero. Con molti tipi compare un campo di ricerca. Ogni elenco mostra al massimo i 100 tipi più frequenti.

## Decidere su un tipo proposto

Fai clic su un tipo in **To review**. Vedi connessioni di esempio, ciascuna con il passaggio del documento in cui è stata trovata e il nome del documento. Scegli uno dei tre pulsanti:

* **Approve.** Il tipo entra tra quelli approvati. Le sue connessioni diventano visibili nella ricerca e nella chat.
* **Change …** Apre un piccolo modulo con due possibilità:
  * **Give it another name.** Approva il tipo con un nome a tua scelta. I futuri rilevamenti con il vecchio nome vengono assegnati automaticamente al nuovo.
  * **It is the same as …** Indica che il tipo significa lo stesso di un tipo approvato già esistente (l'assistente preseleziona uno simile quando lo trova). Le connessioni passano a quel tipo e anche i futuri rilevamenti vengono assegnati lì.
* **Reject.** Le connessioni restano nascoste e il tipo non viene riproposto.

Dopo una decisione la verifica passa al tipo successivo, così puoi scorrere l'elenco con un clic per tipo.

Se molti tipi sono in sospeso, **Approve all found more than once** approva in un colpo solo ogni tipo che ha almeno due connessioni. Il pulsante mostra quanti tipi riguarda prima che tu faccia clic.

## Annullare

Dopo una decisione una riga verde indica che cosa è successo e offre **Undo**. Puoi anche cambiare idea più tardi da un altro elenco:

* In **Approved** scegli **Change …** per rinominare un tipo o unirlo a un altro tipo approvato, oppure scegli **Take approval back**. Il tipo torna in **To review** e le sue connessioni vengono nascoste di nuovo.
* In **Rejected** scegli **Restore**. Il tipo torna in **To review**.

<figure><img src="../../.gitbook/assets/ka-ontology-approve-undo-en.png" alt="Pannello Review connection types con il messaggio che un tipo è stato approvato ed è ora visibile nella ricerca e nella chat, con il link Undo"><figcaption><p>Dopo una decisione il pannello indica che cosa è cambiato e offre Undo. Lo screenshot mostra l'interfaccia in inglese.</p></figcaption></figure>

{% hint style="warning" %}
**Un'unione non si annulla con un solo clic.** Dopo **It is the same as …** le connessioni vengono spostate nell'altro tipo. Se hai dubbi, usa **Give it another name** o **Reject**: entrambi si possono annullare.
{% endhint %}

## Eliminare definitivamente

Un tipo rifiutato conserva le sue connessioni nascoste, così puoi ripristinarlo. **Delete for good** nell'elenco **Rejected** elimina definitivamente queste connessioni, dopo una conferma che indica quante connessioni vengono eliminate. Il tipo resta rifiutato finché non lo ripristini. È l'unico passaggio che non si può annullare.

<figure><img src="../../.gitbook/assets/ka-ontology-rejected-en.png" alt="La scheda Rejected con un tipo rifiutato, la sua connessione di esempio e i pulsanti Restore e Delete for good"><figcaption><p>Un tipo rifiutato con Restore e Delete for good. Lo screenshot mostra l'interfaccia in inglese.</p></figcaption></figure>

## Che cosa significa «nascosta»

Le connessioni nascoste non vengono usate quando l'assistente cerca nel grafo della conoscenza e non fanno parte delle risposte alle tue domande. Nell'immagine del grafo le connessioni del tipo che stai guardando sono disegnate come **linee tratteggiate**, così vedi dove passano. Le connessioni nascoste vengono conservate; sono solo escluse finché non le approvi.

## Domande frequenti

| Domanda | Risposta |
| --- | --- |
| L'ho attivato, ma non vedo suggerimenti. | L'impostazione si applica ai documenti letti da ora in poi. Carica nuovi documenti o elabora di nuovo quelli esistenti. I suggerimenti compaiono quando l'assistente trova un tipo di connessione che non è ancora nel tuo elenco. |
| Due tipi significano lo stesso («emette» ed «emesso»). | Aprine uno, scegli **Change …** e poi **It is the same as …**. |
| Ho approvato un tipo per errore. | Scegli **Undo** nella riga verde oppure **Take approval back** nell'elenco **Approved**. |
| Chi non ha il diritto di modificare può vedere la verifica? | No. La verifica è riservata alle persone che possono modificare la base di conoscenza. |
| Che cosa succede a un tipo rifiutato quando arrivano nuovi documenti? | Le nuove connessioni di quel tipo non vengono salvate e il tipo non viene riproposto finché non lo ripristini. |

Vedi anche [Scegliere da dove proviene una connessione](set-connection-source.md) per consentire un tipo di connessione solo da determinate fonti, e [Modelli, limiti e glossario](models-limits-glossary.md).
