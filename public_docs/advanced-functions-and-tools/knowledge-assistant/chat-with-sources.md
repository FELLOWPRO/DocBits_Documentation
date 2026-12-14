# Chat con le fonti

[Quale agente è adatto alla mia domanda?](choose-the-right-agent.md)

In **Chat** fai una domanda con parole tue e Company Brain risponde dai documenti delle tue basi di conoscenza. Ogni risposta che proviene da un documento mostra un riferimento alla fonte. Un clic apre il documento accanto alla risposta.

{% hint style="info" %}
Tutti gli esempi di questa pagina utilizzano **dati demo inventati**: aziende fittizie, numeri di documento e valori.
{% endhint %}

## Fare una domanda

1. Apri **Company Brain** → **Chat**.
2. Scegli un agente con il pulsante sotto il campo di input. **Standard** è l'agente predefinito.
3. Scrivi la domanda in **Poni una domanda o descrivi un'attività...** e inviala.

<figure><img src="../../.gitbook/assets/cb-agent-picker-it.png" alt="Campo di input della chat con la selezione degli agenti aperta: gli agenti integrati Standard, Thorough, Domande al wiki e Analista dati DocBits, poi gli agenti personalizzati"><figcaption><p>La selezione dell'agente sotto il campo di input. Prima gli agenti integrati, poi i tuoi agenti personalizzati.</p></figcaption></figure>

Sotto il campo di input trovi anche:

* **Graffetta:** allega un file alla domanda.
* **@:** scegli una o più basi di conoscenza per questa domanda. Compaiono come chip sopra il campo di input. Senza una scelta valgono le impostazioni dell'agente selezionato.
* **Modello:** mostra il modello usato dall'agente, per esempio **DocBits Fast**.

Sii preciso. Se hai il numero del documento, usalo. Se chiedi di un numero che non esiste, l'assistente risponde «non presente nei documenti» invece di fornire il valore di un numero simile.

## Standard o Thorough

| Modalità | Cosa fa | Quando usarla |
| --- | --- | --- |
| **Standard** | Una risposta rapida dai tuoi documenti. | Singoli valori e domande chiare. |
| **Thorough** | Cerca in più passaggi e controlla le fonti. | Confronti, contraddizioni e domande che richiedono più documenti. |

Gli altri agenti integrati e gli agenti dei tuoi modelli settoriali sono descritti in [Scegliere l'agente giusto](choose-the-right-agent.md) e in [Agenti](agents.md).

## Leggere la risposta e aprire la fonte

Una risposta indica quante chiamate di strumento sono servite all'agente e quanto tempo ha impiegato, per esempio «2 chiamata/e di strumento · 5s». Il testo nomina il documento e il punto in cui si trova il valore. Sotto, un chip della fonte riporta il nome del file.

<figure><img src="../../.gitbook/assets/cb-chat-answer-it.png" alt="Risposta della chat sul peso lordo di una spedizione, con un chip della fonte sotto il testo e la base di conoscenza scelta sopra la domanda"><figcaption><p>Una risposta con il suo chip della fonte. La base di conoscenza della domanda è mostrata sopra di essa.</p></figcaption></figure>

Fai clic sul chip della fonte. L'anteprima si apre a destra e mostra il documento con la pagina in cui è stata trovata la risposta. Come si comporta ciascun tipo di file nell'anteprima è descritto in [Attività e dove trovarle](tasks-and-where-to-find-them.md#fare-una-domanda-e-aprire-la-fonte).

* Se un valore manca nei tuoi documenti, la risposta dice «non presente nei documenti». I riferimenti alle fonti accanto elencano i documenti controllati dall'agente. Non sono la prova di un valore.
* Se un documento esiste in due versioni, la risposta fornisce il valore più recente e indica la versione che ha sostituito.
* Se due documenti si contraddicono, la risposta riporta entrambi i valori con le relative fonti.

## Cronologia delle chat

L'elenco a sinistra conserva le tue conversazioni. Con **Nuova chat** inizi una conversazione vuota, con **Cerca chat** ne ritrovi una precedente. Apri una conversazione per rileggere risposte e fonti. Le impostazioni **Chat history** e **Memory** in **Settings** stabiliscono che cosa viene conservato.

## Chiedere all'assistente di cambiare qualcosa

L'assistente non si limita a rispondere: può creare un agente, impostare un'automazione o compilare un modulo. Prima di cambiare qualcosa te lo chiede, a meno che tu non abbia scelto un altro livello di accesso. Vedi [Approvazioni e livelli di accesso](approvals.md).

## Limiti

* La risposta è uno strumento di ricerca. Apri la fonte prima di agire in base a un valore.
* Un agente risponde solo dalle basi di conoscenza che può usare. Una domanda su un argomento che non è presente in esse riceve «non presente nei documenti».
* Totali e filtri su molti documenti («tutte le fatture aperte superiori a 10.000 EUR») provengono dalla dashboard di DocBits, non dalla Chat.

Vedi [Cosa può e cosa non può fare](what-it-can-and-cannot-do.md) e [Risoluzione dei problemi](troubleshooting.md).
