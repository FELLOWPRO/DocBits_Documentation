# Approvazione e rifiuto

Usa l’approvazione quando un documento deve essere controllato e rilasciato da una persona responsabile prima di essere esportato, ad esempio una fattura che richiede il via libera del responsabile del budget. Con l’approvazione attiva, un documento convalidato attende una decisione di approvazione invece di passare direttamente all’esportazione. Un revisore può approvarlo, rifiutarlo indicando un motivo oppure, con una seconda fase di approvazione, inoltrarlo a un secondo revisore indipendente.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/invoice-approval-admin/v2/it.mp4" %}
Configurare e testare le approvazioni delle fatture
{% endembed %}

[Guarda con i sottotitoli](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/invoice-approval-admin/v2/it.html)

## Prima di iniziare

* Decidi quale tipo di documento richiede l’approvazione. Tutte le impostazioni di approvazione valgono per un solo tipo di documento alla volta.
* Decidi chi approva. Un interruttore da solo non assegna una persona: i revisori devono appartenere a un gruppo con il permesso di approvazione per la fase su cui lavorano e il documento deve essere assegnato a loro. Vedi [Gruppi, utenti e permessi](../../../groups-users-and-permissions/README.md).
* Decidi se ti serve una seconda revisione indipendente.

## Attivare l’approvazione

Apri **Impostazioni → Document Processing → Tipi di documento**, seleziona l’icona a ingranaggio sulla scheda del tipo di documento per aprire **Altre impostazioni** ed espandi **Approvazione e rifiuto**. Le modifiche vengono salvate quando cambi un interruttore; ricarica la pagina per controllare che cosa è stato memorizzato.

| Impostazione | Cosa fa |
| --- | --- |
| Approvare prima dell’esportazione | Richiede una decisione di approvazione prima che il documento passi all’esportazione. |
| Approvare prima dell’esportazione V2 | Usa la schermata di approvazione più recente. Con V2 attiva, la schermata **Pronto per l’approvazione** mostra un modulo di approvazione ricostruito che può limitare i campi per l’approvatore. Lascia V2 disattivata per mantenere la schermata di approvazione precedente. Vedi [Stato del documento](../../../../../../end-user-and-partner-section/end-user-section/dashboard/document-status.md) per sapere dove un documento attende l’approvazione. |
| Seconda approvazione | Aggiunge una seconda fase di approvazione al processo configurato. |
| [Storia dell’approvazione](approval-history.md) | Mostra chi ha approvato o rifiutato il documento, quando e con quale nota, nella schermata di approvazione e nella convalida dei campi. |
| [Timbro di approvazione](approval-stamp.md) | Applica al documento, quando viene approvato, un timbro con il nome dell’approvatore e la data. |

I moduli che vedono i revisori si progettano nella stessa scheda; vedi [Progettare i moduli di approvazione](#progettare-i-moduli-di-approvazione) più sotto.

{% hint style="warning" %}
Attivare l’approvazione cambia il percorso di ogni nuovo documento di questo tipo. I documenti attendono una decisione finché un revisore autorizzato non interviene, quindi conferma prima revisori e permessi. La sola storia delle approvazioni non dimostra che un documento sia arrivato all’ERP.
{% endhint %}

<figure><img src="../../../../../../.gitbook/assets/admin-options-en-2322c0ba802b.png" alt="Impostazioni di approvazione salvate nella scheda Approvazione e rifiuto di un tipo di documento"><figcaption><p>Impostazioni di approvazione di un tipo di documento (schermata in inglese).</p></figcaption></figure>

## Verificare il processo con documenti di prova

Prima di usare il processo su documenti reali, fai passare un documento di prova per ogni fase:

1. Assegna al primo e al secondo revisore gruppi separati con il permesso per la loro fase e assegna loro il documento.
2. Come primo revisore, controlla il documento, aggiungi una nota e approva. Il documento deve restare in attesa della seconda approvazione e questo account non deve poter eseguire la seconda fase.
3. Assegna il documento in attesa al secondo revisore, controllalo e approvalo con una nota separata.
4. Apri la storia delle approvazioni e verifica entrambi i revisori, gli orari e le note.
5. Rifiuta un altro documento di prova indicando un motivo e verifica la decisione dopo aver ricaricato la pagina. Prima approvazione, seconda approvazione in sospeso e rifiuto sono esiti diversi, e i valori della fattura devono restare invariati dopo ogni decisione.

<figure><img src="../../../../../../.gitbook/assets/admin-second-en-2322c0ba802b.png" alt="Storia delle approvazioni con due revisori diversi e le loro note di revisione"><figcaption><p>Due revisori diversi e le loro note di revisione salvate (schermata in inglese).</p></figcaption></figure>

## Progettare i moduli di approvazione

Ogni fase di approvazione mostra al revisore un proprio modulo. Progetta il modulo prima di attivare la fase, in modo che il revisore veda i campi giusti nell’ordine giusto.

Con **Approvare prima dell’esportazione** attivo, il pannello mostra un collegamento accanto a ogni fase di approvazione. Seleziona il collegamento per aprire il generatore del modulo:

| Collegamento nel pannello | Accanto a | Modulo che vede il revisore |
| --- | --- | --- |
| **MODULO DI APPROVAZIONE DEL PROGETTO** (DESIGN APPROVAL FORM) | **Approvare prima dell’esportazione** | Il modulo di approvazione standard per un documento in attesa di approvazione. |
| **MODULO DI APPROVAZIONE DEL PROGETTO V2** (DESIGN APPROVAL FORM V2) | **Approvare prima dell’esportazione V2** | Il modulo di approvazione per la schermata di approvazione più recente. |
| **MODULO DI SECONDA APPROVAZIONE DEL PROGETTO** (DESIGN SECOND APPROVAL FORM) | **Seconda approvazione** | Il modulo per la seconda fase di approvazione. |
| **MODULO DI REVISIONE DEL PROGETTO** (DESIGN IN REVIEW FORM) | una riga propria, mostrata finché **Approvare prima dell’esportazione** è attivo | Il modulo che un revisore usa mentre controlla un documento in revisione. |
| **PROGETTA IL MODULO DI RIFIUTO** (DESIGN REJECT FORM) | una riga propria | Il modulo che un revisore usa per rifiutare un documento, così da registrare un motivo. |

Un collegamento compare solo quando la fase corrispondente è attiva. La riga del modulo in revisione viene mostrata finché **Approvare prima dell’esportazione** è attivo; la riga del modulo di rifiuto è sempre disponibile nel pannello. Il pannello dell’esempio qui sotto ha **Approvare prima dell’esportazione** attivo, quindi mostra già il collegamento di approvazione più le righe del modulo in revisione e del modulo di rifiuto:

<figure><img src="../../../../../../.gitbook/assets/approval-design-form-buttons-en-20261012.png" alt="Pannello Approvazione e rifiuto in inglese con il collegamento DESIGN APPROVAL FORM e le righe Design In Review Form e Design Reject Form"><figcaption>Le fasi di approvazione e i relativi collegamenti di progettazione. Ogni collegamento apre il generatore del modulo per quella fase (schermata in inglese).</figcaption></figure>

Selezionando un collegamento si apre il **generatore del modulo**. È lo stesso generatore usato per i layout dei documenti: la barra superiore inizia con il selettore lingua-origine (qui **Predefinito**) seguito da un badge colorato che indica il modulo che stai modificando: **Approval**, **Review** o **Reject**. Il pannello a sinistra ha tre schede:

- **Impostazioni** (icona a ingranaggio): controllano il comportamento del modulo: **Mostra indice schede** e **Genera automaticamente l’indice delle schede** per l’ordine di tabulazione, **Disattivare l’estrazione** e **Tempo di convalida del contatore**.
- **Elementi**: espandi **GRUPPI**, **CAMPI** ed **ELEMENTI DI FORMA** e trascina ciò che ti serve nell’area di lavoro. **Campi** contiene i campi del documento; **Elementi di forma** contiene i controlli che inserisci nel modulo, come **Text**, **Label**, **Check Box**, **Horizontal Separator**, **Notes** e **Button**, insieme ai controlli per gli approvatori **Document Approver** e **Second Approver**.
- **Proprietà**: seleziona qualcosa nell’area di lavoro per cambiarne etichetta, dimensione, colore e altre impostazioni.

La barra superiore offre inoltre **Usa il modello predefinito** per scartare le modifiche, **Modifica JSON** per lavorare direttamente sulla definizione del modulo e **Salva**. Il salvataggio memorizza il modulo solo per quella fase e quel tipo di documento: il modulo di approvazione, quello di revisione e quello di rifiuto restano separati e nessuno di essi modifica il layout del documento.

Vedi [Navigare nel Layout Builder](../../layout-manager/navigating-the-layout-manager.md) per una guida ai pannelli e [Salvare e applicare le modifiche](../../layout-manager/save-and-apply-changes.md) per sapere che cosa fa il salvataggio.

## Pagine correlate

- [Gruppi, utenti e permessi](../../../groups-users-and-permissions/README.md)
- [Storia dell’approvazione](approval-history.md)
- [Timbro di approvazione](approval-stamp.md)

**Chi dà la seconda approvazione?** · [Approvazione e workflow](../../../../../../practice/50-cases.md#set-5)
