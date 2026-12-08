# Validazione per ogni tipo di documento

Gli amministratori decidono, per ogni tipo di documento, se DocBits convalida le fatture elettroniche in entrata e se un controllo non superato blocca il documento. Ogni modifica viene confermata e registrata nel [registro delle modifiche](validation-change-log.md).

> Solo gli **amministratori dell'organizzazione** possono cambiare queste impostazioni.

## La tabella

Vai a **Settings → Document Processing → E-Documents → E-Invoice Validation**. La scheda **Regole e politiche** inizia con la tabella **Validation for each document type**.

<figure><img src="../../../../../.gitbook/assets/einvoice-validation-settings-it-20261104.png" alt="Validazione e blocco per tipo di documento"><figcaption><p>La tabella con gli interruttori Abilitato e Blocco.</p></figcaption></figure>

La tabella ha quattro colonne: **Document Type**, **Abilitato**, **Blocco** e **Accepted Versions And Profiles**. I tipi di documento sono mostrati con il loro nome visualizzato, ad esempio Invoice o Credit Note.

| Interruttore | Cosa fa |
| --- | --- |
| **Abilitato** | DocBits convalida ogni fattura elettronica in entrata di questo tipo di documento e salva un [rapporto di convalida](validation-report.md). |
| **Blocco** | Un risultato di tipo errore blocca il documento, che passa allo stato **Error**. Quando il blocco è disattivato, DocBits salva il rapporto e il documento prosegue. Puoi attivare **Blocco** solo quando **Abilitato** è attivo. |

Entrambi gli interruttori mostrano **On** oppure **Off**. La colonna **Accepted Versions And Profiles** mostra le versioni XRechnung e i profili ZUGFeRD / Factur-X accettati che valgono per il tipo di documento, come impostati in [Configurazione della validazione e versioni accettate](validation-setup.md). Se un tipo di documento ha impostazioni per sottotipi, la tabella mostra accanto la nota «Subtype settings override this policy.».

Quando modificare: attiva **Abilitato** per i tipi di documento che arrivano regolarmente come fatture elettroniche. Attiva **Blocco** quando ti fidi delle regole e vuoi che le fatture non valide vengano fermate prima di raggiungere il tuo processo. Rischio di **Blocco**: le fatture con un errore non vengono elaborate finché non sono corrette o rifiutate, quindi se non sei sicuro inizia con **Blocco** disattivato (vedi **Migration / Testing** nella procedura guidata di configurazione).

## Cambiare un'impostazione

1. Seleziona l'interruttore che vuoi cambiare.
2. DocBits mostra **Confirm validation change** con il tipo di documento e la modifica, ad esempio *Invoice: Blocking → On*, e una riga che spiega cosa succede, ad esempio «New documents of this type are checked.».

<figure><img src="../../../../../.gitbook/assets/einvoice-validation-confirm-it.png" alt="La finestra di dialogo Confirm validation change. La modifica è stata annullata per questa schermata."><figcaption><p>Ogni modifica richiede una conferma</p></figcaption></figure>

3. Leggi la nota: **Already saved reports do not change.** (i rapporti già salvati non vengono modificati). La modifica si applica solo ai nuovi controlli, anche quando l'elaborazione di un documento viene riavviata.
4. Seleziona **Confirm change**, oppure **Cancel** per mantenere l'impostazione precedente.

Se non hai l'autorizzazione, DocBits mostra un messaggio che indica che serve un amministratore dell'organizzazione, e non cambia nulla.

## Pagine correlate

* [Validazione delle fatture elettroniche](./)
* [Registro delle modifiche](validation-change-log.md)
* [Configurazione della validazione e versioni accettate](validation-setup.md)
* [Rapporto di convalida](validation-report.md)
* [Attivare o disattivare la convalida delle fatture elettroniche](../#attivare-o-disattivare-la-convalida-delle-fatture-elettroniche)
