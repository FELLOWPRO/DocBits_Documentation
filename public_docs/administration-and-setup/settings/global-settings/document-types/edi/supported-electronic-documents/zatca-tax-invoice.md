---
description: Supporto documenti elettronici ZATCA TAX INVOICE in DocBits
---

# 🇸🇦 ZATCA TAX INVOICE

{% hint style="info" %}
ZATCA è l’autorità fiscale dell’Arabia Saudita (Zakat, Tax and Customs Authority). DocBits legge, mostra in anteprima e mappa i file XML ZATCA UBL 2.1. Non firma le fatture, non le sottopone a clearance presso ZATCA e non le segnala a ZATCA: questi passaggi restano a carico del sistema dell’emittente. Per le quattro etichette ZATCA e per la verifica della configurazione consulta la guida del paese: [Arabia Saudita](saudi-arabia.md).
{% endhint %}

| Proprietà             | Valore                     |
| --------------------- | -------------------------- |
| **Paese / Regione**   | Arabia Saudita             |
| **Tipi di documento** | Fattura fiscale standard   |
| **Formato**           | UBL 2.1 XML                |
| **Standard**          | ZATCA Standard Tax Invoice |

ZATCA Tax Invoice è la fattura fiscale standard business-to-business (B2B) nel sistema saudita di fatturazione elettronica. Richiede l’identificazione completa di acquirente e venditore (inclusi i numeri di partita IVA) e righe dettagliate con i calcoli dell’IVA. L’emittente deve sottoporla a clearance tramite la piattaforma ZATCA prima di condividerla con l’acquirente.

Le fatture semplificate business-to-consumer utilizzano invece [ZATCA SIMPLIFIED](zatca-simplified.md).

## Stato del supporto

| Componente | Stato |
| --- | --- |
| Anteprima | ✅ Supportato |
| Estrazione campi | ✅ Supportato |
| Trasformazione | ✅ Supportato |

## Correlati

* [ZATCA FATOORAH](zatca-fatoorah.md)
* [ZATCA REPORTING](zatca-reporting.md)
* [ZATCA SIMPLIFIED](zatca-simplified.md)
* [Guida paese Arabia Saudita](saudi-arabia.md)
* [Documenti elettronici supportati](./)
