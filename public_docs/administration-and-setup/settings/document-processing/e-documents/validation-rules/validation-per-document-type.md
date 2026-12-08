# Validazione per ogni tipo di documento

Gli amministratori decidono, per ogni tipo di documento, se DocBits convalida le fatture elettroniche in entrata e se un controllo non superato blocca il documento. Ogni modifica viene confermata e registrata nel [registro delle modifiche](validation-change-log.md).

> Solo gli **amministratori dell'organizzazione** possono cambiare queste impostazioni.

## La tabella

Vai a **Impostazioni → Elaborazione documenti → Documenti elettronici → Validazione della fattura elettronica**. La scheda **Regole e politiche** inizia con la tabella **Validazione per ogni tipo di documento**.

<figure><img src="../../../../../.gitbook/assets/einvoice-settings-table-20261207-it.png" alt="La tabella Validazione per ogni tipo di documento con gli interruttori Abilitato e Blocco e le versioni e i profili accettati della riga Invoice"><figcaption><p>La tabella con gli interruttori Abilitato e Blocco.</p></figcaption></figure>

La tabella ha quattro colonne: **Tipo Di Documento**, **Abilitato**, **Blocco** e **Versioni E Profili Accettati**. I tipi di documento sono mostrati con il loro nome visualizzato, ad esempio Invoice o Credit Note.

| Interruttore | Cosa fa |
| --- | --- |
| **Abilitato** | DocBits convalida ogni fattura elettronica in entrata di questo tipo di documento e salva un [rapporto di convalida](validation-report.md). |
| **Blocco** | Un risultato di tipo errore blocca il documento, che passa allo stato **Errore**. Quando il blocco è disattivato, DocBits salva il rapporto e il documento prosegue. Puoi attivare **Blocco** solo quando **Abilitato** è attivo. |

Entrambi gli interruttori mostrano **Attivo** oppure **Spento**. La colonna **Versioni E Profili Accettati** mostra le versioni XRechnung e i profili ZUGFeRD / Factur-X accettati che valgono per il tipo di documento, come impostati in [Configurazione della validazione e versioni accettate](validation-setup.md). Se un tipo di documento ha impostazioni per sottotipi, la tabella mostra accanto la nota «Le impostazioni del sottotipo hanno la precedenza su questa policy.».

Quando modificare: attiva **Abilitato** per i tipi di documento che arrivano regolarmente come fatture elettroniche. Attiva **Blocco** quando ti fidi delle regole e vuoi che le fatture non valide vengano fermate prima di raggiungere il tuo processo. Rischio di **Blocco**: le fatture con un errore non vengono elaborate finché non sono corrette o rifiutate, quindi se non sei sicuro inizia con **Blocco** disattivato (vedi **Migrazione / Test** nella procedura guidata di configurazione).

## Cambiare un'impostazione

1. Seleziona l'interruttore che vuoi cambiare.
2. DocBits mostra **Conferma la modifica della convalida** con il tipo di documento e la modifica, ad esempio *Invoice: Blocco → Spento*, e una riga che spiega cosa succede, ad esempio «I documenti con errori non vengono più bloccati. Il report viene comunque salvato.».

<figure><img src="../../../../../.gitbook/assets/einvoice-confirm-dialog-20261207-it.png" alt="La finestra di dialogo Conferma la modifica della convalida per Invoice: Blocco → Spento, con i pulsanti Annullamento e Conferma la modifica. La modifica è stata annullata per questa schermata."><figcaption><p>Ogni modifica richiede una conferma</p></figcaption></figure>

3. Leggi la nota: «I report già salvati non vengono modificati.». La modifica si applica solo ai nuovi controlli, anche quando l'elaborazione di un documento viene riavviata.
4. Seleziona **Conferma la modifica**, oppure **Annullamento** per mantenere l'impostazione precedente.

Se non hai l'autorizzazione, DocBits mostra un messaggio che indica che serve un amministratore dell'organizzazione, e non cambia nulla.

## Pagine correlate

* [Validazione delle fatture elettroniche](./)
* [Registro delle modifiche](validation-change-log.md)
* [Configurazione della validazione e versioni accettate](validation-setup.md)
* [Rapporto di convalida](validation-report.md)
* [Attivare o disattivare la convalida delle fatture elettroniche](../#attivare-o-disattivare-la-convalida-delle-fatture-elettroniche)
