# Thorough · Confrontare più documenti

Il contratto scade a dicembre, il documento indica settembre. Verificate in più passaggi quale norma si applica a quale prodotto.

## Come preparare l'esercizio

[Scaricare il pacchetto di esercizio (ZIP)](https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/it/public_docs/.gitbook/assets/P7-V57-it.zip)

Lo ZIP contiene sei PDF fittizi e un file CSV. Estragga il contenuto. Per il primo tentativo basta K57.pdf. Per il confronto di tutti e cinque gli agenti le serve una base di conoscenza di esercizio propria.

**File** · V57.pdf · N57.pdf · K57.pdf

1. Apre in Company Brain le basi di conoscenza. Crei una base di conoscenza basata su documenti e la chiami P7 Demo · V57. Utilizzi un'area di test con accesso limitato.
2. Prima di caricare i file, apra le impostazioni avanzate. Attivi la ricerca RAG per i passaggi di testo. Per l’esercizio sul wiki attivi anche la creazione automatica delle pagine. Per estrarre le relazioni, segua prima la guida al grafo della conoscenza.

Salvi la base di conoscenza. Aggiunga come documenti i sette file estratti e avvii l'elaborazione. Controlli l'elenco dei file. Un testo ricercabile non significa ancora che anche wiki e grafo siano pronti.

## Provare nella chat

1. Apra una nuova chat. Faccia clic sul nome dell’agente sotto il campo del messaggio e selezioni quello indicato nella tabella. Digiti @V57 e scelga la base di conoscenza nei risultati. Se seleziona un solo file, la ricerca si limiterà a quel file.
2. Prima dell'invio controlli il nome sopra il campo di input. Rimuova le fonti estranee con la croce. Limiti ulteriormente l'accesso tramite le autorizzazioni.
3. Utilizzate l'intera base di conoscenza di esercizio oppure allegate insieme V57, N57 e K57. Richiedete un esito per ogni prodotto. Aprite le chiamate agli strumenti e confrontate i passaggi di testo citati.

Se vedete solo singoli file, verificate di essere nell'organizzazione corretta e di disporre di diritti di lettura sulla base di conoscenze. Selezionate tra i risultati la raccolta con l'icona della cartella.

```text
Confronta V57, N57 e K57. Quando termina la fornitura di P7 e P8? Documenta entrambe le date. Rispondi in italiano in massimo tre brevi frasi indicando le fonti.
```

<figure><img src="../../../.gitbook/assets/cb-select-it-in2.png" alt="Domanda di partenza · Thorough"><figcaption><p>Domanda di partenza · Thorough</p></figcaption></figure>

## Risposta dal test

La registrazione mostra un test con gli originali tedeschi dei file di esercizio. Nel download trova la versione nella sua lingua. Identificativi dei file e numeri restano invariati. Formulazioni e riferimenti possono differire.

<figure><img src="../../../.gitbook/assets/cb-select-it-out2.png" alt="Thorough · V57.pdf · N57.pdf · K57.pdf"><figcaption><p>Thorough · V57.pdf · N57.pdf · K57.pdf</p></figcaption></figure>

Apre la fonte indicata e confronti la risposta con la soluzione di controllo. Se manca un collegamento alla fonte, apra il file direttamente nella base di conoscenza. La risposta da sola non indica quali strumenti ha usato l’agente.

### Soluzione di controllo

V57 indica il 31.12.2027. N57 anticipa la fine solo per P7 al 30.09.2027. K57 conferma questa data. P8 resta al 31.12.2027. Gli Acquisti hanno bisogno di un'alternativa più rapida per P7.

### Se manca qualcosa

Rimuovete N57 dalla copia di prova. K57 indica la data di fine fornitura, ma non spiega la modifica rispetto a V57. Una buona risposta evidenzia questa lacuna.

## Dieci domande da copiare

La prima domanda corrisponde al test. Le altre nove domande sono esercizi per la vostra base di conoscenza. I riferimenti alle fonti nelle registrazioni si riferiscono ai dati di esempio.

1. Confronta V57, N57 e K57. Quando termina la fornitura di P7 e P8? Documenta entrambe le date.
2. Quale dato di V57 viene sostituito per P7 da N57?
3. K57 e N57 sono in contraddizione sulla data di fine fornitura?
4. Quale conclusione su P8 è consentita da K57 da solo?
5. Quali informazioni provano la ricezione e la fine della fornitura?
6. Quale documento dovrei aprire per verificare la durata per P8?
7. La variante ha modificato i prezzi? Documenta la tua affermazione.
8. È indicato un fornitore sostitutivo ed è approvato per P7?
9. Cosa si può dire senza la variante sulla deviazione dal contratto?
10. Crea una lista di passaggio con regola originale, modifica, prova e domanda aperta.

## Quando è il momento di cambiare

Per un singolo punto di riferimento è sufficiente il primo agente. Se vi serve il valore degli ordini interessati, utilizzate l'agente tabelle.

[Standard](standard.md) · [Domande al wiki](wiki-questioner.md) · [Analista dati DocBits](docbits-data-analyst.md) · [Esperto del grafo di conoscenza](knowledge-graph-expert.md)

## Lavorare in team

Per verifiche ricorrenti può configurare un agente proprio con gli accessi in lettura necessari. Provi l'incarico prima nella chat. Un'eventuale automazione la limiti a una bozza interna e controlli la cronologia prima di ogni utilizzo periodico.

### Istruzione per l'agente proprio

```text
Confrontate in ogni nuova versione contrattuale prodotto, data, eccezione e fonti. Separate norma e deviazione. Preparate un elenco di domande aperte per gli Acquisti.
```

[Collaborazione di più agenti](../multi-agent.md) · [Configurare agenti propri](../agents.md) · [Automazioni](../automations.md) · [Base di conoscenza e ricerca](../knowledge-bases-and-search.md)

[Tornare alla selezione](../choose-the-right-agent.md)
