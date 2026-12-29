# Calcolo della data di scadenza

<figure><img src="../../../.gitbook/assets/due-date-calculation-overview-20261207-it.png" alt="Pagina Calcolo della data di scadenza con la scheda Calcolo della data di scadenza della fattura, la convenzione per i fine settimana, il campo del codice di assegnazione AP e le due schede di sostituzione"><figcaption><p>La pagina delle impostazioni Calcolo della data di scadenza</p></figcaption></figure>

La pagina **Calcolo della data di scadenza** (**Impostazioni → Elaborazione Documenti → Calcolo della data di scadenza**) controlla come DocBits determina la data di scadenza di una fattura, la data di scadenza del relativo sconto per pagamento anticipato (*Skonto*, una riduzione del prezzo per chi paga in anticipo) e il codice di assegnazione AP.

**Come funziona il calcolo**

* DocBits calcola la **data di scadenza della fattura** a partire dalla data della fattura e dalla condizione di pagamento memorizzata per il fornitore abbinato nei tuoi dati anagrafici dei fornitori. La condizione di pagamento non viene letta dalla fattura stessa. Ad esempio, se il fornitore ha la condizione `N30` (netto 30 giorni), la scadenza è 30 giorni dopo la data della fattura.
* La **data di scadenza dello sconto** viene calcolata a partire dalla data della fattura e dalla condizione di sconto riportata sulla fattura. Se la fattura non ne riporta alcuna, DocBits ricorre alla condizione del fornitore.
* Il **codice di assegnazione AP** viene preso da un campo personalizzato del record anagrafico del fornitore (vedi sotto).
* Il calcolo viene eseguito solo dopo che DocBits ha abbinato un fornitore e quando la fattura ha una data di fattura. Senza abbinamento del fornitore o senza data di fattura non viene calcolato nulla.
* Se uno di questi campi contiene già un valore, un (nuovo) calcolo lo sovrascrive.
* L'impostazione dei fine settimana descritta sotto viene applicata per ultima, sia alla data di scadenza della fattura sia a quella dello sconto.

La pagina è composta dalla scheda **Calcolo della data di scadenza della fattura**, dalle due schede di associazione **Le condizioni di sconto sovrascrivono** e **Sovrascrittura dei termini di pagamento** e da un riferimento dei formati supportati. Fai clic sull'intestazione di una colonna in una tabella per ordinarla. Ogni scheda può essere compressa con la sua freccia.

{% hint style="info" %}
Non tutto in questa pagina viene salvato con il pulsante **Salva**. **Salva** memorizza la convenzione per i fine settimana e il campo del codice di assegnazione AP. **Mostra i campi calcolati** e le tabelle di associazione vengono salvati immediatamente quando le usi.
{% endhint %}

## Calcolo della data di scadenza della fattura

### Mostra i campi calcolati

Attiva **Mostra i campi calcolati** affinché i campi della fattura calcolati (data di scadenza, data di scadenza dello sconto, condizioni di pagamento e codice di assegnazione AP) compaiano nelle Impostazioni dei campi e come variabili nella Ricerca rapida e nei modelli di e-mail. I tipi di documento personalizzati non sono mai interessati.

* **Predefinito:** disattivato.
* **Effetto:** l'interruttore viene salvato immediatamente, senza **Salva**. Controlla solo la visibilità. DocBits calcola comunque i campi, quindi disattivarlo non interrompe il calcolo.
* **Quando attivarlo:** quando vuoi mostrare questi campi sul documento, cercarli o usarli nei modelli di e-mail.

### Gestione dei fine settimana

Scegli la **Convention del fine settimana** (sezione **Gestione del fine settimana**) per controllare come viene rettificata una data di scadenza che cade di sabato o di domenica. Questo vale **sia** per la data di scadenza della fattura sia per quella dello sconto. Il valore predefinito è **Nessuna modifica**. Usa **Salva** per memorizzare la scelta.

| Convenzione | Effetto |
|-------------|---------|
| **Nessuna modifica** (predefinita) | Mantieni la data di calendario (nessuna rettifica). |
| **Di seguito** | Sposta sabato/domenica al lunedì successivo. |
| **Precedente** | Sposta sabato/domenica al venerdì precedente. |
| **Più vicino** | Sabato → venerdì, domenica → lunedì. |
| **Modificato in seguito** | Lunedì successivo, a meno che non passi al mese successivo; in tal caso, venerdì precedente. |

<figure><img src="../../../.gitbook/assets/due-date-weekend-convention-20261207-it.png" alt="Elenco delle convenzioni per i fine settimana con le cinque opzioni"><figcaption><p>Le opzioni della convenzione per i fine settimana</p></figcaption></figure>

Scegli la convenzione che corrisponde al tuo ciclo di pagamento o ai tuoi contratti. Anticipare una data (**Precedente**) significa pagare prima della data contrattuale, mentre posticiparla (**Di seguito**) può significare pagare dopo di essa e perdere la scadenza dello sconto.

### Codice di assegnazione contabilità fornitori (AP)

Seleziona il **Campo del codice di assegnazione AP** (da Custom Field 1 a 10, predefinito **Custom Field 2**). DocBits copia il valore di questo campo personalizzato dal record anagrafico del fornitore abbinato, invariato, nel codice di assegnazione AP della fattura. Il codice può poi essere usato per instradare automaticamente le fatture, ad esempio verso approvatori o gruppi di contabilità fornitori diversi. Usa **Salva** per memorizzare la scelta.

Se cambi il campo, assicurati che i dati anagrafici del fornitore contengano in quel campo il valore di instradamento; altrimenti il codice resta vuoto o assume un valore errato.

## Sostituzioni delle condizioni di sconto

Usa la scheda **Le condizioni di sconto sovrascrivono** per definire un significato tuo per un codice di sconto. Inserisci il codice di sconto così come compare sulla fattura, o un suo prefisso (ad esempio `143`). L'associazione imposta la percentuale e il numero di giorni per la voce corrispondente più lunga, così una voce per il codice completo prevale su una voce per un prefisso più corto. Lascia vuoto **Percentuale** o **Giorni** per mantenere la lettura standard di quella parte (vedi Formati supportati).

<figure><img src="../../../.gitbook/assets/due-date-discount-overwrites-20261207-it.png" alt="Scheda Le condizioni di sconto sovrascrivono con una tabella di prefissi, percentuali e giorni"><figcaption><p>La scheda Le condizioni di sconto sovrascrivono</p></figcaption></figure>

Fai clic su **Aggiungi mappatura** per aggiungere una riga con questi campi:

| Campo | Regola |
|-------|--------|
| **Prefisso** | Obbligatorio, fino a 10 caratteri. |
| **Percentuale** | Da 0 a 100. |
| **Giorni** | Da 0 a 365. |

La tabella mostra le colonne **Prefisso**, **Percentuale**, **Giorni** e **Azioni**. Una percentuale o un numero di giorni pari o inferiore a 0 significa nessuno sconto.

<figure><img src="../../../.gitbook/assets/due-date-add-discount-dialog-20261207-it.png" alt="Finestra Aggiungi sconto Sovrascrivi con i campi Prefisso, Percentuale e GIORNI"><figcaption><p>La finestra Aggiungi sconto Sovrascrivi</p></figcaption></figure>

* **Aggiungere:** l'aggiunta di un'associazione ha effetto immediato.
* **Modificare:** non c'è un'azione di modifica. Fai clic su **Aggiungi mappatura** e inserisci di nuovo lo stesso prefisso: la riga esistente viene sovrascritta.
* **Rimuovere:** apri il menu della riga (⋮) e scegli **Cancellare**, poi conferma.

<figure><img src="../../../.gitbook/assets/due-date-row-menu-delete-20261207-it.png" alt="Menu della riga di un'associazione di sconto che contiene solo la voce Cancellare"><figcaption><p>Il menu della riga contiene solo Cancellare</p></figcaption></figure>

Le associazioni valgono solo per la tua organizzazione.

## Sostituzioni dei termini di pagamento

<figure><img src="../../../.gitbook/assets/due-date-payment-overwrites-20261207-it.png" alt="Scheda Sovrascrittura dei termini di pagamento con una tabella di codici, tipi di termine, giorni e descrizioni"><figcaption><p>La scheda Sovrascrittura dei termini di pagamento</p></figcaption></figure>

Usa la scheda **Sovrascrittura dei termini di pagamento** per definire un significato tuo per un codice di condizione di pagamento, ad esempio un codice specifico di un fornitore o del tuo ERP. DocBits controlla prima queste associazioni, prima della lettura standard di un codice. Fai clic su **Aggiungi mappatura** per aggiungere una riga con questi campi:

| Campo | Regola |
|-------|--------|
| **Codice ERP** (colonna **Codice**) | Obbligatorio, fino a 20 caratteri, memorizzato in maiuscolo. |
| **Tipo di termine** | Vedi la tabella sotto. Predefinito: Net (Standard). |
| **Giorni** | Da 0 a 365 (per Day of Month: da 1 a 31). |
| **Description** | Fino a 100 caratteri. |

<figure><img src="../../../.gitbook/assets/due-date-add-payment-dialog-20261207-it.png" alt="Finestra Aggiungi la mappatura dei termini di pagamento con l'elenco Tipo di termine aperto"><figcaption><p>La finestra Aggiungi la mappatura dei termini di pagamento con l'elenco Tipo di termine</p></figcaption></figure>

| Term Type | Significato |
|-----------|-------------|
| **Net (Standard)** | Scadenza trascorso il numero di giorni indicato dalla data della fattura. |
| **Receipt (Immediate)** | Scadenza alla data della fattura. |
| **DOM (Day of Month)** | Scadenza in un giorno fisso del mese (da 1 a 31). |
| **EOM (End of Month)** | Scadenza a fine mese più i giorni indicati. |

* **Aggiungere:** l'aggiunta di un'associazione ha effetto immediato.
* **Modificare:** non c'è un'azione di modifica. Fai clic su **Aggiungi mappatura** e inserisci di nuovo lo stesso codice: la riga esistente viene sovrascritta.
* **Rimuovere:** apri il menu della riga (⋮) e scegli **Cancellare**, poi conferma.

## Formati supportati

DocBits riconosce i seguenti codici di condizioni di pagamento e di sconto.

**Formati di condizioni di pagamento supportati**

| Formato | Esempio | Significato |
|---------|---------|-------------|
| Infor M3 | `N90`, `N30`, `B28` | Netto 90 / 30 / 28 giorni |
| Infor M3 | `NET` | Pagamento alla ricezione |
| Infor M3 | `M20` | Il 20 del mese (questo mese se la data della fattura è precedente al 20, altrimenti il mese successivo) |
| Infor M3 | `E15`, `EOM` | Fine mese + 15 giorni; fine mese |
| Infor ERP / SAP | `030`, `30` | Netto 30 giorni |
| Reversed | `14N`, `30N`, `15E` | Netto 14 / 30 giorni; fine mese + 15 giorni |
| Codici di testo | `REC`, `DUE`, `COD`, `CIA`, `ZRO`, `PRO`, `CIP`, `IC1`, `IRC` | Pagamento alla ricezione |

Valori segnaposto come `-`, `XXX`, `ZZZ`, `TBD` e `PND` vengono ignorati.

**Formato delle condizioni di sconto**

Le cifre prima delle ultime due sono la percentuale di sconto, le ultime due cifre sono i giorni entro cui pagare. I prefissi speciali integrati sono `5` = 0,5%, `8` = 10% e `9` = nessuno sconto.

| Codice | Significato |
|--------|-------------|
| `210` | 2% di sconto se pagato entro 10 giorni |
| `314` | 3% di sconto se pagato entro 14 giorni |
| `510` | 0,5% di sconto se pagato entro 10 giorni |
| `545` | 0,5% di sconto se pagato entro 45 giorni |
| `0` | Nessuno sconto |

**Guide correlate** · [Elaborazione Documenti](README.md)
