# Scegliere l'agente giusto

## Quale agente è adatto alla mia domanda?

Demo Nord interromperà le forniture di P7. L’ufficio acquisti deve chiarire tre punti. Quando termineranno le forniture? Quanto valgono gli ordini confermati? Quali stabilimenti hanno bisogno di un’alternativa? Scelga l’agente in base alla domanda a cui vuole rispondere.

Queste cinque voci sono agenti integrati. La selezione del modello linguistico è un'impostazione separata. Gli agenti propri si possono configurare separatamente per incarichi fissi e fonti di dati.

<figure><img src="../../.gitbook/assets/cb-select-it-choice.png" alt="Quale agente è adatto alla mia domanda?"><figcaption><p>Quale agente è adatto alla mia domanda?</p></figcaption></figure>

| La sua domanda | Agente nella chat | Che cosa verifica |
| --- | --- | --- |
| Trovare una data | [Standard](choose-the-right-agent/standard.md) | Ricezione e fine fornitura |
| Confrontare più documenti | [Thorough](choose-the-right-agent/thorough.md) | Norma ed eccezione |
| Comprendere una procedura | [Domande al wiki](choose-the-right-agent/wiki-questioner.md) | Competenze e passaggi di verifica |
| Calcolare con tabelle | [Analista dati DocBits](choose-the-right-agent/docbits-data-analyst.md) | Importo e righe escluse |
| Monitorare dipendenze | [Esperto del grafo di conoscenza](choose-the-right-agent/knowledge-graph-expert.md) | Collegamento e documento originale |

<figure><img src="../../.gitbook/assets/cb-select-it-menu.png" alt="Voce nel menu di selezione"><figcaption><p>Voce nel menu di selezione</p></figcaption></figure>

Nelle versioni più vecchie le prime due voci possono chiamarsi ancora Quick Answer e Smart Reasoning. L'ordine e gli agenti visibili dipendono dalle funzioni abilitate.

Alcuni nomi nelle schermate sono in tedesco. Ecco a quali agenti corrispondono. **Domande al wiki** ↔ Wiki-Fragen · **Analista dati DocBits** ↔ DocBits Datenanalyst · **Esperto del grafo di conoscenza** ↔ Wissensgraph-Experte

## Come preparare l'esercizio

[Scaricare il pacchetto di esercizio (ZIP)](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/it/public_docs/.gitbook/assets/P7-V57-it.zip)

Lo ZIP contiene sei PDF fittizi e un file CSV. Estragga il contenuto. Per il primo tentativo basta K57.pdf. Per il confronto di tutti e cinque gli agenti le serve una base di conoscenza di esercizio propria.

### Avvio rapido con un file

Per la domanda rapida potete caricare K57.pdf direttamente in una nuova chat. Per gli esercizi wiki e grafo un semplice allegato non è sufficiente.

### File

1. Apre in Company Brain le basi di conoscenza. Crei una base di conoscenza basata su documenti e la chiami P7 Demo · V57. Utilizzi un'area di test con accesso limitato.
2. Prima di caricare i file, apra le impostazioni avanzate. Attivi la ricerca RAG per i passaggi di testo. Per l’esercizio sul wiki attivi anche la creazione automatica delle pagine. Per estrarre le relazioni, segua prima la guida al grafo della conoscenza.
3. Salvi la base di conoscenza. Aggiunga come documenti i sette file estratti e avvii l'elaborazione. Controlli l'elenco dei file. Un testo ricercabile non significa ancora che anche wiki e grafo siano pronti.

[Attivare il grafo della conoscenza](choose-the-right-agent/knowledge-graph-expert.md)

<figure><img src="../../.gitbook/assets/cb-select-it-index.png" alt="Base di conoscenza e ricerca"><figcaption><p>Base di conoscenza e ricerca</p></figcaption></figure>

Apra una nuova chat. Faccia clic sul nome dell’agente sotto il campo del messaggio e selezioni quello indicato nella tabella. Digiti @V57 e scelga la base di conoscenza nei risultati. Se seleziona un solo file, la ricerca si limiterà a quel file.

Prima dell'invio controlli il nome sopra il campo di input. Rimuova le fonti estranee con la croce. Limiti ulteriormente l'accesso tramite le autorizzazioni.

Se vedete solo singoli file, verificate di essere nell'organizzazione corretta e di disporre di diritti di lettura sulla base di conoscenze. Selezionate tra i risultati la raccolta con l'icona della cartella.

## Un caso, cinque punti di vista

La registrazione mostra un test con gli originali tedeschi dei file di esercizio. Nel download trova la versione nella sua lingua. Identificativi dei file e numeri restano invariati. Formulazioni e riferimenti possono differire.

### 1 · [Standard](choose-the-right-agent/standard.md)

A quale data termina secondo K57 la fornitura di P7? Indica la fonte.

<figure><img src="../../.gitbook/assets/cb-select-it-out1.png" alt="Standard · K57.pdf"><figcaption><p>Standard · K57.pdf</p></figcaption></figure>

K57 conferma la data di fine fornitura per P7 al 30.09.2027. Il 15.06.2027 è la data di ricezione del documento. Questa fonte non dice nulla su P8.

### 2 · [Thorough](choose-the-right-agent/thorough.md)

Confronta V57, N57 e K57. Quando termina la fornitura di P7 e P8? Documenta entrambe le date.

<figure><img src="../../.gitbook/assets/cb-select-it-out2.png" alt="Thorough · V57.pdf · N57.pdf · K57.pdf"><figcaption><p>Thorough · V57.pdf · N57.pdf · K57.pdf</p></figcaption></figure>

V57 indica il 31.12.2027. N57 anticipa la fine solo per P7 al 30.09.2027. K57 conferma questa data. P8 resta al 31.12.2027. Gli Acquisti hanno bisogno di un'alternativa più rapida per P7.

### 3 · [Domande al wiki](choose-the-right-agent/wiki-questioner.md)

Come si svolge il cambio fornitore per P7? Indica le responsabilità e collega le pagine wiki.

<figure><img src="../../.gitbook/assets/cb-select-it-out3.png" alt="Domande al wiki · W57.pdf"><figcaption><p>Domande al wiki · W57.pdf</p></figcaption></figure>

Gli Acquisti registrano la disdetta e individuano gli stabilimenti. L'assicurazione qualità verifica Z17 e Z18. Se manca una data, richiede informazioni per iscritto. Solo dopo la verifica la direzione di stabilimento conferma il passaggio.

### 4 · [Analista dati DocBits](choose-the-right-agent/docbits-data-analyst.md)

Qual è il valore netto confermato per P7 per singolo stabilimento e nel totale? Moltiplica la quantità per il prezzo unitario ed escludi gli ordini annullati.

<figure><img src="../../.gitbook/assets/cb-select-it-out4.png" alt="Analista dati DocBits · B57.csv · B57.pdf"><figcaption><p>Analista dati DocBits · B57.csv · B57.pdf</p></figcaption></figure>

Per P7, B01 e B02 nello stabilimento Nord danno complessivamente 1900 EUR. B03 nello stabilimento Sud dà 1200 EUR. Il valore netto confermato è 3100 EUR. B04 è annullato e B05 appartiene a P8. L'importo è un valore d'ordine, non una previsione di costi aggiuntivi.

### 5 · [Esperto del grafo di conoscenza](choose-the-right-agent/knowledge-graph-expert.md)

Quali stabilimenti e linee sono collegati a Demo Nord tramite P7? Mostra le relazioni con le fonti.

<figure><img src="../../.gitbook/assets/cb-select-it-out5.png" alt="Esperto del grafo di conoscenza · R57.pdf"><figcaption><p>Esperto del grafo di conoscenza · R57.pdf</p></figcaption></figure>

Demo Nord fornisce P7. Lo stabilimento Nord utilizza P7 in L1 e lo stabilimento Sud in L2. Lo stabilimento Ovest utilizza P8 in L3. Il solo fornitore comune non rende ancora L3 una linea interessata.

## Cinque risultati per il passaggio di consegne

Raccogli i cinque risultati verificati in una tabella con fonte, rilievo, domanda aperta e persona responsabile. Il cambio nel menu di selezione non trasferisce automaticamente un incarico. In caso di delega verifichi le chiamate agli strumenti e il completamento di ogni incarico. Se la funzione manca, trasferisca i risultati manualmente.

```text
Riassumi esclusivamente i rilievi verificati sul cambio fornitore. Separa date finali, valore d'ordine confermato, linee interessate, prove mancanti e responsabilità. Indica la fonte per ogni affermazione. Segnala le lacune. Non innescare ordini, approvazioni o messaggi.
```

### Testare due sottocompiti nella stessa chat

Per questo esercizio selezioni il secondo agente nell'elenco. Avvia una nuova chat. L'incarico contiene i dati già verificati. In questo modo testi la delega. Per la ricerca nei documenti originali utilizza le singole esercitazioni.

```text
Avvia due subagenti in parallelo con spawn_agent. Usa solo questi dati di esercizio verificati. A verifica le scadenze da V57 e N57. B verifica l'entità da R57 e B57. V57 scade il 31.12.2027, N57 porta P7 al 30.09.2027. R57 indica P7 in L1 e L2, P8 in L3. Il valore confermato di P7 secondo B57 è 3100 EUR. Attendi entrambi e riassumi i risultati per gli acquisti in massimo tre frasi. Nessuna spedizione, nessuna approvazione. Se non riesci ad avviare entrambi i sottoagenti, indica quale non è partito. Rispondi in italiano in massimo tre brevi frasi indicando le fonti.
```

Aprite le chiamate agli strumenti e cercate due incarichi completati. Due paragrafi nella risposta non sono sufficienti come prova. I ruoli A e B valgono per questo incarico. Le cinque voci nel menu non vengono eseguite automaticamente insieme.

<figure><img src="../../.gitbook/assets/cb-select-it-joint.png" alt="Verificare le chiamate agli strumenti"><figcaption><p>Verificare le chiamate agli strumenti</p></figcaption></figure>

[Collaborazione di più agenti](multi-agent.md) · [Configurare agenti propri](agents.md) · [Automazioni](automations.md) · [Base di conoscenza e ricerca](knowledge-bases-and-search.md)

## Provare da soli ora

Per il primo tentativo scelga un caso con risultato noto. Sostituisca poi i file di esercizio con documenti propri autorizzati. Verifichi prima un caso con documenti completi e poi un caso con una lacuna.

[Collaborazione di più agenti · 12](multi-agent-use-cases.md)

## Assistenti dei modelli settoriali

I **Custom Agents** nell'elenco sono gli assistenti dei tuoi modelli settoriali (vedi [Modelli settoriali](industry-templates/README.md)). Sono pronti per i documenti di un settore: ognuno ha istruzioni fisse e lavora con le basi di conoscenza del proprio modello. Tutti lavorano in più passaggi e usano la ricerca, la lettura e l'elenco dei documenti; alcuni possono anche farti una domanda.

Quando ne scegli uno, le sue basi di conoscenza compaiono come chip sopra il campo di input. Per domande sui documenti del tuo settore, scegli l'assistente corrispondente invece di un agente integrato.

## Scegliere le basi di conoscenza

Gli agenti integrati sono impostati per cercare in tutte le basi di conoscenza che puoi leggere. I chip sopra il campo di input mostrano quali basi di conoscenza vengono usate; puoi rimuoverne una con la sua **×** per restringere la ricerca. Poche basi di conoscenza pertinenti danno risposte più precise.

## Wiki e grafo della conoscenza: cosa aspettarsi

I due agenti specializzati sono utili solo su basi di conoscenza che hanno il relativo indice. Otto dei nove modelli settoriali usano la ricerca documentale standard («RAG Search») e non hanno né un Wiki né un grafo della conoscenza. Il modello **Diritto e contratti** costruisce un grafo della conoscenza nella sua base di conoscenza **Contracts and amendments** (vedi [Diritto e contratti](industry-templates/legal-and-contracts.md)). L'opzione Wiki e l'impostazione del grafo della conoscenza sono disponibili nelle impostazioni della base di conoscenza ed entrambi gli agenti compaiono nell'elenco degli agenti. Abbiamo testato Wiki e grafo della conoscenza su basi di conoscenza demo separate, non end-to-end sui modelli settoriali.
## Che cosa è abilitato nel suo ambiente?

In Impostazioni, Organizzazione, Funzioni vede lo stato di ogni funzione. Vale per la sua organizzazione e può differire dal nostro ambiente di prova.

* **Attivo:** l'organizzazione consente la funzione. Ad esempio, i modelli che ha aggiunto lei stesso sono utilizzabili solo finché la funzione dei modelli propri (**Own models**) è su **Attivo**.
* **Disattivo:** la funzione è offerta, ma disattivata. Verifichi i prerequisiti; poi un amministratore può attivarla.
* **Non ancora disponibile:** la funzione al momento non è offerta nel suo ambiente e non può attivarla.

Nel nostro ambiente di prova (verificato il 14 dicembre 2026) erano attivati modelli propri e servizi MCP. Ricerca web, fonti di dati esterne, ambiente di codice e canali mostravano Non ancora disponibile. È un esempio, non una promessa: non ci impegniamo su queste funzioni né su un canale o connettore specifico per il suo ambiente. Fa fede ciò che viene mostrato in Impostazioni, Organizzazione, Funzioni. La presenza di un interruttore non prova da sola una connessione utilizzabile.

[Amministrazione](administration.md) · [Come far collaborare più agenti](multi-agent.md)

Vedi anche: [Attività e dove trovarle](tasks-and-where-to-find-them.md#fare-una-domanda-e-aprire-la-fonte) e [Cosa può e cosa non può fare](what-it-can-and-cannot-do.md).
