---
description: Supporto documenti elettronici ZUGFERD 2.3 in DocBits
---

# 🇩🇪 ZUGFERD 2.3

{% hint style="info" %}
Consulta la guida del paese per i limiti delle versioni, la configurazione effettivamente utilizzata e il video esplicativo del paese: [Germania](germany.md). Sintassi, versione di pubblicazione e profilo sono scelte distinte; una voce di catalogo da sola non dimostra che ogni file o profilo venga elaborato.
{% endhint %}

| Proprietà             | Valore                       |
| --------------------- | ---------------------------- |
| **Paese / Regione**   | Germania                     |
| **Tipi di documento** | Fattura, Nota di credito     |
| **Formato**           | CII (incorporato in PDF/A-3) |
| **Standard**          | ZUGFeRD 2.3                  |
| **Basato su**         | EN 16931                     |

ZUGFeRD 2.3, pubblicato a settembre 2024, equivale a Factur-X 1.0.07. Aggiorna l’XML CII alla specifica D22B, aggiunge regole di convalida migliorate e introduce il supporto per il profilo di riferimento XRechnung, per soddisfare i requisiti tedeschi B2G.

## Configurazione

DocBits fornisce voci di Preview, Field Extraction e Transformation per ZUGFeRD 2.3 in **Impostazioni → Elaborazione dei documenti → Tipi di Documento → Fattura → E-Doc**. Consulta [Configurazione di ZUGFeRD](../zugferd/configuration.md) per sapere come verificarle o modificarle. Queste voci confermano la configurazione disponibile, non l’elaborazione riuscita di ogni file o profilo. Prima dell’uso produttivo prova fatture e note di credito rappresentative, i campi obbligatori e l’esportazione ERP.

## Correlati

* [Mappatura dei campi ZUGFeRD 2.3](../zugferd/README.md)
* [Configurazione di ZUGFeRD](../zugferd/configuration.md)
* [Documenti elettronici supportati](./)
