# Script di esempio

Questi esempi mostrano attività tipiche degli script nell'elaborazione dei documenti. Ognuno contiene una breve descrizione, il trigger a cui è destinato, lo script completo, una spiegazione e le funzioni utilizzate.

{% hint style="warning" %}
**Adattali prima di usarli.** Gli esempi sono punti di partenza, non soluzioni finite. Nomi dei campi (ad esempio `supplier_id`, `purchase_order`, `net_amount`), nomi di tabelle e colonne, tabelle di lookup, gruppi di utenti, soglie, valute e codici fiscali sono segnaposto che devi adattare al tuo tipo di documento e alla tua organizzazione. Testa ogni script in un'organizzazione di test con documenti rappresentativi prima di attivarlo per i documenti in produzione.
{% endhint %}

## Dove si creano gli script

Gli script appartengono a un tipo di documento. Apri **Impostazioni → Tipi di documento** (gruppo **Elaborazione documenti**), seleziona **Scripts** sul tipo di documento e usa **Nuovo**. Il **Trigger** che scegli lì decide quando viene eseguito lo script. Vedi [Attivare e gestire gli script](../../script-activation-and-management.md) e [Test degli script](../../testing-scripts.md).

## Trigger

I nomi dei trigger qui sotto sono quelli offerti dall'editor degli script, con un'eccezione: `ON_AUTO_LOOKUP_POPULATION` viene avviato dal sistema quando un lookup compila dei campi e **non può essere selezionato** nell'editor. Gli esempi usano soprattutto `AFTER_FORMATTING` e `ON_FIELD_CHANGE`.

| Trigger | Quando viene eseguito lo script |
| --- | --- |
| `AFTER_EXTRACTION` | Dopo che i valori sono stati estratti dal documento. |
| `BEFORE_TRANSFORMATION`, `AFTER_TRANSFORMATION` | Prima o dopo la fase di trasformazione. |
| `BEFORE_PO_MATCHING` | Prima dell'abbinamento PO. |
| `BEFORE_VALIDATION`, `AFTER_VALIDATION` | Prima o dopo la fase di validazione. |
| `BEFORE_FORMATTING`, `AFTER_FORMATTING` | Prima o dopo la formattazione dei valori (date, importi). `AFTER_FORMATTING` è la scelta abituale per controlli e calcoli su documenti appena elaborati; viene eseguito una volta per ogni elaborazione. |
| `ON_FIELD_CHANGE` | Ogni volta che un utente modifica un campo nella schermata di validazione, così regole come «obbligatorio se» restano aggiornate mentre le persone lavorano. |
| `ON_TABLE_CHANGE` | Ogni volta che un utente modifica una tabella. |
| `ON_AUTO_LOOKUP_POPULATION` | Quando un lookup compila automaticamente dei campi. Non selezionabile nell'editor. |
| `ON_SAVE` | Quando un utente salva il documento. |
| `APPROVAL` | Nella fase di approvazione. |
| `ALL` | Nella maggior parte dei punti di attivazione e sempre dopo gli script del trigger specifico. Da usare con cautela, perché lo script viene eseguito molto spesso. |

## Esempi per caso d'uso

### Validazione dei dati
- [Validazione Fornitore tramite Lookup](lookup-supplier-validation.md) — Validare il fornitore rispetto ai dati anagrafici
- [Validazione Somma Tabella](table-sum-validation.md) — Verificare che i totali di riga corrispondano all'importo netto

### Automazione
- [Corrispondenza Automatica OA](auto-po-matching.md) — Avviare l'abbinamento PO automatico
- [Auto-Esportazione per Condizioni](status-auto-export.md) — Saltare la validazione per fatture a basso rischio (da usare con cautela)
- [Calcolo della Data di Scadenza](due-date-calculation.md) — Calcolare le condizioni di pagamento saltando i fine settimana

### Regole aziendali
- [Rilevamento Codice Fiscale](tax-code-detection.md) — Ricavare un codice fiscale dal testo del documento e dagli importi
- [Attivita per Importo Elevato della Fattura](task-high-amount.md) — Creare un'attività di approvazione per fatture di importo elevato
- [Campi Obbligatori Dinamici](dynamic-required-fields.md) — Modificare i campi obbligatori in base alla valuta

### Ricerca fulltext e vettoriale
Questi esempi richiedono che la ricerca fulltext sia abilitata per la tua organizzazione (vedi [Funzioni di Ricerca Fulltext e Vettoriale](../fulltext-search-functions.md)).
- [Rilevamento Fatture Duplicate](duplicate-invoice-detection.md) — Trovare possibili fatture duplicate
- [Rilevamento Documenti Simili](similar-document-detection.md) — Mostrare un avviso per documenti molto simili
- [Ricerca Testo di Conformita](compliance-text-search.md) — Usare l'archivio per trovare fornitori che hanno già usato una formulazione di conformità
- [Validazione Fornitore ERP](erp-vendor-validation.md) — Validare il fornitore rispetto ai dati anagrafici ERP
- [Compilazione Campi Mancanti dalla Cronologia](fill-missing-fields-from-history.md) — Suggerire il nome di un fornitore da documenti precedenti

### Altri esempi
- [Calcolo degli Addebiti Totali](calculating-total-charges-script-for-docbits-1.md) — Sommare gli importi di trasporto e imballaggio
- [Eliminare Righe Vuote](delete-lines-with-empty-quantity-and-amount.md) — Rimuovere le righe vuote e controllare l'importo netto
- [Altri esempi di script](more-examples.md) — Completare i numeri di riferimento con zeri, costruire numeri di fattura estesi
- [USD come Valuta Predefinita](usd-as-default-currency.md) — Impostare e controllare una valuta predefinita
