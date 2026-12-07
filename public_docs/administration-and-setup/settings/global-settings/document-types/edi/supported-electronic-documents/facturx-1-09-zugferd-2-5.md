---
description: "Supporto del documento elettronico FACTURX 1.09 - ZUGFERD 2.5 in DocBits"
---

# 🇫🇷 FACTURX 1.09 - ZUGFERD 2.5

{% hint style="info" %}
**Prima di fare affidamento su questo formato.** Il marcatore XML 1p0 e Factur-X XMP Version 1.0 non identificano una versione di pubblicazione. Mantenete l’etichetta generica quando la pubblicazione è sconosciuta. Panoramica del paese: [Francia](france.md).
{% endhint %}

| Proprietà | Valore |
| --- | --- |
| **Paese / Regione** | Francia / Germania |
| **Tipi di documento** | Fattura, Nota di credito (verificare la mappatura effettiva) |
| **Formato** | XML CII incorporato in un PDF/A-3 |
| **Standard** | Factur-X 1.09 / ZUGFeRD 2.5 |
| **Basato su** | EN 16931 |

ZUGFeRD 2.5 e Factur-X 1.09 sono pubblicazioni equivalenti. Il formato ibrido incorpora XML CII D22B in un PDF/A-3; UBL non è la sua sintassi XML. Consultare il [riferimento della pubblicazione FeRD](https://www.ferd-net.de/publikationen-produkte/publikationen/detailseite/zugferd-25-english).

Lo standard definisce i profili MINIMUM, BASIC WL, BASIC, EN16931 ed EXTENDED. Un nome di profilo nel catalogo non dimostra il rilevamento automatico né una copertura completa dei campi. MINIMUM e BASIC WL possono omettere informazioni sulle righe necessarie alla propria integrazione.

Esiste una [pubblicazione successiva Factur-X 1.09.2 / ZUGFeRD 2.5.2](https://fnfe-mpe.org/factur-x/factur-x_en/) che deve essere identificata separatamente; il solo identificatore di famiglia `1p0` non basta.

## Dove trovarlo

Aprite **Impostazioni → Elaborazione Documenti → Tipi di documento**, selezionate il tipo di documento e aprite **E-Doc**. Qui vedete i tre passaggi che DocBits esegue per questo formato (Trasformazione, Percorsi di estrazione, Anteprima). Vedere [Documenti elettronici e configurazione EDI](../README.md).

## Cosa offre DocBits

Per le fatture DocBits dispone di una configurazione per `FACTURX 1.09 - ZUGFERD 2.5`:

| Componente | Configurazione |
| --- | --- |
| Anteprima | `PREVIEW` (XSLT) |
| Estrazione dei campi | `EXTRACTION_PATHS` (JSON) |
| Trasformazione | `TRANSFORMATION` (XSLT) |

Queste voci confermano una configurazione disponibile, non l’elaborazione riuscita di ogni file o profilo. Verificare la fonte predefinita o personalizzata e la versione attiva nella propria organizzazione. La retrocompatibilità dello standard non garantisce risultati di estrazione o trasformazione invariati. Provare separatamente fatture e note di credito rappresentative, i campi necessari e l’esportazione ERP; la validazione legale e i requisiti della rete di trasmissione richiedono verifiche dedicate.

## Correlati

* [ZUGFeRD 2.5](zugferd-2-5.md)
* [ZUGFeRD Configuration](../zugferd/configuration.md)
* [ZUGFeRD Field Mapping](../zugferd/)
* [Documenti elettronici supportati](./)
