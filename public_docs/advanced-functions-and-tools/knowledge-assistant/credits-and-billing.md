# Crediti e fatturazione

Company Brain usa crediti quando i documenti vengono importati in una base di conoscenza. Questa pagina spiega come vengono conteggiati i crediti.

## Cosa viene conteggiato

Ogni documento importato usa crediti in base alle sue pagine:

* **1 pagina = 1,00 credito.**
* Un documento usa almeno 1 credito, anche quando ha meno pagine o DocBits non riesce a leggere il numero di pagine.
* DocBits prende il numero di pagine dal documento. Se il documento non ne indica nessuno, usa il numero di pagine passate attraverso il riconoscimento del testo; altrimenti conta 1 pagina.
* Ogni documento importato viene contato una sola volta. Una segnalazione ripetuta della stessa importazione viene ignorata.

Se un documento ha richiesto il riconoscimento del testo (una scansione o una foto), l'importazione viene registrata con un proprio metodo di utilizzo, **RAG import with OCR**. Oggi entrambi i metodi contano allo stesso modo, 1,00 credito per pagina.

<!-- Beleg: doc2-api services/rag_usage.py (origin/dev): credit_used = max(1, pages) * Multiplikator der Methode (heute 1x); Methoden RAG_IMPORT und RAG_IMPORT_OCR; App DOC_RAG; Seitenzahl aus page_count, sonst ocr_page_count, sonst 1 (usagelog/pages.go, Deckel 100000). Stand: dev. Auf main/prod von doc2-api noch nicht vorhanden, vor Veröffentlichung für prod bestätigen. -->

## Cosa qui non viene conteggiato

Questa pagina riguarda l'importazione dei documenti. Fare una domanda in Chat, eseguire un agente o un'automazione non fa parte di questo conteggio. <!-- Verbrauch von Fragen/Läufen: nicht belegt, hier nicht behauptet. -->

## Sotto-organizzazioni

L'importazione viene registrata per l'organizzazione e, quando la base di conoscenza appartiene a una sotto-organizzazione, per quella sotto-organizzazione.

## Esempio

Una base di conoscenza riceve un contratto di 12 pagine (PDF digitale), una lettera scansionata di 3 pagine e la foto di 1 pagina di una bolla di consegna.

| Documento | Pagine | Metodo | Crediti |
| --- | --- | --- | --- |
| Contratto | 12 | Import | 12,00 |
| Lettera scansionata | 3 | Import with OCR | 3,00 |
| Foto | 1 | Import with OCR | 1,00 |

Le tre importazioni usano 16,00 crediti.

## Mantenere basso il consumo

* Carica solo i documenti che appartengono alla base di conoscenza. Una descrizione che dice che cosa non ne fa parte aiuta i tuoi colleghi.
* Un documento caricato di nuovo viene rifiutato e non usa altri crediti.
* Il grafo della conoscenza e altre funzioni opzionali effettuano chiamate aggiuntive al modello durante la lettura dei documenti. Vedi [Grafo della conoscenza](knowledge-graph.md).

<!-- Abschnitt "Wo der Verbrauch sichtbar ist" bewusst weggelassen: Anzeige der App DOC_RAG in der Verbrauchsübersicht (/credits/consumption) nicht geprüft. -->
