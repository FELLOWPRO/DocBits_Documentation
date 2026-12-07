# Alberi decisionali

{% embed url="https://youtu.be/omFWSkSjlL0" %}
Come creare un albero decisionale in DocBits (condizioni, criteri, test ed esportazione)
{% endembed %}

## Panoramica

Un albero decisionale è una tabella di regole: descrivi condizioni sui campi del documento (ad esempio *Total Amount <= 1000*) e cosa deve essere restituito quando le condizioni sono vere (ad esempio un utente o un gruppo). DocBits valuta le regole per un documento e restituisce il risultato, così puoi automatizzare decisioni di instradamento e assegnazione senza scripting. Un uso frequente è la scelta del gruppo di approvazione per una fattura in base al suo importo.

Gli alberi decisionali vengono usati dai workflow: una scheda del workflow può chiedere a un albero decisionale un utente o un gruppo, ad esempio per assegnare un'attività. Vedi [Workflow](../../workflow/README.md).

Apri la pagina da **Settings → Document Processing → Decision Trees**. Solo gli amministratori possono vederla.

#### Componenti chiave

* **Elenco degli alberi decisionali**: è l'interfaccia principale in cui sono elencati tutti gli alberi decisionali esistenti. Ogni albero decisionale può essere associato a un tipo di documento specifico, come `INVOICE` o `QUOTE`.
* **Designer dell'albero decisionale**: questa interfaccia consente di creare e modificare gli alberi decisionali, dove è possibile definire regole, operatori e azioni da intraprendere quando determinate condizioni sono soddisfatte.

## Interfaccia dell'albero decisionale

#### Elenco degli alberi decisionali

L'elenco degli alberi decisionali mostra tutti gli alberi decisionali configurati.

<figure><img src="../../../.gitbook/assets/site-extra-decision-trees-it.png" alt="Elenco degli alberi decisionali con nomi e dati dell’organizzazione nascosti. Le righe mascherate non indicano un elenco vuoto."><figcaption><p>Elenco degli alberi decisionali con nomi e dati dell’organizzazione nascosti. Le righe mascherate non indicano un elenco vuoto.</p></figcaption></figure>

Ogni voce mostra:

| Colonna | Descrizione |
|--------|-------------|
| **Name** | Il nome dell'albero decisionale. Fai clic su di esso per aprire il Designer. |
| **Document Type** | Il tipo di documento a cui si applica l'albero (ad es. `INVOICE`, `QUOTE`). |
| **Last Modified By** | L'utente che ha modificato per ultimo l'albero. |
| **Last Modified At** | Timestamp dell'ultima modifica. |
| **Actions** | Menu a tre puntini per modificare, copiare, esportare o eliminare l'albero. |

#### Creazione di un albero decisionale

1. Fai clic su **+ Add Decision Tree** nell'angolo in alto a destra.
2. Inserisci un **Name** e seleziona il **Document Type**.
3. Usa il Designer dell'albero decisionale (di seguito) per definire condizioni, criteri e risultati.

#### Importazione di un albero decisionale

Fai clic su **Import Decision Tree** per caricare un file di albero decisionale esportato in precedenza (formato JSON). Questo è utile per copiare un albero tra organizzazioni o ambienti.

## Designer dell'albero decisionale

Il Designer dell'albero decisionale consente di configurare le regole che governano il modo in cui vengono prese le decisioni.

### **Componenti del Designer dell'albero decisionale**

* **Select Decision Tree Policy**: sceglie come più regole corrispondenti vengono combinate in un unico risultato. È obbligatorio; un albero non può essere salvato senza criterio. Vedi [Criterio dell'albero decisionale](#criterio-dellalbero-decisionale).
* **Regole**: ogni regola è una riga. È composta da condizioni e da un risultato.
* **Select Source**: questo menu a discesa consente di specificare il campo di origine da valutare.
* **Select Operator**: definisce l'operatore logico (ad es. `<=`, `>=`, `=`, `!=`) da applicare al campo di origine.
* **Result**: definisce l'esito restituito quando tutte le condizioni della riga sono soddisfatte. Per ogni colonna di risultato scegli un **Return Type**:

| Return Type | Cosa restituisce la regola |
| --- | --- |
| **Return Value** | Un valore fisso che digiti. |
| **Return User** | Un utente. Se vengono restituiti più utenti, viene assegnato solo il primo. |
| **Return Group** | Un gruppo. |
| **Priority** | Un numero di priorità, usato dal criterio Priorità. |
| **Return Document Field** | Il valore di un campo del documento selezionato. |
| **Set Document Field** | Scrive un valore in un campo del documento selezionato. |

* **Add New Row**: consente di aggiungere ulteriori regole all'albero decisionale.

### Esempio di configurazione di un albero decisionale

Questo albero decisionale valuta il campo **Total Amount** e lo assegna a gruppi diversi in base a condizioni predefinite. Ogni regola confronta l'importo totale con un valore specifico e, in base a quale condizione è vera, viene restituito il corrispondente **Group**.

| Regola | Condizione | Return Group |
| ---- | --------- | ------------ |
| 1 | Total Amount <= 1000 | GROUP_1 |
| 2 | Total Amount <= 5000 | GROUP_2 |
| 3 | Total Amount <= 20000 | GROUP_3 |

Questo albero decisionale valuta due condizioni chiave per determinare quale gruppo deve essere assegnato: **Total Amount** e **Warehouse Status**. L'albero utilizza soglie basate sull'importo totale per definire quale gruppo viene restituito, con l'ulteriore distinzione del fatto che il magazzino sia designato come "Warehouse Main", "Warehouse Sub" o "Not Warehouse Main".

<figure><img src="../../../.gitbook/assets/decision_tree_example_warehouse_status.png" alt="Esempio di albero decisionale Warehouse Status"><figcaption></figcaption></figure>

Il modo in cui più regole corrispondenti vengono combinate dipende dal criterio scelto (vedi sotto). Nota che con l'esempio precedente un importo di 800 corrisponde a tutte e tre le regole, quindi è il criterio a decidere quale gruppo viene restituito.

## Criterio dell'albero decisionale

Il criterio dell'albero decisionale definisce come vengono elaborate più regole all'interno di un albero decisionale. Scegli il criterio in **Select Decision Tree Policy** nella parte alta del designer.

| Se vuoi... | Usa |
| --- | --- |
| Garantire che possa corrispondere esattamente una regola e trattare qualsiasi altro caso come errore | [Unico](decision-trees/unique-policy.md) |
| Prendere la prima regola corrispondente dall'alto | [Primo](decision-trees/first-policy.md) |
| Far portare a ogni regola una priorità e prendere la migliore | [Priorità](decision-trees/priority-policy.md) |
| Sommare i valori di tutte le regole corrispondenti | [Raccogliere (somma)](decision-trees/collect-sum-policy.md) |
| Ottenere il valore minimo o massimo, oppure il numero di regole corrispondenti | [Raccogliere (Min/max/conteggio)](decision-trees/collect-min-max-count-policy.md) |
| Ottenere i risultati di tutte le regole corrispondenti come elenco, nell'ordine delle regole | [Ordine della regola](decision-trees/rule-order-policy.md) |
| Accettare più regole corrispondenti solo se restituiscono tutte lo stesso risultato | [Qualsiasi](decision-trees/any-policy.md) |
| Trovare una catena di due approvatori tramite il richiedente | [Primo e adiacente](decision-trees/first-and-adjacent-policy.md) |

Puoi scegliere tra questi criteri:

* [Unico](decision-trees/unique-policy.md)
* [Primo](decision-trees/first-policy.md)
* [Priorità](decision-trees/priority-policy.md)
* [Raccogliere (somma)](decision-trees/collect-sum-policy.md)
* [Raccogliere (Min/max/conteggio)](decision-trees/collect-min-max-count-policy.md)
* [Ordine della regola](decision-trees/rule-order-policy.md)
* [Qualsiasi](decision-trees/any-policy.md)
* [Primo e adiacente](decision-trees/first-and-adjacent-policy.md)
* **First & Next**: restituisce il risultato della prima regola corrispondente e il risultato della regola direttamente sotto di essa.

## **Test dell'albero decisionale**

**Panoramica:**
Il designer dell'albero decisionale include una funzionalità di test per convalidare la logica delle regole configurate. Questa funzionalità consente agli utenti di testare l'albero decisionale fornendo valori di input specifici per i campi selezionati.

**Passaggi per utilizzare la funzionalità di test:**

1.  **Individuare il pulsante Test:**

    * Nel designer dell'albero decisionale, trova il pulsante **Test**.

    <figure><img src="../../../.gitbook/assets/decision_tree_test_button.png" alt="Pulsante Test dell'albero decisionale" width="563"><figcaption></figcaption></figure>
2.  **Aprire la finestra popup di test:**

    * Fai clic sul pulsante **Test**.
    * Apparirà una finestra popup che fornisce campi di input corrispondenti ai criteri utilizzati nell'albero decisionale.

    <figure><img src="../../../.gitbook/assets/decision_tree_test_popup.png" alt="Popup di test dell'albero decisionale" width="421"><figcaption></figcaption></figure>
3. **Fornire i valori di input:**
   *   Inserisci i valori nei campi di input per simulare uno scenario reale.

       <figure><img src="../../../.gitbook/assets/decision_tree_test_input.png" alt="Input di test dell'albero decisionale" width="428"><figcaption></figcaption></figure>
4.  **Valutare i risultati:**

    * Dopo aver inserito gli input, l'albero li elabora in base al criterio scelto.
    * Il sistema evidenzia la regola o le regole che corrispondono agli input forniti.

    <figure><img src="../../../.gitbook/assets/decision_tree_test_result.png" alt="Risultato di test dell'albero decisionale" width="563"><figcaption></figcaption></figure>
5. **Esaminare il feedback in caso di nessuna corrispondenza:**
   * Se nessuna regola viene evidenziata, il sistema mostrerà un feedback che spiega perché nessuna regola ha corrisposto.
   * Usa questo feedback per modificare gli input o rivedere la configurazione dell'albero per individuare potenziali problemi.

## Esportazione e salvataggio

* **Save**: salva la configurazione corrente dell'albero decisionale.
* **Export**: consente di esportare la configurazione dell'albero decisionale, che può poi essere importata in un altro ambiente o utilizzata a scopo di backup.

## Casi d'uso

* **Flussi di lavoro di approvazione** — instrada le fatture a diversi approvatori in base a soglie di importo (ad esempio, gli importi superiori a 10.000 richiedono l'approvazione del responsabile).
* **Regole di convalida** — convalida automaticamente i valori dei campi e contrassegna i documenti che non soddisfano i criteri configurati.
* **Assegnazione sequenziale** — assegna i documenti agli utenti in un ordine specifico in base alle condizioni.
