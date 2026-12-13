# Attivazione dei Permessi

Il sistema di autorizzazioni basato sui gruppi si attiva o disattiva con un solo interruttore, **Activate/de-activate Groups & Permissions**, in alto in **Impostazioni → Organizzazione e accesso → Gruppi e autorizzazioni**. L'interruttore interessa tutti gli utenti dell'organizzazione contemporaneamente e viene salvato immediatamente, perciò decidi con attenzione quando cambiarlo.

{% embed url="https://youtu.be/xE4RQnbOMug" %}
DocBits Tutorial su gruppi e autorizzazioni: imposta ruoli utente, diritti di accesso e proteggi il tuo spazio di lavoro
{% endembed %}

| | Attivato | Disattivato |
|---|---|---|
| Elenco dei gruppi nella pagina | Mostrato; puoi creare gruppi e impostare autorizzazioni | Non mostrato |
| Accesso degli utenti | Gli utenti non amministratori ottengono solo ciò che i loro gruppi consentono; se un utente è in più gruppi, vale l'autorizzazione più alta per azione | Le autorizzazioni di gruppo non vengono applicate; tutti gli utenti hanno accesso completo |
| Amministratori dell'organizzazione | Mai limitati | Mai limitati |

## Abilitazione del sistema di permessi

<figure><img src="../../../../../.gitbook/assets/groups-and-permissions-toggle-on-20261207.png" alt="Pagina Gruppi e autorizzazioni con l'interruttore di attivazione acceso e l'elenco dei gruppi"><figcaption><p>L'interruttore di attivazione in alto nella pagina è acceso; sotto sono elencati i gruppi.</p></figcaption></figure>

* Quando il sistema di permessi è abilitato, vengono applicati i permessi di accesso di utenti e gruppi.
* Gli utenti ottengono l'accesso solo a ciò che i permessi dei loro gruppi consentono esplicitamente.
* Gli amministratori gestiscono i permessi per gruppo e fanno in modo che solo le persone autorizzate possano visualizzare o modificare i dati.

<figure><img src="../../../../../.gitbook/assets/group-permission-matrix-20261207.png" alt="Pagina Controllo Accessi di un gruppo con Accesso, Elenco, Visualizza, Modifica, Elimina, Aggiornamento di massa e livelli di approvazione per tipo di documento"><figcaption><p>La matrice dei permessi di un gruppo (vedi <a href="access-control.md">Controllo Accessi</a>).</p></figcaption></figure>

{% hint style="warning" %}
Prima di attivare il sistema in un'organizzazione in produzione, configura prima i gruppi e i relativi permessi e provali con un utente di prova non amministratore. Un tipo di documento che nessun gruppo ha abilitato non è disponibile per gli utenti non amministratori. Un utente che non appartiene ad alcun gruppo è limitato, nella dashboard, ai documenti che ha caricato o che gli sono assegnati: verifica quindi che ogni utente sia nel gruppo giusto.
{% endhint %}

## Limitare gli utenti ai documenti propri o assegnati

Non esiste un interruttore separato per questo. Nel [Controllo Accessi](access-control.md) del gruppo imposta l'ambito di un'azione come **List** o **View** su **Owner**, **Assignee** oppure **Owner & Assignee**. I membri vedono o gestiscono allora solo i documenti che hanno caricato o che sono assegnati a loro o a uno dei loro gruppi. I documenti che nessuno ha assegnato sono invisibili a tali membri, perciò verifica il tuo processo di assegnazione prima di usare questi ambiti.

## Disabilitazione del sistema di permessi

* Quando il sistema di permessi è disattivato, le impostazioni dei gruppi restano memorizzate ma non vengono applicate e tutti gli utenti hanno accesso completo.
* Questo può essere utile quando serve temporaneamente una collaborazione aperta.
* Il rischio di perdita di dati o di accesso non autorizzato aumenta, perché gli utenti potrebbero aprire informazioni sensibili che non sono autorizzati a vedere.

Abilitare o disabilitare il sistema di permessi è una decisione importante, basata sui tuoi requisiti di sicurezza e sul modo in cui lavora la tua organizzazione. Dove privacy e controllo degli accessi sono critici, lascia il sistema abilitato. Disattivalo solo temporaneamente e con cautela.

## Pagine correlate

* [Controllo Accessi](access-control.md) per la matrice dei permessi.
* [Risoluzione dei problemi](troubleshooting.md) se gli utenti non riescono a vedere documenti o azioni.

**Come attivo i permessi del gruppo?** · [Gestione e consegna](../../../../../practice/50-cases.md#set-9)
