# Flusso standard

Il builder **Flusso standard** è l'editor lineare basato su schede per automatizzare l'elaborazione dei documenti. Un workflow è composto da tre gruppi di schede — **Quando** (il trigger), **E** (condizioni aggiuntive) e **Allora** (le azioni da eseguire). Quando un documento soddisfa le condizioni When/And, le azioni Then vengono eseguite automaticamente.

## Creare e testare uno Flusso di lavoro standard <a id="standard-workflow-tutorial"></a>

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-standard/v1/it.mp4" %}

**Video:** Creare un Workflow Standard · 1:10 · [Sottotitoli (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-standard/v1/it.vtt)

<details>

<summary>Trascrizione</summary>

**Nuovo flusso di lavoro, Standard** · [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-standard/v1/it.mp4#t=0.25)

Un flusso di lavoro Standard è il modo semplice per automatizzare un documento. Fai clic su Nuovo flusso di lavoro e scegli Standard.

**Una scheda Quando lo avvia** · [0:11](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-standard/v1/it.mp4#t=11.716)

Dai un nome al flusso. Ogni flusso Standard ha esattamente una scheda Quando: decide quando parte il flusso. Qui: quando il tipo di documento è Fattura.

**Schede E: devono riuscire tutte** · [0:24](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-standard/v1/it.mp4#t=24.083)

Le schede E filtrano ancora. Aggiungine quante servono, o nessuna: tutte devono riuscire, altrimenti il flusso si ferma qui.

**Schede Poi: agiscono in ordine** · [0:34](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-standard/v1/it.mp4#t=34.483)

Le schede Poi fanno il lavoro, una dopo l'altra. Qui la fattura viene assegnata a un utente. Salva con Salva flusso di lavoro, non con Salva modello. Un flusso salvato è subito attivo.

**Limiti dei flussi Standard** · [0:47](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-standard/v1/it.mp4#t=47.716)

I flussi Standard sono semplici. Hanno una scheda Quando, tutte le schede E devono riuscire e non ci sono altri percorsi: se una condizione fallisce, il flusso si ferma. Le schede si testano una alla volta. Per diramazioni, gestione degli errori, variabili o note, usa un flusso di lavoro avanzato.

</details>

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-standard-test/v1/it.mp4" %}

**Video:** Testare le schede in un Workflow Standard · 0:51 · [Sottotitoli (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-standard-test/v1/it.vtt)

<details>

<summary>Trascrizione</summary>

**Testa scheda: una scheda alla volta** · [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-standard-test/v1/it.mp4#t=0.25)

In un Workflow Standard si testa una scheda alla volta. Apri il menu di una scheda, qui la scheda E, e scegli Testa scheda. Cerca un documento su cui testarla.

**Il risultato e i log della scheda** · [0:12](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-standard-test/v1/it.mp4#t=12.216)

Fai clic su Testa sul documento. La fattura è pronta per la validazione, non in attesa di approvazione, quindi la condizione non è soddisfatta. I log della scheda dicono perché.

**Testare un'azione non cambia nulla** · [0:24](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-standard-test/v1/it.mp4#t=24.516)

Si possono testare anche le azioni. Il risultato mostra cosa farebbe la scheda, ma il documento non viene modificato.

**Una scheda, impostazioni attuali, nessuna modifica** · [0:35](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-standard-test/v1/it.mp4#t=35.15)

Testa scheda usa le impostazioni sullo schermo, anche prima di salvare. Testa una scheda, non l'intero Workflow, quindi non mostra se la scheda successiva partirebbe. Per testare un intero flusso in una volta, usa un Advanced Workflow.

</details>

Crea uno Standard Workflow completo nella vera interfaccia DocBits: seleziona la fattura, verifica il numero e un importo superiore a 1000, assegna un revisore e modifica lo stato. Salva la regola, esegui tre scenari di test e verifica il risultato effettivo sul documento.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/standard-workflow-admin/v2/it.mp4" %}

[Guarda con i sottotitoli](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/standard-workflow-admin/v2/it.html) · [Apri il video](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/standard-workflow-admin/v2/it.mp4) · [Sottotitoli (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/standard-workflow-admin/v2/it.vtt) · [Trascrizione](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/standard-workflow-admin/v2/it.txt) · 4:05

<details>
<summary>Capitoli e trascrizione</summary>

| Capitolo | Inizio |
| --- | --- |
| Cosa fa questo workflow | [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/standard-workflow-admin/v2/it.mp4#t=0.000) |
| Assegnare un nome al workflow | [0:15](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/standard-workflow-admin/v2/it.mp4#t=15.333) |
| When: tipo di documento | [0:26](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/standard-workflow-admin/v2/it.mp4#t=26.750) |
| And: numero di fattura | [0:39](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/standard-workflow-admin/v2/it.mp4#t=39.792) |
| And: importo superiore a 1000 | [0:55](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/standard-workflow-admin/v2/it.mp4#t=55.000) |
| Then: assegnare un revisore | [1:10](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/standard-workflow-admin/v2/it.mp4#t=70.417) |
| Then: modificare lo stato | [1:25](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/standard-workflow-admin/v2/it.mp4#t=85.708) |
| Verificare e salvare | [1:38](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/standard-workflow-admin/v2/it.mp4#t=98.542) |
| Controllare la regola salvata | [1:55](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/standard-workflow-admin/v2/it.mp4#t=115.458) |
| Preparare lo scenario di test | [2:08](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/standard-workflow-admin/v2/it.mp4#t=128.333) |
| Eseguire il caso positivo | [2:30](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/standard-workflow-admin/v2/it.mp4#t=150.958) |
| Testare il valore limite | [2:52](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/standard-workflow-admin/v2/it.mp4#t=172.375) |
| Testare un altro numero di fattura | [3:11](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/standard-workflow-admin/v2/it.mp4#t=191.708) |
| Verificare il risultato sul documento | [3:29](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/standard-workflow-admin/v2/it.mp4#t=209.500) |
| Attivare la regola testata | [3:49](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/standard-workflow-admin/v2/it.mp4#t=229.208) |

**Cosa fa questo workflow**

Allora, creo uno Standard Workflow completo per una fattura di formazione. Sopra mille deve essere assegnata a un revisore e attendere approvazione. Un numero di fattura dedicato limita l’esempio al documento previsto.

**Assegnare un nome al workflow**

Nell’elenco faccio clic su Nuovo workflow. Assegno un nome chiaro prima di aggiungere le schede. Questa organizzazione apre direttamente il designer Standard.

**When: tipo di documento**

In Quando apro la libreria e seleziono la scheda del tipo di documento. Imposto l’operatore È e scelgo Fattura. Così definisco il tipo di documento controllato dalla regola.

**And: numero di fattura**

In E aggiungo una condizione su un campo del documento. Scelgo invoice_id, imposto Uguale e inserisco il numero della fattura di formazione. Questa condizione limita la dimostrazione alla fattura prevista.

**And: importo superiore a 1000**

Un’altra condizione E controlla total_amount. Scelgo Maggiore di e inserisco mille. Esattamente mille non soddisfa questa condizione. Importo e valuta devono corrispondere al documento di formazione.

**Then: assegnare un revisore**

In Allora seleziono l’azione per assegnare il documento a un utente. Scelgo Docs User A2, il nostro revisore di test della documentazione. Questa azione assegna il documento senza creare una notifica via email.

**Then: modificare lo stato**

La seconda azione cambia lo stato in In attesa di approvazione. Imposto Attiva workflow su falso. Questo esempio non richiede un’altra esecuzione quando la propria azione cambia lo stato.

**Verificare e salvare**

Prima di salvare rileggo tutta la regola. Devono corrispondere Fattura, il numero esatto e un importo superiore a mille. Le due azioni vengono poi eseguite nell’ordine mostrato. Salvo il workflow e controllo la conferma.

**Controllare la regola salvata**

Nell’elenco controllo il workflow salvato e il suo stato di attivazione. Il salvataggio può già attivare un workflow. Disattivo questa regola di formazione mentre preparo i test.

**Preparare lo scenario di test**

In Test Manager aggiungo uno scenario e seleziono il workflow salvato. Inserisco un nome chiaro e carico i file JSON di ingresso e del risultato atteso. L’ingresso contiene il numero della fattura, l’importo mille settecentottantacinque e lo stato Pronto per la convalida. Lo stato atteso è In attesa di approvazione.

**Eseguire il caso positivo**

Invio lo scenario e scelgo Esegui test dal menu. Riapro l’elenco per caricare il risultato salvato. Il test superato confronta lo stato atteso del documento. In questo sandbox, il pannello delle schede non mostra in modo affidabile i singoli messaggi, quindi controllo anche il documento reale.

**Testare il valore limite**

Provo poi esattamente mille. Il numero e il tipo di documento corrispondono ancora, ma Maggiore di deve risultare falso. In questo ingresso di test, lo stato atteso resta Pronto per la convalida. Salvo ed eseguo lo scenario separato, poi controllo il risultato.

**Testare un altro numero di fattura**

Un altro scenario usa un numero di fattura diverso e un importo superiore a mille. Il solo importo non deve avviare le azioni. Salvo ed eseguo lo scenario con lo stato iniziale come risultato atteso. Questi casi negativi verificano i limiti della regola.

**Verificare il risultato sul documento**

Nella Dashboard trovo il documento di formazione. Lo stato reale è In attesa di approvazione ed è assegnato a Docs User A2. Questo conferma il risultato visibile di entrambe le azioni. La modifica deriva dal test manuale e non dimostra un’elaborazione automatica.

**Attivare la regola testata**

Nell’elenco attivo la regola testata e controllo che l’interruttore sia acceso. Prima della messa in servizio verifico condizioni, destinatari e risultati. Dopo la dimostrazione disattivo nuovamente la regola di formazione.

</details>

## Come accedere

Apri **Dashboard dei flussi → Elenco dei flussi**, quindi clicca su **Aggiungi flusso di lavoro** per creare un nuovo workflow Standard, oppure clicca su un workflow esistente per modificarlo.

<figure><img src="../../../.gitbook/assets/prior-u033-it.png" alt="Elenco dei workflow e comandi di importazione."><figcaption><p>Elenco dei workflow e comandi di importazione.</p></figcaption></figure>

## Il modello When / And / Then

<figure><img src="../../../.gitbook/assets/workflow_example_routing.png" alt="Canvas Standard Workflow con schede When, And e Then"><figcaption><p>Il canvas Standard Workflow. Questo esempio si attiva sulle fatture in una sotto-organizzazione e le assegna a un utente.</p></figcaption></figure>

- **Quando** — il trigger che avvia il workflow (es. *Il tipo di documento è Fattura*).
- **E** — condizioni aggiuntive che devono essere anch'esse vere (es. *Il documento fa parte di una sotto-organizzazione*). Lascia vuoto per eseguire a ogni corrispondenza della scheda When.
- **Allora** — le azioni da eseguire (es. *Assegna il documento all'utente*, crea un'attività, chiama un'API, invia un'email).

## Aggiungere schede

Clicca su **Aggiungi scheda** in qualsiasi gruppo per aprire la libreria delle schede. Le schede sono organizzate per categoria così puoi trovare il blocco di base di cui hai bisogno:

<figure><img src="../../../.gitbook/assets/workflow_add_card_picker.png" alt="Libreria Add Card raggruppata per categoria"><figcaption><p>La libreria <strong>Add Card</strong> — schede di condizione, schede di confronto, schede di azione e altro, raggruppate per categoria.</p></figcaption></figure>

Salva con **Salva flusso di lavoro**, oppure salva il layout come template riutilizzabile con **Salva modello**.

## Prossimi passi

- Scopri cosa fa ogni scheda nella sezione **Schede**.
- Combina le schede in soluzioni collaudate con le **Guide ai modelli di flusso**.
- Per flussi con ramificazioni e percorsi paralleli (Wait ALL / Wait ANY / OR), usa il builder **Flusso di lavoro avanzato**.

**Guide correlate** · [Quando viene eseguito il mio workflow?](../workflow-learning-path/workflow-execution-model.md) · [Diagnosticare sistematicamente i problemi di workflow](../workflow-learning-path/workflow-troubleshooting.md)
