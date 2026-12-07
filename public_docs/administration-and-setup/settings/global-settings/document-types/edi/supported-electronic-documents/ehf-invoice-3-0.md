---
description: "Supporto in DocBits per il documento elettronico EHF INVOICE 3.0"
---

# 🇳🇴 EHF INVOICE 3.0

{% hint style="info" %}
**Prima di fare affidamento su questo formato.** Scegliete la mappatura per il documento aziendale effettivo. Un ordine o un avviso di spedizione non è una fattura. Panoramica del paese: [Norvegia](norway.md).
{% endhint %}

| Proprietà | Valore |
| --- | --- |
| **Paese / Regione** | Norvegia |
| **Tipi di documento** | Fattura, nota di credito |
| **Formato** | UBL 2.1 XML |
| **Standard** | EHF Invoice 3.0 (basato su Peppol BIS Billing 3.0) |

EHF (Elektronisk Handelsformat) Invoice 3.0 è lo standard norvegese di fatturazione elettronica, mantenuto dall'Agenzia per la gestione pubblica e l'eGovernment (Difi). La versione 3.0 è allineata a Peppol BIS Billing 3.0, il che rende le fatture elettroniche norvegesi interoperabili nell'intera rete europea Peppol.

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

<figure><img src="../../../../../../.gitbook/assets/ehf-invoice-3-0-preview.png" alt="Anteprima di EHF Invoice 3.0 in DocBits"><figcaption><p>Anteprima predefinita di DocBits per una EHF Invoice 3.0 norvegese</p></figcaption></figure>

## Correlati

* [Documenti elettronici supportati](./)
* [Peppol BIS 3.0](peppol-bis-3-0.md)
