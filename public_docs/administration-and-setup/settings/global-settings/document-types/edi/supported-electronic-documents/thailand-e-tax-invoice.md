---
description: Supporto documenti elettronici THAILAND E-TAX INVOICE in DocBits
---

# 🇹🇭 THAILAND E-TAX INVOICE

Usa questa pagina quando fornitori thailandesi inviano e-Tax Invoice. DocBits legge l’XML strutturato, che può anche essere incorporato in un file PDF/A-3, e lo utilizza per l’anteprima e per i campi della fattura.

{% hint style="info" %}
DocBits legge i dati XML. La verifica della firma digitale e la consegna al Revenue Department non fanno parte della lettura del file e richiedono controlli separati. Conserva l’XML originale o il PDF con il relativo XML incorporato.
{% endhint %}

| Proprietà             | Valore                                         |
| --------------------- | ---------------------------------------------- |
| **Paese / Regione**   | Thailandia                                     |
| **Tipi di documento** | Fattura fiscale, Ricevuta                      |
| **Formato**           | XML (incorporato in PDF/A-3)                   |
| **Standard**          | e-Tax Invoice & e-Receipt (Revenue Department) |

Thailand e-Tax Invoice è lo standard di fattura fiscale e ricevuta elettronica regolamentato dal Revenue Department. Utilizza un formato ibrido simile a ZUGFeRD, che incorpora dati XML strutturati in un documento PDF/A-3. Il sistema richiede la firma digitale con un certificato rilasciato da una CA thailandese.

## Come DocBits gestisce il formato

DocBits dispone di una voce di formato dedicata per questo standard (etichetta esatta: `THAILAND E-TAX INVOICE`). Per le fatture sono disponibili classificazione, transformation, preview ed extraction paths. La [guida Thailandia](thailand.md) elenca i componenti di configurazione esatti. Puoi verificare o sostituire la mappatura in **Impostazioni → Elaborazione dei documenti → Tipi di Documento → E-Doc**; le impostazioni della tua organizzazione hanno la precedenza su quelle predefinite.

## Limiti

* Note di credito: l’elenco delle regole non contiene una voce separata per le note di credito per questo formato. Una transformation può classificare una nota di credito tramite la mappatura delle fatture: prova quindi una nota di credito rappresentativa prima di fare affidamento su di essa.

## Anteprima predefinita

<figure><img src="../../../../../../.gitbook/assets/thailand-e-tax-invoice-preview.png" alt="Anteprima Thailand e-Tax Invoice in DocBits"><figcaption><p>Anteprima DocBits predefinita per una Thailand e-Tax Invoice</p></figcaption></figure>

## Correlati

* [Documenti elettronici supportati](./)
* [Guida Thailandia](thailand.md)
