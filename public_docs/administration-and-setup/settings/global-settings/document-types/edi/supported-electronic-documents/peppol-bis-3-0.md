---
description: "Supporto documenti elettronici PEPPOL BIS 3.0 in DocBits"
---

# 🇪🇺 PEPPOL BIS 3.0

Usate questa pagina quando i fornitori inviano fatture come Peppol BIS Billing 3.0, il profilo europeo di fattura elettronica più diffuso. DocBits legge l’XML UBL e lo usa per l’anteprima e per i campi della fattura.

{% hint style="info" %}
La lettura di un file Peppol in DocBits non vi collega alla rete Peppol. La ricezione di file tramite un access point è un collegamento separato. Per la Germania vedere anche [XRechnung](../xrechnung/). Fatture, ordini, risposte agli ordini e avvisi di spedizione Peppol hanno voci separate.
{% endhint %}

| Proprietà | Valore |
| --- | --- |
| **Paese / Regione** | Unione europea / Internazionale |
| **Tipi di documento** | Fattura, nota di credito |
| **Formato** | UBL 2.1 XML |
| **Standard** | Peppol BIS Billing 3.0 |

Peppol BIS Billing 3.0 è il profilo europeo di fatturazione elettronica utilizzato in tutta la rete Peppol. Si basa su OASIS UBL 2.1 e implementa la norma europea EN 16931 per la fatturazione elettronica. Peppol consente lo scambio transfrontaliero di fatture B2B e B2G tramite Access Point certificati.

Esistono le seguenti voci Peppol:

| Etichetta esatta del formato | Tipo di documento |
| --- | --- |
| `PEPPOL BIS 3.0` | Fattura |
| `PEPPOL ORDER 3.0` | Ordine di acquisto |
| `PEPPOL ORDER RESPONSE 3.0` | Risposta all’ordine |
| `PEPPOL DESPATCH ADVICE 3.0` | Avviso di spedizione (bolla di consegna) |

## Come lo gestisce DocBits

DocBits dispone di una voce di formato dedicata a questo standard (etichetta esatta: `PEPPOL BIS 3.0`). Per le fatture sono disponibili classificazione, trasformazione, anteprima e percorsi di estrazione. I componenti di configurazione esatti sono elencati nella [guida Internazionale](international.md). Potete verificare o sostituire la mappatura in **Impostazioni → Elaborazione Documenti → Tipi di documento → E-Doc**; le impostazioni della vostra organizzazione hanno la precedenza su quelle predefinite.

## Limiti

* Note di credito: nell’elenco delle regole questo formato non ha una voce separata per le note di credito. Una trasformazione può classificare una nota di credito tramite la mappatura delle fatture: provate quindi una nota di credito rappresentativa prima di fare affidamento su di essa.
* Peppol BIS 3.0 è uno dei vari profili basati su UBL. Confrontate gli identificatori di personalizzazione e di profilo del file con le voci [OIOUBL 2.1](oioubl-2-1.md), [SI-UBL 2.0](si-ubl-2-0.md) e con la voce generica [UBL 2.1](ubl-2-1.md).

## Anteprima predefinita

<figure><img src="../../../../../../.gitbook/assets/peppol-bis-3-0-preview.png" alt="Anteprima fattura Peppol BIS 3.0 in DocBits"><figcaption><p>Anteprima DocBits predefinita per una fattura Peppol BIS 3.0</p></figcaption></figure>

## Correlati

* [Documenti elettronici supportati](./)
* [Guida Internazionale](international.md)
* [Peppol BIS Billing 3.0](../peppol-bis-billing-3.0/)
