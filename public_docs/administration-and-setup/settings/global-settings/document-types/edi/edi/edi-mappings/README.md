# Mappature EDI

Le pagine delle mappature EDI sono tabelle di riferimento. Ogni riga indica un campo DocBits, l'elemento EDI (segmento e posizione, ad esempio `BIG02`) che di solito ne fornisce il valore e una breve descrizione. Le righe contrassegnate come «not mapped yet» non hanno un elemento di origine nel riferimento. Usa le tabelle quando prepari o verifichi la transformation e gli extraction paths per un tipo di documento EDI; per la configurazione dell'EDI vedi [Impostazioni EDI](../README.md).

Per trovare la gerarchia delle mappature nell'applicazione attuale:

1. Apri **Impostazioni → Elaborazione dei documenti → Tipi di Documento** e trova il tipo di documento che usi per il documento elettronico, ad esempio **Fattura**.
2. Seleziona **E-Doc** nella scheda di quel tipo di documento. La vista successiva raggruppa le parti di mappatura disponibili per formato di documento elettronico.
3. Trova **EDI** nell'elenco dei formati ed espandi il gruppo. La gerarchia illustrata contiene **Structure Descriptor**, **Transformation**, **Preview** ed **Extraction Paths**. Le colonne mostrano nome, stato, tipo, versione e data dell'ultima modifica di ogni parte.

<figure><img src="../../../../../../../.gitbook/assets/dbdc226228-invoice-card-en-20261030.png" alt="Scheda del tipo di documento Invoice (interfaccia in inglese) con il collegamento E-Doc nel piè di pagina"><figcaption><em>Immagine · inglese</em> — Seleziona E-Doc nella scheda del tipo di documento interessato. Questo esempio usa Invoice.</figcaption></figure>

<figure><img src="../../../../../../../.gitbook/assets/dbdc228-edi-hierarchy-en-20261030.png" alt="Gruppo di mappatura EDI espanso con Structure Descriptor, Transformation, Preview ed Extraction Paths, con i tipi JSON e XSLT"><figcaption><em>Immagine · inglese</em> — Il gruppo EDI espanso. La colonna Status indica se un file è la versione Default o una versione Custom per la tua organizzazione.</figcaption></figure>

Apri la pagina del tipo di messaggio con cui lavori:

* [Mappatura EDI 810 (Fattura)](edi-810-invoice-mapping.md)
* [Mappatura EDI 850 (Ordine di Acquisto)](edi-850-purchase-order-mapping.md)
* [Mappatura EDI 855 (Conferma Ordine di Acquisto)](edi-855-purchase-order-acknowledgement-mapping.md)
* [Mappatura EDI 856 (Avviso di Spedizione Anticipata)](edi-856-advance-shipment-notice-mapping.md)

Le tabelle sono esemplificative. Verifica ogni mappatura con la guida all'implementazione del tuo partner e testa con un file rappresentativo prima di farvi affidamento.
