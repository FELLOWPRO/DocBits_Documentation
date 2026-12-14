# Analista dati DocBits · Calcolare con tabelle

Gli Acquisti necessitano di un importo per gli ordini interessati. Le righe relative a P8 e agli ordini annullati falsano il totale.

## Come preparare l'esercizio

[Scaricare il pacchetto di esercizio (ZIP)](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/it/public_docs/.gitbook/assets/P7-V57-it.zip)

Lo ZIP contiene sei PDF fittizi e un file CSV. Estragga il contenuto. Per il primo tentativo basta K57.pdf. Per il confronto di tutti e cinque gli agenti le serve una base di conoscenza di esercizio propria.

**File** · B57.csv · B57.pdf

1. Apre in Company Brain le basi di conoscenza. Crei una base di conoscenza basata su documenti e la chiami P7 Demo · V57. Utilizzi un'area di test con accesso limitato.
2. Prima di caricare i file, apra le impostazioni avanzate. Attivi la ricerca RAG per i passaggi di testo. Per l’esercizio sul wiki attivi anche la creazione automatica delle pagine. Per estrarre le relazioni, segua prima la guida al grafo della conoscenza.

Salvi la base di conoscenza. Aggiunga come documenti i sette file estratti e avvii l'elaborazione. Controlli l'elenco dei file. Un testo ricercabile non significa ancora che anche wiki e grafo siano pronti.

## Provare nella chat

1. Apra una nuova chat. Faccia clic sul nome dell’agente sotto il campo del messaggio e selezioni quello indicato nella tabella. Digiti @V57 e scelga la base di conoscenza nei risultati. Se seleziona un solo file, la ricerca si limiterà a quel file.
2. Prima dell'invio controlli il nome sopra il campo di input. Rimuova le fonti estranee con la croce. Limiti ulteriormente l'accesso tramite le autorizzazioni.
3. Selezionate la base di conoscenza con B57.csv. Leggete la regola di calcolo in B57.pdf. Chiedete prodotto, stato, quantità e prezzo unitario. Fatevi indicare le righe utilizzate e confrontate il totale con la tabella originale.

**Analista dati DocBits** ↔ DocBits Datenanalyst

Se vedete solo singoli file, verificate di essere nell'organizzazione corretta e di disporre di diritti di lettura sulla base di conoscenze. Selezionate tra i risultati la raccolta con l'icona della cartella.

```text
Qual è il valore netto confermato per P7 per singolo stabilimento e nel totale? Moltiplica la quantità per il prezzo unitario ed escludi gli ordini annullati. Rispondi in italiano in massimo tre brevi frasi indicando le fonti.
```

<figure><img src="../../../.gitbook/assets/cb-select-it-in4.png" alt="Domanda di partenza · Analista dati DocBits"><figcaption><p>Domanda di partenza · Analista dati DocBits</p></figcaption></figure>

## Risposta dal test

La registrazione mostra un test con gli originali tedeschi dei file di esercizio. Nel download trova la versione nella sua lingua. Identificativi dei file e numeri restano invariati. Formulazioni e riferimenti possono differire.

<figure><img src="../../../.gitbook/assets/cb-select-it-out4.png" alt="Analista dati DocBits · B57.csv · B57.pdf"><figcaption><p>Analista dati DocBits · B57.csv · B57.pdf</p></figcaption></figure>

Apre la fonte indicata e confronti la risposta con la soluzione di controllo. Se manca un collegamento alla fonte, apra il file direttamente nella base di conoscenza. La risposta da sola non indica quali strumenti ha usato l’agente.

### Soluzione di controllo

Per P7, B01 e B02 nello stabilimento Nord danno complessivamente 1900 EUR. B03 nello stabilimento Sud dà 1200 EUR. Il valore netto confermato è 3100 EUR. B04 è annullato e B05 appartiene a P8. L'importo è un valore d'ordine, non una previsione di costi aggiuntivi.

Il file CSV non riporta la valuta. B57.pdf specifica che i prezzi unitari sono in euro.

Solo gli ordini confermati per P7 concorrono al valore netto interessato. La colonna quantità contiene numeri di pezzi. Il prezzo unitario è indicato in EUR. Le righe annullate non sono conteggiate.

| Ordine | Stabilimento | Prodotto | Stato | Quantità | Prezzo unitario (EUR) |
| --- | --- | --- | --- | --- | --- |
| B01 | Nord | P7 | Confermato | 10 | 120 |
| B02 | Nord | P7 | Confermato | 5 | 140 |
| B03 | Sud | P7 | Confermato | 8 | 150 |
| B04 | Nord | P7 | Annullato | 3 | 120 |
| B05 | Ovest | P8 | Confermato | 2 | 200 |

**B01 + B02 + B03** · 10 × 120 + 5 × 140 + 8 × 150 = **3100 EUR**

### Se manca qualcosa

Se la tabella non viene trovata, verificate l'importazione del file CSV o Excel e i nomi delle colonne. B57.pdf da solo non contiene importi. In caso di deviazione controllate stato, prodotto e formato dei numeri.

## Dieci domande da copiare

La prima domanda corrisponde al test. Le altre nove domande sono esercizi per la vostra base di conoscenza. I riferimenti alle fonti nelle registrazioni si riferiscono ai dati di esempio.

1. Qual è il valore netto confermato per P7 per singolo stabilimento e nel totale? Moltiplica la quantità per il prezzo unitario ed escludi gli ordini annullati.
2. Quanti ordini confermati per P7 contiene la tabella?
3. Quanti pezzi di P7 sono confermati per ogni stabilimento?
4. Qual è il valore dell'ordine annullato?
5. Quali righe hai utilizzato per il valore confermato di P7?
6. Qual è il valore netto confermato di P8?
7. Qual è la differenza tra i valori confermati di P7 e P8?
8. Quale quota del valore confermato di P7 spetta allo stabilimento Sud?
9. Qual sarebbe il risultato per P7 se si includesse erroneamente l’ordine annullato?
10. Le somme dei singoli stabilimenti corrispondono al valore totale di tutti gli ordini confermati?

## Quando è il momento di cambiare

Se volete sapere se l'ordine viene registrato nella variante contrattuale, passate al confronto contrattuale. Per il collegamento tra ordine e linea vi serve anche una prova di impiego.

[Standard](standard.md) · [Thorough](thorough.md) · [Domande al wiki](wiki-questioner.md) · [Esperto del grafo di conoscenza](knowledge-graph-expert.md)

## Lavorare in team

Per verifiche ricorrenti può configurare un agente proprio con gli accessi in lettura necessari. Provi l'incarico prima nella chat. Un'eventuale automazione la limiti a una bozza interna e controlli la cronologia prima di ogni utilizzo periodico.

### Istruzione per l'agente proprio

```text
Calcola per ogni nuovo elenco ordini i valori netti confermati per prodotto e stabilimento. Indica filtri, righe utilizzate e un totale di controllo. Sottoponi le righe incomplete alla verifica.
```

[Collaborazione di più agenti](../multi-agent.md) · [Configurare agenti propri](../agents.md) · [Automazioni](../automations.md) · [Base di conoscenza e ricerca](../knowledge-bases-and-search.md)

[Tornare alla selezione](../choose-the-right-agent.md)
