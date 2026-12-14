# Standard · Trovare una data

State telefonando con lo stabilimento e avete bisogno della data di fine fornitura per P7. Basta una domanda precisa su un singolo valore.

## Come preparare l'esercizio

[Scaricare il pacchetto di esercizio (ZIP)](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/it/public_docs/.gitbook/assets/P7-V57-it.zip)

Lo ZIP contiene sei PDF fittizi e un file CSV. Estragga il contenuto. Per il primo tentativo basta K57.pdf. Per il confronto di tutti e cinque gli agenti le serve una base di conoscenza di esercizio propria.

**File** · K57.pdf

1. Apre in Company Brain le basi di conoscenza. Crei una base di conoscenza basata su documenti e la chiami P7 Demo · V57. Utilizzi un'area di test con accesso limitato.
2. Prima di caricare i file, apra le impostazioni avanzate. Attivi la ricerca RAG per i passaggi di testo. Per l’esercizio sul wiki attivi anche la creazione automatica delle pagine. Per estrarre le relazioni, segua prima la guida al grafo della conoscenza.

Salvi la base di conoscenza. Aggiunga come documenti i sette file estratti e avvii l'elaborazione. Controlli l'elenco dei file. Un testo ricercabile non significa ancora che anche wiki e grafo siano pronti.

## Provare nella chat

1. Apra una nuova chat. Faccia clic sul nome dell’agente sotto il campo del messaggio e selezioni quello indicato nella tabella. Digiti @V57 e scelga la base di conoscenza nei risultati. Se seleziona un solo file, la ricerca si limiterà a quel file.
2. Prima dell'invio controlli il nome sopra il campo di input. Rimuova le fonti estranee con la croce. Limiti ulteriormente l'accesso tramite le autorizzazioni.
3. Aprite K57.pdf tramite la graffetta oppure selezionate la base di conoscenza di esercizio. Ponete la domanda indicando l'identificativo del documento. Aprite il riferimento alla fonte accanto alla data.

Se vedete solo singoli file, verificate di essere nell'organizzazione corretta e di disporre di diritti di lettura sulla base di conoscenze. Selezionate tra i risultati la raccolta con l'icona della cartella.

```text
A quale data termina secondo K57 la fornitura di P7? Indica la fonte. Rispondi in italiano in massimo tre brevi frasi indicando le fonti.
```

<figure><img src="../../../.gitbook/assets/cb-select-it-in1.png" alt="Domanda di partenza · Standard"><figcaption><p>Domanda di partenza · Standard</p></figcaption></figure>

## Risposta dal test

La registrazione mostra un test con gli originali tedeschi dei file di esercizio. Nel download trova la versione nella sua lingua. Identificativi dei file e numeri restano invariati. Formulazioni e riferimenti possono differire.

<figure><img src="../../../.gitbook/assets/cb-select-it-out1.png" alt="Standard · K57.pdf"><figcaption><p>Standard · K57.pdf</p></figcaption></figure>

Apre la fonte indicata e confronti la risposta con la soluzione di controllo. Se manca un collegamento alla fonte, apra il file direttamente nella base di conoscenza. La risposta da sola non indica quali strumenti ha usato l’agente.

### Soluzione di controllo

K57 conferma la data di fine fornitura per P7 al 30.09.2027. Il 15.06.2027 è la data di ricezione del documento. Questa fonte non dice nulla su P8.

### Se manca qualcosa

Escludete K57 e chiedete la data di ricezione del documento. Nel contratto è presente solo la norma sulla documentazione. Non confondete la durata del contratto con la data di ricezione della disdetta.

## Dieci domande da copiare

La prima domanda corrisponde al test. Le altre nove domande sono esercizi per la vostra base di conoscenza. I riferimenti alle fonti nelle registrazioni si riferiscono ai dati di esempio.

1. A quale data termina secondo K57 la fornitura di P7? Indica la fonte.
2. Quando è stata ricevuta la comunicazione K57?
3. Chi ha inviato la disdetta?
4. Quale pompa viene menzionata in K57?
5. Secondo K57 è già stato confermato un fornitore sostitutivo?
6. Quando termina la durata del contratto originale V57?
7. Qual è il periodo di preavviso in V57?
8. Quali prodotti indica V57?
9. Secondo V57 chi documenta la ricezione?
10. Come si chiama il certificato di collaudo per P7 secondo W57?

## Quando è il momento di cambiare

Quando sono presenti due date, confrontate il contratto originale e la variante con il secondo agente.

[Thorough](thorough.md) · [Domande al wiki](wiki-questioner.md) · [Analista dati DocBits](docbits-data-analyst.md) · [Esperto del grafo di conoscenza](knowledge-graph-expert.md)

## Lavorare in team

Per verifiche ricorrenti può configurare un agente proprio con gli accessi in lettura necessari. Provi l'incarico prima nella chat. Un'eventuale automazione la limiti a una bozza interna e controlli la cronologia prima di ogni utilizzo periodico.

### Istruzione per l'agente proprio

```text
Registrate per ogni nuova disdetta la data di ricezione, il prodotto interessato, la data di fine fornitura e il punto di riferimento. Contrassegnate i dati sconosciuti e sottoponeteli all’ufficio acquisti per la verifica.
```

[Collaborazione di più agenti](../multi-agent.md) · [Configurare agenti propri](../agents.md) · [Automazioni](../automations.md) · [Base di conoscenza e ricerca](../knowledge-bases-and-search.md)

[Tornare alla selezione](../choose-the-right-agent.md)
