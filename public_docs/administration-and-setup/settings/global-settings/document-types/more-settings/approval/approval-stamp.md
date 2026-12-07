# Timbro di approvazione

Il timbro di approvazione contrassegna un documento come approvato. Quando l’opzione è attiva e un revisore approva un documento, DocBits applica alla pagina del documento un timbro con il nome dell’approvatore e la data e l’ora dell’approvazione. Chiunque apra il documento, o il PDF del documento prodotto dal tuo flusso di lavoro, può vedere chi lo ha rilasciato e quando senza aprire la storia delle approvazioni.

Il timbro viene aggiunto una sola volta per documento: se il documento ha già un timbro di approvazione, un’ulteriore approvazione non ne aggiunge un secondo. È un’aggiunta facoltativa del [flusso di approvazione](README.md) ed è separato da **Seconda approvazione** e dalla [Storia dell’approvazione](approval-history.md); attivarne una non attiva le altre.

## Attivare il timbro

1. Apri **Impostazioni → Document Processing → Tipi di documento**.
2. Sulla scheda del tipo di documento, ad esempio **Invoice**, seleziona l’**icona a ingranaggio** per aprire **Altre impostazioni**.

   <figure><img src="../../../../../../.gitbook/assets/dbdc-86-document-type-card-it-20261031.png" alt="Scheda del tipo di documento Invoice con l’icona a ingranaggio che apre Altre impostazioni"><figcaption><p>L’icona a ingranaggio sulla scheda del tipo di documento apre Altre impostazioni.</p></figcaption></figure>

3. Espandi **Approvazione e rifiuto** e attiva **Timbro di approvazione**. L’interruttore si trova accanto a **Approvare prima dell’esportazione**, **Seconda approvazione** e **Storia dell’approvazione**. L’impostazione viene salvata non appena cambi l’interruttore e vale solo per questo tipo di documento.

   <figure><img src="../../../../../../.gitbook/assets/dbdc-86-approval-stamp-panel-it-20261031.png" alt="Scheda Approvazione e rifiuto con l’interruttore Timbro di approvazione accanto alle altre opzioni di approvazione"><figcaption><p>La scheda Approvazione e rifiuto. Timbro di approvazione è mostrato qui disattivato.</p></figcaption></figure>

Il timbro viene applicato quando un documento viene approvato, quindi compare solo per i documenti che attraversano una fase di approvazione.

## Cosa controllare

* Approva un documento di prova di questo tipo con un account autorizzato, riaprilo e controlla che il timbro mostri il nome e la data previsti.
* Se il tuo processo scarica o esporta il documento come PDF, controlla anche quel file, perché è il PDF usato dal tuo flusso di lavoro a stabilire se il timbro vi è visibile.
* Se il timbro manca, controlla il tipo di documento, lo stato di approvazione del documento e l’interruttore.

{% hint style="info" %}
Il timbro contiene il nome dell’utente che approva. Tienine conto prima di condividere documenti approvati con soggetti esterni.
{% endhint %}
