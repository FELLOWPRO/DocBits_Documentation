# Risoluzione dei problemi

Se un'e-mail attesa non arriva, esamina la tabella seguente. Controlla prima la regola, poi il documento, infine il destinatario.

| Sintomo | Causa probabile | Cosa fare |
| --- | --- | --- |
| Nessuna e-mail | La regola non è attiva. | In **Impostazioni → Comunicazione e notifiche → Notifica e-mail** apri il menu **Actions** della regola e seleziona **Attivare**. |
| Nessuna e-mail per un documento | Il documento non ha mai raggiunto lo stato della regola, oppure il suo tipo è diverso da quello della regola. | Confronta lo stato e il tipo del documento con la regola. |
| L'e-mail arriva più tardi del previsto | Il ritardo della regola non è ancora trascorso. Il ritardo minimo è di cinque minuti. | Controlla **Unità di tempo** e **Ritardo** della regola. |
| Nessuna e-mail anche se il ritardo è trascorso | Lo stato del documento è cambiato prima della fine del ritardo. L'e-mail viene inviata solo se lo stato è invariato dopo il ritardo. | Apri i **Registri** della regola per vedere quali notifiche sono state attivate. |
| Il modello non può essere selezionato nella regola | Non esiste un modello di e-mail per il tipo di documento. | Crea un modello per il tipo di documento in **Impostazioni → Comunicazione e notifiche → Modelli di e-mail**, poi torna alla regola. Vedi [Modelli di e-mail](../e-mail-templates.md). |
| Il destinatario non riceve l'e-mail | **Inviare l'e-mail all'utente/gruppo assegnato** è attivo, ma nessuno è assegnato al documento, oppure l'indirizzo e-mail fisso è errato. | Controlla l'assegnazione del documento oppure l'**Indirizzo e-mail** della regola. Chiedi inoltre al destinatario di controllare la cartella spam. |
| Troppe e-mail | **Ripetere** è attivo con un ritardo breve. | Passa a **Non ripetere** oppure allunga il ritardo. |

## Controllare i registri

Apri il menu **Actions** della regola e seleziona **Registri**. Il registro elenca nome del documento, momento dell'attivazione, destinatario e stato di ogni notifica. Se il documento non compare nel registro, la regola non è stata attivata per esso. Se compare, l'e-mail è stata attivata e il passo successivo è controllare l'indirizzo del destinatario e la cartella spam.
