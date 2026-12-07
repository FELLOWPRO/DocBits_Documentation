---
description: Supporto documenti elettronici UAE VAT INVOICE in DocBits
---

# 🇦🇪 UAE VAT INVOICE

Usa questa pagina quando fornitori degli Emirati Arabi Uniti inviano fatture IVA strutturate. DocBits legge l’XML e lo utilizza per l’anteprima e per i campi della fattura.

{% hint style="info" %}
Una mappatura per fatture IVA non significa che ogni versione Peppol o PINT degli Emirati Arabi Uniti sia supportata. Conferma il contenuto con il tuo fornitore; le integrazioni di consegna sono separate.
{% endhint %}

| Proprietà             | Valore                                        |
| --------------------- | --------------------------------------------- |
| **Paese / Regione**   | Emirati Arabi Uniti                           |
| **Tipi di documento** | Fattura fiscale, Fattura fiscale semplificata |
| **Formato**           | XML                                           |
| **Standard**          | FTA VAT Invoice (Federal Tax Authority)       |

UAE VAT Invoice è il formato di fattura allineato ai requisiti della Federal Tax Authority (FTA). DocBits elabora documenti di fattura IVA strutturati che seguono le regole IVA della FTA, inclusa l’identificazione tramite TRN (Tax Registration Number) e il calcolo dell’IVA (ad esempio all’aliquota ordinaria del 5 %).

## Come DocBits gestisce il formato

DocBits dispone di una voce di formato dedicata per questo standard (etichetta esatta: `UAE VAT INVOICE`). Per le fatture sono disponibili classificazione, transformation, preview ed extraction paths. La [guida Emirati Arabi Uniti](united-arab-emirates.md) elenca i componenti di configurazione esatti. Puoi verificare o sostituire la mappatura in **Impostazioni → Elaborazione dei documenti → Tipi di Documento → E-Doc**; le impostazioni della tua organizzazione hanno la precedenza su quelle predefinite.

## Limiti

* Note di credito: l’elenco delle regole non contiene una voce separata per le note di credito per questo formato. Una transformation può classificare una nota di credito tramite la mappatura delle fatture: prova quindi una nota di credito rappresentativa prima di fare affidamento su di essa.
* Per questa voce è documentato solo il percorso XML. I payload JSON non sono descritti come supportati.

## Anteprima predefinita

<figure><img src="../../../../../../.gitbook/assets/uae-vat-invoice-preview.png" alt="Anteprima UAE VAT Invoice in DocBits"><figcaption><p>Anteprima DocBits predefinita per una UAE VAT Invoice</p></figcaption></figure>

## Correlati

* [Documenti elettronici supportati](./)
* [Guida Emirati Arabi Uniti](united-arab-emirates.md)
