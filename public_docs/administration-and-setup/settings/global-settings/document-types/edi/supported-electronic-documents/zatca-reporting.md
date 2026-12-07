---
description: Supporto documenti elettronici ZATCA REPORTING in DocBits
---

# 🇸🇦 ZATCA REPORTING

{% hint style="info" %}
ZATCA è l’autorità fiscale dell’Arabia Saudita (Zakat, Tax and Customs Authority). DocBits legge, mostra in anteprima e mappa i file XML ZATCA UBL 2.1. Non firma le fatture, non le sottopone a clearance presso ZATCA e non le segnala a ZATCA: questi passaggi restano a carico del sistema dell’emittente. Per le quattro etichette ZATCA e per la verifica della configurazione consulta la guida del paese: [Arabia Saudita](saudi-arabia.md).
{% endhint %}

| Proprietà             | Valore                                |
| --------------------- | ------------------------------------- |
| **Paese / Regione**   | Arabia Saudita                        |
| **Tipi di documento** | Fattura segnalata                     |
| **Formato**           | UBL 2.1 XML                           |
| **Standard**          | ZATCA Reporting (integrazione Fase 2) |

ZATCA Reporting è l’etichetta per le fatture gestite nel processo della Fase 2 (integrazione), in cui le fatture vengono trasmesse alla piattaforma ZATCA. «Fattura segnalata» descrive lo stato di elaborazione di una fattura, non un tipo di fattura separato.

## In che cosa differisce dalle altre varianti

* Le fatture semplificate (business-to-consumer, vedi [ZATCA SIMPLIFIED](zatca-simplified.md)) vengono segnalate a ZATCA dopo l’emissione, entro 24 ore.
* Le fatture standard (business-to-business, vedi [ZATCA TAX INVOICE](zatca-tax-invoice.md)) vengono sottoposte a clearance tramite la piattaforma ZATCA prima di essere condivise con l’acquirente.

DocBits legge l’XML di una fattura segnalata ed estrae i relativi campi. DocBits non verifica se una fattura sia stata effettivamente sottoposta a clearance o segnalata.

## Stato del supporto

| Componente | Stato |
| --- | --- |
| Anteprima | ✅ Supportato |
| Estrazione campi | ✅ Supportato |
| Trasformazione | ✅ Supportato |

## Anteprima predefinita

<figure><img src="../../../../../../.gitbook/assets/zatca-reporting-preview.png" alt="Anteprima di una fattura ZATCA Reporting in DocBits"><figcaption><p>Anteprima DocBits predefinita per una fattura saudita ZATCA Reporting</p></figcaption></figure>

## Correlati

* [ZATCA FATOORAH](zatca-fatoorah.md)
* [ZATCA SIMPLIFIED](zatca-simplified.md)
* [ZATCA TAX INVOICE](zatca-tax-invoice.md)
* [Guida paese Arabia Saudita](saudi-arabia.md)
* [Documenti elettronici supportati](./)
