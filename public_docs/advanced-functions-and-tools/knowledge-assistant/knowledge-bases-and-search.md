# Basi di conoscenza: cosa viene letto e come fare domande

Quando crei una base di conoscenza **non** definisci che cosa l'assistente deve estrarre. Non esistono un elenco di campi né un modello di estrazione per base di conoscenza. L'assistente legge il **testo completo** di ogni documento che carichi e risponde da esso. Questa pagina spiega che cosa significa per la creazione di una base di conoscenza e per le domande.

## Cosa viene letto automaticamente

| Contenuto | Come viene letto |
| --- | --- |
| Testo in file PDF, Word, Markdown e di testo | Letto per intero e suddiviso in passaggi. |
| Tabelle in PDF ed Excel | Lette **riga per riga**. |
| PDF scansionati e foto | Letti tramite riconoscimento del testo, poi consultabili come qualsiasi altro testo. |
| Un breve riepilogo per documento | Scritto automaticamente dopo la lettura del testo. |

Su tutto ciò che è nel documento si possono fare domande, per esempio un numero di bolla di consegna, un ordine di produzione o un indirizzo di consegna. Non devi indicare prima questi valori.

{% hint style="info" %}
L'estrazione di **campi** come numero di fattura, importo o fornitore è un'altra funzione: l'elaborazione dei documenti in DocBits. Totali, elenchi e filtri su molti documenti provengono dalla dashboard di DocBits, non dall'assistente di conoscenza.
{% endhint %}

## Nome e descrizione quando crei una base di conoscenza

| Campo | Cosa fa |
| --- | --- |
| **Name** | Compare nell'elenco e nel campo della domanda quando selezioni la base di conoscenza. |
| **Description** | Facoltativa. L'assistente vede i primi 240 caratteri quando deve scegliere tra più basi di conoscenza. **Non** cambia ciò che viene letto o trovato. |

Una descrizione vuota va bene finché selezioni tu stesso la base di conoscenza (vedi sotto). Se la tua organizzazione ha più basi di conoscenza, scrivi una riga che dica che cosa sono i documenti, per esempio «Bolle di consegna e conferme d'ordine di Pfaudler, 2025».

## Chiedere di un numero o di un nome specifico

1. **Seleziona la base di conoscenza** nel campo della domanda (il pulsante **@**), così l'assistente cerca solo lì.
2. **Scrivi il valore esattamente come compare nel documento**, insieme al tipo di documento e, se lo conosci, all'etichetta. Per esempio: «Nella bolla di consegna di Pfaudler, quali ordine di produzione e numero di consegna sono indicati? 9353939 è il numero di consegna?»
3. **Apri la fonte** sotto la risposta e conferma il valore nel documento.

Le etichette nella domanda e nel documento non devono coincidere. Una bolla di consegna può riportare «Lieferungsnr.» dove tu scrivi «numero di consegna» o «Belegnummer»; nominare il numero stesso aiuta di più.

## Se l'assistente non trova un valore che è nel documento

* Verifica che il documento mostri **Completed** nella base di conoscenza. Un documento ancora in elaborazione non viene ancora cercato.
* Seleziona con **@** la base di conoscenza del documento invece di cercare in tutte.
* Scegli **Rebuild Document** per il documento, attendi che mostri **Completed** e fai di nuovo la domanda. In questo modo il documento viene letto e indicizzato da capo.
* Se la risposta continua a dire che non può verificare il valore, segnala al supporto il **nome del documento e il valore**.

Vedi anche [Risoluzione dei problemi](troubleshooting.md) e [Cosa può e cosa non può fare](what-it-can-and-cannot-do.md).
