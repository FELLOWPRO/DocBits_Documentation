# Risoluzione dei Problemi relativi al Controllo degli Accessi e alle Autorizzazioni

Usa questa pagina quando gli utenti segnalano restrizioni inattese, come documenti mancanti, campi che non si possono modificare o azioni negate. Esamina prima la tabella rapida, poi la checklist.

## Tabella rapida

| Cosa segnala l'utente | Da controllare per primo |
|---|---|
| "Non vedo alcun documento di un tipo" | Il tipo di documento è **Enabled** per uno dei gruppi dell'utente e **List** e **View** non sono **No Access** ([passo 3](#3-esaminare-i-permessi-di-accesso-del-gruppo)) |
| "Vedo alcuni documenti ma non altri" | L'ambito **Owner** o **Assignee** di **List**/**View** e se il documento è assegnato all'utente ([passo 5](#5-controllare-le-assegnazioni-dei-documenti)) |
| "Non posso modificare un campo" | Il livello del campo è **Read Only** o **No Access** ([passo 4](#4-confermare-i-permessi-a-livello-di-campo)) |
| "Non posso approvare" | **First/Second Approval** è impostata e sono concessi anche **Edit** e **View** ([Controllo Accessi](access-control.md#lapprovazione-richiede-anche-modifica)) |
| "Nulla è limitato per nessuno" | L'interruttore Groups & Permissions è disattivato, oppure l'utente è un amministratore ([passo 1](#1-verificare-che-groups-and-permissions-sia-attivo)) |

## 1. Verificare che Groups & Permissions sia attivo

Il Controllo Accessi viene applicato solo finché il sistema dei gruppi è attivato.

* Apri **Impostazioni → Organizzazione e accesso → Gruppi e autorizzazioni**.
* Assicurati che l'interruttore **Activate/de-activate Groups & Permissions** in alto sia acceso.
* Se è spento, le autorizzazioni di gruppo non vengono applicate. Ricorda inoltre che **gli amministratori dell'organizzazione ignorano sempre il Controllo Accessi**, perciò prova con un utente non amministratore.

## 2. Controllare le assegnazioni ai gruppi

* In **Impostazioni → Organizzazione e accesso → Gruppi e autorizzazioni** seleziona il gruppo nel navigatore.
* Conferma che l'utente sia membro del gruppo previsto.
* Un utente che non appartiene ad alcun gruppo è limitato ai documenti che ha caricato o che gli sono assegnati. Se l'utente appartiene a più gruppi, vale l'autorizzazione più alta per azione.

## 3. Esaminare i permessi di accesso del gruppo

L'accesso viene concesso per tipo di documento e per azione.

* Apri il menu **⋮** del gruppo e scegli **Manage Access Control**.
* Controlla il tipo di documento (per esempio Invoice o Purchase Order): il suo badge **Access** è **ENABLED**? I nuovi tipi di documento partono come **Disabled** con **No Access**.
* Controlla le azioni **List**, **View**, **Edit**, **Delete**, **Mass Update**, **First Approval** e **Second Approval**.
* Controlla l'ambito di ogni azione: **No Access**, **Everyone**, **Owner**, **Assignee** oppure **Owner & Assignee**. Un ambito **Owner** o **Assignee** funziona solo per i documenti che l'utente ha caricato o che gli sono assegnati.

## 4. Confermare i permessi a livello di campo

* Nel Controllo Accessi del gruppo fai clic sulla riga del tipo di documento e apri il pannello **Field Permissions**.
* Controlla se il campo è **Read/Write**, **Read Only**, **Approval** o **No Access**. Adattalo in base al ruolo dell'utente.

## 5. Controllare le assegnazioni dei documenti

Se un'azione è impostata su **Owner**, **Assignee** o **Owner & Assignee**, gli utenti vedono o gestiscono solo i documenti che hanno caricato o che sono assegnati a loro o a uno dei loro gruppi. Apri il documento come amministratore e controlla o modifica l'assegnazione nella vista di dettaglio del documento. Vedi [Attivazione dei Permessi](activating-permissions.md#limitare-gli-utenti-ai-documenti-propri-o-assegnati).

## 6. Confrontare con un utente che funziona

Accedi come utente di un gruppo con accesso confermato e confronta quali documenti e azioni sono disponibili. Così capisci se il problema riguarda un solo utente, un solo gruppo o l'intera organizzazione.

## 7. Modificare i permessi con cautela

Se i permessi sono stati modificati di recente o gli utenti sono stati spostati tra gruppi, verifica che le impostazioni del Controllo Accessi corrispondano ancora alla nuova struttura dei gruppi.

{% hint style="warning" %}
Non sperimentare permessi ampi su un gruppo in produzione. Crea un gruppo di prova e un utente di prova per provare le modifiche, oppure usa un'organizzazione di prova, perché un gruppo con permessi ampi dà ai suoi membri accesso a documenti reali.
{% endhint %}

**Perché posso leggere ma non approvare?** · [Connessioni e accesso](../../../../../practice/50-cases.md#set-4)
