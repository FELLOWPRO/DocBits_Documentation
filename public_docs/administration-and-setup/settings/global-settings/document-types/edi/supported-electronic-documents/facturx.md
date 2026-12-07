---
description: "Supporto in DocBits per il documento elettronico FACTURX"
---

# 🇫🇷 FACTURX

{% hint style="info" %}
**Prima di fare affidamento su questo formato.** Il marcatore XML 1p0 e Factur-X XMP Version 1.0 non identificano una versione di pubblicazione. Mantenete l’etichetta generica quando la pubblicazione è sconosciuta. Panoramica del paese: [Francia](france.md).
{% endhint %}

| Proprietà | Valore |
| --- | --- |
| **Paese / Regione** | Francia / Germania |
| **Tipi di documento** | Fattura, nota di credito |
| **Formato** | CII (incorporato in PDF/A-3) |
| **Standard** | Factur-X |
| **Basato su** | EN 16931 |

Factur-X è il formato francese di fattura elettronica ibrida, equivalente al ZUGFeRD tedesco: un file PDF/A-3 con i dati della fattura incorporati come XML CII. Un Guideline ID CII armonizzato può identificare una famiglia e un profilo pur condividendo lo stesso marcatore 1p0 tra più versioni. Factur-X XMP Version 1.0 è un marcatore di schema, non una pubblicazione come 1.08 o 1.09. I metadati XMP di ZUGFeRD possono dichiararne la versione. In assenza di metadati autorevoli, mantenete il risultato della famiglia generica e confermate il file originale con il mittente.

## Versioni

| Versione | Che cos’è |
| --- | --- |
| Factur-X (generico) | Da usare quando la pubblicazione non è identificabile dal file. |
| Factur-X 1.0.05 / ZUGFeRD 2.1 | Pubblicazioni equivalenti, uscite nel 2020. La prima versione pubblicata congiuntamente, che ha stabilito l’interoperabilità tra gli ecosistemi di fatturazione elettronica francese e tedesco. Profili: Minimum, Basic WL, Basic, EN 16931, Extended. |
| Factur-X 1.0.07.2 / ZUGFeRD 2.3.2 | Pubblicazioni equivalenti, uscite a novembre 2024. Correzioni e aggiornamenti delle regole di business, validazione Schematron migliorata e allineamento alla specifica CII D22B. |
| [Factur-X 1.09 / ZUGFeRD 2.5](facturx-1-09-zugferd-2-5.md) | Pubblicazioni equivalenti. Ha una propria pagina con l’elenco dei profili e le note per i test. |

## Dove trovarlo

Aprite **Impostazioni → Elaborazione Documenti → Tipi di documento**, selezionate il tipo di documento e aprite **E-Doc**. Qui vedete i tre passaggi che DocBits esegue per questo formato (Trasformazione, Percorsi di estrazione, Anteprima). Vedere [Documenti elettronici e configurazione EDI](../README.md).

## Cosa offre DocBits

| Componente           | Stato         |
| -------------------- | ------------- |
| Anteprima            | ✅ Supportato |
| Estrazione dei campi | ✅ Supportato |
| Trasformazione       | ✅ Supportato |

Questi sono i passaggi che DocBits offre per questo formato. Non certificano una firma digitale né l’accettazione da parte di un’autorità fiscale o di una rete. Prima della messa in produzione, provate file rappresentativi dei vostri partner commerciali.

## Anteprima predefinita

<figure><img src="../../../../../../.gitbook/assets/facturx-preview.png" alt="Anteprima di una fattura Factur-X in DocBits"><figcaption><p>Anteprima predefinita di DocBits per una fattura francese Factur-X</p></figcaption></figure>

## Correlati

* [Francia](france.md)
* [Factur-X 1.09 / ZUGFeRD 2.5](facturx-1-09-zugferd-2-5.md)
* [ZUGFeRD Configuration](../zugferd/)
* [Documenti elettronici supportati](./)
