# Rilevamento dei duplicati

## Rileva i duplicati e prendi una decisione informata

<figure><picture><source srcset="../../../../../.gitbook/assets/intro-process-02-dubletten-it-dark-20261029.png" media="(prefers-color-scheme: dark)"><img src="../../../../../.gitbook/assets/intro-process-02-dubletten-it-light-20261029.png" alt="Rileva i duplicati e prendi una decisione informata"></picture><figcaption><p>Rileva i duplicati e prendi una decisione informata</p></figcaption></figure>

Il rilevamento dei duplicati ti protegge dal rischio di pagare o registrare due volte lo stesso documento, ad esempio quando un fornitore invia una fattura per e-mail e poi di nuovo per posta. DocBits confronta i campi da te scelti con gli altri documenti dello stesso tipo all'interno di una finestra temporale e contrassegna le corrispondenze. Un documento contrassegnato non viene archiviato né bloccato automaticamente: un utente confronta i documenti e decide. Il blocco dell'esportazione dei duplicati è un interruttore separato.

## Aprire le impostazioni

1. Apri **Impostazioni → Elaborazione documenti → Tipi di documento**.
2. Sulla scheda del tipo di documento che vuoi configurare, seleziona l'**icona a ingranaggio** per aprire **Altre impostazioni**.
3. Espandi **Rilevamento dei duplicati**.

<figure><img src="../../../../../.gitbook/assets/dbdc663-duplicate-settings-off-it-20261011.png" alt="Altre impostazioni della fattura con la sezione Rilevamento dei duplicati aperta e le opzioni di rilevamento disattivate"><figcaption><p>Le impostazioni della fattura mostrano quattro interruttori separati. I selettori di campo e di intervallo compaiono quando il rilevamento è attivato.</p></figcaption></figure>

## Scegliere cosa conta come duplicato

1. Attiva **Rilevamento di documenti doppi**. Compaiono i selettori **Campi di rilevamento dei duplicati** e **Intervallo di rilevamento duplicati**.
2. Seleziona i campi che devono corrispondere. Per una fattura puoi scegliere **Nome del fornitore** e **Numero di fattura**. Scegli campi che identificano lo stesso documento nel tuo processo. Con pochi campi (ad esempio solo **Nome del fornitore**) molti documenti legittimi vengono segnalati come duplicati; con troppi campi (ad esempio includendo la data) i veri duplicati passano inosservati quando un valore viene letto in modo diverso.
3. Scegli un intervallo: **1 mese**, **3 mesi (consigliato)**, **6 mesi** o **1 anno**. Un intervallo più lungo controlla un periodo di date più ampio e può richiedere più tempo per il caricamento.

DocBits salva subito ogni modifica. Per le fatture, i menu per scegliere i campi e l’intervallo restano visibili se è attiva almeno una delle opzioni «Rilevamento di documenti doppi» e «Rilevamento di fatture doppie». I menu scompaiono solo quando disattivi entrambe le opzioni.

<figure><img src="../../../../../.gitbook/assets/dbdc663-duplicate-settings-on-it-20261011.png" alt="Rilevamento di documenti doppi attivato, con i selettori dei campi e dell'intervallo"><figcaption><p>Attiva il rilevamento prima di selezionare i campi di confronto e l'intervallo di tempo.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/duplicate-comparison-fields-0102-it.png" alt="Elenco dei campi di confronto con il numero di fattura selezionato e le opzioni per la data di consegna e la data dell’ordine" width="350"><figcaption><p>Il numero di fattura è già selezionato. Aggiungi un campo solo se il suo valore deve coincidere nei due documenti.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/dbdc663-duplicate-interval-options-it-20261011.png" alt="Menu Intervallo di rilevamento duplicati con un mese, tre mesi, sei mesi e un anno"><figcaption><p>Nel menu, l'intervallo di tre mesi è contrassegnato come consigliato.</p></figcaption></figure>

## Interruttori aggiuntivi per le fatture

Per la **Fattura**, la sezione offre anche tre interruttori separati, ciascuno contrassegnato come **Consigliato**. Non sono mostrati per gli altri tipi di documento. Attiva solo il comportamento necessario al tuo processo fatturario.

| Interruttore | Cosa succede | Quando usarlo |
| --- | --- | --- |
| **Rilevamento di fatture doppie** | Per le fatture ancora in lavorazione (pronte per la validazione, in attesa di approvazione o in attesa di esportazione) vengono cercate le fatture correlate dello stesso fornitore, rese disponibili per il confronto. | Quando gli utenti devono vedere le fatture precedenti dello stesso fornitore mentre controllano una nuova fattura. |
| **Blocca l'esportazione di documenti duplicati** | Un documento contrassegnato come duplicato non può essere esportato. Viene bloccato solo il documento successivo, non quello precedente. L'esportazione fallisce con il messaggio che il documento è contrassegnato come duplicato e che le impostazioni dell'organizzazione non consentono l'esportazione di duplicati. | Quando una doppia registrazione nell'ERP sarebbe costosa. Gli utenti devono quindi risolvere il duplicato (ad esempio archiviarlo) prima dell'esportazione, per cui un documento contrassegnato per errore resta fermo finché qualcuno decide. |
| **Ignora la linea Tax Free** (attivo per impostazione predefinita) | Le righe di fattura esenti da imposta vengono escluse quando si costruiscono le righe fiscali per l'esportazione. | Quando il tuo ERP si aspetta righe fiscali solo per gli importi tassati. Controlla un'esportazione di prova, perché una riga fiscale mancante modifica ciò che viene registrato. |

## Esaminare un documento contrassegnato

Quando DocBits trova una corrispondenza, la riga del documento nel **Cruscotto** mostra un'icona di duplicato. Seleziona l'icona per confrontare i record corrispondenti nel pannello laterale. L'icona appare solo quando esiste una corrispondenza.

Quando apri un documento contrassegnato, l'avviso di duplicato offre **Visualizza duplicato**, **Procedi comunque** e, se il documento non è già stato archiviato, **Archivia**. Esamina i record corrispondenti prima di scegliere un'azione. Consulta la [guida del Cruscotto](../../dashboard/README.md) per l'elenco dei documenti.

Quando controlli presunti duplicati, confronta numero di fattura, fornitore, data e importo. Usa l'avviso di duplicato e i dettagli dei documenti corrispondenti per decidere cosa richiede una correzione.
