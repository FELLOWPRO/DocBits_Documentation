# Dettagli dell’ordine di acquisto

È arrivata tutta la merce ordinata? Confronta la quantità ordinata con quella ricevuta per ogni riga. Se trovi una differenza, verifica i dati nell’anteprima del documento originale.

## Aprire un ordine

1. Apri la dashboard degli ordini di acquisto dal menu principale.
2. Cerca il numero dell’ordine oppure restringi l’elenco con i filtri.
3. Nella riga che ti interessa, seleziona il comando per visualizzare l’ordine. Cerca l’icona a forma di occhio o la colonna delle azioni.

Prima di esaminare le righe, controlla il numero dell’ordine nel titolo.

<figure><img src="../../.gitbook/assets/purchase-order-detail-it.png" alt="Dettagli dell’ordine in italiano con otto campi e le colonne delle quantità e dei prezzi"><figcaption><p>In alto trovi i dati dell’ordine, sotto le intestazioni delle righe. I valori sono oscurati. Le singole righe e il documento originale sono fuori dall’inquadratura.</p></figcaption></figure>

## Dati dell’ordine

| Campo | Significato |
| --- | --- |
| **Stato dell'ordine** | Stato di elaborazione, per esempio OPEN per un ordine aperto. |
| **Numero dell'ordine di acquisto** | Numero che identifica l’ordine. |
| **Data dell'ordine** | Giorno in cui è stato effettuato l’ordine. |
| **Data di consegna richiesta** | Data indicata nell’ordine per la consegna della merce. |
| **Importo totale** | Valore dell’intero ordine. |
| **Nome del destinatario della spedizione** | Chi riceve la merce. |
| **Magazzino** | Magazzino per il quale è stata ordinata la merce. |
| **Geocodice** | Codice che identifica la posizione del magazzino. |

## Verificare le righe

Ogni riga corrisponde a una voce dell’ordine. Un segno di spunta verde accanto alla quantità ricevuta indica che è arrivata tutta la quantità ordinata per quella riga.

| Colonna | Significato |
| --- | --- |
| **Stato** | Stato della riga, per esempio OPEN. |
| **Numero di riga** | Numero della riga nell’ordine. |
| **Articolo ID** | Codice interno dell’articolo. |
| **ID articolo fornitore** | Codice assegnato all’articolo dal fornitore. |
| **Descrizione** | Nome del prodotto o del servizio. |
| **Quantità** | Numero di unità ordinate. |
| **Quantità ricevuta** | Numero di unità già ricevute. |
| **Prezzo unitario** | Prezzo di una singola unità. |
| **Importo totale** | Valore della riga. |

### Spese per riga

Se a una riga è attribuita una parte delle spese di trasporto o di gestione, nella prima colonna compare l’icona delle spese. Selezionala per mostrare o nascondere la tabella con l’ID della spesa, l’importo, il tipo e il numero dell’ordine associato. Se la riga non ha spese, l’icona non compare.

DocBits estrae le spese dal documento dell’ordine. Per confrontarle con la fattura, consulta [Strumenti di confronto degli ordini](purchase-order-matching/purchase-order-matching-tools.md) e [Confrontare le spese totali](../../administration-and-setup/workflow/cards-overview/and/compare-with-purchase-order/compare-total-charges.md).

## Anteprima del documento

Confronta i dati acquisiti con l’anteprima PDF dell’ordine originale. Se non vedi l’anteprima accanto ai dati dell’ordine, scorri sotto le righe.

## Ordine non trovato

Se il numero nell’indirizzo non corrisponde a un ordine della tua organizzazione, DocBits segnala che non ha trovato dati. Torna alla [dashboard degli ordini di acquisto](purchase-order-dashboard.md) e apri l’ordine dall’elenco.

## Altre guide

- [Dashboard degli ordini di acquisto](purchase-order-dashboard.md) per cercare e filtrare gli ordini
- [Confronto degli ordini](purchase-order-matching/README.md) per verificare una fattura rispetto a un ordine
