# Schermata di Abbinamento Ordini di Acquisto

[Verificare una fattura in 5 minuti](../../../practice/invoice-check.md) · [Diagnosi per sintomo](../../../practice/diagnosis.md) · [Stato dei documenti](../dashboard/document-status.md)

**Ordine non corrispondente** · Verifica numero, fornitore e unità. Se abbini 50 EUR su 118 EUR, restano 68 EUR. [Consulente senior · differenze in un ordine](../../../practice/50-cases.md#chat-4)

Usa **PO Matching** per confrontare le righe dell’ordine di acquisto caricate per un documento con le righe di fattura estratte. I dati dell’ordine di acquisto possono provenire da un’integrazione ERP o da un’altra importazione configurata. La schermata mostra il documento accanto alle due tabelle, così puoi controllare numeri, quantità, prezzi e differenze prima di salvare o esportare.

## Abbinare le righe della fattura a un ordine di acquisto

La dimostrazione parte da un numero di ordine di acquisto riconosciuto e da tre righe di fattura abbinate. Mostra poi la ricerca manuale come eccezione, un collegamento volutamente errato, un abbinamento parziale, l’abbinamento automatico e il salvataggio. Controlla il risultato dopo aver ricaricato: salvare un abbinamento non approva né esporta la fattura.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/po-matching-customer/v4/it.mp4" %}

[Guarda il video con i sottotitoli](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/po-matching-customer/v4/it.html)

{% hint style="info" %}
La registrazione usa dati di test sintetici con tre righe di fattura estratte e il relativo ordine di acquisto. Carta, scatole per archivio e consegna ammontano a 118 EUR netti. L’abbinamento completo mostra 118 EUR abbinati e nessun importo aperto.
{% endhint %}

<figure><img src="../../../.gitbook/assets/po-practice-v4-full-it.png" alt="Abbinamento completo: tutte e tre le righe di fattura sono collegate, con 118 EUR abbinati e 0 EUR aperti."><figcaption><p>Abbinamento completo: tutte e tre le righe di fattura sono collegate, con 118 EUR abbinati e 0 EUR aperti.</p></figcaption></figure>

## Trovare e ispezionare un ordine di acquisto

1. Apri la fattura in **PO Matching**. Quando il suo numero di ordine di acquisto viene riconosciuto, DocBits carica l’ordine corrispondente. Usa la ricerca manuale quando il numero manca o devi ispezionare un altro ordine.
2. Seleziona l’icona del filtro accanto alla casella di ricerca per **Keyword**, **Supplier**, **Status**, **Order Status**, date, intervallo di importo, ordinamento e numero di record visualizzati. Seleziona **More** per criteri aggiuntivi. Seleziona **Apply** per cercare o **Clear** per azzerare i filtri.
3. Seleziona un numero di ordine di acquisto sopra la tabella per ispezionarne le righe. L’icona di aggiornamento accanto al numero ricarica i dati di quell’ordine. Un ricaricamento può dipendere dall’integrazione configurata.
4. Confronta ogni riga dell’ordine di acquisto con la fattura e la sua tabella estratta. Il **+** apre i dettagli degli abbinamenti esistenti; non collega da solo la riga alla fattura.

<figure><img src="../../../.gitbook/assets/po-practice-v4-search-it.png" alt="La ricerca manuale mostra le tre righe dell’ordine di acquisto di prova. Usa i filtri quando serve; un numero d’ordine riconosciuto non richiede una seconda ricerca."><figcaption><p>La ricerca manuale mostra le tre righe dell’ordine di acquisto di prova. Usa i filtri quando serve; un numero d’ordine riconosciuto non richiede una seconda ricerca.</p></figcaption></figure>

<figure><img src="../../../.gitbook/assets/po-practice-v4-partial-it.png" alt="Abbinamento parziale: la carta corrisponde a 50 EUR abbinati; restano aperti 68 EUR. Un abbinamento parziale non significa una soglia fissa del cinquanta per cento."><figcaption><p>Abbinamento parziale: la carta corrisponde a 50 EUR abbinati; restano aperti 68 EUR. Un abbinamento parziale non significa una soglia fissa del cinquanta per cento.</p></figcaption></figure>

## Abbinare le righe e rivedere il risultato

Quando entrambe le tabelle contengono righe, collega una riga di fattura alla riga corrispondente dell’ordine di acquisto trascinandola, oppure usa le azioni di abbinamento del menu contestuale della riga. **Auto Match** tenta di collegare le righe idonee usando le regole della tua organizzazione. Controlla il risultato prima di salvare: il solo numero di articolo corrispondente non dimostra che quantità, prezzo o condizioni di consegna coincidano. Vedi [Strumenti di abbinamento degli ordini di acquisto](purchase-order-matching-tools.md) per la barra degli strumenti, i controlli delle colonne e le azioni manuali, e [Scorciatoie da tastiera](keyboard-shortcuts.md) per le azioni da tastiera.

Se un documento non è abbinato, leggi il motivo mostrato sopra l’area dell’ordine di acquisto. Può indicare che il numero PO manca, che l’ordine non è stato trovato, che le sue righe non sono disponibili o che la fattura non ha righe estratte. Correggi il documento o la configurazione indicata da quel motivo. Un amministratore può esaminare le [regole di abbinamento](../../../administration-and-setup/settings/global-settings/document-types/more-settings/purchase-order/purchase-order-matching-rules.md) e l’[estrazione delle tabelle](../../../administration-and-setup/settings/document-processing/classification-and-extraction/README.md) quando non compaiono righe di fattura.

Messaggi comuni e passi successivi:

| Cosa vedi | Cosa controllare |
| --- | --- |
| Nessun numero di ordine di acquisto | Inserisci o correggi il numero PO sul documento, poi salva. |
| Nessun ordine di acquisto trovato | Controlla il numero e se l’ordine è stato importato in questa organizzazione. |
| L’ordine è stato trovato ma non è collegato | Prova **Auto Match** oppure collega le righe manualmente dopo aver controllato entrambe le tabelle. |
| Nessuna riga dell’ordine corrisponde | Confronta i valori della fattura con l’ordine e controlla la cronologia degli abbinamenti. |
| Nessuna riga di fattura | Controlla l’[estrazione delle tabelle](../../../administration-and-setup/settings/document-processing/classification-and-extraction/README.md) prima di provare ad abbinare. |
| Nessuna riga d’ordine aperta | Controlla gli [stati delle righe consumate](../../../administration-and-setup/settings/global-settings/document-types/more-settings/purchase-order/consumed-po-line-status.md) e gli stati esclusi. |

{% hint style="warning" %}
Il salvataggio può attivare di nuovo l’abbinamento dopo che un numero PO è cambiato o è stato rilevato per la prima volta. Controlla il risultato mostrato dopo il salvataggio. Se un abbinamento non può essere salvato, leggi l’errore mostrato sullo schermo e chiedi a un amministratore di verificare le [regole di trasformazione](../../../administration-and-setup/settings/global-settings/document-types/transformation-rules/README.md) e le [regole di abbinamento](../../../administration-and-setup/settings/global-settings/document-types/more-settings/purchase-order/purchase-order-matching-rules.md).
{% endhint %}

Usa **Matching history** (icona dell’orologio, dove i tuoi permessi lo consentono) per esaminare come è stato deciso un abbinamento precedente. È una vista di sola lettura. Puoi vedere quali regole sono state eseguite e perché un candidato non ha trovato corrispondenza; aprire la cronologia non esporta il documento.

### Più righe per un singolo abbinamento

Una singola riga di fattura può corrispondere a più righe d’ordine, o viceversa, dove le tue regole di abbinamento lo consentono. Apri i dettagli **+** su una riga per esaminare un eventuale abbinamento multiplo esistente. Controlla la quantità e il prezzo combinati, non una sola riga. Un pannello dei dettagli vuoto significa che non c’è alcun abbinamento multiplo da esaminare. Vedi [Strumenti di abbinamento degli ordini di acquisto](purchase-order-matching-tools.md) per modificare i collegamenti.

### Quantità, differenze e sconti

A seconda della configurazione, l’abbinamento può confrontare la quantità ordinata, ricevuta o ancora da consegnare, oltre al prezzo unitario, al numero di articolo e ad altri campi mappati. Una differenza può essere accettata se il tipo di documento ha una tolleranza configurata. Controlla la discrepanza mostrata prima di accettarla. Le [impostazioni di tolleranza](../../../administration-and-setup/settings/global-settings/document-types/more-settings/purchase-order/purchase-order-tolerance-settings-additional-purchase-order-tolerance.md) e la [guida sugli sconti](../review-quote-details/discounts.md) spiegano questi casi.

L’area dei totali, quando disponibile, aiuta a riconciliare l’importo netto della fattura con le righe abbinate e gli addebiti. Se resta un **Unsettled amount**, esamina i valori delle singole righe e l’eventuale [elemento di costo](../../../administration-and-setup/settings/document-processing/classification-and-extraction/table-extraction-for-costing-element.md) prima dell’esportazione.

## Controllare i totali e salvare

Rivedi l’anteprima della fattura a destra e confronta i totali delle righe e gli eventuali addebiti. Per una spiegazione completa delle azioni nella barra degli strumenti superiore, vedi [Strumenti di abbinamento degli ordini di acquisto](purchase-order-matching-tools.md). Seleziona **Save** dopo aver modificato gli abbinamenti. Seleziona **Export** solo dopo aver controllato il documento e il risultato dell’abbinamento; la freccia accanto a Export mostra ulteriori scelte di esportazione configurate. La tua organizzazione potrebbe avere azioni di esportazione diverse.

La barra degli strumenti dell’anteprima permette di spostarsi tra le pagine del documento, zoomare, scaricare l’originale e aprire una vista più grande. Usala per verificare che il numero dell’ordine di acquisto e i valori delle righe compaiano davvero sulla fattura. Se esci con modifiche di abbinamento non salvate, potrebbero andare perse.

I confronti disponibili e i valori di tolleranza dipendono dalle impostazioni del tipo di documento. Leggi [Regole di abbinamento PO](../../../administration-and-setup/settings/global-settings/document-types/more-settings/purchase-order/purchase-order-matching-rules.md), [Impostazioni di tolleranza](../../../administration-and-setup/settings/global-settings/document-types/more-settings/purchase-order/purchase-order-tolerance-settings-additional-purchase-order-tolerance.md), [Stati disabilitati](../../../administration-and-setup/settings/global-settings/document-types/more-settings/purchase-order/purchase-order-disable-statuses.md) e [Stato delle righe PO consumate](../../../administration-and-setup/settings/global-settings/document-types/more-settings/purchase-order/consumed-po-line-status.md) per le impostazioni dell’amministratore. Per le righe da molti a uno, vedi [Sconti](../review-quote-details/discounts.md) e gli [Strumenti di abbinamento](purchase-order-matching-tools.md).
