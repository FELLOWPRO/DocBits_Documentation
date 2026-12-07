---
description: Supporto documenti elettronici URUGUAY E-NOTA CREDITO in DocBits
---

# 🇺🇾 URUGUAY E-NOTA CREDITO

{% hint style="info" %}
Usa questa voce per le note di credito emesse nel sistema CFE dell’Uruguay. Per l’elenco completo dei formati e delle versioni dell’Uruguay e per la verifica della configurazione consulta la guida del paese: [Uruguay](uruguay.md).
{% endhint %}

| Proprietà             | Valore                              |
| --------------------- | ----------------------------------- |
| **Paese / Regione**   | Uruguay                             |
| **Tipi di documento** | Nota di credito (e-Nota de Crédito) |
| **Formato**           | XML                                 |
| **Standard**          | e-Nota de Crédito (CFE Type 112)    |

Uruguay e-Nota de Crédito è la nota di credito elettronica all’interno del sistema CFE, identificata dal codice di tipo 112. Viene utilizzata per rettificare o annullare e-Factura emesse in precedenza e deve fare riferimento al documento originale.

## Che cosa fa DocBits

DocBits riconosce il documento come nota di credito (classificazione dedicata). Estrazione dei campi, transformation e preview utilizzano i percorsi condivisi delle fatture; per questa etichetta non esiste un insieme di componenti separato per le note di credito. Prima di fare affidamento su di essa, verifica con un file rappresentativo che la mappatura effettiva di fatture o note di credito nella tua organizzazione produca i valori corretti (importi, imposte, riferimento alla e-Factura originale). La voce correlata [URUGUAY CFE](uruguay-cfe.md) riguarda la fattura stessa.

## Anteprima predefinita

<figure><img src="../../../../../../.gitbook/assets/uruguay-e-nota-credito-preview.png" alt="Anteprima fattura Uruguay E-Nota Credito in DocBits"><figcaption><p>Anteprima DocBits predefinita per una fattura Uruguay E-Nota Credito</p></figcaption></figure>

## Correlati

* [Guida paese Uruguay](uruguay.md)
* [URUGUAY CFE](uruguay-cfe.md)
* [Documenti elettronici supportati](./)
