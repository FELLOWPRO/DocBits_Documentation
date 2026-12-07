# Quantità esportata nell'unità di misura base

L'interruttore **Export quantity in base unit of measure** si trova nella sezione **Purchase Order** dei **More Settings** di un tipo di documento. Modifica la quantità e il prezzo unitario che l'esportazione verso Infor ERP / SAP scrive per le righe di ordine abbinate.

Aprilo in **Impostazioni → Elaborazione documenti → Tipi di documento**, seleziona l'icona a ingranaggio (**More Settings**) sulla scheda del tipo di documento ed espandi **Purchase Order**.

## Cosa fa l'interruttore

* **Off:** DocBits esporta la quantità e il prezzo unitario nell'unità della fattura.
* **On:** DocBits converte la quantità e il prezzo unitario di ogni riga dell'ordine di acquisto abbinata nell'unità di misura base di quella riga, usando il relativo fattore di conversione, e scrive il codice dell'unità base invece del codice dell'unità fatturata.

Ad esempio, se la riga dell'ordine di acquisto è ordinata in un'unità di base «pezzi» con un fattore di conversione di 12 per l'unità *cartone*, una riga di fattura di 2 cartoni viene esportata come 24 pezzi e il prezzo unitario viene convertito nel prezzo per pezzo. Una riga senza fattore di conversione viene esportata invariata, quindi un fattore mancante non blocca l'esportazione.

{% hint style="info" %}
La conversione vale solo per l'esportazione verso Infor ERP / SAP. Gli altri destinatari dell'esportazione mantengono l'unità fatturata.
{% endhint %}

## Quando usarlo

Attiva l'interruttore quando l'istanza Infor ERP / SAP si aspetta quantità d'ordine nell'unità di misura base. La conversione usa il fattore memorizzato sulla riga d'ordine, non un fattore che DocBits calcola dall'anagrafica articoli.

Le impostazioni possono influire sui documenti in uso. Verifica il risultato con un documento di prova prima di salvare la modifica in produzione. L'interruttore cambia i valori esportati; non cambia il modo in cui vengono abbinate le righe di fattura e d'ordine.

## Pagine correlate

* [Ordine di acquisto](README.md)
* [Esporta righe di PO non corrispondenti](export-not-matched-po-lines.md)
* [Esportazione alternativa](alternate-export.md)

