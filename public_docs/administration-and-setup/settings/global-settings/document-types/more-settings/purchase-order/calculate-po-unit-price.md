# Calcolare il prezzo unitario del PO

## **Panoramica**

Normalmente DocBits confronta il prezzo della fattura con il prezzo unitario fornito con l'ordine di acquisto. Con questa impostazione, DocBits calcola invece il prezzo unitario di ogni riga dell'ordine di acquisto a partire dall'importo netto e dalla quantità della riga. È utile quando il prezzo unitario nell'ordine di acquisto (in Infor ERP / SAP) differisce dal prezzo sulla fattura, ad esempio perché nell'ordine di acquisto lo sconto è applicato al prezzo unitario, mentre la fattura lo applica all'importo netto.

## **Passaggi di attivazione**

1.  Vai a **Impostazioni → Elaborazione documenti → Tipi di documento**.

2.  Seleziona il tipo di documento desiderato e fai clic su **More Settings**.

    <figure><img src="../../../../../../.gitbook/assets/prior-u044-it.png" alt="Accesso alle impostazioni aggiuntive del tipo di documento Fattura."><figcaption><p>Accesso alle impostazioni aggiuntive del tipo di documento Fattura.</p></figcaption></figure>
3.  Nella sezione **Purchase Order**, attiva l’opzione **Calculate PO Unit Price**.

    <figure><img src="../../../../../../.gitbook/assets/prior-u045-it.png" alt="Sezione Purchase Order di Altre impostazioni con l'opzione Calculate PO Unit Price"><figcaption><p>L'opzione <strong>Calculate PO Unit Price</strong> nella sezione Purchase Order.</p></figcaption></figure>

## Come viene calcolato il prezzo

Una volta attivata l'impostazione, il prezzo unitario di una riga dell'ordine di acquisto viene calcolato come:

**`Unit Price = Line Amount ÷ Quantity × Unit Price Per`**

dove l'**importo della riga** viene scelto così:

| La riga dell'ordine di acquisto contiene                                                      | Importo della riga utilizzato          |
| -------------------------------------------------------------------------------------------- | ------------------------------------ |
| un **importo netto** maggiore di 0 e non superiore al totale della riga   | l'importo netto                       |
| nessun importo netto, o un importo netto superiore al totale della riga                       | il **totale** della riga |
| nessun importo positivo, o nessuna quantità positiva                                         | non viene calcolato nulla, il prezzo PO rimane |

Perché l'importo netto viene considerato prima: l'ERP invia l'importo netto della riga e riporta **imposte e oneri aggiuntivi** nel totale della riga. Dividere un totale comprensivo di imposte per la quantità dà un prezzo unitario lordo, e ogni fattura prezzata al netto risulterebbe quindi come _prezzo unitario sottostimato_ anche se è corretta. L'esempio pratico qui sotto mostra la differenza.

Se l'importo netto è **superiore** al totale della riga, non può essere un importo netto: in quel caso viene usato il totale.

**Unit Price Per** è la quantità a cui si riferisce il prezzo, ad esempio 100 quando un prezzo è indicato per 100 pezzi. Un valore pari a 0 o vuoto vale 1.

{% hint style="info" %}
Il prezzo calcolato viene memorizzato insieme ai dati dell'ordine di acquisto nel documento, ed è **ricalcolato ogni volta che il documento viene abbinato** (Auto PO Match, abbinamento manuale, abbinamento al salvataggio). Un documento che è stato abbinato prima della modifica dell'impostazione acquisisce quindi il nuovo prezzo al suo prossimo abbinamento — non è necessario ricaricare l'ordine di acquisto.
{% endhint %}

## Esempio pratico

Una riga di ordine di acquisto con quantità 9, importo netto 879,84 e totale della riga 954,63 (imposta dell'8,5% inclusa), con Unit Price Per = 1:

| Base dell'importo | Calcolo | Prezzo unitario |
| --- | --- | --- |
| Importo netto della riga | 879,84 ÷ 9 × 1 | 97,76 |
| Totale con l'8,5% di imposta | 954,63 ÷ 9 × 1 | 106,07 |

Il confronto con una fattura prezzata al netto richiede in questo esempio il prezzo unitario netto di 97,76.

## Impostazioni correlate

* [Regole di abbinamento dell'ordine di acquisto](purchase-order-matching-rules.md) — le regole confrontano il prezzo unitario **effettivo**, che è questo prezzo calcolato quando l'impostazione è attiva.
* [Impostazioni di tolleranza dell'ordine di acquisto](purchase-order-tolerance-settings-additional-purchase-order-tolerance.md) — quanto può discostarsi il prezzo della fattura dal prezzo calcolato.
