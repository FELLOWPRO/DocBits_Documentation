# Esportare in M3 con una mappatura TOML

Una mappatura TOML indica a DocBits **quali dati della fattura inviare a M3 e come prepararli**. Consente di associare numero di fattura, valuta e righe d'ordine ai campi M3. Può anche contenere regole per gestire determinate differenze tra una fattura e il suo ordine di acquisto.

Il file contiene istruzioni; non invia fatture da solo. DocBits lo utilizza tramite una configurazione attiva **Infor IDM + M3 (TOML)** applicabile al documento.

## Che cosa posso fare con TOML?

| Obiettivo | Configurazione | Esempio |
| --- | --- | --- |
| Inviare i dati della fattura | Associare un campo DocBits a un campo di testata M3. | Numero di fattura in `SINO`. |
| Inviare i dati dell'ordine | Associare i valori di ogni riga di ricevimento preparata. | Numero d'ordine della riga in `PUNO`. |
| Inviare importi e righe aggiuntive | Mappare le righe di imposte, costi e addebiti presenti. | Importo di un costo in una riga M3. |
| Gestire differenze con l'ordine | Definire criteri e azioni per i casi supportati dal processo. | Stabilire il trattamento di un prezzo fuori tolleranza. |
| Gestire note di debito o credito | Configurare mappature separate quando il processo le genera. | Testata e righe della nota risultante. |

I campi obbligatori dipendono dalla configurazione M3. Concordate regole ed effetti contabili con i responsabili M3 e amministrativi. Non tutte le fatture generano tutti i tipi di riga.

## Seguire una fattura durante l'esportazione

Immaginate una fattura di prova **INV-1001** con una riga d'ordine:

1. DocBits legge la fattura e i campi estratti.
2. Se viene abbinata a un ordine, le regole configurate contribuiscono a determinare righe e valori preparati.
3. TOML inserisce i valori nei campi M3: nell'esempio, numero di fattura in `SINO` e numero d'ordine di ogni ricevimento in `PUNO`.
4. La configurazione TOML attiva invia i dati alla destinazione configurata. Verificate l'esito in DocBits e confermate ricezione e registrazione contabile in M3.

Un'anteprima o una configurazione attiva non dimostrano da sole ricezione o registrazione. L'esempio non implica che ogni esportazione generi righe d'ordine o registri automaticamente la fattura.

## Passaggio 1: Preparare una prova sicura

1. Identificate organizzazione, tipo di documento ed eventuale sotto-organizzazione.
2. Ottenete un modello TOML approvato e i file corretti per la connessione Infor e la mappatura IDM. Il file di connessione può contenere credenziali e va gestito in modo sicuro.
3. Conservate una copia della mappatura funzionante. Preparate una fattura rappresentativa e una destinazione M3 di **test**, includendo i casi d'ordine e di differenza pertinenti.

## Passaggio 2: Scegliere i dati da inviare a M3

Aprite **Impostazioni → Elaborazione documenti → Ricerca dati anagrafici → Gestione delle regole**, quindi il set pertinente. Duplicate prima un modello **Default** di sola lettura. Il pannello del file TOML mostra la mappatura; l'elenco delle regole mostra ciò che può influire sui dati preparati.

Cercate la mappatura della testata e delle righe di ricevimento. Questo frammento è illustrativo, **non è un file completo**:

```toml
[export_configuration.header.fields]
SINO = "[invoice_id]"

[export_configuration.receipt_lines.fields]
PUNO = "[[purchase_order]]"
```

Leggete `SINO = "[invoice_id]"` così:

1. `SINO` è il campo di destinazione in M3.
2. `[invoice_id]` identifica il campo del documento DocBits da leggere.
3. Se contiene `INV-1001`, questo è il valore previsto per `SINO`.

`[[purchase_order]]` legge l'ordine della **riga corrente**. In questi esempi, parentesi quadre singole tra virgolette indicano un campo del documento, doppie un valore di riga. Il testo senza parentesi è fisso. Le parentesi dell'intestazione di sezione identificano invece una parte del file.

Confermate gli identificatori di origine e destinazione con il responsabile dell'integrazione. Mantenete virgolette e parentesi nelle modifiche e salvate il set di regole. Un TOML valido può produrre valori errati se il campo o il tipo di riga è sbagliato.

### Altre parti del file

| Sezione | Funzione |
| --- | --- |
| `metadata` | Descrive file e versione; non attiva l'esportazione. |
| `export_configuration.header.fields` | Mappa i dati dell'intera fattura. |
| `export_configuration.receipt_lines.fields` | Mappa ogni riga di ricevimento preparata. |
| `tax_lines`, `cost_lines`, `order_header_charges`, `order_line_charges` | Mappano imposte, costi e addebiti presenti. |
| `debit_note`, `credit_note` | Mappature separate delle note generate dal processo. |
| `conflict_resolution.rule` | Regole con indicatore attivo, criteri e azioni. |
| `enums` | Opzioni denominate; non le attiva automaticamente come regole. |

La [Gestione delle regole](../../../administration-and-setup/settings/document-processing/rule-manager/README.md) spiega criteri e azioni. Provate un caso che soddisfi la condizione e uno che non la soddisfi; l'esito corretto dipende dalla regola concordata.

## Passaggio 3: Assegnare TOML all'esportazione

<figure><img src="../../../.gitbook/assets/prior-u024-it.png" alt="Bozza di esportazione verso Infor IDM M3 con TOML. Le etichette Informazioni e Tipo di informazione indicano Infor e il relativo sottotipo."><figcaption><p>Bozza di esportazione verso Infor IDM M3 con TOML. Le etichette Informazioni e Tipo di informazione indicano Infor e il relativo sottotipo.</p></figcaption></figure>

1. Aprite **Impostazioni → Esportazione** nell'organizzazione prevista. Create o aprite una configurazione che siete autorizzati a gestire.
2. Scegliete **Tipo di documento** ed eventuale **Sotto-organizzazione**.
3. Selezionate **Infor** per l'esportazione e **Infor IDM + M3 (TOML)** per il tipo Infor. Nell'immagine, le etichette **Informazioni** e **Tipo di informazione** si riferiscono a Infor e al suo sottotipo.
4. Aggiungete i file di connessione e mappatura IDM richiesti. Nel campo della mappatura TOML caricate il file approvato oppure scegliete il set salvato tramite la selezione TOML. Nella schermata il pulsante è **Selezionare il campione di Toml**; altre versioni usano **Select Toml Sample** o **Select TOML**. Il file `.properties` dell'altra variante M3 è diverso.
5. Controllate tipo, ambito e file prima di salvare. Riaprite la configurazione per verificare il TOML assegnato. Seguite la procedura di approvazione per attivazioni o modifiche.

## Passaggio 4: Controllare l'esportazione TOML attiva

Nell'elenco cercate la riga del tipo di documento e della sotto-organizzazione corretti:

1. Deve essere **attiva**, con indicatore verde.
2. Il **Metodo di esportazione** deve essere `infor-m3-toml-cloud`. `infor-m3-cloud` identifica l'altra variante di mappatura M3.
3. Aprite la configurazione e confermate il file o set TOML previsto. Il titolo è liberamente scelto e non basta per identificare il metodo.

Questo mostra la configurazione attuale; non dimostra quale file sia stato usato da un'esportazione precedente né la ricezione di una fattura in M3.

## Passaggio 5: Provare valori e trasferimento

1. In un ambiente non produttivo, salvate il set e assegnatelo alla configurazione pertinente. In Gestione delle regole aprite **Test Export Json**, inserite l'ID del documento e scegliete **Test**. Si usa la configurazione salvata e assegnata, non le modifiche non salvate.
2. Confrontate numero di fattura, fornitore, valuta, date e totale con il documento. Poi verificate tutte le righe di ricevimento, imposte, costi e addebiti pertinenti. Nell'esempio, `SINO` deve contenere `INV-1001`.
3. Provate i casi d'ordine e di differenza rilevanti. Una testata corretta non convalida da sola righe o regole.
4. Eseguite la prova completa verso una destinazione autorizzata. Verificate DocBits e fate confermare dal responsabile M3 **ricezione e registrazione contabile separatamente**. Una richiesta accettata non conferma la registrazione.

## Se il risultato non è quello previsto

| Osservazione | Primo controllo |
| --- | --- |
| Campo vuoto o errato | ID DocBits, parentesi, tipo di riga e TOML salvato assegnato alla configurazione attiva. |
| Riga assente o importo diverso | Documento di origine, righe preparate e risultato delle regole prima di modificare la mappatura. |
| M3 rifiuta il trasferimento | Risposta, requisiti dei campi di destinazione e connessione. Prima di reinviare, controllate se il documento è già stato ricevuto. |

Vedere anche l'[integrazione M3](README.md).
