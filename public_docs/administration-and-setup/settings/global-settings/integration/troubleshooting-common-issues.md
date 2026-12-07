# Risoluzione dei problemi comuni

| Sintomo | Causa probabile e cosa fare |
| --- | --- |
| **Configurare** non salva l'identity provider. | Non è stato selezionato alcun file di metadati. Seleziona prima l'XML dell'identity provider con **Importa**; il solo ID tenant non basta. |
| La configurazione viene accettata ma l'accesso non riesce. | Potresti aver caricato i metadati del service provider DocBits invece di quelli dell'identity provider. Esporta l'XML dal tuo identity provider e importa quel file. |
| L'identity provider rifiuta la richiesta. | Confronta l'Entity ID, l'SSO Url (URL del consumer di asserzioni) e l'SLO Url presso l'identity provider con i valori in **Impostazioni del fornitore di servizi SSO**. Ogni indirizzo deve essere completo, con schema, host e percorso. |
| L'accesso funziona ma l'utente finisce nell'organizzazione sbagliata o ha l'accesso sbagliato. | Verifica che l'e-mail dell'utente nell'identity provider corrisponda all'utente DocBits e controlla l'assegnazione dell'utente presso l'identity provider. |
| L'SSO funzionava e ha smesso di funzionare. | Il certificato o i metadati dell'identity provider potrebbero essere scaduti o rinnovati. Esporta i metadati attuali e importali di nuovo. |
| La disconnessione non termina la sessione presso altre applicazioni. | Il Single Log-Out funziona solo quando sia l'identity provider sia DocBits lo supportano e lo hanno configurato. |

Se non riesci a trovare la causa, mantieni la tua sessione amministrativa, annota l'ora dell'accesso non riuscito e l'utente, e contatta il supporto DocBits o l'amministratore del tuo identity provider.

Per le guide di configurazione vedi [Configurazione del Single Sign-On (SSO)](configuring-single-sign-on-sso/README.md).
