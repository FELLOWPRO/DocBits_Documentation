# Mappature EDI

Le pagine delle mappature EDI sono tabelle di riferimento. Ogni riga indica un campo DocBits, l'elemento EDI (segmento e posizione, ad esempio `BIG02`) che di solito ne fornisce il valore e una breve descrizione. Le righe contrassegnate come «not mapped yet» non hanno un elemento di origine nel riferimento. Usa le tabelle quando prepari o verifichi la transformation e gli extraction paths per un tipo di documento EDI; per la configurazione dell'EDI vedi [Impostazioni EDI](../README.md).

Per trovare la gerarchia delle mappature nell'applicazione attuale:

1. Apri **Impostazioni → Tipi di Documento** e trova il tipo di documento che usi per il documento elettronico, ad esempio **Fattura**.
2. Nella parte inferiore della scheda **Fattura**, seleziona **E-Doc** per visualizzare le mappature per formato.
3. Trova **EDI** nell'elenco dei formati ed espandi il gruppo. La gerarchia illustrata contiene **STRUCTURE DESCRIPTOR**, **TRANSFORMATION**, **PREVIEW** ed **EXTRACTION PATHS**. Le colonne mostrano nome, stato, tipo, versione e data dell'ultima modifica di ogni parte.

<figure><img src="../../../../../../../.gitbook/assets/doc-type-invoice-0101-it.png" alt="Scheda «Fattura» con il collegamento «E-Doc» in basso" width="800"><figcaption><p>Per le mappature EDI, seleziona «E-Doc» nella scheda del tipo di documento interessato.</p></figcaption></figure>

<figure><img src="../../../../../../../.gitbook/assets/doc-type-edi-0101-it.png" alt="Gruppo EDI con descrizione della struttura, trasformazione, anteprima e percorsi di estrazione" width="800"><figcaption><p>La colonna «Stato» indica se l’organizzazione usa il file predefinito o una versione personalizzata.</p></figcaption></figure>

Apri la pagina del tipo di messaggio con cui lavori:

* [Mappatura EDI 810 (Fattura)](edi-810-invoice-mapping.md)
* [Mappatura EDI 850 (Ordine di Acquisto)](edi-850-purchase-order-mapping.md)
* [Mappatura EDI 855 (Conferma Ordine di Acquisto)](edi-855-purchase-order-acknowledgement-mapping.md)
* [Mappatura EDI 856 (Avviso di Spedizione Anticipata)](edi-856-advance-shipment-notice-mapping.md)

Le tabelle sono esemplificative. Verifica ogni mappatura con la guida all'implementazione del tuo partner e testa con un file rappresentativo prima di farvi affidamento.
