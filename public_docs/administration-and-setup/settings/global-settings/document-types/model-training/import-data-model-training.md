# Importare documenti di esempio per l’addestramento del modello

<figure><picture><source srcset="../../../../../.gitbook/assets/intro-process-04-trainingsimport-it-dark-20261029.png" media="(prefers-color-scheme: dark)"><img src="../../../../../.gitbook/assets/intro-process-04-trainingsimport-it-light-20261029.png" alt="Schema dei passaggi di importazione: preparare i documenti PDF, scegliere il formato, importarli nell’elenco di addestramento"></picture><figcaption><p>Preparare, importare e controllare i documenti di esempio</p></figcaption></figure>

L’importazione aggiunge documenti di esempio all’elenco di addestramento di un tipo di documento. I campioni importati vengono usati da **Addestra il modello** insieme agli esempi di addestramento che DocBits raccoglie automaticamente dai tuoi documenti elaborati.

## Preparare i documenti

* Usa file PDF. Gli altri tipi di file vengono rifiutati con il messaggio che si possono caricare solo file PDF.
* Scegli documenti che rappresentino i layout, le lingue e i fornitori che elabori. Diversi esempi variati sono meglio di molte copie dello stesso layout.
* Rimuovi i duplicati. Un documento già presente nell’elenco viene rifiutato come «already uploaded».
* Tieni separati i documenti per il test da quelli di addestramento. Vedi [Testare il modello](testing-the-model.md).

## Importare i documenti

1. Apri **Impostazioni → Document Processing → Tipi di documento** e seleziona **Model Training** sulla scheda del tipo di documento.
2. Fai clic su **Importazione**. Si apre la finestra **Caricatore di documenti**.
3. Scegli l’**Importo e formato della data** che corrisponde ai file. Viene memorizzato come origine del campione, cioè ciò che DocBits impara per l’origine dei tuoi documenti. Ad esempio, `1.234,56` e `1,234.56` usano separatori diversi, e `05/06/2026` viene letto secondo il formato selezionato.
4. Trascina i file PDF nella finestra oppure selezionali con il campo di caricamento.

<figure><img src="../../../../../.gitbook/assets/model-training-import-dialog-format-20261207-it.png" alt="Finestra Caricatore di documenti aperta da Train Model con Italian selezionato nel campo Importo e formato della data, l’area Trascina e rilascia i file qui e il campo di caricamento; nessun file selezionato"><figcaption><p>La finestra <strong>Caricatore di documenti</strong> con un formato scelto: seleziona prima il formato di importi e date, poi i file.</p></figcaption></figure>

Dopo il caricamento, i documenti compaiono nell’elenco di addestramento. Se il caricamento viene rifiutato, il messaggio indica il motivo (tipo di file errato o già caricato).

## Passo successivo

Quando l’elenco contiene abbastanza documenti vari, fai clic su **Addestra il modello** nella pagina [Addestramento del modello](README.md). Non esiste un numero minimo fisso di documenti. L’addestramento vale per l’intera organizzazione, non solo per questo tipo di documento.
