# Farsi spiegare in chat i tempi di elaborazione delle fatture

Se una fattura è stata pagata in ritardo, Company Brain può dirti **dove è andato il tempo**. Fai una domanda su una singola fattura e l'assistente spiega il tempo di elaborazione passo dopo passo, con i giorni per ogni fase. Costruisce la risposta a partire dalla cronologia del documento, dai dati della fattura e dal momento dell'importazione.

{% hint style="info" %}
Questa funzione è facoltativa e **disattivata per impostazione predefinita**. Un amministratore la attiva per organizzazione (vedi [Configurare i tempi di elaborazione delle fatture](invoice-processing-times-setup.md)). Se l'assistente non ti fornisce una cronologia, chiedi al tuo amministratore se **Invoice processing times** è attivato.
{% endhint %}

{% hint style="info" %}
Gli esempi in questa pagina utilizzano **fatture demo inventate**. Abbiamo misurato il comportamento qui descritto sulla nostra installazione di test DocBits Local il 28 novembre 2026. Come la funzione si comporti con le tue fatture e nel tuo ambiente non è oggetto di questa pagina.
{% endhint %}

## Cosa ottieni

Per una fattura l'assistente spiega il tempo di elaborazione in queste fasi, ciascuna con il numero di giorni:

1. **Ricezione**: la fonte e l'ora in cui la fattura è arrivata.
2. **Creazione nel sistema**
3. **Estrazione**
4. **Convalida**
5. **Approvazione**
6. **Esportazione**
7. **Pagamento**

Se un contratto contiene un termine di pagamento (per esempio in un accordo quadro), l'assistente lo confronta con la data di scadenza del tuo ERP e segnala un'eventuale contraddizione. Vedi [Condizioni contrattuali](#condizioni-contrattuali).

## Come fare la domanda

1. Apri **Company Brain** → **Chat**.
2. Scegli l'agente **Smart Reasoning** sotto il campo di input. Vedi [Scegliere l'agente giusto](choose-the-right-agent.md).
3. Fai una domanda su una fattura e indica il **numero di fattura** o l'**ID del documento**.

Esempi di domande:

* «Perché la fattura DEMO-UC1-R09 è stata pagata in ritardo?»
* «Dove è andato il tempo con la fattura DEMO-UC1-R09?»
* «Quanti giorni ha richiesto l'approvazione della fattura DEMO-UC1-R09?»
* «Per la fattura DEMO-UC1-R09 è stato superato il termine dello sconto?»

L'assistente ha bisogno di **una sola fattura**. Una domanda su molte fatture insieme («Quali fatture sono state pagate in ritardo questo mese?») non trova risposta con questa funzione. Vedi [Limiti](#limiti).

## Risposta di esempio

I valori provengono dalla fattura demo inventata DEMO-UC1-R09. La formulazione di una risposta varia da caso a caso; ciò su cui puoi contare è che ogni fase riporti i propri giorni.

> **La fattura DEMO-UC1-R09 è stata pagata con 6 giorni di ritardo.**
>
> * Dalla ricezione al pagamento: **20 giorni** in totale, a fronte di un termine di pagamento di 14 giorni netti.
> * Ricezione: 10 giorni.
> * Approvazione: 9 giorni.
> * Pagamento: 1 giorno.

Come leggerla: le parti più lunghe sono stati i primi 10 giorni e i 9 giorni di approvazione. Queste due fasi spiegano gran parte del ritardo. Apri la fattura in DocBits per vedere la cronologia dietro ogni fase.

## Condizioni contrattuali

Le condizioni di un contratto, per esempio il termine di pagamento di un accordo quadro, vengono **lette dall'assistente dai contratti presenti in una base di conoscenza**. Non sono memorizzate come campi strutturati.

* Se il contratto e la scadenza dell'ERP **si contraddicono**, l'assistente indica entrambi i valori.
* Per una fattura **senza contratto** vedi «no structured contract». L'assistente lavora quindi solo con i dati della fattura.

## Cosa significa «not recorded»

Alcune fasi non vengono registrate nel sistema per ogni fattura, per esempio approvazione, esportazione o pagamento. L'assistente non ipotizza un valore per una fase simile: scrive **«not recorded»**. Significa che DocBits non ha una marca temporale per questa fase, non che la fase non abbia richiesto tempo.

## Perché compare «no invoice found»

Vedi solo le fatture della **tua vista**. Se il tuo utente lavora in una sotto-organizzazione, le fatture di altre sotto-organizzazioni **non vengono trovate**. L'assistente risponde allora «no invoice found» e non dice se la fattura esista altrove. Se ti aspetti che la fattura esista, controlla il numero di fattura e chiedi al tuo amministratore in quale organizzazione stai lavorando.

## Limiti

* **Nessun importo.** L'assistente spiega i tempi, non le somme. Per esempio manca l'importo di uno sconto per pagamento rapido. Un termine di sconto superato può essere riconosciuto solo attraverso i giorni.
* **Una fattura per domanda.** Una valutazione su molte fatture (per esempio il tempo medio di elaborazione per fornitore) non esiste ancora. È pianificata, ma non disponibile.
* **L'approvatore come persona non viene valutato.** Vedi quanto è durata l'approvazione, non chi ha approvato.
* **Giorni di calendario.** Tutti i giorni sono giorni di calendario, inclusi fine settimana e festivi.
* **Valori arrotondati.** L'assistente arrotonda. Per esempio, un'approvazione di 8,83 giorni viene indicata come 9 giorni.

## Messaggi che puoi vedere

| Messaggio | Cosa significa | Cosa fare |
| --- | --- | --- |
| no invoice found | Nella tua vista non esiste alcuna fattura con questo numero o ID, oppure appartiene a un'altra sotto-organizzazione. | Controlla il numero o l'ID. Chiedi al tuo amministratore in quale organizzazione stai lavorando. |
| not recorded (per una fase) | DocBits non ha una marca temporale per questa fase. | Apri la fattura e controlla la sua cronologia. |
| no structured contract | Per questa fattura non è disponibile alcuna condizione contrattuale. | Nulla da fare; l'assistente lavora solo con i dati della fattura. |

Vedi anche: [Attività e dove trovarle](tasks-and-where-to-find-them.md), [Scegliere l'agente giusto](choose-the-right-agent.md) e [Cosa può e cosa non può fare](what-it-can-and-cannot-do.md).
