# Configurare le notifiche via e-mail

Le notifiche e-mail possono avvisare i destinatari quando un documento raggiunge uno stato selezionato. Prima di creare una notifica, assicurati che esista un [modello di e-mail](../e-mail-templates.md) per il tipo di documento che vuoi usare.

## Aprire l'elenco delle notifiche

In **Impostazioni** scegli **Comunicazione e notifiche → Notifica e-mail**. L'elenco mostra le regole esistenti con tipo di documento, stato, priorità, ritardo, destinatario e ultima modifica. Seleziona **Nuovo** per creare una regola.

<figure><img src="../../../../.gitbook/assets/dbdc181-notification-list-en.png" alt="Elenco delle impostazioni Notifica e-mail con il pulsante Nuovo sopra la tabella delle regole"><figcaption><p><em>Immagine · inglese</em> — Seleziona Nuovo per configurare una notifica e-mail.</p></figcaption></figure>

## Impostare una regola

La finestra **Nuovo** contiene i seguenti comandi:

| Comando | Cosa inserire |
| --- | --- |
| **Nome** | Un nome che riconoscerai nell'elenco delle notifiche. Usa lettere, numeri e spazi. |
| **Tipo di documento** | Il tipo di documento a cui si applica questa regola. Sceglilo prima di selezionare un modello. |
| **Seleziona modello di e-mail** | Un modello per il tipo di documento scelto. Il selettore non è disponibile finché i modelli corrispondenti non sono stati caricati. |
| **Stato** | Lo stato del documento che attiva la notifica. |
| **Priorità** | **Bassa**, **Media** o **Alta**. Il valore viene memorizzato con la regola e mostrato nella colonna **Priorità** dell'elenco delle notifiche, così da distinguere le regole urgenti da quelle di routine. |
| **Unità di tempo** e **Ritardo** | Quanto attendere prima dell'invio. L'unità di tempo è minuti, ore o giorni. L'e-mail viene inviata solo se lo stato del documento è ancora invariato dopo il ritardo. Per i minuti il ritardo deve essere almeno cinque; inserisci un numero intero. |
| **Non ripetere / Ripetere** | Attiva **Ripetere** se la notifica deve essere inviata di nuovo finché la condizione persiste, per esempio come promemoria per un documento che resta nello stato. |
| **Inviare l'e-mail all'utente/gruppo assegnato** | Invia al destinatario assegnato al documento invece che a un indirizzo fisso. Questo nasconde **Indirizzo e-mail**. |
| **Indirizzo e-mail** | Inserisci un indirizzo valido quando l'opzione del destinatario assegnato è disattivata. |
| **Inviare di nuovo la notifica in caso di riassegnazione** | Invia di nuovo se il documento viene assegnato a un'altra persona, così che venga informato anche il nuovo assegnatario. |

<figure><img src="../../../../.gitbook/assets/dbdc181-notification-create-en.png" alt="Modulo di nuova notifica e-mail con nome, tipo di documento, modello, stato, priorità, tempistica, destinatario e Salva"><figcaption><p><em>Immagine · inglese</em> — Scegli un tipo di documento e il relativo modello di e-mail, poi definisci l'attivazione e il destinatario.</p></figcaption></figure>

Quando è selezionato **Inviare l'e-mail all'utente/gruppo assegnato**, il campo fisso **Indirizzo e-mail** scompare. L'interruttore di ripetizione cambia etichetta da **Non ripetere** a **Ripetere**.

<figure><img src="../../../../.gitbook/assets/dbdc181-notification-recipient-repeat-en.png" alt="Modulo di notifica con Ripetere attivato e Inviare l'e-mail all'utente/gruppo assegnato selezionato"><figcaption><p><em>Immagine · inglese</em> — Usa l'opzione del destinatario assegnato quando l'e-mail deve essere ricevuta dal responsabile del documento.</p></figcaption></figure>

Seleziona **Salva** per aggiungere la regola all'elenco, oppure **Annulla** per scartare la bozza. Se **Seleziona modello di e-mail** non offre alcuna scelta, crea prima un modello per il tipo di documento selezionato e poi torna a questa finestra.

## Consigli per buone regole di notifica

* **Scegli con cura gli attivatori.** Crea regole solo per gli stati in cui qualcuno deve agire, così da non inondare di e-mail i destinatari.
* **Usa ritardo e ripetizione con moderazione.** Un ritardo breve insieme a **Ripetere** può inviare molte e-mail per lo stesso documento. Inizia con un ritardo più lungo e accorcialo se necessario.
* **Preferisci l'utente o il gruppo assegnato** a un indirizzo e-mail fisso, così che un cambio di responsabilità non richieda alcuna modifica della regola.
* **Mantieni aggiornati gli indirizzi fissi** quando usi **Indirizzo e-mail**, per esempio dopo cambi di personale.
* **Verifica ogni nuova regola** con un documento di prova nello stato selezionato e controlla il risultato nei [registri della regola](managing-notifications.md).
