---
description: Supporto documenti elettronici ZATCA FATOORAH in DocBits
---

# 🇸🇦 ZATCA FATOORAH

{% hint style="info" %}
ZATCA è l’autorità fiscale dell’Arabia Saudita (Zakat, Tax and Customs Authority). DocBits legge, mostra in anteprima e mappa i file XML ZATCA UBL 2.1. Non firma le fatture, non le sottopone a clearance presso ZATCA e non le segnala a ZATCA: questi passaggi restano a carico del sistema dell’emittente. Per le quattro etichette ZATCA e per la verifica della configurazione consulta la guida del paese: [Arabia Saudita](saudi-arabia.md).
{% endhint %}

| Proprietà             | Valore                                            |
| --------------------- | ------------------------------------------------- |
| **Paese / Regione**   | Arabia Saudita                                    |
| **Tipi di documento** | Fattura (Fatoorah)                                |
| **Formato**           | UBL 2.1 XML                                       |
| **Standard**          | ZATCA FATOORAH (Zakat, Tax and Customs Authority) |

«Fatoorah» è il nome della piattaforma e del programma di fatturazione elettronica di ZATCA in Arabia Saudita, non un tipo di fattura separato. La Fase 1 (generazione delle fatture elettroniche) è diventata obbligatoria a dicembre 2022; la Fase 2 (integrazione) richiede la segnalazione in tempo reale alla piattaforma ZATCA.

## Quando usare questa voce

Usa `ZATCA FATOORAH` per le fatture UBL 2.1 di fornitori sauditi che DocBits riconosce con questa etichetta. Il tipo di fattura di un file dipende dalla variante: usa [ZATCA TAX INVOICE](zatca-tax-invoice.md) per le fatture standard (business-to-business), [ZATCA SIMPLIFIED](zatca-simplified.md) per le fatture semplificate (business-to-consumer) e [ZATCA REPORTING](zatca-reporting.md) per la variante della fattura segnalata. Se non sei sicuro di quale etichetta si applichi ai tuoi file, prova un file rappresentativo e controlla il risultato in Impostazioni → Tipi di Documento → E-Doc.

## Stato del supporto

| Componente | Stato |
| --- | --- |
| Anteprima | ✅ Supportato |
| Estrazione campi | ✅ Supportato |
| Trasformazione | ✅ Supportato |

## Correlati

* [ZATCA REPORTING](zatca-reporting.md)
* [ZATCA SIMPLIFIED](zatca-simplified.md)
* [ZATCA TAX INVOICE](zatca-tax-invoice.md)
* [Guida paese Arabia Saudita](saudi-arabia.md)
* [Documenti elettronici supportati](./)
