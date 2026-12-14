# Domande al wiki · Comprendere una procedura

Una nuova collega prende in carico gli Acquisti. Non conosce ancora i nomi dei file e vuole capire chi prepara un cambio e chi lo conferma.

## Come preparare l'esercizio

[Scaricare il pacchetto di esercizio (ZIP)](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/it/public_docs/.gitbook/assets/P7-V57-it.zip)

Lo ZIP contiene sei PDF fittizi e un file CSV. Estragga il contenuto. Per il primo tentativo basta K57.pdf. Per il confronto di tutti e cinque gli agenti le serve una base di conoscenza di esercizio propria.

**File** · W57.pdf

1. Apre in Company Brain le basi di conoscenza. Crei una base di conoscenza basata su documenti e la chiami P7 Demo · V57. Utilizzi un'area di test con accesso limitato.
2. Prima di caricare i file, apra le impostazioni avanzate. Attivi la ricerca RAG per i passaggi di testo. Per l’esercizio sul wiki attivi anche la creazione automatica delle pagine. Per estrarre le relazioni, segua prima la guida al grafo della conoscenza.

<figure><img src="../../../.gitbook/assets/cb-select-it-index.png" alt="Base di conoscenza e ricerca"><figcaption><p>Base di conoscenza e ricerca</p></figcaption></figure>

Salvi la base di conoscenza. Aggiunga come documenti i sette file estratti e avvii l'elaborazione. Controlli l'elenco dei file. Un testo ricercabile non significa ancora che anche wiki e grafo siano pronti.

## Provare nella chat

1. Apra una nuova chat. Faccia clic sul nome dell’agente sotto il campo del messaggio e selezioni quello indicato nella tabella. Digiti @V57 e scelga la base di conoscenza nei risultati. Se seleziona un solo file, la ricerca si limiterà a quel file.
2. Prima dell'invio controlli il nome sopra il campo di input. Rimuova le fonti estranee con la croce. Limiti ulteriormente l'accesso tramite le autorizzazioni.
3. Aprite la scheda Wiki nella base di conoscenza. Attendete la generazione delle pagine. Iniziate nella chat con la domanda di processo. Seguite un collegamento tematico fino all'istruzione operativa W57.

**Domande al wiki** ↔ Wiki-Fragen

Se vedete solo singoli file, verificate di essere nell'organizzazione corretta e di disporre di diritti di lettura sulla base di conoscenze. Selezionate tra i risultati la raccolta con l'icona della cartella.

```text
Come si svolge il cambio fornitore per P7? Indica le responsabilità e collega le pagine wiki. Rispondi in italiano in massimo tre brevi frasi indicando le fonti.
```

<figure><img src="../../../.gitbook/assets/cb-select-it-in3.png" alt="Domanda di partenza · Domande al wiki"><figcaption><p>Domanda di partenza · Domande al wiki</p></figcaption></figure>

## Risposta dal test

La registrazione mostra un test con gli originali tedeschi dei file di esercizio. Nel download trova la versione nella sua lingua. Identificativi dei file e numeri restano invariati. Formulazioni e riferimenti possono differire.

<figure><img src="../../../.gitbook/assets/cb-select-it-out3.png" alt="Domande al wiki · W57.pdf"><figcaption><p>Domande al wiki · W57.pdf</p></figcaption></figure>

Apre la fonte indicata e confronti la risposta con la soluzione di controllo. Se manca un collegamento alla fonte, apra il file direttamente nella base di conoscenza. La risposta da sola non indica quali strumenti ha usato l’agente.

### Soluzione di controllo

Gli Acquisti registrano la disdetta e individuano gli stabilimenti. L'assicurazione qualità verifica Z17 e Z18. Se manca una data, richiede informazioni per iscritto. Solo dopo la verifica la direzione di stabilimento conferma il passaggio.

### Se manca qualcosa

Verificate senza W57 se la responsabilità per la conferma resta aperta. Se mancano pagine wiki, verificate l'indicizzazione, la generazione automatica e lo stato di elaborazione. Per una citazione esatta leggete W57 nell'originale.

## Dieci domande da copiare

La prima domanda corrisponde al test. Le altre nove domande sono esercizi per la vostra base di conoscenza. I riferimenti alle fonti nelle registrazioni si riferiscono ai dati di esempio.

1. Come si svolge il cambio fornitore per P7? Indica le responsabilità e collega le pagine wiki.
2. Quali passaggi compie l’ufficio acquisti dopo la ricezione di una disdetta?
3. Quali prove verifica l'assicurazione qualità?
4. Chi conferma il passaggio?
5. Come procede il team quando manca una data?
6. Perché una bozza non è sufficiente per il passaggio?
7. Dove trovo le istruzioni operative originali per il passaggio?
8. Quali articoli dovrebbe leggere prima una nuova collega?
9. Cosa dovrebbe sapere il sostituto su P7 e P8?
10. Quali punti per l'integrazione restano aperti nel wiki?

## Quando è il momento di cambiare

Per il testo esatto utilizzate la ricerca documenti. Se volete sapere quale linea di stabilimento è interessata, verificate le relazioni nel grafo della conoscenza.

[Standard](standard.md) · [Thorough](thorough.md) · [Analista dati DocBits](docbits-data-analyst.md) · [Esperto del grafo di conoscenza](knowledge-graph-expert.md)

## Lavorare in team

Per verifiche ricorrenti può configurare un agente proprio con gli accessi in lettura necessari. Provi l'incarico prima nella chat. Un'eventuale automazione la limiti a una bozza interna e controlli la cronologia prima di ogni utilizzo periodico.

### Istruzione per l'agente proprio

```text
Crea dalle pagine wiki approvate una checklist per la sostituzione. Indica compito, ruolo responsabile e fonte originale. Contrassegna le prove mancanti e le istruzioni obsolete.
```

[Collaborazione di più agenti](../multi-agent.md) · [Configurare agenti propri](../agents.md) · [Automazioni](../automations.md) · [Base di conoscenza e ricerca](../knowledge-bases-and-search.md)

[Tornare alla selezione](../choose-the-right-agent.md)
