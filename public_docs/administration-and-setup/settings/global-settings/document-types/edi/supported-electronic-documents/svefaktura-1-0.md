---
description: Supporto documenti elettronici SVEFAKTURA 1.0 in DocBits
---

# 🇸🇪 SVEFAKTURA 1.0

Usa questa pagina quando fornitori svedesi inviano ancora file Svefaktura 1.0. DocBits legge l’XML UBL e lo utilizza per l’anteprima e per i campi della fattura.

{% hint style="info" %}
Svefaktura 1.0 è un formato legacy. Tienilo distinto da [Peppol BIS Billing 3.0](peppol-bis-3-0.md) e verifica quale profilo si aspetta il destinatario.
{% endhint %}

| Proprietà             | Valore         |
| --------------------- | -------------- |
| **Paese / Regione**   | Svezia         |
| **Tipi di documento** | Fattura        |
| **Formato**           | UBL XML        |
| **Standard**          | Svefaktura 1.0 |

Svefaktura 1.0 è il formato svedese di fatturazione elettronica basato su UBL, gestito dall’Associazione svedese delle autorità locali e delle regioni (SFTI). Sebbene la più recente fatturazione elettronica svedese sia passata a Peppol BIS, Svefaktura 1.0 rimane in uso ed è supportato per l’elaborazione di documenti legacy.

## Come DocBits gestisce il formato

DocBits dispone di una voce di formato dedicata per questo standard (etichetta esatta: `SVEFAKTURA 1.0`). Per le fatture sono disponibili classificazione, transformation, preview ed extraction paths. La [guida Svezia](sweden.md) elenca i componenti di configurazione esatti. Puoi verificare o sostituire la mappatura in **Impostazioni → Elaborazione dei documenti → Tipi di Documento → E-Doc**; le impostazioni della tua organizzazione hanno la precedenza su quelle predefinite.

## Anteprima predefinita

<figure><img src="../../../../../../.gitbook/assets/svefaktura-1-0-preview.png" alt="Anteprima fattura Svefaktura 1.0 in DocBits"><figcaption><p>Anteprima DocBits predefinita per una fattura svedese Svefaktura 1.0</p></figcaption></figure>

## Correlati

* [Documenti elettronici supportati](./)
* [Guida Svezia](sweden.md)
* [Peppol BIS 3.0](peppol-bis-3-0.md)
