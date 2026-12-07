---
description: "Le voci internazionali comprendono Peppol BIS 3.0, UBL 2.1, CII puro, EDI, INVOIC02, cXML, OCI, BOD e SPS Commerce RSX 7.7.4."
---

# Internazionale

Questa pagina elenca i formati di documento elettronico che DocBits ha configurato per questa voce (Internazionale), le etichette esatte dei formati da cercare nelle Impostazioni e i componenti di configurazione disponibili per ciascuno. Come verificare e provare un formato è descritto nella [panoramica](README.md#verificare-un-formato-nellorganizzazione).

[Tutti i paesi e ambito del supporto](README.md)

## Video esplicativo del paese

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_international/v2/it.mp4" %}

[Sottotitoli (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_international/v2/it.vtt)

## Varianti e limiti delle versioni

Le voci internazionali comprendono Peppol BIS 3.0, UBL 2.1, CII puro, EDI, INVOIC02, cXML, OCI, BOD e SPS Commerce RSX 7.7.4.

**Sintassi:** UBL / CII / EDI / cXML

Le mappature per fatture, ordini, risposte e avvisi di spedizione sono distinte. L’elaborazione dei file non fornisce, di per sé, un punto di accesso Peppol o la connettività con i partner commerciali.

Le tabelle riflettono una verifica della configurazione di ottobre 2026. Elencano le regole e i componenti di configurazione disponibili, senza certificare ogni file, requisito legale o distribuzione in produzione. Vedere [come leggere la matrice dei componenti](README.md#leggere-la-matrice-dei-componenti-nelle-pagine-dei-paesi).

## Che cosa sono le famiglie di formati

* **Peppol BIS 3.0 e le altre voci Peppol:** documenti delle specifiche commerciali Peppol (fattura, ordine, risposta all’ordine, avviso di spedizione), basati su XML UBL.
* **UBL 2.1 e CII puro:** due sintassi XML per fatture e note di credito elettroniche. Le voci CII pure sono elencate per pubblicazione (da D16B a D24B) e per varianti UE ed extra-UE.
* **EDI e INVOIC02:** messaggi classici in stile EDI per ordini di acquisto, conferme d’ordine e fatture.
* **cXML e OCI:** formati di ordine di acquisto e di conferma d’ordine usati dai cataloghi di approvvigionamento e punch-out.
* **BOD:** Business Object Documents (ordine di acquisto). La voce denominata `BOD` ha solo la classificazione; `PURCHASE ORDER BOD` ha tutti i componenti.
* **SPS Commerce RSX 7.7.4:** un formato XML per partner commerciali; i tipi di documento sono indicati nella matrice.

## Matrice delle regole e dei componenti esaminati

| Etichetta esatta del formato | Tipo di documento | Componenti disponibili (C / T / P / E) |
| --- | --- | --- |
| `BOD` | `PURCHASE_ORDER` | C / — / — / — |
| `CXML ORDER CONFIRMATION` | `ORDER_CONFIRMATION` | C / T / P / E |
| `CXML PURCHASE ORDER` | `PURCHASE_ORDER` | C / T / P / E |
| `EDI` | `PURCHASE_ORDER` | C / T / P / E |
| `EDI` | `ORDER_CONFIRMATION` | C / T / P / E |
| `EDI` | `INVOICE` | C / T / P / E |
| `INVOIC02` | `INVOICE` | C / T / P / E |
| `OCI CATALOG ORDER` | `PURCHASE_ORDER` | C / T / P / E |
| `PEPPOL BIS 3.0` | `INVOICE` | C / T / P / E |
| `PEPPOL DESPATCH ADVICE 3.0` | `DELIVERY_NOTE` | C / T / P / E |
| `PEPPOL ORDER 3.0` | `PURCHASE_ORDER` | C / T / P / E |
| `PEPPOL ORDER RESPONSE 3.0` | `ORDER_CONFIRMATION` | C / T / P / E |
| `PURCHASE ORDER BOD` | `PURCHASE_ORDER` | C / T / P / E |
| `PURE CII D16B EU` | `INVOICE` | C / T / P / E |
| `PURE CII D16B EU CREDITNOTE` | `CREDIT_NOTE` | C / T / P / E |
| `PURE CII D16B NON-EU` | `INVOICE` | C / T / P / E |
| `PURE CII D16B NON-EU CREDITNOTE` | `CREDIT_NOTE` | C / T / P / E |
| `PURE CII D22B EU` | `INVOICE` | C / T / P / E |
| `PURE CII D22B EU CREDITNOTE` | `CREDIT_NOTE` | C / T / P / E |
| `PURE CII D22B NON-EU` | `INVOICE` | C / T / P / E |
| `PURE CII D22B NON-EU CREDITNOTE` | `CREDIT_NOTE` | C / T / P / E |
| `PURE CII D23B EU` | `INVOICE` | C / T / P / E |
| `PURE CII D23B EU CREDITNOTE` | `CREDIT_NOTE` | C / T / P / E |
| `PURE CII D23B NON-EU` | `INVOICE` | C / T / P / E |
| `PURE CII D23B NON-EU CREDITNOTE` | `CREDIT_NOTE` | C / T / P / E |
| `PURE CII D24B EU` | `INVOICE` | C / T / P / E |
| `PURE CII D24B EU CREDITNOTE` | `CREDIT_NOTE` | C / T / P / E |
| `PURE CII D24B NON-EU` | `INVOICE` | C / T / P / E |
| `PURE CII D24B NON-EU CREDITNOTE` | `CREDIT_NOTE` | C / T / P / E |
| `PURE CII V1 EU` | `INVOICE` | C / T / P / E |
| `PURE CII V1 EU CREDITNOTE` | `CREDIT_NOTE` | C / T / P / E |
| `PURE CII V1 NON-EU` | `INVOICE` | C / T / P / E |
| `PURE CII V1 NON-EU CREDITNOTE` | `CREDIT_NOTE` | C / T / P / E |
| `SPS COMMERCE RSX 7.7.4` | `PURCHASE_ORDER_ACKNOWLEDGMENT` | C / T / P / E |
| `SPS COMMERCE RSX 7.7.4` | `ADVANCE_SHIP_NOTICE` | C / T / P / E |
| `SPS COMMERCE RSX 7.7.4` | `PURCHASE_ORDER` | C / T / P / E |
| `SPS COMMERCE RSX 7.7.4` | `INVOICE` | C / T / P / E |
| `SPS COMMERCE RSX 7.7.4` | `PURCHASE_ORDER_CHANGE` | C / T / P / E |
| `UBL 2.1` | `INVOICE` | C / T / P / E |
| `UBL 2.1 CREDITNOTE` | `CREDIT_NOTE` | C / T / P / E |
| `UBL 2.1 DESPATCH ADVICE` | `DELIVERY_NOTE` | C / T / P / E |
| `UBL 2.1 ORDER` | `PURCHASE_ORDER` | C / T / P / E |
| `UBL 2.1 ORDER RESPONSE` | `ORDER_CONFIRMATION` | C / T / P / E |

C = classificazione, T = Trasformazione, P = Anteprima, E = Percorsi di estrazione. Un trattino indica che per questo formato e questo tipo di documento non è stato rilevato alcun componente dedicato. Dettagli: [leggere la matrice dei componenti](README.md#leggere-la-matrice-dei-componenti-nelle-pagine-dei-paesi).

## Trovare la mappatura in DocBits

<figure><img src="../../../../../../.gitbook/assets/edocs-support-international-it.png" alt="Elenco E-Doc nelle Impostazioni con UBL 2.1 e i relativi componenti di configurazione"><figcaption><p>Il formato rappresentativo nell’elenco E-Doc con i relativi componenti di configurazione. Le altre versioni sono elencate nella matrice.</p></figcaption></figure>

## Provare prima della messa in produzione

Provate un file sorgente rappresentativo prima di fare affidamento su un formato, come descritto in [Verificare un formato nell’organizzazione](README.md#verificare-un-formato-nellorganizzazione) e in [Verifiche di accettazione](README.md#verifiche-di-accettazione).

## Riferimento al formato correlato

* [INVOIC02](invoic02.md)
* [🇪🇺 PEPPOL BIS 3.0](peppol-bis-3-0.md)
* [SPS COMMERCE RSX 7.7.4](sps-commerce-rsx-7-7-4.md)
* [UBL 2.1](ubl-2-1.md)
