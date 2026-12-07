---
description: Supporto documenti elettronici TURKEY E-FATURA in DocBits
---

# 🇹🇷 TURKEY E-FATURA

Usa questa pagina quando ricevi fatture e-Fatura da contribuenti turchi registrati. DocBits legge l’XML UBL-TR e lo utilizza per l’anteprima e per i campi della fattura.

{% hint style="info" %}
La voce non identifica una specifica versione UBL-TR: controlla quindi il profilo e la struttura del documento del tuo file. La lettura di un file non invia nulla alla GİB e un file letto correttamente non è una prova che la GİB lo abbia accettato.
{% endhint %}

| Proprietà             | Valore                                  |
| --------------------- | --------------------------------------- |
| **Paese / Regione**   | Turchia                                 |
| **Tipi di documento** | Fattura, Nota di credito                |
| **Formato**           | UBL-TR XML                              |
| **Standard**          | e-Fatura (GİB - Revenue Administration) |
| **Destinatario**      | Contribuente e-Fatura registrato        |

Turkey e-Fatura è il principale standard di fattura elettronica imposto dalla GİB (Revenue Administration) per le transazioni B2B tra contribuenti registrati. Le fatture vengono scambiate tramite integratori registrati e la piattaforma GİB. Il formato utilizza UBL-TR, la versione localizzata di UBL per la Turchia, con campi specifici turchi per l’identificazione fiscale TCKN/VKN.

## Come DocBits gestisce il formato

DocBits dispone di una voce di formato dedicata per questo standard (etichetta esatta: `TURKEY E-FATURA`). Per le fatture sono disponibili classificazione, transformation, preview ed extraction paths. La [guida Turchia](turkey.md) elenca i componenti di configurazione esatti. Puoi verificare o sostituire la mappatura in **Impostazioni → Elaborazione dei documenti → Tipi di Documento → E-Doc**; le impostazioni della tua organizzazione hanno la precedenza su quelle predefinite.

## Limiti

* Note di credito: l’elenco delle regole non contiene una voce separata per le note di credito per questo formato. Una transformation può classificare una nota di credito tramite la mappatura delle fatture: prova quindi una nota di credito rappresentativa prima di fare affidamento su di essa.

## Anteprima predefinita

<figure><img src="../../../../../../.gitbook/assets/turkey-e-fatura-preview.png" alt="Anteprima fattura Turkey E-Fatura in DocBits"><figcaption><p>Anteprima DocBits predefinita per una fattura Turkey E-Fatura</p></figcaption></figure>

## Correlati

* [Documenti elettronici supportati](./)
* [Guida Turchia](turkey.md)
* [TURKEY E-ARSIV](turkey-e-arsiv.md)
