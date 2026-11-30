# Che cos'è la base di conoscenza DocBits?

La **base di conoscenza DocBits** è la tua biblioteca personale nel Knowledge Assistant. Inserisci i documenti e l'assistente risponde alle domande esattamente a partire da quei documenti. Ogni risposta indica il documento da cui proviene e un clic apre quel documento accanto alla risposta, nel punto in cui è stata trovata l'informazione.

<figure><img src="../../.gitbook/assets/knowledge-base-overview-it.png" alt="Panoramica in tre colonne: aggiungere documenti, fare domande, verificare la fonte. Ogni colonna mostra tre passaggi."><figcaption><p>La base di conoscenza in tre passaggi: i documenti entrano, fai domande con parole semplici, ogni risposta mostra la sua fonte.</p></figcaption></figure>

## In breve

* **Che cos'è:** una raccolta dei tuoi documenti in cui l'assistente può cercare. Puoi creare più basi di conoscenza, ad esempio una per argomento o reparto.
* **A cosa serve:** trovare informazioni in contratti, direttive, bolle di consegna e altri documenti ponendo una domanda invece di sfogliare i file.
* **Come funziona:** DocBits legge ogni documento, lo rende ricercabile e risponde indicando il documento come fonte.
* **Che cosa non è:** un archivio, uno strumento di reportistica o un decisore (vedi sotto).

## Che cosa puoi inserire

* **File:** PDF, PDF scansionato, Word, Excel, Markdown, testo e foto. Lo schermo indica un massimo di 50 MB per file.
* **Intere cartelle:** la struttura delle cartelle viene mantenuta.
* **Testo scritto da te:** con **Online Edit** scrivi un documento Markdown direttamente nella base di conoscenza.
* **Documenti che DocBits già contiene,** ad esempio fatture: usa **From DocBits** invece di caricarli di nuovo.

{% hint style="warning" %}
Chiunque possa aprire una base di conoscenza può leggere il contenuto dei documenti che aggiungi, anche se non può aprirli in DocBits. Aggiungi solo documenti che tutti i lettori della base di conoscenza possono vedere.
{% endhint %}

## Che cosa succede a un documento

1. DocBits lo **legge**. I PDF scansionati vengono letti con il riconoscimento del testo.
2. Il testo viene **diviso in sezioni**. Puoi vedere le sezioni e correggerle (**View Chunks**).
3. Il documento diventa **ricercabile**. La colonna dello stato mostra Completed, Failed o May be stuck.

Ordini i documenti con cartelle e tag e puoi aggiungere fino a 20 campi personalizzati per documento.

## Come si usa

1. Apri **Knowledge Assistant** → **Chat**, scegli un agente e fai la tua domanda con parole tue.
2. Leggi la risposta e fai clic sul riferimento alla fonte sotto di essa. Il documento si apre accanto alla risposta, nel punto in cui è stata trovata l'informazione.
3. Se l'informazione non è nei tuoi documenti, l'assistente lo dice («non è nei documenti») invece di inventare un valore.

La risposta segue la lingua della tua domanda, anche quando il documento è scritto in un'altra lingua.

## Che cosa non è

* **Non è un archivio.** Il tuo archivio o sistema di gestione documentale resta il luogo degli originali.
* **Non sostituisce i report e le dashboard** di DocBits. Totali, elenchi e filtri su molti documenti provengono dalla dashboard di DocBits e dai campi estratti.
* **Non fornisce consulenza legale** e non prende decisioni di approvazione, pagamento o conformità.
* **Non è un sistema validato.** Apri la fonte e verifica il valore prima di decidere.

## Contesto tecnico

Tecnicamente, la base di conoscenza funziona con la Retrieval-Augmented Generation (RAG): i documenti vengono divisi in sezioni e indicizzati; per ogni domanda si cercano le sezioni più pertinenti e le si fornisce al modello linguistico come base della risposta.

## Prossimi passi

[Knowledge Assistant](README.md)
