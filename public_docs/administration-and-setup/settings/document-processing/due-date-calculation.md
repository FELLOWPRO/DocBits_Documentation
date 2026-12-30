# Calcolo della data di scadenza

<figure><img src="../../../.gitbook/assets/due-date-calculation-overview-20261207-it.png" alt="Pagina Calcolo della data di scadenza con la scheda Calcolo della data di scadenza della fattura, la convenzione per i fine settimana, il campo del codice di assegnazione AP e le due schede di sostituzione"><figcaption><p>La pagina delle impostazioni Calcolo della data di scadenza</p></figcaption></figure>

La pagina **Due Date Calculation** (**Settings → Document Processing → Due Date Calculation**) controlla come DocBits determina la data di scadenza di una fattura, la data di scadenza del relativo sconto per pagamento anticipato (*Skonto*, una riduzione del prezzo per chi paga in anticipo) e il codice di assegnazione AP.

**How the calculation works**

* DocBits calcola la **invoice due date** a partire dalla data della fattura e dalla condizione di pagamento memorizzata per il fornitore abbinato nei tuoi dati anagrafici dei fornitori. La condizione di pagamento non viene letta dalla fattura stessa. Ad esempio, se il fornitore ha la condizione `N30` (netto 30 giorni), la scadenza è 30 giorni dopo la data della fattura.
* La **discount due date** viene calcolata a partire dalla data della fattura e dalla condizione di sconto riportata sulla fattura. Se la fattura non ne riporta alcuna, DocBits ricorre alla condizione del fornitore.
* Il **AP assignment code** viene preso da un campo personalizzato del record anagrafico del fornitore (vedi sotto).
* Il calcolo viene eseguito solo dopo che DocBits ha abbinato un fornitore e quando la fattura ha una data di fattura. Senza abbinamento del fornitore o senza data di fattura non viene calcolato nulla.
* Se uno di questi campi contiene già un valore, un (nuovo) calcolo lo sovrascrive.
* L'impostazione dei fine settimana descritta sotto viene applicata per ultima, sia alla data di scadenza della fattura sia a quella dello sconto.

La pagina è composta dalla scheda **Invoice Due Date Calculation**, dalle due schede di associazione **Discount Term Overwrites** e **Payment Term Overwrites** e da un riferimento dei formati supportati. Fai clic sull'intestazione di una colonna in una tabella per ordinarla. Ogni scheda può essere compressa con la sua freccia.

{% hint style="info" %}
Non tutto in questa pagina viene salvato con il pulsante **Save**. **Save** memorizza la convenzione per i fine settimana e il campo del codice di assegnazione AP. **Show Calculated Fields** e le tabelle di associazione vengono salvati immediatamente quando le usi.
{% endhint %}

## Calcolo della data di scadenza della fattura

### Mostra i campi calcolati

Attiva **Show Calculated Fields** affinché i campi della fattura calcolati (data di scadenza, data di scadenza dello sconto, condizioni di pagamento e codice di assegnazione AP) compaiano nelle Impostazioni dei campi e come variabili nella Ricerca rapida e nei modelli di e-mail. I tipi di documento personalizzati non sono mai interessati.

* **Default:** disattivato.
* **Effect:** l'interruttore viene salvato immediatamente, senza **Save**. Controlla solo la visibilità. DocBits calcola comunque i campi, quindi disattivarlo non interrompe il calcolo.
* **When to switch it on:** quando vuoi mostrare questi campi sul documento, cercarli o usarli nei modelli di e-mail.

### Gestione dei fine settimana

Scegli la **Weekend convention** per controllare come viene rettificata una data di scadenza che cade di sabato o di domenica. Questo vale **both** per la data di scadenza della fattura sia per quella dello sconto. Il valore predefinito è **None**. Usa **Save** per memorizzare la scelta.

| Convenzione | Effetto |
|-------------|---------|
| **None** (predefinita) | Mantieni la data di calendario (nessuna rettifica). |
| **Following** | Sposta sabato/domenica al lunedì successivo. |
| **Preceding** | Sposta sabato/domenica al venerdì precedente. |
| **Nearest** | Sabato → venerdì, domenica → lunedì. |
| **Modified Following** | Lunedì successivo, a meno che non passi al mese successivo; in tal caso, venerdì precedente. |

<figure><img src="../../../.gitbook/assets/due-date-weekend-convention-20261207-it.png" alt="Elenco delle convenzioni per i fine settimana con le cinque opzioni"><figcaption><p>Le opzioni della convenzione per i fine settimana</p></figcaption></figure>

Scegli la convenzione che corrisponde al tuo ciclo di pagamento o ai tuoi contratti. Anticipare una data (**Preceding**) significa pagare prima della data contrattuale, mentre posticiparla (**Following**) può significare pagare dopo di essa e perdere la scadenza dello sconto.

### Codice di assegnazione contabilità fornitori (AP)

Seleziona il **AP Assignment Code Field** (da Custom Field 1 a 10, predefinito **Custom Field 2**). DocBits copia il valore di questo campo personalizzato dal record anagrafico del fornitore abbinato, invariato, nel codice di assegnazione AP della fattura. Il codice può poi essere usato per instradare automaticamente le fatture, ad esempio verso approvatori o gruppi di contabilità fornitori diversi. Usa **Save** per memorizzare la scelta.

Se cambi il campo, assicurati che i dati anagrafici del fornitore contengano in quel campo il valore di instradamento; altrimenti il codice resta vuoto o assume un valore errato.

## Sostituzioni delle condizioni di sconto

Usa la scheda **Discount Term Overwrites** per definire un significato tuo per un codice di sconto. Inserisci il codice di sconto così come compare sulla fattura, o un suo prefisso (ad esempio `143`). L'associazione imposta la percentuale e il numero di giorni per la voce corrispondente più lunga, così una voce per il codice completo prevale su una voce per un prefisso più corto. Lascia vuoto **Percentage** o **Days** per mantenere la lettura standard di quella parte (vedi Formati supportati).

<figure><img src="../../../.gitbook/assets/due-date-discount-overwrites-20261207-it.png" alt="Scheda Le condizioni di sconto sovrascrivono con una tabella di prefissi, percentuali e giorni"><figcaption><p>La scheda Le condizioni di sconto sovrascrivono</p></figcaption></figure>

Fai clic su **Add Mapping** per aggiungere una riga con questi campi:

| Campo | Regola |
|-------|--------|
| **Prefix** | Obbligatorio, fino a 10 caratteri. |
| **Percentage** | Da 0 a 100. |
| **Days** | Da 0 a 365. |

La tabella mostra le colonne **Prefix**, **Percentage**, **Days** e **Actions**. Una percentuale o un numero di giorni pari o inferiore a 0 significa nessuno sconto.

<figure><img src="../../../.gitbook/assets/due-date-add-discount-dialog-20261207-it.png" alt="Finestra Aggiungi sconto Sovrascrivi con i campi Prefisso, Percentuale e GIORNI"><figcaption><p>La finestra Aggiungi sconto Sovrascrivi</p></figcaption></figure>

* **Add:** l'aggiunta di un'associazione ha effetto immediato.
* **Change:** non c'è un'azione di modifica. Fai clic su **Add Mapping** e inserisci di nuovo lo stesso prefisso: la riga esistente viene sovrascritta.
* **Remove:** apri il menu della riga (⋮) e scegli **Delete**, poi conferma.

<figure><img src="../../../.gitbook/assets/due-date-row-menu-delete-20261207-it.png" alt="Menu della riga di un'associazione di sconto che contiene solo la voce Cancellare"><figcaption><p>Il menu della riga contiene solo Cancellare</p></figcaption></figure>

Le associazioni valgono solo per la tua organizzazione.

## Sostituzioni dei termini di pagamento

<figure><img src="../../../.gitbook/assets/due-date-payment-overwrites-20261207-it.png" alt="Scheda Sovrascrittura dei termini di pagamento con una tabella di codici, tipi di termine, giorni e descrizioni"><figcaption><p>La scheda Sovrascrittura dei termini di pagamento</p></figcaption></figure>

Usa la scheda **Payment Term Overwrites** per definire un significato tuo per un codice di condizione di pagamento, ad esempio un codice specifico di un fornitore o del tuo ERP. DocBits controlla prima queste associazioni, prima della lettura standard di un codice. Fai clic su **Add Mapping** per aggiungere una riga con questi campi:

| Campo | Regola |
|-------|--------|
| **ERP Code** (colonna **Code**) | Obbligatorio, fino a 20 caratteri, memorizzato in maiuscolo. |
| **Term Type** | Vedi la tabella sotto. Predefinito: Net (Standard). |
| **Days** | Da 0 a 365 (per Day of Month: da 1 a 31). |
| **Description** | Fino a 100 caratteri. |

<figure><img src="../../../.gitbook/assets/due-date-add-payment-dialog-20261207-it.png" alt="Finestra Aggiungi la mappatura dei termini di pagamento con l'elenco Tipo di termine aperto"><figcaption><p>La finestra Aggiungi la mappatura dei termini di pagamento con l'elenco Tipo di termine</p></figcaption></figure>

| Term Type | Significato |
|-----------|-------------|
| **Net (Standard)** | Scadenza trascorso il numero di giorni indicato dalla data della fattura. |
| **Receipt (Immediate)** | Scadenza alla data della fattura. |
| **DOM (Day of Month)** | Scadenza in un giorno fisso del mese (da 1 a 31). |
| **EOM (End of Month)** | Scadenza a fine mese più i giorni indicati. |

* **Add:** l'aggiunta di un'associazione ha effetto immediato.
* **Change:** non c'è un'azione di modifica. Fai clic su **Add Mapping** e inserisci di nuovo lo stesso codice: la riga esistente viene sovrascritta.
* **Remove:** apri il menu della riga (⋮) e scegli **Delete**, poi conferma.

## Formati supportati

DocBits riconosce i seguenti codici di condizioni di pagamento e di sconto.

**Supported Payment Term Formats**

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

**Discount Term Format**

Le cifre prima delle ultime due sono la percentuale di sconto, le ultime due cifre sono i giorni entro cui pagare. I prefissi speciali integrati sono `5` = 0,5%, `8` = 10% e `9` = nessuno sconto.

| Codice | Significato |
|--------|-------------|
| `210` | 2% di sconto se pagato entro 10 giorni |
| `314` | 3% di sconto se pagato entro 14 giorni |
| `510` | 0,5% di sconto se pagato entro 10 giorni |
| `545` | 0,5% di sconto se pagato entro 45 giorni |
| `0` | Nessuno sconto |

**Related guides** · [Elaborazione Documenti](README.md)