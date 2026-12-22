# Mappa dei Numeri di Articolo Fornitore - Documentazione Amministrativa

## Panoramica

La **Mappa dei Numeri di Articolo Fornitore** (**Supplier Item Number Map**) è una tabella delle assegnazioni tra i tuoi numeri di articolo interni e i numeri di articolo che un fornitore usa per lo stesso prodotto. DocBits usa queste assegnazioni durante l'abbinamento degli ordini di acquisto, così che una riga di fattura con il numero di articolo del fornitore possa essere abbinata alla riga dell'ordine di acquisto che riporta il tuo numero di articolo. Come amministratore puoi controllare la tabella ed eliminare le assegnazioni errate.

## Dove trovarla

Vai su **Impostazioni → Elaborazione documenti → Tipi di documento**, seleziona l'icona a ingranaggio (**Altre impostazioni**) sulla scheda del tipo di documento e scorri fino alla scheda **Mappa dei Numeri di Articolo Fornitore** alla fine della pagina, sotto le impostazioni dell'ordine di acquisto.

<figure><img src="../../../../../../.gitbook/assets/doc-type-settings-po-supplier-item-map-it.png" alt="La tabella Supplier Item Number Map"><figcaption><p>La Mappa dei Numeri di Articolo Fornitore nelle impostazioni del tipo di documento.</p></figcaption></figure>

## La tabella

| Colonna | Significato |
| --- | --- |
| **ID Fornitore** | Identificatore del fornitore. |
| **Numero di Articolo** | Il tuo numero di articolo interno. |
| **Numero di Articolo Fornitore** | Il numero di articolo che il fornitore usa per lo stesso prodotto. |
| **Azione** | Elimina l'assegnazione (icona del cestino). |

Usa il campo di ricerca sopra la tabella (**Cerca per colonna**) per trovare una voce in base all'ID fornitore, al numero di articolo o al numero di articolo del fornitore.

## Eliminare un'assegnazione errata

1. Trova la voce con il campo di ricerca.
2. Fai clic sull'icona del cestino nella colonna **Azione**.
3. Conferma la richiesta.

La tabella non può essere modificata direttamente. Elimina un'assegnazione quando è errata, perché un'assegnazione sbagliata può portare ad abbinare le righe all'articolo sbagliato. Controlla la tabella dopo che un fornitore ha cambiato la propria numerazione degli articoli.

{% hint style="warning" %}
L'eliminazione di una voce non può essere annullata da questa tabella. Controlla l'ID fornitore e i due numeri di articolo prima di confermare.
{% endhint %}

**Guide correlate** · [Regole di Corrispondenza degli Ordini di Acquisto](purchase-order-matching-rules.md) · [definire riferimento delle tolleranze e confronto PO](../../../../../workflow/workflow-learning-path/tolerances-and-po.md)
