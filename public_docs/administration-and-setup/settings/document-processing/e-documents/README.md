# Documenti elettronici

DocBits convalida le fatture elettroniche in entrata (e-invoice) rispetto agli standard ufficiali — **XRechnung**, **ZUGFeRD** e **Factur-X** — e instrada eventuali problemi rilevati al gestore giusto. Questi standard descrivono i dati strutturati all'interno di un file di fattura, in modo che la fattura possa essere elaborata senza reinserimento manuale. Il gruppo di impostazioni **Documenti elettronici** (**Settings → Document Processing → E-Documents**) ha queste pagine:

* [**Validazione delle fatture elettroniche**](validation-rules/README.md): scegli quali versioni e profili di fattura elettronica accetti e imposta la gravità di ogni regola di validazione per la tua organizzazione.
* [**Rapporto di convalida**](validation-rules/validation-report.md): cosa vede un utente quando una fattura non supera la validazione: i risultati in linguaggio semplice, il passo successivo e la possibilità di rifiutare il documento.
* [**Validazione per ogni tipo di documento**](validation-rules/validation-per-document-type.md): per gli amministratori: attiva la validazione e imposta se blocca, per ogni tipo di documento, con un registro delle modifiche.
* [**Instradamento delle notifiche**](notification-routing.md): nella barra laterale appare come **Azioni**; decidi quali risultati vengono inoltrati a quale gestore (un agente automatico) per il seguito.
* [**Mappatura dei codici fiscali**](tax-code-mapping.md): associa le categorie IVA delle fatture elettroniche ai codici fiscali del tuo ERP prima dell'esportazione.

Insieme ti permettono di decidere **cosa viene considerato un problema** su una fattura elettronica in entrata e **chi se ne occupa**.

## Attivare o disattivare la convalida delle fatture elettroniche

Le pagine Documenti elettronici hanno effetto solo dopo che la **convalida delle fatture elettroniche è attivata per il tipo di documento**. L'interruttore principale si trova sul tipo di documento stesso.

Vai a **Settings → Document Processing → Document Types**, seleziona l'icona a forma di ingranaggio (**More Settings**) sulla scheda **Invoice** e apri la scheda **E-Invoice Validation**.

<figure><img src="../../../../.gitbook/assets/einvoice-enable-toggle-it.png" alt="Gli interruttori di convalida della fattura elettronica sul tipo di documento Fattura"><figcaption><p>Attiva o disattiva la convalida delle fatture elettroniche per tipo di documento, con notifica facoltativa al fornitore</p></figcaption></figure>

* **Convalida le fatture elettroniche in entrata**: l'interruttore principale. Quando è **attivo**, ogni fattura caricata viene controllata con le regole XRechnung ufficiali (il set di regole KoSIT), i requisiti di formato PDF/A-3 del file di fattura incorporato e i controlli di IBAN e partita IVA, usando le gravità impostate nella pagina [Validazione delle fatture elettroniche](validation-rules/README.md). Le fatture non valide vengono bloccate. Quando è **disattivato**, le fatture saltano completamente la convalida delle fatture elettroniche e le pagine Validazione delle fatture elettroniche e Instradamento delle notifiche non hanno effetto.
* **Notifica al fornitore in caso di rifiuto**: appare una volta attivata la convalida. Quando è **attivo**, una fattura rifiutata invia un'email al fornitore con l'elenco dei campi mancanti o errati così da poterla riemettere. Chi riceve e gestisce ogni risultato si configura nella pagina [Instradamento delle notifiche](notification-routing.md).

> L'interruttore descritto qui è disponibile per il tipo di documento **Invoice**. La tabella [Validazione per ogni tipo di documento](validation-rules/validation-per-document-type.md) nella pagina E-Invoice Validation mostra lo stato di validazione per tipo di documento e permette agli amministratori di decidere anche se un controllo non superato blocca il documento.

Puoi anche saltare direttamente qui con la **ricerca rapida globale**: premi <kbd>Cmd</kbd> + <kbd>K</kbd> (<kbd>Ctrl</kbd> + <kbd>K</kbd> su Windows e Linux) ovunque in DocBits e digita *e-invoice*.

<figure><img src="../../../../.gitbook/assets/einvoice-quicksearch-it.png" alt="La ricerca rapida globale apre la Convalida fattura elettronica"><figcaption><p>Digita «e-invoice» nella ricerca rapida per saltare direttamente all'interruttore.</p></figcaption></figure>

Per la conversione fiscale verso l'ERP, vedi [Associare categorie IVA delle fatture elettroniche ai codici ERP](tax-code-mapping.md).
