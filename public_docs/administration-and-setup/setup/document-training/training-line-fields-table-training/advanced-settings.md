# Impostazioni Avanzate

In alcuni documenti, le strutture delle tabelle possono essere complesse, con più righe, contenenti informazioni raggruppate o includendo righe extra non necessarie. Le _Impostazioni Avanzate_ in modalità di addestramento ti consentono di ottimizzare l'estrazione delle tabelle per tali casi, migliorando precisione e coerenza.

Per accedere a queste impostazioni, attiva la **Modalità di Addestramento** e clicca sull'icona a ingranaggio **Impostazioni** nella barra delle azioni in alto:

![](../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-gear-en-20261014.png)

## Conteggio Righe Intestazione

**Usa questa impostazione per definire quante righe compongono l'intestazione della tabella.**

Alcune tabelle hanno intestazioni su più righe. Ad esempio, l'intestazione di questa tabella si estende su due righe:

![](../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-header-two-lines-en-20261014.png)

Imposta il **Conteggio righe intestazione** di conseguenza:

![](../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-header-row-count-en-20261014.png)

### Perché è importante?

Se non imposti questo, DocBits potrebbe considerare la seconda riga come dati anziché parte dell'intestazione, portando a errori di estrazione:

**Prima:**

![](../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-header-before-en-20261014.png)

Dopo:

![](../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-header-after-en-20261014.png)

## Sposta Righe Extra nel Cestino

**Usa questa opzione per eliminare voci su più righe non desiderate, come descrizioni troppo lunghe.**

In questo esempio, la descrizione si estende su più righe, ma solo la prima riga è rilevante:

![](../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-overflow-doc-en-20261014.png)

Abilita **Sposta righe extra nel Cestino** per rimuovere il testo superfluo:

![](../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-move-extra-rows-en-20261014.png)

**Risultato dopo la mappatura:**

![](../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-trash-result-en-20261014.png)

## Numero Minimo di Righe Raggruppate

**Usa questa opzione quando le righe devono essere raggruppate sotto una riga principale (es. articoli con più sottorighe).**

Qui, solo tre righe su sei sono rilevanti. Due colonne chiave sono mappate (es. Posizione, Descrizione), mentre altre sono considerate campi personalizzati.

Inizia impostando il **Conteggio righe intestazione** e il **Numero minimo di righe raggruppate**:

![](../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-min-grouped-en-20261014.png)

Abilita anche **Sposta righe extra nel Cestino** per pulire i dati non rilevanti.

Successivamente, definisci la colonna chiave di raggruppamento, ad es. _Posizione_:

![](../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-group-key-en-20261014.png)

**Risultato:**

![](../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-grouped-result-en-20261014.png)

## Raggruppamento Inverso

**Usa questa opzione quando la riga di raggruppamento appare** _**dopo**_ **le righe che dovrebbe raggruppare.**

Se la riga che dovrebbe essere raggruppata con altri dati appare _sopra_ la chiave di raggruppamento, abilita questa opzione:

![](../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-reverse-doc-en-20261014.png)

Abilita il **Raggruppamento inverso**, raggruppa per una colonna principale (es. Importo Netto), e usa **Sposta righe extra nel Cestino** se necessario:

![](../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-reverse-dialog-en-20261014.png)

**Risultato finale:**

![](../../../../.gitbook/assets/a-training-line-fields-table-training-advanced-settings-reverse-result-en-20261014.png)

## Riassunto

Utilizza le _Impostazioni Avanzate_ per insegnare a DocBits come gestire con precisione strutture di tabelle più complesse o inconsistenti. Queste impostazioni migliorano la precisione dell'estrazione tenendo conto di:

* Intestazioni su più righe
* Descrizioni su più righe
* Articoli di linea raggruppati
* Ordine inverso dei dati raggruppati

Abilitare queste opzioni durante l'addestramento garantisce che DocBits ricordi la struttura corretta della tabella per i documenti futuri con lo stesso layout.

**Guide correlate** · [Addestramento dei campi di riga e delle tabelle](README.md) · [Addestramento dei documenti](../README.md)
