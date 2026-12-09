# Pianificare l’integrazione API DocBits

Questa roadmap aiuta un integratore di sistemi a collegare un sistema cliente a DocBits. Copre i dati di fornitori e ordini di acquisto in entrata in DocBits e i documenti elaborati e i dati in uscita. Usate la [guida API passo per passo](import-and-export.md) per operazioni, esempi e precauzioni.

![Roadmap dell’integrazione DocBits dalla configurazione al monitoraggio](../../.gitbook/assets/api-integration-overview-it.png)

| Fase | Responsabile | Risultato |
| --- | --- | --- |
| 1. Concordare l’ambito | Cliente, amministratore DocBits e integratore | Ambienti, organizzazione, dataset, tipi di documento, mappatura e responsabilità approvati. |
| 2. Collegarsi | Amministratore e integratore | Credenziali di test funzionanti e controllo della connessione di sola lettura riuscito. |
| 3. Caricare i fornitori | Integratore e responsabile del sistema sorgente | File fornitori mappato, importazione riuscita e record fornitori verificati. |
| 4. Caricare gli ordini di acquisto | Integratore e responsabile del sistema sorgente | Intestazioni e posizioni mappate, fornitori collegati e record verificati. |
| 5. Caricare documenti, se necessario | Integratore | ID dei documenti di test e stato di elaborazione controllato. |
| 6. Consegnare dati e file dei documenti con stato finished | Amministratore e integratore | Notifica, recupero e trasferimento alla destinazione concordati, con esiti registrati. |
| 7. Testare e gestire | Cliente e integratore | Evidenze di test accettate, pianificazione, monitoraggio e responsabilità del recupero. |

## 1. Concordare ambito e passaggio di consegne

Il cliente è responsabile dei sistemi sorgente e destinazione e delle relative mappature. L’integratore implementa richieste, trasformazioni, tentativi ripetuti e monitoraggio. Concordate assistenza DocBits e responsabilità prima dell’implementazione.

L’amministratore DocBits fornisce:

- URL di base API e URL Swagger per test e produzione, gli ID dell’organizzazione prevista e dell’eventuale sotto-organizzazione.
- Una chiave API dedicata con le autorizzazioni necessarie, consegnata tramite un canale sicuro approvato, e il responsabile di rotazione e revoca.
- Tipi di documento, dataset fornitori e ordini di acquisto, definizioni dei campi e relazione tra gli identificativi dei fornitori nei due dataset.
- Trigger di notifica, payload, autenticazione del ricevitore e contratto di risposta concordati; per il recupero dei file, token accettato e selezione del nome file.
- Contatto di assistenza, restrizioni dell’ambiente e gestione prevista degli errori.

L’integratore registra la mappatura e valida le ipotesi con dati di test rappresentativi. Seguite la [checklist di configurazione](import-and-export.md#checklist-per-amministratore-e-integratore).

## 2. Collegarsi ed esaminare Swagger

Aprite l’URL Swagger dell’ambiente selezionato, autorizzate con `X-API-KEY` ed eseguite una richiesta di sola lettura per elencare i tipi di documento. Confermate ambito dell’organizzazione e autorizzazioni prima di qualsiasi scrittura. Vedete gli [esempi di connessione e operazioni](import-and-export.md#prima-di-iniziare).

## 3. Mappare e caricare i fornitori

Concordate identificativi stabili di fornitori e clienti, quindi mappate i campi sorgente nelle colonne CSV DocBits. Importate un piccolo lotto di fornitori, esaminate la risposta e rileggete i record. Confermate quali modifiche sorgente richiedono un aggiornamento e come gestire i fornitori rimossi. Vedete [mappatura e importazione fornitori](import-and-export.md#importazione-inviare-dati-di-fornitori-e-ordini-di-acquisto).

## 4. Mappare e caricare gli ordini di acquisto

Dopo aver verificato i fornitori, mappate ogni intestazione e posizione d’ordine, inclusi ID stabili di ordine e posizione, riferimento fornitore, quantità, unità e prezzi. Ripetete i valori di intestazione per più posizioni. Testate un ordine con due posizioni e controllate entrambe e la relazione con il fornitore in DocBits. Concordate caricamento iniziale, aggiornamenti incrementali e gestione delle posizioni rimosse o chiuse. Vedete [esempio completo e riconciliazione](import-and-export.md#progettare-il-flusso-di-fornitori-e-ordini).

## 5. Caricare documenti se necessario

Se l’integrazione del cliente fornisce documenti a DocBits, inviate un file di test e salvate l’ID documento restituito. Controllate stato di elaborazione ed errori separatamente. Vedete [caricamento e stato](import-and-export.md#caricare-un-documento-e-controllarne-lo-stato).

## 6. Recuperare e consegnare dati e file dei documenti

Concordate se l’integrazione riceve un webhook di esportazione configurato con i dati del documento oppure una notifica dello stato finished configurata separatamente con un ID. Contratti e tempistiche differiscono. Create un ricevitore, recuperate dati e file necessari dove applicabile, mappateli nella destinazione e registrate ogni esito tramite ID documento. Vedete [webhook e recupero](import-and-export.md#esportazione-ricevere-una-notifica-e-recuperare-un-documento).

## 7. Testare, pianificare e monitorare

Testate notifiche normali e ripetute, accesso mancante, CSV non valido, aggiornamenti ed errori dei sistemi a valle. Confrontate record sorgente, risultati DocBits e record destinazione; registrate ID, errori e azioni di recupero senza segreti nei log. Concordate pianificazione delle importazioni, responsabilità degli avvisi, riconciliazione, tentativi sicuri e recupero delle attività mancanti prima della produzione. Vedete [rilettura](import-and-export.md#rileggere-e-riconciliare) e [risoluzione dei problemi](import-and-export.md#risoluzione-dei-problemi).
