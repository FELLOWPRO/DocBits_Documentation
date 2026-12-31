# Configurare una nuova versione di un modulo

Quando cambia un modulo che DocBits elabora già, ad esempio perché nella versione del nuovo anno alcuni campi sono stati aggiunti o spostati, è possibile gestire entrambe le versioni. Copia il sottotipo precedente e configura la copia come nuovo sottotipo dello stesso tipo di documento. Mantieni il precedente finché ricevi moduli della vecchia versione. La configurazione va eseguita in ogni organizzazione e non richiede codice.

## Procedura

Esegui i passaggi da 2 a 9 **nell’organizzazione di test**. Modifica **l’organizzazione di produzione** solo al passaggio 10, dopo aver superato i test.

1. **Confronta le due versioni.** Verifica i campi, la loro posizione e il numero di pagine. Annota ogni differenza da configurare. Conserva un esempio di ciascuna versione per i test del passaggio 9.
2. **Copia il sottotipo precedente.** Nella sezione dei sottotipi di documento, apri **Azioni** sul sottotipo precedente e scegli **Copia**. Includi nel nome l’anno della nuova versione. Non potrai più cambiare il nome. Apri **Modifica** e imposta il titolo. Vedi [Utilizzo delle azioni](using-actions.md).
3. **Controlla i campi e il layout.** La copia comprende i layout e i campi dei gruppi che appartengono al sottotipo. Aggiungi di nuovo i campi inseriti in un gruppo del tipo di documento. Possono mancare anche alcune impostazioni, come l’elenco dei valori e l’etichetta del campo. Confronta ogni campo con quello del sottotipo precedente. Oltre all’elenco delle impostazioni, controlla un documento di prova elaborato con il nuovo sottotipo. Aggiungi, rimuovi o sposta i campi in base alle differenze riscontrate. Per il passaggio 8 annota tutti i campi aggiunti, rinominati o rimossi. Vedi [Configurare i sottotipi](configure-subtypes.md).
4. **Associa di nuovo gli script.** Gli script limitati al sottotipo precedente non vengono copiati. Nella sezione [Script](configure-subtypes.md#script), associa al nuovo sottotipo gli script necessari e attivali.
5. **Definisci come assegnare il nuovo sottotipo.** La copia non modifica le regole esistenti. Quelle che indicano il sottotipo precedente continuano ad assegnarlo anche ai moduli della nuova versione.
   * Controlla tutte le [regole di classificazione](../../document-processing/classification-and-extraction/README.md#classification-rules) che indicano il sottotipo precedente. Crea una regola per il nuovo sottotipo con un criterio che identifichi solo la nuova versione, ad esempio il suo codice a barre. La finestra di dialogo rifiuta i criteri già usati da un’altra regola. Se invece modifichi la regola precedente, anche i vecchi moduli che la soddisfano riceveranno il nuovo sottotipo.
   * Se usi [modelli di IA](../../document-processing/classification-and-extraction/README.md#ai-models), verifica il sottotipo di documento delle etichette. La finestra di modifica dell’etichetta non consente di scegliere il sottotipo. Chiedi al consulente DocBits di modificare l’associazione.
6. **Controlla gli altri riferimenti al sottotipo precedente.** Queste impostazioni non si estendono automaticamente alla copia. Aggiungi il nuovo sottotipo dove serve lo stesso comportamento e mantieni il precedente finché arrivano vecchi moduli.
   * Controlla le [condizioni](rule-conditions-applies-when.md) sul sottotipo nelle regole di convalida, trasformazione e selezione del layout.
   * Verifica le [regole di selezione del layout](layout-manager/layout-selection-rules.md) che richiamano un layout del sottotipo precedente. La copia ha layout propri.
   * Esamina i [flussi di lavoro](../../../workflow/README.md) con condizioni sul sottotipo.
   * Controlla gli script dell’intero tipo di documento che verificano il sottotipo nel codice.
7. **Importa gli esempi e addestra il modello.** [Importa PDF di esempio](model-training/import-data-model-training.md) della nuova versione e avvia l’addestramento. L’operazione riguarda l’intera organizzazione e vale solo per i nuovi documenti. [Prova la classificazione](model-training/testing-the-model.md) prima di fare affidamento sul risultato. L’addestramento memorizza il tipo di documento e l’origine dell’esempio, ma non il sottotipo. Il passaggio 5 resta quindi necessario.
8. **Aggiorna l’esportazione.** DocBits sceglie la configurazione di esportazione in base al tipo di documento. Le due versioni utilizzano quindi la stessa configurazione.
   * Inserisci nel file di mappatura o di esportazione, ad esempio nell’output XML, tutti i campi aggiunti al passaggio 3 che servono al sistema di destinazione. Controlla le voci relative ai campi rinominati o rimossi e mantieni quelle ancora necessarie alla versione precedente. Vedi [Esportazione](../../document-processing/export/README.md).
   * L’impostazione per esportare le righe degli ordini di acquisto senza corrispondenza viene salvata per sottotipo e non viene copiata. La pagina delle impostazioni degli ordini non consente di scegliere il sottotipo. Se il precedente ha un valore specifico, chiedi al consulente DocBits di configurarlo per quello nuovo.
9. **Esegui i test con documenti reali.** Nell’organizzazione di test elabora più esempi della nuova versione e almeno uno della precedente. Verifica sottotipo, valori dei campi, layout, flusso di lavoro e risultato dell’esportazione. Se il sottotipo è errato, torna al passaggio 5.
10. **Ripeti la configurazione in produzione.** Ripeti i passaggi da 2 a 8 e controlla i primi documenti elaborati. La chiave interna del sottotipo include l’organizzazione. Seleziona o inserisci di nuovo il sottotipo nelle regole senza copiare il valore di test. Elimina il sottotipo precedente solo quando non arrivano più vecchi moduli e non rimangono documenti di quella versione.

Serve una distribuzione del software solo se uno script, un’esportazione o un’integrazione richiede nuovo codice.

## Responsabilità e verifiche

| Passaggio | Prerequisito | Responsabile | Riscontro |
| --- | --- | --- | --- |
| 1. Confrontare i moduli | Nuovo modulo e sottotipo precedente | Consulente | Note di confronto e file di esempio |
| 2. Copiare il sottotipo | Passaggio 1 | Amministratore | Nuovo sottotipo nell’elenco con nome e titolo |
| 3. Verificare campi e layout | Passaggi 1 e 2 | Amministratore | Confronto delle impostazioni, anteprima del layout ed elenco delle modifiche |
| 4. Associare gli script | Passaggi 2 e 3 | Amministratore | Elenco degli script attivi |
| 5. Definire l’assegnazione | Passaggio 2 | Amministratore | Regola di classificazione con il nuovo sottotipo |
| 6. Verificare i riferimenti | Passaggi 2 e 3 | Amministratore | Elenco delle regole e dei flussi controllati |
| 7. Importare e addestrare | Passaggio 1 ed esempi | Amministratore | Elenco di addestramento ed esito del test di classificazione |
| 8. Aggiornare l’esportazione | Elenco dei campi del passaggio 3 | Responsabile ERP | File di mappatura con i campi aggiunti |
| 9. Provare i documenti | Passaggi da 3 a 8 | Consulente | Documenti elaborati di entrambe le versioni |
| 10. Configurare in produzione | Test del passaggio 9 superato | Amministratore | Sottotipo di produzione e primi documenti elaborati |

## Pagine correlate

* [Sottotipi di documento](document-sub-types.md)
* [Configurare sottotipi](configure-subtypes.md)
* [Utilizzo delle azioni](using-actions.md)
* [Addestramento del modello](model-training/README.md)
* [Classificazione ed estrazione](../../document-processing/classification-and-extraction/README.md)
* [Condizioni delle regole (Applies when)](rule-conditions-applies-when.md)
* [Esportazione](../../document-processing/export/README.md)
