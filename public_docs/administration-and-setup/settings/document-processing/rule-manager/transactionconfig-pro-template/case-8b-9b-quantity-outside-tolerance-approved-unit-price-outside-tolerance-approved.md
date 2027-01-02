# Caso 8b, 9b: Quantità fuori tolleranza (approvata), prezzo unitario fuori tolleranza (approvato)

{% hint style="info" %}
Questo è un esempio illustrativo di una mappatura configurata, non un comportamento predefinito. I risultati effettivi dipendono dalle regole attive, dalla mappatura di esportazione e dalle decisioni di approvazione. Vedere la [panoramica](README.md).
{% endhint %}

## Scenario:

Sia la quantità sia il prezzo unitario sono fuori dall'intervallo di tolleranza, ma sono stati approvati.

## Azione:

La mappatura di esempio elabora la transazione utilizzando i valori della fattura sia per la quantità sia per il prezzo unitario, applicando le eventuali rettifiche o gli addebiti di riga necessari.

## Esempio:

* **Ordine di acquisto (PO):**
  * Quantità: 200 unità
  * Prezzo unitario: 25,00 USD per unitàà
  * Importo totale: 5.000,00 USD
* **Fattura ricevuta:**
  * Quantità: 220 unità — 10% sopra il valore del PO, fuori dalla tolleranza configurata di ±5%; approvata.
  * Prezzo unitario: 27,00 USD per unitàà — 8% sopra il valore del PO, fuori dalla tolleranza configurata di ±2%; approvato.
  * Importo totale: 5.940,00 USD
* **Livelli di tolleranza:**
  * Tolleranza della quantità: ±5%
  * Tolleranza del prezzo unitario: ±2%

Poiché sia la quantità (220 unità) sia il prezzo unitario (27,00 USD) sono fuori dai limiti di tolleranza accettabili ma sono stati approvati, la mappatura di esempio esegue le operazioni seguenti:

1. **Accettare la quantità approvata:** la mappatura di esempio accetta la quantità fatturata di 220 unità, perché è stata approvata nonostante sia fuori dall'intervallo di tolleranza.
2. **Accettare il prezzo unitario approvato:** la mappatura di esempio accetta il prezzo unitario fatturato di 27,00 USD per unitàà, perché è stato approvato nonostante sia fuori dall'intervallo di tolleranza.
3. **Calcolare l'importo totale:** la mappatura di esempio calcola l'importo totale in base ai valori approvati della fattura:
   * **Importo totale = Quantità × Prezzo unitario**
   * **Importo totale = 220 unità × 27,00 USD per unitàà = 5.940,00 USD**
4. **Applicare le rettifiche o gli addebiti di riga necessari:** se applicabile, la mappatura di esempio può applicare ulteriori addebiti di riga o rettifiche in base alle policy dell'organizzazione per la gestione degli scostamenti approvati.
5. **Elaborare la fattura:** la mappatura di esempio elabora la fattura utilizzando i valori approvati sia per la quantità sia per il prezzo unitario e finalizza la transazione all'importo totale di 5.940,00 USD.
