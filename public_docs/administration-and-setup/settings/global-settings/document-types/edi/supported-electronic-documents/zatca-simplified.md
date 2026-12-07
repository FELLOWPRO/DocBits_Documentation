---
description: Supporto documenti elettronici ZATCA SIMPLIFIED in DocBits
---

# 🇸🇦 ZATCA SIMPLIFIED

{% hint style="info" %}
ZATCA è l’autorità fiscale dell’Arabia Saudita (Zakat, Tax and Customs Authority). DocBits legge, mostra in anteprima e mappa i file XML ZATCA UBL 2.1. Non firma le fatture, non le sottopone a clearance presso ZATCA e non le segnala a ZATCA: questi passaggi restano a carico del sistema dell’emittente. Per le quattro etichette ZATCA e per la verifica della configurazione consulta la guida del paese: [Arabia Saudita](saudi-arabia.md).
{% endhint %}

| Proprietà             | Valore                       |
| --------------------- | ---------------------------- |
| **Paese / Regione**   | Arabia Saudita               |
| **Tipi di documento** | Fattura fiscale semplificata |
| **Formato**           | UBL 2.1 XML                  |
| **Standard**          | ZATCA Simplified Tax Invoice |

ZATCA Simplified Tax Invoice viene utilizzata per le transazioni B2C in Arabia Saudita in cui l’importo totale (IVA inclusa) non supera 1.000 SAR. A differenza delle fatture fiscali standard, le fatture semplificate non richiedono l’identificazione dell’acquirente, ma devono includere un codice QR con le informazioni del venditore codificate in TLV, l’importo dell’IVA e il timestamp. Le fatture semplificate vengono segnalate a ZATCA dopo l’emissione, entro 24 ore; le fatture standard vengono sottoposte a clearance prima di essere condivise (vedi [ZATCA TAX INVOICE](zatca-tax-invoice.md)).

## Stato del supporto

| Componente | Stato |
| --- | --- |
| Anteprima | ✅ Supportato |
| Estrazione campi | ✅ Supportato |
| Trasformazione | ✅ Supportato |

## Anteprima predefinita

<figure><img src="../../../../../../.gitbook/assets/zatca-simplified-preview.png" alt="Anteprima di una fattura ZATCA Simplified in DocBits"><figcaption><p>Anteprima DocBits predefinita per una fattura saudita ZATCA Simplified</p></figcaption></figure>

## Correlati

* [ZATCA TAX INVOICE](zatca-tax-invoice.md)
* [ZATCA REPORTING](zatca-reporting.md)
* [Guida paese Arabia Saudita](saudi-arabia.md)
* [Documenti elettronici supportati](./)
