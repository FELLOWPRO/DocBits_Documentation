# Ordine di acquisto

Nella sezione **Ordine di acquisto** puoi definire per ogni tipo di documento come DocBits lo abbina agli ordini di acquisto.

Per trovare, ad esempio, le impostazioni di una fattura:

1. Apri **Impostazioni → Tipi di Documento**.
2. Nella scheda **Fattura**, seleziona l’ingranaggio **Altre impostazioni** in alto a destra.
3. Espandi **Ordine di acquisto** per controllare le opzioni di abbinamento e convalida.

<figure><img src="../../../../../../.gitbook/assets/doc-type-invoice-0101-it.png" alt="Scheda «Fattura» con l’ingranaggio «Altre impostazioni» in alto a destra" width="800"><figcaption><p>L’ingranaggio apre le impostazioni del tipo di documento.</p></figcaption></figure>

<figure><img src="../../../../../../.gitbook/assets/doc-type-po-0101-it.png" alt="Sezione «Ordine di acquisto» chiusa con il sottotitolo «Corrispondenza e convalida degli ordini di acquisto»" width="800"><figcaption><p>Seleziona «Ordine di acquisto» per vedere le opzioni di abbinamento.</p></figcaption></figure>

Inizia con le regole di abbinamento e le tolleranze, poi regola il comportamento di abbinamento ed esportazione:

* [Regole di Corrispondenza degli Ordini di Acquisto](purchase-order-matching-rules.md) e [Impostazioni di tolleranza per gli ordini di acquisto / Ulteriore tolleranza per gli ordini di acqui](purchase-order-tolerance-settings-additional-purchase-order-tolerance.md) definiscono come vengono confrontate le righe di fattura e di ordine.
* [Opzioni di Auto Match & Export](auto-match-and-export-options.md), [Esporta righe di PO non corrispondenti](export-not-matched-po-lines.md) e [Esportazione alternativa](alternate-export.md) descrivono cosa succede dopo un abbinamento.
* [Quantità esportata nell'unità di misura base](export-quantity-in-base-unit-of-measure.md) converte la quantità e il prezzo unitario esportati nell'unità di misura base, per l'esportazione verso Infor ERP / SAP.
* [Table PO dans le Constructeur de Mise en Page](po-table-in-layout-builder.md), [Stato della riga dell'ordine d'acquisto consumato](consumed-po-line-status.md) e [Calcolare il prezzo unitario del PO](calculate-po-unit-price.md) cambiano ciò che gli utenti vedono nella vista di abbinamento.
* [Controllo automatico degli aggiornamenti PO](auto-check-for-po-updates.md), [Stati di disabilitazione dell'OP](purchase-order-disable-statuses.md) e [Aggiornare lo stato dell'ordine di acquisto del documento](update-document-purchase-order-status.md) controllano come vengono mantenuti aggiornati i dati e gli stati dell'ordine di acquisto.
* [Mappa dei Numeri di Articolo Fornitore - Documentazione Amministrativa](supplier-item-number-map-admin-documentation.md) e la pagina generale [Ordine di acquisto](purchase-order.md) forniscono ulteriore contesto.

Le impostazioni possono influire sui documenti in produzione. Verifica le modifiche con un documento di prova prima di salvarle in produzione.

Questa panoramica mostra dove trovare le impostazioni. Non verifica un abbinamento PO né un'esportazione completati.
