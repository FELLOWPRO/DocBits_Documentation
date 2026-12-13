# Gruppi e Autorizzazioni

Gruppi e Autorizzazioni stabiliscono che cosa possono fare gli utenti in DocBits e quali documenti possono vedere. Raccogli gli utenti in **gruppi** (per esempio ACCOUNTS_PAYABLE o PROCUREMENT) e assegni a ogni gruppo i propri diritti per tipo di documento e per campo. Un utente eredita i diritti di ogni gruppo a cui appartiene; se più gruppi concedono livelli diversi per la stessa azione, vale il più alto. Gli amministratori dell'organizzazione non sono mai limitati dai gruppi.

Uso tipico: il team Contabilità fornitori deve vedere e modificare le fatture ma non eliminarle, mentre il team Acquisti deve vedere solo gli ordini di acquisto. Crei un gruppo per ogni team, aggiungi gli utenti e imposti le autorizzazioni una sola volta, invece di configurare ogni persona separatamente.

Aprilo da **Impostazioni → Organizzazione e accesso → Gruppi e autorizzazioni**.

{% embed url="https://youtu.be/xE4RQnbOMug" %}
DocBits Tutorial su gruppi e autorizzazioni: imposta ruoli utente, diritti di accesso e proteggi il tuo spazio di lavoro
{% endembed %}

<figure><img src="../../../../../.gitbook/assets/prior-t009-it.png" alt="Pagina Gruppi e autorizzazioni con il navigatore dei gruppi a sinistra e i dettagli del gruppo selezionato a destra"><figcaption><p>Il navigatore dei gruppi (a sinistra) e i dettagli del gruppo selezionato (a destra).</p></figcaption></figure>

## Attivare o disattivare il sistema

L'interruttore **Activate/de-activate Groups & Permissions** in alto nella pagina attiva o disattiva l'intero sistema basato sui gruppi. L'interruttore salva immediatamente; non c'è un pulsante **Salva**. Finché è disattivato, l'elenco dei gruppi non viene mostrato, le impostazioni dei gruppi restano memorizzate ma non vengono applicate e tutti gli utenti hanno accesso completo. Che cosa cambia, e i rischi della disattivazione, sono descritti in [Attivazione delle autorizzazioni](activating-permissions.md).

## Il navigatore dei gruppi

La pagina è divisa in due riquadri. Il riquadro di sinistra è il navigatore dei gruppi:

| Elemento | Descrizione |
|---------|-------------|
| **Cerca gruppo** | Filtra l'elenco dei gruppi per nome e descrizione mentre scrivi. |
| **+ Nuovo** | Crea un nuovo gruppo. Vedi [Creare o modificare un gruppo](#creare-o-modificare-un-gruppo). |
| **Voce del gruppo** | Seleziona il gruppo e ne apre i dettagli nel riquadro di destra. Finché non è selezionato un gruppo, il riquadro di destra mostra *Select a group to view details*. |

Ogni voce del gruppo ha un menu **⋮** (altre azioni). Il riquadro dei dettagli a destra offre le stesse azioni come pulsanti a icona (modifica, gestione del controllo degli accessi, eliminazione) e un pulsante di chiusura.

| Azione | Descrizione |
|--------|-------------|
| **Modifica** | Cambia il nome e la descrizione del gruppo. |
| **Gestisci controllo degli accessi** | Apre la matrice delle autorizzazioni del gruppo, in cui si impostano le autorizzazioni per tipo di documento e per campo. Vedi [Controllo degli accessi](access-control.md). |
| **Elimina** | Rimuove il gruppo dopo una conferma. |

## Creare o modificare un gruppo

1. Fai clic su **+ Nuovo** nel navigatore dei gruppi. Per modificare un gruppo esistente, apri il suo menu **⋮** e scegli **Modifica**.
2. Inserisci un **Nome del gruppo** (obbligatorio, fino a 80 caratteri) e una **Descrizione** facoltativa. Il nome può contenere solo lettere, cifre e trattini bassi; spazi e caratteri speciali non sono ammessi, perciò usa un nome come ACCOUNTS_PAYABLE.
3. Fai clic su **Salva**. Il nuovo gruppo compare nel navigatore.
4. Seleziona il gruppo, poi aggiungi i suoi utenti nella scheda **Membri del gruppo**: scegli **Aggiungi utente**, seleziona l'utente e fai clic su **Salva**. L'opzione **Rimuovere da altri gruppi** toglie l'utente contemporaneamente da tutti gli altri gruppi; lasciala disattivata (impostazione predefinita) se l'utente deve mantenere i suoi altri gruppi. L'elenco dei membri ha una propria ricerca. Per rimuovere un membro, usa l'azione di eliminazione nella riga del membro; ha effetto immediato.
<figure><img src="../../../../../.gitbook/assets/group-create-dialog-error-20261207-it.png" alt="Finestra Creare un nuovo gruppo con un nome che contiene uno spazio e un punto esclamativo e il messaggio Gli spazi e i caratteri speciali non sono ammessi"><figcaption><p>Il nome del gruppo accetta solo lettere, cifre e trattini bassi. Qualsiasi altro carattere viene rifiutato con un messaggio.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/group-add-user-dialog-20261207-it.png" alt="Finestra Aggiungi utente di un gruppo con il campo Selezionare l'utente e l'opzione Rimuovere da altri gruppi"><figcaption><p>Aggiungere un utente a un gruppo. L'opzione **Rimuovere da altri gruppi** è impostata su **NO** per impostazione predefinita.</p></figcaption></figure>

5. Apri **⋮ → Gestisci controllo degli accessi** e imposta che cosa il gruppo può fare per tipo di documento e per campo (vedi [Controllo degli accessi](access-control.md)).

Se un utente non vede un documento o un'azione che dovrebbe vedere, vedi [Risoluzione dei problemi](troubleshooting.md).

## Accesso alle schede del menu

Gli amministratori vedono una sezione **Menu tabs** nel riquadro dei dettagli del gruppo. Definisce, per questo gruppo, quali schede del menu possono vedere i membri del gruppo:

* Spunta una scheda per concederla a questo gruppo.
* Deseleziona una scheda per toglierla a questo gruppo.
* Ogni clic viene salvato immediatamente; un breve messaggio lo conferma.

Ogni gruppo è configurato in modo indipendente, perciò due gruppi possono vedere schede del menu diverse. L'elenco contiene solo le schede che un amministratore può assegnare a un gruppo, attualmente la **Analytics dashboard**.

{% hint style="info" %}
**Vuoto = solo amministratori dell'organizzazione.** Se per un gruppo non è spuntata alcuna scheda, i membri di quel gruppo non vedono nessuna delle schede protette; solo gli amministratori dell'organizzazione mantengono l'accesso.
{% endhint %}

<figure><img src="../../../../../.gitbook/assets/settings-roles-menu-tabs-en-20261010.png" alt="Dettagli del gruppo con la sezione Menu tabs"><figcaption><p><em>Immagine · inglese</em> — Selezionando un gruppo si aprono i suoi dettagli, compresa la sezione <strong>Menu tabs</strong>.</p></figcaption></figure>
