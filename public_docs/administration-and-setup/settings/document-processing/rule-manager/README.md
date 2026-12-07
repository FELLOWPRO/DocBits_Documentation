# Gestione delle regole

Rule Management definisce che cosa fa DocBits quando una fattura non corrisponde al proprio ordine di acquisto (PO): ad esempio quando quantità, prezzo unitario, costi aggiuntivi o imposte differiscono. Un set di regole descrive, per ogni tipo di differenza, se i valori della fattura vengono accettati, se vengono usati invece i valori del PO e come una differenza residua viene trasmessa nell'esportazione (ad esempio come costo di riga o come nota di debito/credito).

Usalo quando esporti verso un ERP e il tuo processo richiede una gestione definita degli scostamenti rispetto al PO. I set di regole vengono modificati dagli amministratori, di solito insieme a chi è responsabile della mappatura di esportazione verso l'ERP.

## Dove si trova

**Settings** → **Document Processing** → **Lookup Master Data** → **Rule Management**. Se la voce non è visibile, un amministratore può verificare se il modulo Rule Management è attivato in **Settings** → **Module**.

<figure><img src="../../../../.gitbook/assets/s150-rule_management-it.png" alt="Elenco di Rule Management con il pulsante New; i nomi dei set di regole sono nascosti"><figcaption><p>Elenco di Rule Management. In questo esempio i nomi configurati sono nascosti.</p></figcaption></figure>

## L'elenco dei set di regole

| Colonna | Significato |
| --- | --- |
| **Name** | Nome del set di regole. Le voci con il tag **default** sono modelli forniti con DocBits. |
| **Description** | Breve riepilogo di ciò che il set di regole gestisce. |
| **Last Modified By** | Utente che ha modificato per ultimo il set di regole. |
| **Last Modified At** | Momento dell'ultima modifica. |
| **Actions** | Modificare, duplicare o eliminare un set di regole. |

Fai clic su **New** per creare un set di regole. Un nuovo set di regole parte dal modello predefinito, quando disponibile. Fai clic su un nome (o scegli la modifica) per aprire l'editor.

{% hint style="info" %}
I modelli **default** sono di sola lettura: non puoi salvarvi modifiche né eliminarli. Per adattarne uno, duplicalo. La copia riceve il suffisso «(Copy)» e può essere modificata liberamente.
{% endhint %}

## L'editor

<figure><img src="../../../../.gitbook/assets/s150-rule_detailed_editing-it.png" alt="Editor delle regole con i campi Name e Description, una riga Add Rule con un menu a discesa Section, la tabella delle regole con le colonne Active, Name e Section e il file TOML sulla destra"><figcaption><p>Editor delle regole: le regole a sinistra, il file TOML sottostante a destra.</p></figcaption></figure>

* **Name** e **Description** identificano il set di regole nell'elenco.
* **Add Rule**: inserisci il nome di una regola, scegli la **Section** a cui si applica (**Cost Lines**, **Tax Lines**, **Position Lines**, **Line Charges** o **Header Charges**) e fai clic su **Add Rule**.
* La tabella delle regole elenca ogni regola con il suo interruttore **Active**, il **Name** e la **Section**. Le regole non attive non vengono applicate.
* Il pannello **TOML-File** mostra come testo la configurazione completa del set di regole. Le regole che aggiungi vi vengono scritte; gli utenti esperti possono modificarlo direttamente.
* **Save** memorizza il set di regole.
* **Test Export Json** apre un pannello di prova: inserisci un **Document id** e fai clic su **Test** per vedere il risultato dell'esportazione di quel documento con il set di regole attuale.

Prima di affidarti in produzione a un set di regole modificato, provalo con un documento che rappresenti lo scostamento che stai configurando.

## Come sono costruite le regole

Ogni regola è composta da condizioni e azioni.

* Le **condizioni** confrontano il valore della fattura con il valore atteso del PO usando un operatore (uguale, maggiore di, maggiore o uguale a, minore di, minore o uguale a, entro la tolleranza, fuori tolleranza) e uno stato di approvazione (**approved**, **rejected** o **any**).
* Le **azioni** indicano che cosa fare quando le condizioni sono soddisfatte: usare la riga di ricezione, la riga di costo, il costo di testata, il costo di riga o la riga d'imposta, oppure creare la corrispondente voce di nota di debito o di credito (riga di ricezione, riga di costo, costo di testata, costo di riga; per la nota di credito anche la riga d'imposta).

Il file TOML contiene inoltre un blocco di metadati (versione, revisione, autore, descrizione, data di creazione e di aggiornamento) e una configurazione di esportazione che associa i campi di DocBits ai campi dell'esportazione (testata, righe d'imposta, costi di testata dell'ordine, righe di ricezione, costi di riga dell'ordine, righe di costo, nota di debito e nota di credito). Modifica la configurazione di esportazione solo insieme alle persone responsabili dell'esportazione verso l'ERP.

## Esempi

Il [TransactionConfig Pro Template](transactionconfig-pro-template/README.md) illustra 18 casi esemplificativi (quantità, prezzo unitario, costi e imposte, ciascuno entro o fuori tolleranza, approvato o rifiutato) con numeri svolti.

## Rischi

* I set di regole influenzano i risultati del PO Matching e ciò che viene esportato verso l'ERP. Una regola errata può causare importi o documenti errati nel sistema di destinazione.
* Se una differenza diventi una nota di debito, una nota di credito, un costo di riga o nulla dipende dal set di regole e dalla mappatura di esportazione. Conferma il trattamento contabile previsto con il tuo reparto finanziario.
* Eliminare un set di regole ne rimuove la configurazione. Duplicalo prima, se potresti averne ancora bisogno.
