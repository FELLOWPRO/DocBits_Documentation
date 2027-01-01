# Includere i documenti precedenti

DocBits registra un risultato Touchless **mentre un documento attraversa l'elaborazione**. Un documento concluso prima dell'attivazione di Touchless Intelligence non ha ancora un risultato, quindi manca in ogni valore del report. La scansione descritta qui ricostruisce quei risultati dalla cronologia dei documenti, così il report copre anche il periodo precedente all'attivazione della funzione.

Serve una sola volta. Dopo la scansione, ogni nuovo documento riceve il proprio risultato in tempo reale.

## Avviare la scansione

Un amministratore la avvia nelle impostazioni, non nel report:

1. Apri **Settings → Document Processing → Module → Dashboards & Analytics**.
2. Verifica che **Analytics dashboard** sia attivo. La scheda della scansione compare solo quando è attivo.
3. Nella scheda **Includi i documenti precedenti nel report Touchless**, seleziona **Scansiona i documenti precedenti**.

<figure><img src="../../../.gitbook/assets/touchless-earlier-documents-status-it.png" alt="Scansione dei documenti precedenti con lo stato Non ancora eseguito"><figcaption><p>La scansione non è ancora partita. Se vedi solo lo stato, chiedi a un amministratore di avviare la scansione nelle impostazioni del modulo.</p></figcaption></figure>

La scansione copre gli **ultimi 12 mesi**. Legge soltanto la cronologia dei documenti e aggiunge dati al report. Non modifica alcun documento né alcuna impostazione. Se non hai il permesso di avviare la scansione, DocBits risponde con il messaggio **Non si dispone dell'autorizzazione per avviare la scansione.**

## Che cosa vedi mentre è in corso

| Visualizzazione | Significato |
| --- | --- |
| **Non ancora eseguito** | La scansione non è mai stata avviata. |
| **Scansione in corso…** | I documenti vengono letti. Una barra e una percentuale mostrano l'avanzamento, e una riga come **1.200 di 4.000 documenti scansionati** indica i numeri. |
| **Scansionato – calcolo dei risultati** | Tutti i documenti sono stati letti. La riga **I documenti 300 sono ancora in fase di elaborazione** (il numero cambia) scende mentre vengono ricavati i valori del report. |
| **Completato** | Fatto. La riga **3.800 I documenti precedenti fanno parte del rapporto** (il numero cambia) indica quanti documenti sono stati aggiunti. |
| **Annullato – i documenti già scansionati vengono conservati** | Hai selezionato **Annulla scansione**. Nulla di ciò che era già stato scansionato va perso. |
| **Ha smesso di rispondere: puoi riavviarlo** | La scansione si è interrotta, ad esempio perché un servizio è stato riavviato. Seleziona **Continua la scansione**. |
| **Non superato** | La scansione non ha potuto essere completata. Seleziona **Continua la scansione** per riprovare. |

**Annulla scansione** è disponibile mentre la scansione è in corso. **Continua la scansione** compare dopo un annullamento, un errore o un'interruzione, finché mancano ancora dei documenti, e riprende da dove la scansione si era fermata. Quando ogni documento dei 12 mesi ha il suo risultato, non resta nulla da avviare.

Se compare la riga **Impossibile scansionare i documenti 12** (il numero cambia), DocBits non ha potuto ricostruire il risultato di quei documenti. Vengono conteggiati separatamente e non fermano la scansione. Se il numero è elevato, contatta il supporto DocBits indicando il numero.

## Come viene ricostruito un risultato

DocBits riesegue la cronologia registrata di ogni documento attraverso **le stesse regole che giudicano un documento in tempo reale**. Un documento ricostruito e un documento in tempo reale vengono quindi assegnati agli esiti (Completamente senza contatto, Solo su approvazione, Intervento manuale, Elabora le eccezioni) da un unico insieme di regole. DocBits memorizza un risultato ricostruito contrassegnandolo come tale, così si distingue da un'osservazione in tempo reale.

### Che cosa la cronologia non può mostrare

* **Una correzione che non ha mai cambiato lo stato.** Se una persona ha corretto un campo o una tabella e lo stato del documento non è cambiato, la cronologia non ne conserva traccia. Un documento di questo tipo può sembrare senza contatto pur non esserlo.
* **Documenti senza una cronologia utilizzabile.** Per questi DocBits usa l'utente che ha salvato per ultimo il documento. Un'ipotesi sbagliata può far contare un documento solo come toccato, mai come senza contatto.

Considera i valori del periodo ricostruito una **buona stima, non un conteggio esatto**. I valori successivi alla scansione sono esatti, perché vengono registrati in tempo reale. Quando confronti un periodo precedente e uno successivo all'attivazione della funzione, indica che la parte precedente è ricostruita.

## Leggere il report dopo la scansione

Dopo **Completato**, seleziona **90D** nel report. I documenti precedenti sono inclusi negli indicatori chiave e nell'andamento. Un documento concluso da tempo e conteggiato come **Elabora le eccezioni** con il motivo **Bloccato nella tubatura** è spiegato nella sezione Bloccato nella tubatura di [Usare il pannello](touchless-dashboard.md).

## Pagine correlate

* [Touchless Intelligence](.)
* [Usare il pannello](touchless-dashboard.md)
* [Metriche e calcolo](touchless-metrics.md)
