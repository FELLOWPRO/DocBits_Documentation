---
description: Supporto documenti elettronici SPS COMMERCE RSX 7.7.4 in DocBits
---

# SPS COMMERCE RSX 7.7.4

Usa questa pagina quando i partner commerciali inviano transazioni del retail come file SPS Commerce RSX (Retail Standard XML). DocBits legge l’XML e lo utilizza per l’anteprima e per i campi del documento.

{% hint style="info" %}
SPS Commerce RSX è un formato XML per il retail, non un formato Peppol. L’elaborazione dei file non fornisce, di per sé, la connettività con i partner commerciali.
{% endhint %}

| Proprietà             | Valore                                             |
| --------------------- | -------------------------------------------------- |
| **Paese / Regione**   | Internazionale (principalmente Nord America)       |
| **Tipi di documento** | Fattura (810), Ordine di acquisto (850), ASN (856) |
| **Formato**           | XML                                                |
| **Standard**          | SPS Commerce RSX 7.7.4 (Retail Standard XML)       |

SPS Commerce RSX (Retail Standard XML) 7.7.4 è uno standard di traduzione da EDI a XML utilizzato nella catena di fornitura del retail. Fornisce rappresentazioni XML delle più comuni transazioni EDI, tra cui fatture (810), ordini di acquisto (850) e avvisi di spedizione anticipati (856).

## Come DocBits gestisce il formato

DocBits dispone di una voce di formato dedicata per questo standard (etichetta esatta: `SPS COMMERCE RSX 7.7.4`). Fattura, ordine di acquisto, avviso di spedizione anticipato, conferma d’ordine di acquisto e modifica d’ordine di acquisto hanno ciascuno una propria voce di regola con classificazione, transformation, preview ed extraction paths. La [guida internazionale](international.md) elenca i componenti di configurazione esatti. Puoi verificare o sostituire la mappatura in **Impostazioni → Elaborazione dei documenti → Tipi di Documento → E-Doc**; le impostazioni della tua organizzazione hanno la precedenza su quelle predefinite.

## Correlati

* [Documenti elettronici supportati](./)
* [Guida internazionale](international.md)
