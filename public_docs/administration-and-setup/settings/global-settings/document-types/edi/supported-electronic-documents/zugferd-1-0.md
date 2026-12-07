---
description: Supporto documenti elettronici ZUGFERD 1.0 in DocBits
---

# 🇩🇪 ZUGFERD 1.0

{% hint style="info" %}
Consulta la guida del paese per i limiti delle versioni, la configurazione effettivamente utilizzata e il video esplicativo del paese: [Germania](germany.md). Sintassi, versione di pubblicazione e profilo sono scelte distinte; una voce di catalogo da sola non dimostra che ogni file o profilo venga elaborato.
{% endhint %}

| Proprietà             | Valore                       |
| --------------------- | ---------------------------- |
| **Paese / Regione**   | Germania                     |
| **Tipi di documento** | Fattura, Nota di credito     |
| **Formato**           | CII (incorporato in PDF/A-3) |
| **Standard**          | ZUGFeRD 1.0                  |
| **Profili**           | Basic, Comfort, Extended     |
| **Basato su**         | Specifica ZUGFeRD 1.0        |

ZUGFeRD 1.0 è stato il primo standard tedesco di fattura ibrida, pubblicato nel 2014. Incorpora un file XML CII (ZUGFeRD-invoice.xml) all’interno di un documento PDF/A-3. Questa versione è precedente alla norma europea EN 16931 e utilizza un proprio sistema di profili. DocBits utilizza un’unica configurazione ZUGFeRD 1.0 per tutti e tre i profili.

## Profili

| Profilo | Che cosa aggiunge |
| --- | --- |
| Basic | Dati essenziali della fattura: numero e data della fattura, venditore e acquirente, righe e totali delle imposte. |
| Comfort | Estende Basic con campi aggiuntivi, ad esempio condizioni di pagamento, informazioni di consegna e dettagli delle imposte. |
| Extended | Il profilo più completo; aggiunge estensioni specifiche di settore a Basic e Comfort. |

Più il profilo è completo, più campi DocBits può compilare automaticamente. I campi che un profilo non contiene restano vuoti e devono essere completati manualmente o tramite regole.

## Configurazione

DocBits fornisce voci di Preview, Field Extraction e Transformation per ZUGFeRD 1.0 in **Impostazioni → Elaborazione dei documenti → Tipi di Documento → Fattura → E-Doc**. Consulta [Configurazione di ZUGFeRD](../zugferd/configuration.md) per sapere come verificarle o modificarle. Queste voci confermano la configurazione disponibile, non l’elaborazione riuscita di ogni file. Prima dell’uso produttivo prova fatture e note di credito rappresentative, i campi obbligatori e l’esportazione ERP.

## Correlati

* [Mappatura dei campi ZUGFeRD 1.0](../zugferd/README.md)
* [Configurazione di ZUGFeRD](../zugferd/configuration.md)
* [Documenti elettronici supportati](./)
