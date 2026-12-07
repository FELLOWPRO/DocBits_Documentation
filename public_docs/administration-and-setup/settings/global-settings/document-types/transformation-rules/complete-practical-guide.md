# Regole di trasformazione: esempi pratici

Questa pagina integra [Regole di Trasformazione](README.md). La panoramica spiega cosa sono le regole, come crearle e quando vengono eseguite. Qui trovi, passo per passo, cosa fa ogni trasformazione a un valore concreto, quali controesempi testare e dove un risultato può sorprenderti. Nove brevi video percorrono gli stessi argomenti nell'editor.

**Un'anteprima è solo un primo controllo.** Non dimostra che un documento sia stato salvato correttamente, che un ordine di acquisto sia stato abbinato o che un ERP abbia ricevuto un'esportazione. Testa sempre anche il risultato salvato, con un valore corrispondente, uno non corrispondente, uno vuoto e uno già elaborato.

## Testare una regola in sicurezza

1. Definisci il risultato che ti serve, il campo di destinazione e il formato che il tuo sistema di destinazione si aspetta.
2. Costruisci la regola nell'anteprima live e controlla ogni valore intermedio.
3. Salva la regola, riaprila e verifica sorgente, destinazione, condizioni e passi.
4. Testa su una copia di un documento o su un tipo di documento non usato in produzione. Salva il documento, ricaricalo e confronta il valore memorizzato con il valore visualizzato. Per le tabelle controlla anche il numero di righe e le colonne.
5. Salva di nuovo. I valori non devono continuare a cambiare e le righe non devono moltiplicarsi.
6. Se il processo ne dipende, verifica separatamente l'abbinamento PO e la ricezione nell'ERP. Un log di trasformazione non dimostra nessuno dei due.

**Run only once per document** considera una regola applicata solo dopo che è stata effettivamente eseguita; una passata in cui la condizione non corrisponde non la consuma. Testa sia la sorgente sia la pipeline, perché run once non protegge da una sorgente o da un passo sbagliati.

<figure><img src="../../../../../.gitbook/assets/transformation-document-persisted-it-20261028.png" alt="Un documento dopo il salvataggio: il valore originale resta nel campo sorgente e il valore trasformato INV-4711 è memorizzato nel campo di output"><figcaption><p>Dopo il salvataggio e il ricaricamento, il campo sorgente conserva il valore originale e il campo di output contiene il valore trasformato.</p></figcaption></figure>

## Esempi e controesempi per passo

Gli input e i risultati seguenti sono stati verificati con il test lato server dell'editor delle regole. Un test di questo tipo non modifica i documenti salvati.

### Change case, Trim e Sanitise

| Passo | Input | Risultato | Attenzione |
| --- | --- | --- | --- |
| Change case: UPPERCASE | `inv-4711` | `INV-4711` | Un input già maiuscolo resta invariato. |
| Change case: lowercase | `INFO@BEISPIEL.DE` | `info@beispiel.de` | |
| Change case: Title Case | `acme gmbh` | `Acme Gmbh` | Abbreviazioni e nomi propri cambiano più del previsto. |
| Change case: Capitalise first | `aCME GMBH` | `Acme gmbh` | Le altre lettere diventano minuscole. |
| Trim, entrambi i lati | `··4711··` | `4711` | Gli spazi all'interno di un valore restano: `47 11` resta `47 11`. |
| Trim, sinistra, carattere `0` | `004711` | `4711` | I caratteri formano un insieme, non un prefisso: `000` diventa vuoto. |
| Sanitise: mantieni lettere e cifre | `DE 123.456.789` | `DE123456789` | La punteggiatura può avere un significato; rimuovila solo se il sistema di destinazione lo prevede. |
| Sanitise: mantieni lettere | `DE-123` | `DE` | |
| Sanitise: mantieni cifre | `DE-123` | `123` | |
| Sanitise: mantieni lettere, cifre e spazi | `ACME GmbH!` | `ACME GmbH` | |
| Sanitise: rimuovi i caratteri indicati | `ab-12/3.` | `ab123` | L'input è una classe di caratteri; metti il trattino alla fine della classe perché resti letterale, ad esempio `.-`. |

`·` indica uno spazio. In DocBits inserisci spazi reali.

Video: Pulire il testo

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules-02-text-cleaning-preview-admin/v1/it.mp4" %}
Change case, Trim e Sanitise con esempi pratici e controesempi.
{% endembed %}

### Pad, Truncate, Prefix e Suffix

| Passo | Input | Risultato | Attenzione |
| --- | --- | --- | --- |
| Pad: lunghezza 10, `0`, sinistra | `4711` | `0000004711` | |
| Pad: lunghezza 10, `0`, sinistra | `12345678901` | `12345678901` | Il riempimento non accorcia mai un valore. |
| Pad: lunghezza 6, `_`, destra | `ABC` | `ABC___` | |
| Truncate: 10 | `ABCDEFGHIJKL` | `ABCDEFGHIJ` | La parte rimossa va persa; riferimenti diversi possono diventare identici. |
| Affix: add prefix `INV-` | `4711` | `INV-4711` | |
| Affix: add prefix `INV-` | `INV-4711` | `INV-4711` | Un prefisso esatto già presente non viene aggiunto due volte. |
| Affix: add suffix `-DE` | `4711` | `4711-DE` | |
| Affix: strip prefix `Art.-Nr. ` | `Art.-Nr. 4711` | `4711` | Il confronto distingue maiuscole e minuscole: `ART.-NR. 4711` resta invariato. |
| Affix: strip prefix `Art.-Nr. ` | `Art.-Nr. Art.-Nr. 4711` | `Art.-Nr. 4711` | Per ogni esecuzione viene rimossa un'occorrenza, quindi salvataggi ripetuti possono continuare ad accorciare un valore. Testa una seconda esecuzione. |
| Affix: strip suffix ` EUR` | `123 EUR` | `123` | Agisce solo all'estremità corrispondente: `123 EUR netto` resta invariato. |

Video: Pad, Truncate, Prefix e Suffix

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules-03-numbers-and-affixes-preview-admin/v1/it.mp4" %}
Pad, Truncate, Prefix e Suffix con esempi pratici e controesempi.
{% endembed %}

### Take a slice, Extract e Find & replace

Questi tre passi devono leggere da **un altro campo** rispetto a quello in cui scrivono. L'editor richiede una sorgente separata e **Run only once per document** non elimina questo requisito.

| Passo | Input | Risultato | Attenzione |
| --- | --- | --- | --- |
| Take a slice: inizio 0, lunghezza 4 | `2026-10-28` | `2026` | Il conteggio parte da 0; un valore più corto della porzione resta com'è. |
| Take a slice: inizio 3, fine 7 | `DE-4711-X` | `4711` | La posizione finale è esclusa. |
| Take a slice: inizio -4 | `INV-4711` | `4711` | Le posizioni negative contano dalla fine. |
| Extract: pattern `PO[- ]?(\d+)`, gruppo 1 | `Order PO-45001234` | `45001234` | Il gruppo 0 restituisce l'intera corrispondenza. |
| Extract: stesso pattern | `Invoice 4711` | vuoto | Nessuna corrispondenza produce un valore vuoto; viene usata solo la prima corrispondenza. |
| Find & replace: `\s+` con uno spazio | `ACME····GmbH` | `ACME·GmbH` | Nessuna corrispondenza lascia invariato l'input. |
| Find & replace: `-` con `/`, numero 1 | `AB-CD-EF` | `AB/CD-EF` | Il numero 0 sostituisce ogni corrispondenza. |

Video: Sottostringhe e pattern

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules-04-substrings-and-patterns-preview-admin/v1/it.mp4" %}
Tagliare, estrarre e sostituire con esempi pratici e controesempi.
{% endembed %}

### Map values (per ogni riga di tabella)

| Caso | Input | Risultato | Attenzione |
| --- | --- | --- | --- |
| `STK → PCE`, ignora maiuscole | `stk` | `PCE` | |
| `STK → PCE` | `PCE` | `PCE` | Un valore già normalizzato resta invariato. |
| `STK → PCE`, nessun valore alternativo | `BOX` | `BOX` | Con un valore «nessuna corrispondenza» vuoto l'input viene mantenuto. |
| `STK → PCE`, valore alternativo `C62` | `BOX` | `C62` | Un valore alternativo sovrascrive ogni valore senza coppia. |
| Strip prefix, mantieni alfanumerico, UPPERCASE | `Art.-Nr. ab-12/3` | `AB123` | Usalo solo se i tuoi ordini di acquisto usano esattamente questa forma. |

Gli spazi non vengono tagliati automaticamente; aggiungi prima **Trim** se serve. Coppie come `A → B` e `B → C` possono trasformare `A` in `C` in due esecuzioni. Testa di nuovo ogni codice di output come input.

Video: Mappature dei valori

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules-05-value-mapping-preview-admin/v1/it.mp4" %}
Mappature dei valori e regole per ogni riga di tabella.
{% endembed %}

### Reformat date e Format number

| Passo | Input | Risultato | Attenzione |
| --- | --- | --- | --- |
| Reformat date: `%d.%m.%Y` | `2026-10-28` | `28.10.2026` | L'input deve essere nella forma memorizzata `YYYY-MM-DD`. |
| Reformat date: `%d.%m.%Y` | testo senza data | invariato | Un testo non leggibile resta invariato. |
| Format number: `de_DE`, 2 decimali | `1234.5` | `1234,50` | Nessun separatore delle migliaia; è una formattazione, non una conversione. |
| Format number: `en_US`, 2 decimali | `1234.5` | `1234.50` | |

Per un campo data, il valore memorizzato può restare ISO mentre cambia il formato visualizzato. Verifica separatamente il valore memorizzato e quello visualizzato.

Video: Date e numeri

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules-06-dates-and-numbers-preview-admin/v1/it.mp4" %}
Formattare correttamente date e numeri.
{% endembed %}

### Copiare da un altro campo, Fix value e Clear

| Passo | Input | Risultato | Attenzione |
| --- | --- | --- | --- |
| Read from another field, Trim, UPPERCASE | `··po-4711··` | `PO-4711` | La sorgente resta invariata: è una copia con elaborazione, non uno spostamento. |
| Fix value `EUR` | `USD` | `EUR` | Sovrascrive il valore esistente e non è una conversione di valuta. Limitalo con una condizione. |
| Fix value `EUR` | vuoto | `EUR` | |
| Clear | `Altwert` | vuoto | Svuota il valore; il campo e il documento restano. |

Per compilare solo le destinazioni vuote, aggiungi la condizione **target is empty** e usa **Fix value**. Nel menu dei passi dell'editor non esiste un passo «default» separato.

Video: Copiare campi, valori fissi, Clear

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules-07-field-copy-and-defaults-preview-admin/v1/it.mp4" %}
Riportare campi, valori fissi, Clear e valori predefiniti.
{% endembed %}

### Ricostruire le righe di tabella

**Clear all rows** elimina le righe della tabella selezionata; **Add a row** aggiunge una riga prima della prima o dopo l'ultima riga, usando per ogni colonna un valore fisso o un campo di intestazione. Non è una somma automatica delle righe esistenti.

* L'ordine conta. **Clear all rows** seguito da **Add a row** dà la nuova riga. L'ordine inverso rimuove la riga appena aggiunta.
* Senza un **Clear all rows** precedente, ogni salvataggio aggiunge un'altra riga.
* Ricostruire le righe può cambiare l'identità delle righe e rimuovere un'assegnazione esistente all'ordine di acquisto. Per una fattura abbinata deliberatamente sul totale serve inoltre una [regola di abbinamento PO](../more-settings/purchase-order/purchase-order-matching-rules.md) adatta.
* Una regola di colonna viene eseguita dopo le regole di tabella, quindi ripulisce anche le righe appena aggiunte.
* Controlla di nuovo il numero di righe, i valori delle colonne e lo stato di abbinamento dopo un secondo salvataggio.

Video: Ricostruire le righe di tabella

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules-08-table-rows-preview-admin/v1/it.mp4" %}
Ricostruire le righe di tabella con Clear all rows e Add a row.
{% endembed %}

### Routing, ordine, dati anagrafici e ripetizioni

**Routing** scrive la sotto-organizzazione del documento, come selezione fissa o mappata da un valore sorgente. Non concede permessi agli utenti e non prende decisioni di approvazione. Usa solo sotto-organizzazioni esistenti e testa il caso opposto.

Gli ambiti vengono eseguiti nell'ordine campo di intestazione, routing, righe di tabella, colonna di tabella. Un valore di intestazione ripulito può quindi essere già letto da una regola di routing. **Also run after master data lookup** aggiunge una passata prima dell'abbinamento PO, così che una regola possa usare valori compilati dai dati anagrafici; non sposta lì le altre passate. Insieme a **Run only once per document**, la regola attende quella passata durante la prima estrazione. Controlla nel log di esecuzione condizione, risultato e fase e ricarica il documento per confermare l'effetto memorizzato.

<figure><img src="../../../../../.gitbook/assets/transformation-routing-phases-it-20261028.png" alt="Le opzioni Run only once per document e Also run after master data lookup nell'editor delle regole di trasformazione"><figcaption><p>Le opzioni per l'esecuzione unica e per la passata aggiuntiva dopo il lookup dei dati anagrafici (anteprima non salvata).</p></figcaption></figure>

Video: Routing ed esecuzione

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules-09-routing-and-execution-preview-admin/v1/it.mp4" %}
Routing, ordine, dati anagrafici e ripetizioni.
{% endembed %}

### Fondamenti e ambiti

Video: Fondamenti, ambiti e test sicuri

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/transformation-rules-01-foundations-preview-admin/v1/it.mp4" %}
Scegliere un ambito, configurare sorgente e destinazione e verificare il risultato.
{% endembed %}

## Limiti

Le regole di trasformazione non eseguono di nuovo l'OCR, non convertono matematicamente unità o valute, non aggregano righe di tabella arbitrarie e non completano una registrazione ERP. Il routing è limitato alla sotto-organizzazione. Un'anteprima, un valore salvato, un abbinamento PO e una ricezione nell'ERP sono controlli distinti.

## Documento di formazione

{% file src="../../../../../.gitbook/assets/transformation-training-invoice-it-20261028.pdf" %}
Scarica la fattura di formazione
{% endfile %}

La fattura fittizia contiene due righe, rappresentazioni diverse delle unità e un riferimento a un ordine di acquisto nel testo libero. Usala per provare gli esempi qui sopra.
