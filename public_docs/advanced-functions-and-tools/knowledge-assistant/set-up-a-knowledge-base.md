# Configurare una base di conoscenza

Quando crei una base di conoscenza decidi come DocBits legge i tuoi documenti. Questa pagina spiega ogni scelta con un esempio, così scegli quella giusta al primo tentativo. Alcune scelte non si possono più cambiare quando la base di conoscenza contiene documenti.

{% hint style="info" %}
Nella finestra **Create Knowledge Base** vedi all'inizio solo il nome. Apri la riga **Advanced** per vedere tipo, indicizzazione, descrizione, chunking e le altre impostazioni qui sotto. Le impostazioni di una base di conoscenza esistente si aprono con il simbolo dell'ingranaggio accanto alla scheda **Documents**.
{% endhint %}

## Passaggio 1: scegliere il tipo

| Tipo | Scegli questo quando | Esempio |
| --- | --- | --- |
| **Document-based** | Hai file che le persone leggono: contratti, linee guida, manuali, bolle di consegna. | Una cartella di contratti con i fornitori. Chiedi «Qual è il periodo di preavviso nel contratto con il fornitore X?» e la risposta nomina il contratto. |
| **FAQ Q&A** | Hai già un elenco di domande con risposte fisse. | L'elenco del tuo team di assistenza «Come reimposto la password?» con la risposta approvata. |

* **Document-based** legge file interi e li suddivide in passaggi. È la scelta giusta per la maggior parte delle basi di conoscenza.
* **FAQ Q&A** è pensato per elenchi strutturati di domande e risposte, non per documenti ordinari. Una base di conoscenza FAQ ha le proprie **FAQ Settings** e non offre le impostazioni di indicizzazione, chunking, avanzate e del grafo descritte qui sotto.

{% hint style="warning" %}
Il tipo non può essere cambiato quando la base di conoscenza contiene contenuti.
{% endhint %}

## Passaggio 2: scegliere come indicizzare i documenti

| Indicizzazione | Cosa fa | Scegli questa quando |
| --- | --- | --- |
| **RAG Search** | Suddivide ogni documento in passaggi e li rende ricercabili per significato e per parola chiave. | Vuoi risposte precise da passaggi specifici: «Cosa dice la clausola 7?» |
| **Wiki Knowledge Base** | Costruisce pagine di riepilogo collegate dai tuoi documenti con l'aiuto del modello linguistico. | Vuoi una panoramica e i collegamenti tra gli argomenti: «Quali prodotti consegna questo fornitore?» |

Puoi attivarle entrambe.

{% hint style="warning" %}
Puoi cambiare l'indicizzazione solo finché la base di conoscenza è vuota. Se aggiungi prima i documenti, devi svuotare la base di conoscenza per cambiarla.
{% endhint %}

## Passaggio 3: descrivere la base di conoscenza

La **Knowledge Base Description** (fino a 200 caratteri) dice a persone e agenti che cosa c'è dentro. Gli agenti la leggono per decidere se una domanda appartiene a questa base di conoscenza, quindi una buona descrizione porta le domande giuste nel posto giusto.

Una buona descrizione indica:

* l'argomento («Contratti con i fornitori 2023-2026»),
* il tipo di documenti («contratti e addendum in PDF firmati»),
* per che cosa non serve («niente fatture, si trovano nella base di conoscenza Fatture»).

**Descrizione generata dall'IA:** carica i documenti, attendi che i riepiloghi siano pronti, poi usa **Generate AI description**. DocBits scrive la descrizione dai documenti. Non sovrascrive mai il tuo testo: con **Use as description** la copi nel campo della descrizione (viene tagliata a 200 caratteri), poi salvi. La scheda elenca anche argomenti e domande tipiche e mostra quando è stata generata e da quanti documenti.

{% hint style="info" %}
La generazione richiede una sotto-organizzazione. Se lavori nell'organizzazione principale, scegli prima una sotto-organizzazione. Nell'organizzazione principale non si può creare né caricare nulla.
{% endhint %}

## Passaggio 4: scegliere il tipo di documento (chunking)

DocBits suddivide ogni documento in passaggi (chunk). Chunk troppo piccoli perdono il contesto, chunk troppo grandi rendono le risposte vaghe. I pulsanti **Document kind** inseriscono valori sensati per i casi più comuni. Puoi comunque modificare ogni valore in seguito.

| Tipo di documento | Come viene suddiviso | Scegli questo per |
| --- | --- | --- |
| **Standard** | Sceglie una strategia per documento. I passaggi piccoli restituiscono la sezione circostante. | Documenti misti. Inizia da qui se non sei sicuro. |
| **Scans** | Suddivide per frasi con più sovrapposizione, perché il testo letto dalle scansioni non ha titoli. | Lettere scansionate, fax, pagine fotografate. |
| **Long reports** | Suddivide in corrispondenza dei titoli in passaggi più grandi e restituisce la sezione circostante. | Relazioni annuali, rapporti di audit, manuali con capitoli. |
| **Tables / Excel** | Mantiene unite le tabelle senza sovrapposizione. I riepiloghi nominano il foglio e ogni colonna. | Listini prezzi, elenchi di magazzino, fogli di calcolo. |
| **Contracts** | Suddivide in corrispondenza di clausole e titoli con sovrapposizione, così una clausola mantiene il suo contesto. Tedesco e inglese. | Contratti, condizioni generali, contratti quadro. |
| **Custom** | Compare automaticamente quando i tuoi valori non corrispondono a nessuna preimpostazione. DocBits indica quella più vicina. | Tutto ciò che hai regolato tu. |

In **Chunking Settings** puoi anche impostare la dimensione dei chunk, la sovrapposizione tra i chunk, il chunking parent-child e indicazioni sulla lingua. **Preview chunking** ti permette di incollare un testo di esempio e vedere come verrebbe suddiviso, senza caricare un documento.

{% hint style="warning" %}
Controlla i tuoi valori dopo aver salvato le impostazioni di chunking. In test precedenti il salvataggio della dimensione della sezione non sempre ha avuto effetto.
{% endhint %}

## Passaggio 5: impostazioni avanzate

Sono tutte facoltative. Cambiano il tempo necessario per elaborare un documento.

| Impostazione | Cosa fa | Esempio |
| --- | --- | --- |
| **AI Question Generation** | Scrive domande correlate per ogni passaggio mentre il documento viene letto. Aiuta la ricerca a trovare un passaggio quando qualcuno chiede con altre parole. L'elaborazione richiede più tempo. Puoi impostare il modello, il numero di domande (da 1 a 10) e le istruzioni. | Istruzione: «Scrivi le domande come le farebbe un buyer dell'ufficio acquisti.» |
| **Automatic Tagging** | Dopo la lettura sceglie tag adatti tra quelli che hai già creato. Non crea né elimina mai tag e costa una chiamata aggiuntiva al modello. Puoi limitare i tag per documento e saltare i documenti che hanno già tag. | I tag «Contratto», «Fattura», «Offerta» vengono assegnati automaticamente. |
| **Auto-generate knowledge base description** | Mantiene aggiornata la descrizione dopo che i documenti sono stati aggiunti, rimossi o riassunti di nuovo. | Una base di conoscenza che cresce ogni settimana. |
| **Table Metadata Instructions** | Aggiunge contesto aziendale ai riepiloghi dei file CSV ed Excel. | «Questo è un listino prezzi. Gli importi sono in EUR e per 100 pezzi.» |

## Passaggio 6: Knowledge Graph

Il **Knowledge Graph** è un'impostazione separata. Compare in **Indexing & Parsing** solo quando il tuo amministratore ha attivato la funzione **Knowledge graph** per l'organizzazione e lavori in una sotto-organizzazione. Attiva **Enable Entity-Relationship Extraction** e DocBits legge il testo e trova le cose che contiene (entità, come aziende, persone o prodotti) e come sono collegate (relazioni).

Esempio: dalla frase «Müller GmbH consegna la pompa P-200 allo stabilimento di Amburgo» il grafo conserva *Müller GmbH*, *pompa P-200* e *Amburgo* come entità, con le relazioni «consegna» e «si trova a».

Puoi inserire i tipi di relazione da cercare, aggiungere istruzioni come «concentrati su parti del contratto, importi e date» e provare l'estrazione con un testo di esempio prima di usarla.

{% hint style="info" %}
Non è la stessa cosa del grafo dei collegamenti all'interno di un Wiki. Il grafo del Wiki mostra i rinvii tra le pagine del Wiki. Il Knowledge Graph mostra entità e relazioni estratte dal tuo testo. Il risultato viene mostrato nel [Knowledge Graph Explorer](../knowledge-graph-explorer.md).
{% endhint %}

<figure><img src="../../.gitbook/assets/cb-knowledge-bases-it.png" alt="Scheda Knowledge Base con il pulsante Create Knowledge Base, un avviso sulle basi di conoscenza organisation-wide e le schede delle basi di conoscenza con il numero di documenti"><figcaption><p>La scheda Knowledge Base.</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/cb-kb-create-it.png" alt="Finestra Create Knowledge Base, Basic Information, con nome, tipo Document-based o FAQ Q&A, strategia di indicizzazione RAG Search o Wiki Knowledge Base e descrizione"><figcaption><p>La finestra «Create Knowledge Base».</p></figcaption></figure>

## Passi successivi

* [Che cos'è la knowledge base di DocBits?](what-is-the-knowledge-base.md)
* [Attività e dove trovarle](tasks-and-where-to-find-them.md)
* [Scegliere l'agente giusto](choose-the-right-agent.md)
