# Calcolo della data di scadenza

<figure><img src="../../../.gitbook/assets/core6846-due-date-calculation-it.png" alt="Impostazioni del calcolo della data di scadenza"><figcaption><p>Impostazioni del calcolo della data di scadenza</p></figcaption></figure>

La pagina **Calcolo della data di scadenza** (**Settings → Document Processing → Due Date Calculation**) controlla come DocBits calcola le date di scadenza delle fatture, le date di scadenza dello sconto (Skonto) e le condizioni di pagamento a partire dai codici delle condizioni di pagamento trovati sulle fatture. Ad esempio, il codice `N30` significa netto 30 giorni; l'impostazione dei fine settimana qui sotto decide poi cosa succede se la data risultante è un sabato o una domenica. La data di scadenza dello sconto segue la stessa logica a partire dalle condizioni di sconto (uno sconto, o *Skonto*, è una riduzione del prezzo per il pagamento anticipato).

La scheda **Invoice Due Date Calculation** raccoglie le impostazioni generali. Usa **Salva** nella sua intestazione per memorizzare le modifiche. Più in basso ci sono le tabelle delle condizioni di sconto e di pagamento e un riferimento dei formati supportati.

## Mostra campi calcolati

Attiva **Mostra campi calcolati** affinché i campi della fattura calcolati automaticamente — data di scadenza, data di scadenza dello sconto, condizioni di pagamento e codice di assegnazione contabilità fornitori (AP) — compaiano nelle Impostazioni dei campi e come variabili nella Ricerca rapida e nei modelli di e-mail. I tipi di documento personalizzati non sono mai interessati.

## Calcolo della data di scadenza della fattura

### Gestione dei fine settimana

Scegli la **Gestione dei fine settimana** per controllare come viene rettificata una data di scadenza che cade di sabato o di domenica. Questo vale **sia** per la data di scadenza della fattura sia per quella dello sconto (Skonto).

| Convenzione | Effetto |
|-------------|---------|
| **Nessuna** | Mantieni la data di calendario (nessuna rettifica). |
| **Successiva** | Sposta sabato/domenica al lunedì successivo. |
| **Precedente** | Sposta sabato/domenica al venerdì precedente. |
| **Più vicina** | Sabato → venerdì, domenica → lunedì. |
| **Successiva modificata** | Lunedì successivo, a meno che non passi al mese successivo; in tal caso, venerdì precedente. |

### Codice di assegnazione contabilità fornitori (AP)

Seleziona il **campo del codice di assegnazione AP** per compilare il codice di assegnazione AP della fattura a partire dalle condizioni di pagamento del fornitore. Il codice può poi essere usato per instradare automaticamente le fatture, ad esempio verso approvatori o gruppi di contabilità fornitori diversi, a seconda delle condizioni di pagamento.

## Sostituzioni delle condizioni di sconto

Usa le **Sostituzioni delle condizioni di sconto** per definire un significato tuo per un codice di sconto. Un **Prefisso** è l'inizio del codice così come compare sulla fattura. L'associazione assegna a questo prefisso una percentuale di sconto e un numero di giorni, al posto della lettura standard del codice (vedi Formati supportati). Fai clic su **Aggiungi associazione** per aggiungere una riga con **Prefisso**, **Percentuale** e **Giorni**. Per modificare o eliminare un’associazione esistente, usa il menu (⋮) a fine riga.

## Sostituzioni dei termini di pagamento

<figure><img src="../../../.gitbook/assets/core6846-payment-term-overwrites-it.png" alt="Sostituzioni dei termini di pagamento"><figcaption><p>Sostituzioni dei termini di pagamento</p></figcaption></figure>

Usa le **Sostituzioni dei termini di pagamento** per definire un significato tuo per un codice di condizione di pagamento, ad esempio un codice specifico di un fornitore. Una riga assegna al codice un tipo di termine, un numero di giorni e una descrizione. Fai clic su **Aggiungi associazione** per aggiungere una riga e usa il menu (⋮) a fine riga per modificarla o eliminarla.

## Formati supportati

<figure><img src="../../../.gitbook/assets/core6846-supported-formats-it.png" alt="Formati di condizioni di pagamento e sconto supportati"><figcaption><p>Formati di condizioni di pagamento e sconto supportati</p></figcaption></figure>

DocBits riconosce i seguenti codici di condizioni di pagamento e di sconto.

**Formati di condizioni di pagamento supportati**

| Formato | Esempio | Significato |
|---------|---------|-------------|
| Infor M3 | `N90`, `N30` | Netto 90 / 30 giorni |
| Infor M3 | `NET` | Pagamento alla ricezione |
| Infor M3 | `M20` | Il 20 del mese successivo |
| Infor M3 | `E15` | Fine mese + 15 giorni |
| Infor LN | `030`, `30` | Netto 30 giorni |
| Reversed | `14N`, `30N` | Netto 14 / 30 giorni |
| Codici di testo | `REC`, `DUE`, `COD` | Pagamento alla ricezione |

**Formato delle condizioni di sconto**: le condizioni di sconto codificano gli sconti per pagamento anticipato come codici a 3 cifre: la prima cifra è la percentuale di sconto, le ultime due sono i giorni entro cui pagare.

| Codice | Significato |
|--------|-------------|
| `210` | 2% di sconto se pagato entro 10 giorni |
| `130` | 1% di sconto se pagato entro 30 giorni |
| `545` | 5% di sconto se pagato entro 45 giorni |
| `0` | Nessuno sconto |
