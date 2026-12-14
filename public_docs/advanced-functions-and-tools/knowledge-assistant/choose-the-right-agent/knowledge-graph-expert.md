# Esperto del grafo di conoscenza · Monitorare dipendenze

Demo Nord fornisce P7 e P8. A settembre termineranno solo le forniture di P7. Per quali linee di produzione occorrerà trovare un’alternativa entro quella data?

## Come preparare l'esercizio

[Scaricare il pacchetto di esercizio (ZIP)](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/it/public_docs/.gitbook/assets/P7-V57-it.zip)

Lo ZIP contiene sei PDF fittizi e un file CSV. Estragga il contenuto. Per il primo tentativo basta K57.pdf. Per il confronto di tutti e cinque gli agenti le serve una base di conoscenza di esercizio propria.

**File** · R57.pdf

1. Apre in Company Brain le basi di conoscenza. Crei una base di conoscenza basata su documenti e la chiami P7 Demo · V57. Utilizzi un'area di test con accesso limitato.
2. Prima di caricare i file, apra le impostazioni avanzate. Attivi la ricerca RAG per i passaggi di testo. Per l’esercizio sul wiki attivi anche la creazione automatica delle pagine. Per estrarre le relazioni, segua prima la guida al grafo della conoscenza.

## Attivare il grafo della conoscenza

La voce manca nella chat? Controlli prima l'organizzazione e poi la singola base di conoscenza. Le servono le autorizzazioni di gestione adeguate. Se non vede l'area dell'organizzazione, si rivolga all'amministrazione.

### 1. Abilitare a livello di organizzazione

Apre in Company Brain le impostazioni e passi a Organizzazione. Cerchi il grafo della conoscenza tra le funzioni. Controlli di trovarsi nell'organizzazione desiderata. L'interruttore vale per l'intera organizzazione.

Se alcune voci sono in inglese, cerchi **Knowledge graph** nelle impostazioni dell’organizzazione e **Advanced** nella base di conoscenza.

<figure><img src="../../../.gitbook/assets/cb-select-it-setting.png" alt="Abilitare a livello di organizzazione"><figcaption><p>Abilitare a livello di organizzazione</p></figcaption></figure>

Attivi l'interruttore e attenda la conferma. Secondo l'interfaccia la modifica può richiedere fino a 30 secondi. Apra poi di nuovo Company Brain e controlli la selezione degli agenti. Una finestra già aperta potrebbe mostrare ancora lo stato precedente.

Se manca ancora la voce, apra le basi di conoscenza, attenda che appaia l’elenco e avvii una nuova chat da lì. Controlli di nuovo il menu.

### 2. Attivare l'estrazione nella base di conoscenza

Apre le impostazioni della base di conoscenza di esercizio. Espanda Avanzate, selezioni Grafo della conoscenza e attivi l'estrazione di entità e relazioni. Le entità sono qui fornitore, pompa, stabilimento e linea. Nel menu la voce può apparire come «Grafico della conoscenza».

<figure><img src="../../../.gitbook/assets/cb-select-it-graph.png" alt="Attivare l&#x27;estrazione nella base di conoscenza"><figcaption><p>Attivare l&#x27;estrazione nella base di conoscenza</p></figcaption></figure>

### 3. Selezionare i tipi di relazione

Inserisca in basso i tre tipi di relazione singolarmente. Dopo ogni termine faccia clic sul suggerimento. Controlli che restino tre voci separate con una piccola croce. Il testo inserito da solo può scomparire uscendo dal campo.

`fornisce` · `utilizza` · `gestisce`

I tre termini qui sotto descrivono relazioni nell'esempio. Per i vostri file utilizzate le denominazioni usuali lì. La ricerca automatica di nuovi tipi di relazione non è necessaria per questo esercizio.

<figure><img src="../../../.gitbook/assets/cb-select-it-tags.png" alt="Selezionare i tipi di relazione"><figcaption><p>Selezionare i tipi di relazione</p></figcaption></figure>

### 4. Provare con un testo di esempio

Copi il paragrafo seguente da R57 nel campo del testo di esempio. Avii l'estrazione. Controlli l'elenco delle relazioni da sinistra a destra. Se appare solo un messaggio di errore generico, verifichi prima i tipi di relazione selezionati.

```text
Demo Nord fornisce P7. Lo stabilimento Nord utilizza P7 nella linea L1. Lo stabilimento Sud utilizza P7 nella linea L2. Lo stabilimento Ovest utilizza esclusivamente P8 nella linea L3. Il passaggio riguarda le linee che impiegano P7. Non sono disponibili informazioni sui sottofornitori.
```

Durante il test erano visibili quattro relazioni. Una collega Demo Nord a P7. Le linee erano indicate nel testo. Verifichi se il grafo contiene anche il collegamento dallo stabilimento alla linea. Una lacuna nel grafo non dimostra un malfunzionamento.

Salvi le impostazioni e aggiunga i file. Per i documenti già presenti verifichi se sono state generate relazioni. Se necessario provi una nuova elaborazione su una copia di esercizio separata.

Nel wiki la vista del grafo mostra riferimenti tra pagine. Per la domanda specialistica le servono le relazioni estratte dai documenti. Richieda le fonti quando un collegamento compare solo nel riassunto.

Salvi la base di conoscenza. Aggiunga come documenti i sette file estratti e avvii l'elaborazione. Controlli l'elenco dei file. Un testo ricercabile non significa ancora che anche wiki e grafo siano pronti.

## Provare nella chat

1. Apra una nuova chat. Faccia clic sul nome dell’agente sotto il campo del messaggio e selezioni quello indicato nella tabella. Digiti @V57 e scelga la base di conoscenza nei risultati. Se seleziona un solo file, la ricerca si limiterà a quel file.
2. Prima dell'invio controlli il nome sopra il campo di input. Rimuova le fonti estranee con la croce. Limiti ulteriormente l'accesso tramite le autorizzazioni.
3. Configurate l'estrazione come descritto di seguito. Chiedete il percorso dal fornitore al prodotto, allo stabilimento e alla linea. Aprite R57 e verificate ogni collegamento singolarmente.

**Esperto del grafo di conoscenza** ↔ Wissensgraph-Experte

Se vedete solo singoli file, verificate di essere nell'organizzazione corretta e di disporre di diritti di lettura sulla base di conoscenze. Selezionate tra i risultati la raccolta con l'icona della cartella.

```text
Quali stabilimenti e linee sono collegati a Demo Nord tramite P7? Mostra le relazioni con le fonti. Rispondi in italiano in massimo tre brevi frasi indicando le fonti.
```

<figure><img src="../../../.gitbook/assets/cb-select-it-in5.png" alt="Domanda di partenza · Esperto del grafo di conoscenza"><figcaption><p>Domanda di partenza · Esperto del grafo di conoscenza</p></figcaption></figure>

## Risposta dal test

La registrazione mostra un test con gli originali tedeschi dei file di esercizio. Nel download trova la versione nella sua lingua. Identificativi dei file e numeri restano invariati. Formulazioni e riferimenti possono differire.

<figure><img src="../../../.gitbook/assets/cb-select-it-out5.png" alt="Esperto del grafo di conoscenza · R57.pdf"><figcaption><p>Esperto del grafo di conoscenza · R57.pdf</p></figcaption></figure>

<figure><img src="../../../.gitbook/assets/cb-select-it-proof.png" alt="Verificare le chiamate agli strumenti"><figcaption><p>Verificare le chiamate agli strumenti</p></figcaption></figure>

Apre la fonte indicata e confronti la risposta con la soluzione di controllo. Se manca un collegamento alla fonte, apra il file direttamente nella base di conoscenza. La risposta da sola non indica quali strumenti ha usato l’agente.

### Soluzione di controllo

Demo Nord fornisce P7. Lo stabilimento Nord utilizza P7 in L1 e lo stabilimento Sud in L2. Lo stabilimento Ovest utilizza P8 in L3. Il solo fornitore comune non rende ancora L3 una linea interessata.

### Se manca qualcosa

Senza R57 mancano le indicazioni sulle linee. Una ricerca testuale può fornire una risposta anche se nel grafo manca un arco. Verificate le chiamate agli strumenti e l'elenco delle relazioni prima di considerare un collegamento come estratto.

## Dieci domande da copiare

La prima domanda corrisponde al test. Le altre nove domande sono esercizi per la vostra base di conoscenza. I riferimenti alle fonti nelle registrazioni si riferiscono ai dati di esempio.

1. Quali stabilimenti e linee sono collegati a Demo Nord tramite P7? Mostra le relazioni con le fonti.
2. Quali prodotti fornisce Demo Nord secondo le fonti?
3. Quale linea nello stabilimento Nord utilizza P7?
4. Quale pompa viene utilizzata in L2?
5. Perché L3 non fa parte del passaggio da P7?
6. Quali stabilimenti dipendono dallo stesso tipo di pompa?
7. Quali prove sono collegate a P7?
8. Quale collegamento esiste tra Demo Nord e lo stabilimento Ovest?
9. Per quali collegamenti manca una prova sui subfornitori?
10. Quali linee dovrebbe contattare l’ufficio acquisti in caso di guasto di P7?

## Quando è il momento di cambiare

Per il calcolo del valore dell'ordine utilizzate l'agente tabelle. Per norme o competenze aprite il wiki.

[Standard](standard.md) · [Thorough](thorough.md) · [Domande al wiki](wiki-questioner.md) · [Analista dati DocBits](docbits-data-analyst.md)

## Lavorare in team

Per verifiche ricorrenti può configurare un agente proprio con gli accessi in lettura necessari. Provi l'incarico prima nella chat. Un'eventuale automazione la limiti a una bozza interna e controlli la cronologia prima di ogni utilizzo periodico.

### Istruzione per l'agente proprio

```text
Determina per ogni segnalazione del fornitore i prodotti, gli stabilimenti e le linee interessati. Indica la fonte per ogni collegamento. Contrassegna i collegamenti indiretti e le prove mancanti per la direzione di stabilimento.
```

[Collaborazione di più agenti](../multi-agent.md) · [Configurare agenti propri](../agents.md) · [Automazioni](../automations.md) · [Base di conoscenza e ricerca](../knowledge-bases-and-search.md)

[Tornare alla selezione](../choose-the-right-agent.md)
