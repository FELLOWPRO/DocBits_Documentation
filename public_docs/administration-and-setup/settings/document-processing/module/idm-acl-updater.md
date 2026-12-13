# IDM ACL Updater

## Panoramica

Un'ACL (Access Control List, elenco di controllo degli accessi) in Infor IDM definisce chi può vedere o elaborare un documento. Il modulo IDM ACL Updater gestisce le ACL dei documenti che DocBits esporta in Infor IDM. Mantiene una mappatura da un tipo di documento Infor e dal suo vecchio stato ACL al nuovo stato ACL, in modo che il documento esportato riceva i corretti diritti di accesso.

Ad esempio, una mappatura può stabilire che i documenti di un tipo di documento IDM con lo stato ACL «A» ricevano lo stato «B» dopo l'esportazione (i valori sono indicativi; usa i nomi ACL definiti nel tuo IDM).

## Istruzioni di attivazione

Per attivare il modulo IDM ACL Updater:

1. Vai a **Settings → Document Processing → Module → Document Integration** (gruppo **Document Processing** della barra laterale).
2. Nella sezione **Document Type**, attiva **IDM ACL Updater**.
3. Seleziona l'**ION-Mapping File** da usare.

La ricerca delle impostazioni trova subito la voce: inserisci `IDM ACL`.

<figure><img src="https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/idm-acl-updater-module-en.png" alt="Impostazioni di Document Integration con l'interruttore IDM ACL Updater attivo, il campo ION-Mapping File e la tabella delle mappature ACL"><figcaption><p><em>Immagine · inglese</em> — Il modulo si trova nella sezione Document Type di Document Integration. Una volta attivato, compaiono il campo ION-Mapping File e la tabella delle mappature.</p></figcaption></figure>
<!-- English source image: idm-acl-updater-module-en.png -->

### Aggiunta delle informazioni ACL

Sotto l'interruttore, la tabella elenca le mappature esistenti per l'organizzazione. Ha le colonne **Infor-Doctype**, **Old-ACL** e **New-ACL** e un'azione di eliminazione su ogni riga.

Per aggiungere una mappatura, seleziona **Add** e compila la finestra di dialogo:

* **IDM Document Type**
* **Current IDM ACL status**
* **New IDM ACL status**

Seleziona **Save** per memorizzare la mappatura, oppure **Cancel** per chiudere la finestra senza salvare.

{% hint style="warning" %}
Una mappatura errata assegna ai documenti esportati diritti di accesso sbagliati in Infor IDM. Prova prima una mappatura con un tipo di documento non critico.
{% endhint %}

<figure><img src="https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/idm-acl-mapping-dialog-en.png" alt="Finestra Add IDM ACL Mapping con i campi IDM Document Type, Current IDM ACL status e New IDM ACL status e i pulsanti Cancel e Save"><figcaption><p><em>Immagine · inglese</em> — Una nuova mappatura si inserisce nella finestra Add IDM ACL Mapping.</p></figcaption></figure>
<!-- English source image: idm-acl-mapping-dialog-en.png -->

**Guide correlate** · [Modulo](README.md)
