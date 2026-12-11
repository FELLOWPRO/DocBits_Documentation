# VESTA · Versione di dicembre V2612 (Prevista)

> **Disponibile nell’ambiente di prova dall’8 dicembre 2026. Il passaggio in produzione è previsto per mercoledì 16 dicembre 2026.**

Questa anteprima riflette l’ambiente di prova all’11 dicembre. La disponibilità dipende dalla versione finale, dai moduli attivi e dalle autorizzazioni.

## Nuove funzionalità

### Company Brain

Fai domande sui documenti della tua organizzazione e apri i passaggi citati per verificare le risposte. Ad esempio, confronta una scheda prodotto con i certificati del fornitore per individuare quello che scade per primo e quello privo di data di scadenza.

Gli amministratori possono attivare Company Brain in **Impostazioni → Moduli → Integrazione documenti**. I team possono organizzare i documenti in basi di conoscenza, condividere fonti e usare agenti per le domande ricorrenti.

[Company Brain](../../advanced-functions-and-tools/knowledge-assistant/README.md)

* **Touchless Intelligence.** Scopri perché un documento ha richiesto un intervento manuale. Filtra per fornitore, periodo o tipo di documento e apri i documenti interessati nel pannello laterale.
* **Flussi di lavoro.** Cerca i registri per ID documento, aprili in una finestra separata e aggiungi note alle schede del flusso.
* **Ordini di acquisto e fatture elettroniche.** Affianca il PDF ai dati dell’ordine per confrontarli. Regole e script possono anche verificare il contenuto originale della fattura elettronica.

## Miglioramenti

L’editor di layout consente di annullare, ripristinare e visualizzare in anteprima le modifiche. I dati esportati dalla dashboard usano i formati numerici e di data di Excel per facilitare calcoli e ordinamento.

## Prestazioni

L’app richiede i dati degli abbonamenti una volta per sessione e carica i saldi solo quando servono. Al salvataggio, DocBits elimina solo le voci di cache interessate ed evita di elaborare due volte i valori estratti.

In una prova con un documento sintetico di 10,02 MB, il tempo di preparazione dei dati si è ridotto del **54,8%**. Il risparmio complessivo dipende dalle dimensioni, dalle regole e dal carico del sistema.

## Correzioni di errori

* Nelle fatture CII le maggiorazioni di prezzo sono incluse negli addebiti di riga e nel totale degli addebiti in testata.
* La divisione tramite codice a barre o QR rimane impostata dopo il ricaricamento. Scorrendo il filtro degli assegnatari, l’elenco non torna più all’inizio.
* Una nuova importazione di un ordine di grandi dimensioni ne conserva le righe. Quando un flusso raggiunge il limite di annidamento, viene indicato il motivo dell’arresto.

## La versione in cifre

Dal 17 novembre all’11 dicembre la cronologia delle versioni comprende 1.804 richieste di integrazione, di cui 53 relative al pacchetto Company Brain. I 16 repository dei servizi registrano un aumento netto di 12.864 definizioni di test. Sono stati registrati 1.855 nuovi ID di casi di test e almeno 486.712 esecuzioni automatiche in ambiente di prova, comprese le ripetizioni su versioni diverse.

[Note di rilascio](README.md) · [VESTA · Versione di novembre V2611](vesta-hotfix-18-november-2026.md)
