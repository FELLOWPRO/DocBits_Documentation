# Importare gli elementi di costo M3 per l'estrazione della tabella

Se DocBits segnala **“Costing elements are not properly configured”** all'apertura di un documento, chiedi a un amministratore di controllare sia i dati importati degli elementi di costo sia l'impostazione dell'estrazione della tabella. Questa guida mostra dove preparare i dati e dove verificarli in DocBits.

## 1. Preparare l'esportazione da M3

1. Nel tuo ambiente M3 apri **PPS280** e seleziona le righe degli elementi di costo necessarie alla tua organizzazione. I menu e le righe disponibili dipendono dal tuo tenant M3 e dalle tue autorizzazioni.
2. Se la schermata M3 offre **Strumenti → Esporta in Excel**, esporta le righe selezionate o tutte le righe necessarie. Controlla l'ambito prima di esportare: la finestra storica mostrata di seguito ha un numero massimo di righe.
3. Conserva l'esportazione originale. Lavora su una copia, così potrai confrontare ogni colonna mappata con la sua origine in M3.

<figure><img src="../../../.gitbook/assets/image (431).png" alt="Esempio storico di M3 PPS280 con il menu Strumenti aperto per l'esportazione in Excel"><figcaption><p>Esempio storico di M3: individua l'azione di esportazione nel tuo tenant.</p></figcaption></figure>

<figure><img src="../../../.gitbook/assets/image (432).png" alt="Finestra storica di M3 Esporta in Excel con le opzioni righe selezionate, tutte le righe e formato dei dati"><figcaption><p>Esempio storico di M3: scegli con cura le righe e il formato.</p></figcaption></figure>

## 2. Preparare un CSV per DocBits

Mappa l'esportazione sui seguenti nomi di colonna prima di salvarla come CSV. Verifica il significato di ogni colonna di origine con il tuo amministratore M3: la posizione delle lettere in un'esportazione Excel non è un'interfaccia stabile.

| Colonna DocBits | Valore da verificare nell'esportazione M3 |
| --- | --- |
| `costing_element` | Codice dell'elemento di costo |
| `description` | Nome leggibile dell'elemento |
| `charge_operator` | Operatore dell'addebito |
| `charge_type` | Tipo di addebito |
| `distribution_method` | Metodo di distribuzione |
| `distribution_type` | Tipo di distribuzione |
| `charge_sequence_number` | Numero di sequenza, se previsto dalla tua configurazione |

Rimuovi dalla copia CSV le colonne non pertinenti. Controlla alcune righe, inclusi caratteri speciali e valori vuoti, prima di importare. La schermata seguente è un **esempio meno recente di foglio di calcolo M3**, non un modello di importazione DocBits.

<figure><img src="../../../.gitbook/assets/image (106).png" alt="Foglio di calcolo M3 storico con codici e nomi degli elementi di costo e altre colonne di origine prima della mappatura"><figcaption><p>Usa il foglio di calcolo solo per individuare i dati di origine; mappa le colonne in base al loro significato.</p></figcaption></figure>

## 3. Importare in DocBits

1. Apri **Impostazioni → Elaborazione documenti → Ricerca di dati anagrafici**.
2. In **Imported**, seleziona il pulsante **più**. Si apre **Upload CSV**.
3. Inserisci `costing_element` in **Data Type** e seleziona il tuo CSV in **File**.
4. Imposta **Delimiter** sul separatore usato dal tuo file. La finestra attuale può inizialmente mostrare `;`: non dare per scontato che il file usi la virgola.
5. Controlla **On Conflict**, **Replace All** e **Auto Generate Id** con il tuo amministratore prima del caricamento. Queste scelte possono modificare i dati importati esistenti. **Cancel** chiude la finestra senza importare; **Upload** avvia l'importazione dopo la verifica del CSV e delle opzioni.
6. Dopo l'importazione, apri la nuova voce sotto **Imported** e verifica che siano visibili i codici e le descrizioni degli elementi di costo attesi.

<figure><img src="../../../.gitbook/assets/dbdc160-lookup-master-data-en.png" alt="Schermata attuale di DocBits Lookup Master Data con il gruppo Imported e il relativo pulsante più"><figcaption><p><em>Immagine · inglese</em> — Il pulsante più accanto a Imported apre la finestra di caricamento del CSV.</p></figcaption></figure>

<figure><img src="../../../.gitbook/assets/dbdc160-upload-csv-en.png" alt="Finestra attuale Upload CSV con Data Type, File, Delimiter, On Conflict, Replace All e Auto Generate Id"><figcaption><p><em>Immagine · inglese</em> — Adatta il delimitatore al tuo file e controlla le opzioni di sostituzione prima del caricamento.</p></figcaption></figure>

## 4. Verificare l'impostazione di estrazione

Apri **Impostazioni → Elaborazione documenti → Classificazione ed estrazione → Estrazione** e trova **Estrazione tabella per il costo**. Verifica che l'impostazione sia configurata per il tipo di documento che stai testando. Poi riapri un documento adatto e controlla che l'errore di configurazione iniziale sia scomparso. Se persiste, fornisci al tuo amministratore il tipo di documento, il codice dell'elemento di costo e il testo esatto dell'errore.

<figure><img src="../../../.gitbook/assets/table-extraction-costing-element-20261207.png" alt="Schermata attuale di DocBits Classificazione ed estrazione, sezione Estrazione, con l'impostazione Estrazione tabella per il costo"><figcaption><p>L'impostazione si trova nella sezione Estrazione di Classificazione ed estrazione.</p></figcaption></figure>

Le schermate della Sandbox delle finestre Lookup Master Data e Upload CSV mostrano i controlli attuali nell'organizzazione sintetica **DocBits Documentation Test A**. Durante la preparazione di questa guida non è stato caricato alcun export M3 né alcun CSV, quindi l'esito dell'importazione deve essere verificato nel tuo ambiente.

**Guide correlate** · [M3](README.md) · [Mappature dei campi](../field-mappings.md)
