---
description: Supporto documenti elettronici TURKEY E-ARSIV in DocBits
---

# 🇹🇷 TURKEY E-ARSIV

Usa questa pagina quando ricevi fatture e-Arşiv dalla Turchia. DocBits legge l’XML UBL-TR e lo utilizza per l’anteprima e per i campi della fattura.

{% hint style="info" %}
La voce non identifica una specifica versione UBL-TR: controlla quindi il profilo e la struttura del documento del tuo file. La lettura di un file non invia nulla alla GİB e un file letto correttamente non è una prova che la GİB lo abbia accettato.
{% endhint %}

| Proprietà             | Valore                                        |
| --------------------- | --------------------------------------------- |
| **Paese / Regione**   | Turchia                                       |
| **Tipi di documento** | Fattura di archivio                           |
| **Formato**           | UBL-TR XML                                    |
| **Standard**          | e-Arşiv Fatura (GİB - Revenue Administration) |
| **Destinatario**      | Non registrato nel sistema e-Fatura           |

Turkey e-Arşiv (e-Archive) è utilizzato per le fatture emesse a destinatari non registrati nel sistema turco e-Fatura. Le fatture e-Arşiv sono archiviate sulla piattaforma GİB (Gelir İdaresi Başkanlığı) e possono essere consegnate ai destinatari in formato PDF o cartaceo. DocBits elabora il formato UBL-TR XML.

## Come DocBits gestisce il formato

DocBits dispone di una voce di formato dedicata per questo standard (etichetta esatta: `TURKEY E-ARSIV`). Per le fatture sono disponibili classificazione, transformation, preview ed extraction paths. La [guida Turchia](turkey.md) elenca i componenti di configurazione esatti. Puoi verificare o sostituire la mappatura in **Impostazioni → Elaborazione dei documenti → Tipi di Documento → E-Doc**; le impostazioni della tua organizzazione hanno la precedenza su quelle predefinite.

## Anteprima predefinita

<figure><img src="../../../../../../.gitbook/assets/turkey-e-arsiv-preview.png" alt="Anteprima fattura Turkey E-Arsiv in DocBits"><figcaption><p>Anteprima DocBits predefinita per una fattura Turkey E-Arsiv</p></figcaption></figure>

## Correlati

* [Documenti elettronici supportati](./)
* [Guida Turchia](turkey.md)
* [TURKEY E-FATURA](turkey-e-fatura.md)
