---
description: Supporto documenti elettronici UBL 2.1 in DocBits
---

# UBL 2.1

Usa questa pagina per file UBL 2.1 generici che non appartengono a uno standard specifico di un paese. DocBits legge l’XML UBL e lo utilizza per l’anteprima e per i campi del documento.

{% hint style="info" %}
UBL 2.1 è una sintassi, non un profilo nazionale. Se il tuo file riporta l’identificativo di un profilo nazionale o Peppol, usa la voce corrispondente, ad esempio [Peppol BIS 3.0](peppol-bis-3-0.md), [OIOUBL 2.1](oioubl-2-1.md) o [SI-UBL 2.0](si-ubl-2-0.md). La lettura di un file non ti collega alla rete Peppol; un access point è una connessione separata.
{% endhint %}

| Proprietà             | Valore                                                 |
| --------------------- | ------------------------------------------------------ |
| **Paese / Regione**   | Internazionale                                         |
| **Tipi di documento** | Fattura, Nota di credito, Ordine, Avviso di spedizione |
| **Formato**           | UBL 2.1 XML                                            |
| **Standard**          | OASIS UBL 2.1 (Universal Business Language)            |

UBL 2.1 (Universal Business Language) è lo standard aperto OASIS per i documenti commerciali. Costituisce la base di molti standard nazionali di fatturazione elettronica, tra cui Peppol BIS, XRechnung (variante UBL), OIOUBL e SI-UBL. DocBits elabora le fatture UBL 2.1 generiche che non corrispondono a nessuno standard specifico di un paese.

Per UBL 2.1 esistono le seguenti voci:

| Etichetta esatta del formato | Tipo di documento |
| --- | --- |
| `UBL 2.1` | Fattura |
| `UBL 2.1 CREDITNOTE` | Nota di credito |
| `UBL 2.1 ORDER` | Ordine di acquisto |
| `UBL 2.1 ORDER RESPONSE` | Risposta all’ordine |
| `UBL 2.1 DESPATCH ADVICE` | Avviso di spedizione (documento di trasporto) |

## Come DocBits gestisce il formato

DocBits dispone di una voce di formato dedicata per questo standard (etichetta esatta: `UBL 2.1`). Esistono voci separate per ogni tipo di documento UBL (vedi la tabella sopra). La [guida internazionale](international.md) elenca i componenti di configurazione esatti. Puoi verificare o sostituire la mappatura in **Impostazioni → Elaborazione dei documenti → Tipi di Documento → E-Doc**; le impostazioni della tua organizzazione hanno la precedenza su quelle predefinite.

## Anteprima predefinita

<figure><img src="../../../../../../.gitbook/assets/ubl-2-1-preview.png" alt="Anteprima fattura UBL 2.1 in DocBits"><figcaption><p>Anteprima DocBits predefinita per una fattura UBL 2.1</p></figcaption></figure>

## Correlati

* [Documenti elettronici supportati](./)
* [Guida internazionale](international.md)
