# Gestione delle notifiche

Apri **Impostazioni → Comunicazione e notifiche → Notifica e-mail** per vedere le regole della tua organizzazione. Una regola collega uno stato del documento a un modello di e-mail e a un destinatario. L'esempio seguente mostra una regola per le fatture.

## Esempio: una fattura è pronta per la validazione

Prima di creare una regola, prepara un modello di e-mail per **Invoice** in **Impostazioni → Comunicazione e notifiche → Modelli di e-mail**. Il modello fornisce l'oggetto e il testo dell'e-mail.

1. Seleziona **+ Nuovo** nella pagina **Notifica e-mail**.
2. Inserisci un nome come **Invoice ready for validation**, seleziona **Invoice** come tipo di documento e scegli il modello di e-mail preparato.
3. Scegli **Ready for validation** come stato e **Media** come priorità. Imposta **Unità di tempo** su **MINUTI** e **Ritardo** su **10**. Il ritardo minimo per i minuti è cinque.
4. Seleziona **Inviare l'e-mail all'utente/gruppo assegnato**. Attiva **Non ripetere** se il messaggio deve essere inviato una sola volta. Controlla il destinatario e la tempistica, poi seleziona **Salva**.

<figure><img src="../../../../.gitbook/assets/dbdc-164-example-form-en-20260930.png" alt="Regola di notifica compilata per Invoice, stato Ready for validation, ritardo di dieci minuti e utente o gruppo assegnato"><figcaption><p><em>Immagine · inglese</em> — La regola di esempio aperta per la modifica. I suoi valori mostrano quando e a chi viene inviata la notifica.</p></figcaption></figure>

La regola compare ora nell'elenco. Controlla nome, tipo di documento, stato, ritardo e destinatario prima di attivare una regola. Una regola non attiva mostra **Attivare** nel suo menu **Actions**.

<figure><img src="../../../../.gitbook/assets/dbdc-164-example-list-en-20260930.png" alt="Elenco Notifica e-mail con la regola di esempio per Invoice"><figcaption><p><em>Immagine · inglese</em> — La regola compare nell'elenco.</p></figcaption></figure>

## Modificare, attivare o eliminare una regola

Apri il menu **Actions** della riga. **Modifica** apre la regola con i suoi valori attuali. **Attivare** abilita una regola inattiva; una regola attiva offre al suo posto **Disattivare**. **Registri** apre la cronologia delle notifiche della regola: per ogni notifica elenca il nome del documento, il momento dell'attivazione, il destinatario e lo stato, così puoi verificare se e quando è stata inviata un'e-mail per un documento. **Cancellare** rimuove la regola dopo la conferma. Controlla destinatari e tempistica prima di attivare o modificare una regola: un ritardo breve combinato con **Ripetere** può portare a molte e-mail per lo stesso documento.

<figure><img src="../../../../.gitbook/assets/dbdc-164-example-actions-en-20260930.png" alt="Menu Actions di una regola di notifica inattiva con Modifica, Attivare, Registri e Cancellare"><figcaption><p><em>Immagine · inglese</em> — Le azioni disponibili dipendono dal fatto che la regola sia attiva o meno.</p></figcaption></figure>

Se l'elenco mostra **No Record Found!**, crea prima una regola. Se l'elenco dei **Tipi di Documento** o dei modelli di e-mail è vuoto, configura un tipo di documento attivo e un modello corrispondente prima di tornare a questo modulo.

Per la configurazione iniziale, vedi [Configurazione delle notifiche](configuring-notifications.md). Se le e-mail non arrivano come previsto, vedi [Risoluzione dei problemi](troubleshooting.md).
