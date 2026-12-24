# Gestione delle regole

**Gestione Regole** definisce che cosa fa DocBits quando una fattura non corrisponde al proprio ordine di acquisto (PO): ad esempio quando quantità, prezzo unitario, costi aggiuntivi o imposte differiscono. Un set di regole descrive, per ogni tipo di differenza, se i valori della fattura vengono accettati, se vengono usati invece i valori del PO e come una differenza residua viene trasmessa nell'esportazione (ad esempio come costo di riga o come nota di debito/credito).

Usalo quando esporti verso un ERP e il tuo processo richiede una gestione definita degli scostamenti rispetto al PO. I set di regole vengono modificati dagli amministratori, di solito insieme a chi è responsabile della mappatura di esportazione verso l'ERP. Un set di regole è un file TOML: può essere selezionato come file di mappatura di un'esportazione M3 (vedi [Esportazione](../export/README.md), opzione **Select TOML**), quindi guida anche ciò che viene inviato all'ERP.

## Dove si trova

**Impostazioni** → **Elaborazione documenti** → **Ricerca di dati anagrafici** → **Gestione Regole** (accanto a **Elenco dei valori**). Se la voce non è visibile, un amministratore può verificare se il modulo Gestione Regole è attivato in **Impostazioni** → **Modulo**.

<figure><img src="../../../../.gitbook/assets/s150-rule_management-it.png" alt="Elenco di Gestione Regole con il pulsante Nuovo; i nomi dei set di regole sono nascosti"><figcaption><p>Elenco di Gestione Regole. In questo esempio i nomi configurati sono nascosti.</p></figcaption></figure>

## L'elenco dei set di regole

| Colonna | Significato |
| --- | --- |
| **Nome** | Nome del set di regole. Le voci con il tag arancione **Predefinito** sono modelli forniti con DocBits. |
| **Descrizione** | Breve riepilogo di ciò che il set di regole gestisce. |
| **Ultima Modifica Di** | Utente che ha modificato per ultimo il set di regole. |
| **Ultima Modifica A** | Momento dell'ultima modifica. |
| **Azioni** | Il menu della riga (tre puntini) offre **Modifica**, **Duplicato** e **Cancellare**. **Cancellare** non è offerto per le righe **Predefinito**. |

**Nome** e **Descrizione** possono essere ordinati e filtrati; l'elenco mostra 25 righe per pagina.

<figure><img src="../../../../.gitbook/assets/rule-management-row-menu-20261207-it.png" alt="Elenco di Gestione Regole con il menu della riga aperto: Modifica, Duplicato e Cancellare"><figcaption><p>Il menu della riga di un set di regole: Modifica, Duplicato e Cancellare.</p></figcaption></figure>

Fai clic su **Nuovo** per creare un set di regole. Un nuovo set di regole parte dal modello predefinito, quando disponibile; il **Nome** è obbligatorio prima di poter salvare. Fai clic su una riga (o scegli **Modifica**) per aprire l'editor.

{% hint style="info" %}
I modelli **Predefinito** sono di sola lettura: si aprono come "Visualizza Il Modello", le loro caselle delle regole e **Salva** sono disattivati e non possono essere eliminati. Per adattarne uno, duplicalo. La copia riceve il suffisso «(Copy)» e può essere modificata liberamente.
{% endhint %}

## L'editor

<figure><img src="../../../../.gitbook/assets/rule-editor-default-20261207-it.png" alt="Editor delle regole con i campi Nome e Descrizione, una riga Aggiungi regola con un menu a discesa Sezione, la tabella delle regole con le colonne Attivo, Nome, Sezione e Azioni e il file TOML sulla destra"><figcaption><p>Editor delle regole (modello predefinito, sola lettura): le regole a sinistra, il file TOML sottostante a destra.</p></figcaption></figure>

* **Nome** e **Descrizione** identificano il set di regole nell'elenco.
* **Aggiungi regola**: inserisci il nome di una regola, scegli la **Sezione** a cui si applica (**Linee di costo**, **Linee fiscali**, **Linee di posizione**, **Oneri di linea** o **Spese di intestazione**) e fai clic su **Aggiungi regola**. La sezione **Linee di posizione** nella tabella delle regole è mostrata come **Linee di ricezione**.
* La tabella delle regole elenca ogni regola con la sua casella **Attivo**, il **Nome** e la **Sezione**, oltre a un menu **Azioni** (tre puntini) con **Cancellare** per la regola. Le regole non attive non vengono applicate.
* Fai clic su una regola per selezionarla. Il pulsante **Aggiungi regola** diventa allora **Regola di aggiornamento** (con **Annulla**) e si aprono i pannelli **Criteri** e **Azioni** per quella regola (vedi sotto).
* Il pannello **File TOML** mostra come testo la configurazione completa del set di regole. Le regole che aggiungi vi vengono scritte; gli utenti esperti possono modificarlo direttamente.
* **Salva** memorizza il set di regole.
* **Esportazione di prova Json** apre un pannello di prova accanto al file TOML: inserisci un **Document id** e fai clic su **Test**. Mostra il JSON di esportazione che il documento produce attualmente con la configurazione di esportazione salvata per il suo tipo di documento. Le modifiche alle regole vi compaiono solo dopo che il TOML è stato salvato e assegnato nelle impostazioni di esportazione (**Select TOML**); le modifiche non salvate nell'editor non vengono usate. Il pulsante **Salva** è disattivato per i modelli **Predefinito**.

<figure><img src="../../../../.gitbook/assets/rule-editor-test-20261207-it.png" alt="Il pannello di prova accanto al file TOML con il campo Document id e il pulsante Test"><figcaption><p>Il pannello di prova si apre accanto al file TOML: inserisci un Document id e fai clic su Test.</p></figcaption></figure>

Prima di affidarti in produzione a un set di regole modificato, provalo con un documento che rappresenti lo scostamento che stai configurando.

## Come sono costruite le regole

Ogni regola è composta da criteri e azioni, che si modificano nei pannelli **Criteri** e **Azioni** dopo aver selezionato una regola.

<figure><img src="../../../../.gitbook/assets/rule-editor-criteria-20261207-it.png" alt="Pannello Criteri di una regola selezionata sotto la tabella delle regole"><figcaption><p>Il pannello Criteri della regola selezionata (sotto, il pannello Azioni).</p></figcaption></figure>

* I **criteri** stabiliscono quando la regola si applica. Scegli il valore da confrontare (ad esempio quantità, prezzo unitario o costo per unità), il **Tipo di confronto** (**Differenza** o **Valore**) e l'**Operatore di confronto** (**Pari**, **Greater than**, **Greater than or equal**, **Less than**, **Less than or equal**, **Entro la tolleranza**, **Fuori tolleranza**), quindi inserisci il **Valore**. La selezione **Approved** / **Rejected** viene offerta solo per **Fuori tolleranza**. I singoli criteri possono essere eliminati dalla tabella dei criteri.
* Le **azioni** indicano che cosa fare quando i criteri sono soddisfatti: scegli il **Tipo di azione** (usare la riga di ricezione, la riga di costo, il costo di testata, il costo di riga o la riga d'imposta, oppure creare la corrispondente voce di nota di debito o di credito; per la nota di credito anche la riga d'imposta). A seconda dell'azione puoi impostare valori come quantità, prezzo unitario, importo, elemento di costo, sequenza, conto contabile, testo del giustificativo e da **Dimension 1** a **Dimension 7**, e attivare facoltativamente **Aggiungere un'espressione di condizione** per limitare ulteriormente l'azione.

Il file TOML contiene inoltre un blocco di metadati (versione, revisione, autore, descrizione, data di creazione e di aggiornamento) e una configurazione di esportazione che associa i campi di DocBits ai campi dell'esportazione (testata, righe d'imposta, costi di testata dell'ordine, righe di ricezione, costi di riga dell'ordine, righe di costo, nota di debito e nota di credito). Modifica la configurazione di esportazione solo insieme alle persone responsabili dell'esportazione verso l'ERP.

## Esempi

Il [TransactionConfig Pro Template](transactionconfig-pro-template/README.md) illustra 18 casi esemplificativi (quantità, prezzo unitario, costi e imposte, ciascuno entro o fuori tolleranza, approvato o rifiutato) con numeri svolti.

## Rischi

* I set di regole influenzano i risultati del PO Matching e ciò che viene esportato verso l'ERP. Una regola errata può causare importi o documenti errati nel sistema di destinazione.
* Se una differenza diventi una nota di debito, una nota di credito, un costo di riga o nulla dipende dal set di regole e dalla mappatura di esportazione. Conferma il trattamento contabile previsto con il tuo reparto finanziario.
* L'eliminazione di un set di regole (o di una singola regola) ha effetto immediato; non c'è alcuna richiesta di conferma. Duplica prima il set di regole, se potresti averne ancora bisogno.
