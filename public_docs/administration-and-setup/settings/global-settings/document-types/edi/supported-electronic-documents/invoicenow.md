---
description: "Supporto per documenti elettronici INVOICENOW in DocBits"
---

# 🇸🇬 INVOICENOW

{% hint style="info" %}
**Prima di fare affidamento su questo formato.** Verificate gli identificatori del profilo di Singapore. Un profilo nazionale e Peppol BIS generico possono condividere la sintassi UBL senza condividere tutte le regole aziendali. Panoramica del paese: [Singapore](singapore.md).
{% endhint %}

| Proprietà | Valore |
| --- | --- |
| **Paese / Regione** | Singapore |
| **Tipi di documento** | Fattura, nota di credito |
| **Formato** | UBL 2.1 XML (Peppol) |
| **Standard** | InvoiceNow (IMDA) |

InvoiceNow è l'iniziativa nazionale di Singapore per la fatturazione elettronica, basata sulla rete Peppol e guidata dall'IMDA (Infocomm Media Development Authority). Consente alle aziende di scambiare fatture elettroniche strutturate tramite i Peppol Access Point utilizzando il formato UBL 2.1.

## InvoiceNow SG

DocBits dispone anche di una voce **InvoiceNow SG**. È la localizzazione specifica per Singapore dello standard Peppol BIS Billing: estende il modello Peppol di base con regole di business specifiche di Singapore, la gestione dell’imposta GST e i requisiti di identificazione tramite UEN (Unique Entity Number). Entrambe le voci usano XML UBL 2.1, la stessa anteprima e lo stesso insieme di componenti, per cui sono descritte in questa pagina. Verificate gli identificatori del profilo di Singapore nel file per capire quale voce si applica.

## Dove trovarlo

Aprite **Impostazioni → Elaborazione Documenti → Tipi di documento**, selezionate il tipo di documento e aprite **E-Doc**. Qui vedete i tre passaggi che DocBits esegue per questo formato (Trasformazione, Percorsi di estrazione, Anteprima). Vedere [Documenti elettronici e configurazione EDI](../README.md).

## Cosa offre DocBits

| Componente           | Stato         |
| -------------------- | ------------- |
| Anteprima            | ✅ Supportato |
| Estrazione dei campi | ✅ Supportato |
| Trasformazione       | ✅ Supportato |

Questi sono i passaggi che DocBits offre per questo formato. Non certificano una firma digitale né l’accettazione da parte di un’autorità fiscale o di una rete. Prima della messa in produzione, provate file rappresentativi dei vostri partner commerciali.

## Anteprima predefinita

<figure><img src="../../../../../../.gitbook/assets/invoicenow-preview.png" alt="Anteprima di una fattura InvoiceNow in DocBits"><figcaption><p>Anteprima predefinita DocBits per una fattura InvoiceNow di Singapore</p></figcaption></figure>

## Correlati

* [Singapore](singapore.md)
* [Peppol BIS 3.0](peppol-bis-3-0.md)
* [Documenti elettronici supportati](./)
