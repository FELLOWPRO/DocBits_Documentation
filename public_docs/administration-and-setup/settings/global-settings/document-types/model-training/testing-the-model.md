# Testare il modello

<figure><picture><source srcset="../../../../../.gitbook/assets/intro-process-05-modelltest-it-dark-20261029.png" media="(prefers-color-scheme: dark)"><img src="../../../../../.gitbook/assets/intro-process-05-modelltest-it-light-20261029.png" alt="Schema del test: caricare un documento di test indipendente e leggere il risultato"></picture><figcaption><p>Valutare con documenti di test indipendenti</p></figcaption></figure>

**Classificazione del test** verifica quale tipo di documento e quale origine DocBits assegna a un documento. Usala dopo ogni addestramento per vedere se il modello riconosce correttamente i tuoi documenti.

Testa con documenti che **non** sono stati usati per l’addestramento, altrimenti il risultato dice poco sui nuovi documenti.

## Eseguire un test

1. Apri **Impostazioni → Document Processing → Tipi di documento** e seleziona **Model Training** sulla scheda del tipo di documento che vuoi testare.
2. Fai clic su **Classificazione del test**.
3. Trascina un PDF nella finestra oppure selezionalo con il campo di caricamento.
4. Attendi il risultato.

<figure><img src="../../../../../.gitbook/assets/model-training-test-success-20261207-it.png" alt="Finestra Classificazione del test con il file fattura-demo.pdf e il risultato Status Success, Doc Type INVOICE con punteggio 74%, Doc Locale de_DE con punteggio 100%"><figcaption><p>Un test riuscito mostra lo stato, il tipo di documento e l’origine con i rispettivi punteggi.</p></figcaption></figure>

## Leggere il risultato

| Risultato | Significato |
| --- | --- |
| **Status** | **Success** se il tipo di documento trovato coincide con il tipo di documento che stai testando, altrimenti **Failed**. |
| **Doc Type** e **Doc Type Score** | Il tipo di documento trovato da DocBits e il suo grado di affidabilità in percentuale. Mostrati solo per **Success**. |
| **Doc Locale** e **Doc Locale Score** | L’origine (paese o lingua) trovata da DocBits e il suo grado di affidabilità in percentuale. Mostrati solo per **Success**. |

Per **Failed**, DocBits mostra solo il badge. Non mostra quale tipo di documento è stato trovato né alcun punteggio. Il test usa la classificazione corrente della tua organizzazione, comprese le sue regole di classificazione, non solo il modello addestrato.

<figure><img src="../../../../../.gitbook/assets/model-training-test-failed-20261207-it.png" alt="Finestra Classificazione del test con il file vuoto-demo.pdf e solo il badge rosso Failed accanto a Status, senza tipo di documento né punteggi"><figcaption><p>Un test fallito mostra solo il badge <strong>Failed</strong>.</p></figcaption></figure>

Un singolo test riuscito non garantisce lo stesso risultato per ogni documento futuro. Testa più documenti, anche di fornitori e layout diversi, e annota quali falliscono.

## Se i test falliscono

Importa più campioni e più vari del tipo di documento che ha fallito, addestra di nuovo e ripeti il test con gli stessi documenti. Vedi [Buone pratiche](best-practices.md).
