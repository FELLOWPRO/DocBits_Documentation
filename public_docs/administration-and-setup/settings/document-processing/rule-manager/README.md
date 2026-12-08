# Gestione delle regole

Rule Management definisce che cosa fa DocBits quando una fattura non corrisponde al proprio ordine di acquisto (PO): ad esempio quando quantità, prezzo unitario, costi aggiuntivi o imposte differiscono. Un set di regole descrive, per ogni tipo di differenza, se i valori della fattura vengono accettati, se vengono usati invece i valori del PO e come una differenza residua viene trasmessa nell'esportazione (ad esempio come costo di riga o come nota di debito/credito).

Usalo quando esporti verso un ERP e il tuo processo richiede una gestione definita degli scostamenti rispetto al PO. I set di regole vengono modificati dagli amministratori, di solito insieme a chi è responsabile della mappatura di esportazione verso l'ERP. Un set di regole è un file TOML: può essere selezionato come file di mappatura di un'esportazione M3 (vedi [Esportazione](../export.md), opzione **Select TOML**), quindi guida anche ciò che viene inviato all'ERP.

## Dove si trova

**Impostazioni** → **Elaborazione Documenti** → **Ricerca di dati anagrafici** → **Rule Management** (accanto a **Elenchi di valori**). Se la voce non è visibile, un amministratore può verificare se il modulo Rule Management è attivato in **Impostazioni** → **Modulo**.

<figure><img src="../../../../.gitbook/assets/s150-rule_management-it.png" alt="Elenco di Rule Management con il pulsante New; i nomi dei set di regole sono nascosti"><figcaption><p>Elenco di Rule Management. In questo esempio i nomi configurati sono nascosti.</p></figcaption></figure>

## L'elenco dei set di regole

| Colonna | Significato |
| --- | --- |
| **Name** | Nome del set di regole. Le voci con il tag arancione **Default** sono modelli forniti con DocBits. |
| **Description** | Breve riepilogo di ciò che il set di regole gestisce. |
| **Last Modified By** | Utente che ha modificato per ultimo il set di regole. |
| **Last Modified At** | Momento dell'ultima modifica. |
| **Actions** | Il menu della riga (tre puntini) offre **Edit**, **Duplicate** e **Delete**. **Delete** non è offerto per le righe **Default**. |

**Name** e **Description** possono essere ordinati e filtrati; l'elenco mostra 25 righe per pagina.

Fai clic su **New** per creare un set di regole. Un nuovo set di regole parte dal modello predefinito, quando disponibile; il **Name** è obbligatorio prima di poter salvare. Fai clic su una riga (o scegli **Edit**) per aprire l'editor.

{% hint style="info" %}
I modelli **Default** sono di sola lettura: si aprono come "View Template", le loro caselle delle regole, **Save** e **Test Export Json** sono disattivati e non possono essere eliminati. Per adattarne uno, duplicalo. La copia riceve il suffisso «(Copy)» e può essere modificata liberamente.
{% endhint %}

## L'editor

<figure><img src="../../../../.gitbook/assets/s150-rule_detailed_editing-it.png" alt="Editor delle regole con i campi Name e Description, una riga Add Rule con un menu a discesa Section, la tabella delle regole con le colonne Active, Name e Section e il file TOML sulla destra"><figcaption><p>Editor delle regole: le regole a sinistra, il file TOML sottostante a destra.</p></figcaption></figure>

* **Name** e **Description** identificano il set di regole nell'elenco.
* **Add Rule**: inserisci il nome di una regola, scegli la **Section** a cui si applica (**Cost Lines**, **Tax Lines**, **Position Lines**, **Line Charges** o **Header Charges**) e fai clic su **Add Rule**. La sezione **Position Lines** nella tabella delle regole è mostrata come **Receipt Lines**.
* La tabella delle regole elenca ogni regola con la sua casella **Active**, il **Name** e la **Section**, oltre a un menu **Actions** (tre puntini) con **Delete** per la regola. Le regole non attive non vengono applicate.
* Fai clic su una regola per selezionarla. Il pulsante **Add Rule** diventa allora **Update Rule** (con **Cancel**) e si aprono i pannelli **Criteria** e **Actions** per quella regola (vedi sotto).
* Il pannello **TOML-File** mostra come testo la configurazione completa del set di regole. Le regole che aggiungi vi vengono scritte; gli utenti esperti possono modificarlo direttamente.
* **Save** memorizza il set di regole.
* **Test Export Json** apre un pannello di prova: inserisci un **Document id** e fai clic su **Test**. Mostra il JSON di esportazione che il documento produce attualmente con la configurazione di esportazione salvata per il suo tipo di documento. Le modifiche alle regole vi compaiono solo dopo che il TOML è stato salvato e assegnato nelle impostazioni di esportazione (**Select TOML**); le modifiche non salvate nell'editor non vengono usate. Il pulsante è disattivato per i modelli **Default**.

Prima di affidarti in produzione a un set di regole modificato, provalo con un documento che rappresenti lo scostamento che stai configurando.

## Come sono costruite le regole

Ogni regola è composta da criteri e azioni, che si modificano nei pannelli **Criteria** e **Actions** dopo aver selezionato una regola.

* I **criteri** stabiliscono quando la regola si applica. Scegli il valore da confrontare (ad esempio quantità, prezzo unitario o costo per unità), il **Comparison Type** (**Difference** o **Value**) e il **Comparison Operator** (**Equal**, **Greater than**, **Greater than or equal**, **Less than**, **Less than or equal**, **Within tolerance**, **Outside tolerance**), quindi inserisci il **Value**. La selezione **Approved** / **Rejected** viene offerta solo per **Outside tolerance**. I singoli criteri possono essere eliminati dalla tabella dei criteri.
* Le **azioni** indicano che cosa fare quando i criteri sono soddisfatti: scegli l'**Action Type** (usare la riga di ricezione, la riga di costo, il costo di testata, il costo di riga o la riga d'imposta, oppure creare la corrispondente voce di nota di debito o di credito; per la nota di credito anche la riga d'imposta). A seconda dell'azione puoi impostare valori come quantità, prezzo unitario, importo, elemento di costo, sequenza, conto contabile, testo del giustificativo e da **Dimension 1** a **Dimension 7**, e attivare facoltativamente **Add condition expression** per limitare ulteriormente l'azione.

Il file TOML contiene inoltre un blocco di metadati (versione, revisione, autore, descrizione, data di creazione e di aggiornamento) e una configurazione di esportazione che associa i campi di DocBits ai campi dell'esportazione (testata, righe d'imposta, costi di testata dell'ordine, righe di ricezione, costi di riga dell'ordine, righe di costo, nota di debito e nota di credito). Modifica la configurazione di esportazione solo insieme alle persone responsabili dell'esportazione verso l'ERP.

## Esempi

Il [TransactionConfig Pro Template](transactionconfig-pro-template/README.md) illustra 18 casi esemplificativi (quantità, prezzo unitario, costi e imposte, ciascuno entro o fuori tolleranza, approvato o rifiutato) con numeri svolti.

## Rischi

* I set di regole influenzano i risultati del PO Matching e ciò che viene esportato verso l'ERP. Una regola errata può causare importi o documenti errati nel sistema di destinazione.
* Se una differenza diventi una nota di debito, una nota di credito, un costo di riga o nulla dipende dal set di regole e dalla mappatura di esportazione. Conferma il trattamento contabile previsto con il tuo reparto finanziario.
* L'eliminazione di un set di regole (o di una singola regola) ha effetto immediato; non c'è alcuna richiesta di conferma. Duplica prima il set di regole, se potresti averne ancora bisogno.
