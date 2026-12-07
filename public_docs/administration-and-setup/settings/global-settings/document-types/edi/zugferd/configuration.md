# Configurazione di ZUGFeRD

{% embed url="https://youtu.be/AxrHNEmmXtg" %}
DocBits Tutorial sulla fattura elettronica: elaborare XRechnung / ZUGFeRD (Factur-X), convalidare dati e automatizzare i flussi di lavoro
{% endembed %}

Le fatture ZUGFeRD funzionano subito: la configurazione standard è sempre attiva. Modificala solo se i file dei tuoi fornitori riportano valori in punti che la configurazione predefinita non legge, oppure se ti serve un campo aggiuntivo nella schermata di validazione. Questa pagina spiega dove modificare i tre passaggi di configurazione di un formato ZUGFeRD e come mettere in produzione una modifica in sicurezza. Per l’elenco dei campi che DocBits legge per impostazione predefinita vedi la [panoramica di ZUGFeRD](README.md).

## Versioni supportate

DocBits supporta le versioni ZUGFeRD 1.0, 2.0, 2.1, 2.2, 2.3, 2.3.2, 2.4 e 2.5 (CII e UBL), ciascuna con proprie voci E-Doc. Per i dettagli vedi la [tabella delle versioni](README.md#versioni-zugferd-supportate) e la [guida Germania](../supported-electronic-documents/germany.md).

## Aprire la configurazione

1. Vai a **Impostazioni → Elaborazione dei documenti → Tipi di Documento → Fattura**.
2. Fai clic su **E-Doc**. L’elenco mostra tutti i formati di documento elettronico disponibili, raggruppati per paese.
3. Apri la versione ZUGFeRD che vuoi modificare. Ogni versione ha i tre passaggi **Transformation**, **Preview** ed **Extraction Paths**.

## Quale passaggio modificare?

| Passaggio | Che cosa fa | Modificalo quando |
| --- | --- | --- |
| **Transformation** | Legge l’XML contenuto nel PDF e salva i valori in una nuova struttura XML più semplice. | Un valore si trova in un punto che la configurazione predefinita non legge, oppure vuoi derivare un valore. |
| **Preview** | Produce una vista leggibile del documento. | Solo per **Factur-X**. I documenti ZUGFeRD usano il PDF originale come anteprima. |
| **Extraction Paths** | Compila i campi DocBits nella schermata di validazione, ad esempio la tabella della fattura. | Vuoi un altro valore XML in un campo DocBits esistente oppure vuoi che venga compilato un nuovo campo. |

## Modificare un passaggio in sicurezza

Tutti e tre i passaggi seguono lo stesso schema. Una bozza non influisce mai sui documenti in produzione finché non la attivi.

1. Apri il passaggio (**Transformation**, **Preview** o **Extraction Paths**).
2. Crea una nuova bozza con l’**icona della matita** e selezionala.
3. Crea un nuovo campo o modifica uno esistente (vedi le note specifiche del passaggio più avanti).
4. Fai clic su **Salva**. Il salvataggio memorizza solo una bozza.
5. Prova la bozza con il pannello di prova **Preview** e un documento rappresentativo caricato.
6. Attiva la bozza con il **segno di spunta**.

{% hint style="warning" %}
Dopo l’attivazione la nuova versione viene utilizzata per tutti i futuri documenti ZUGFeRD di questo formato nella tua organizzazione. Prova prima con una fattura rappresentativa e con una nota di credito.
{% endhint %}

### Transformation

Nella transformation definisci il percorso che individua un valore nel file XML e lo salvi in una nuova struttura, che rende i dati più facili da raggiungere in seguito.

Se qui aggiungi o rinomini valori, in **Preview** e negli **Extraction Paths** devi usare i **percorsi XML appena creati**, non quelli originali.

### Preview

L’anteprima viene utilizzata solo per **Factur-X** e non per ZUGFeRD; ZUGFeRD usa il PDF originale. Per Factur-X genera una versione leggibile del documento che puoi personalizzare con HTML. Se hai modificato la Transformation, fai riferimento ai nuovi percorsi XML nel layout dell’anteprima.

### Extraction Paths

Gli Extraction Paths compilano la schermata di validazione, ad esempio la tabella della fattura o i campi configurati nel layout della fattura.

* Il lato sinistro è l’**ID del campo DocBits**. Trovi gli ID in **Impostazioni → Elaborazione dei documenti → Tipi di Documento → Fattura → Campi**.
* Il lato destro è il **percorso del valore** creato nella Transformation.

## Regole effettivamente utilizzate e attivazione

Le regole specifiche dell’organizzazione hanno la precedenza su quelle predefinite per il formato eDoc rilevato. Controlla la Transformation attiva e quale nodo dell’XML trasformato fornisce `invoice_type`; il percorso dipende dal formato. Un’anteprima visualizzata non dimostra il tipo di documento memorizzato. Per i codici 381/261, gli script successivi e le misure di sicurezza per la rielaborazione vedi la [guida alla diagnosi della classificazione](../credit-note-recognized-as-invoice.md).
