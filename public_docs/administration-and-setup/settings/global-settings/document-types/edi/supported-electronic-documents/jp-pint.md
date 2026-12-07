---
description: "Supporto per documenti elettronici JP PINT in DocBits"
---

# 🇯🇵 JP PINT

{% hint style="info" %}
**Prima di fare affidamento su questo formato.** La fatturazione da parte del cliente è una variante del processo aziendale, non una scelta di lingua. Verificate l’identificatore di personalizzazione e la variante configurata. Panoramica del paese: [Giappone](japan.md).
{% endhint %}

| Proprietà | Valore |
| --- | --- |
| **Paese / Regione** | Giappone |
| **Tipi di documento** | Fattura |
| **Formato** | UBL 2.1 XML |
| **Standard** | JP PINT (Peppol International Model for Japan) |

JP PINT è l'implementazione giapponese del modello di fattura Peppol International (PINT). Adatta lo standard Peppol globale alle esigenze commerciali giapponesi, incluso il supporto per il sistema delle fatture qualificate (適格請求書) introdotto con la revisione della legge sull'imposta sui consumi.

## Autofatturazione

DocBits dispone anche di una voce **JP PINT Self-Billing** per la variante di autofatturazione. Nell’autofatturazione la fattura viene emessa dall’acquirente per conto del fornitore, come consentito a condizioni specifiche dalla normativa fiscale giapponese. Segue la stessa struttura JP PINT con i ruoli delle parti invertiti e in DocBits viene mostrata come fattura di autofatturazione (Self-Billed Invoice). L’autofatturazione è una variante del processo aziendale, non una scelta di lingua: verificate l’identificatore di personalizzazione nel file per capire quale variante si applica.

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

<figure><img src="../../../../../../.gitbook/assets/jp-pint-preview.png" alt="Anteprima di una fattura JP PINT in DocBits"><figcaption><p>Anteprima predefinita DocBits per una fattura JP PINT del Giappone</p></figcaption></figure>

## Correlati

* [Giappone](japan.md)
* [Documenti elettronici supportati](./)
