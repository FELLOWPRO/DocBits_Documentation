---
hidden: true
---

# Risoluzione dei problemi

DocBits riceve e legge i messaggi EDI; non li invia. I problemi derivano quindi da uno dei quattro file di configurazione delle [impostazioni EDI](README.md) oppure dal messaggio stesso. Testa con **Sample document** e **Run all steps** usando il documento interessato.

| Sintomo | Causa probabile | Cosa verificare |
| :--- | :--- | :--- |
| I segmenti correlati (ad esempio le righe di nome e indirizzo) non sono raggruppati | Lo [Structure Descriptor](edi-structure-descriptor-file-guide/README.md) non elenca il segmento o il loop | Apri lo Structure Descriptor, seleziona il documento interessato come **Sample document** e fai clic su **Run all steps**. |
| L'XML trasformato è vuoto o manca un valore | La [Transformation](edi-transformation-file-guide.md) non seleziona il segmento che contiene il valore | Confronta le espressioni XSLT `select` con i segmenti del tuo messaggio. |
| Un campo o una tabella di DocBits è vuoto, anche se l'XML contiene il valore | L'XPath negli [Extraction Paths](edi-extraction-paths-file-guide.md) non corrisponde alla struttura dell'XML | Copia il percorso dall'XML trasformato del tuo documento. |
| La vista leggibile appare errata, ma i valori dei campi sono corretti | Il foglio di stile [Preview](edi-preview-file-guide.md) | Correggi il file PREVIEW. Un'anteprima corretta non dimostra il tipo di documento memorizzato. |
| Una modifica non ha effetto | La modifica è ancora una bozza, oppure una versione Custom ha la precedenza su quella Default | Verifica quale versione è contrassegnata come **Active** e il suo Status (Default o Custom). |
| Una nota di credito viene mostrata come fattura | Il codice di tipo non è mappato sul tipo nota di credito | Vedi [Una nota di credito elettronica viene riconosciuta come fattura](../credit-note-recognized-as-invoice.md). |

Se un campo è elencato come «not mapped yet» nelle [mappature EDI](edi-mappings/README.md), il riferimento non ha un elemento di origine per esso; aggiungine uno nella Transformation e negli Extraction Paths se il tuo partner lo invia.
