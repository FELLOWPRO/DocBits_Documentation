---
description: "Supporto in DocBits per il documento elettronico FATTURAPA"
---

# 🇮🇹 FATTURAPA

{% hint style="info" %}
**Prima di fare affidamento su questo formato.** L’etichetta della famiglia non certifica ogni versione FatturaPA né la trasmissione tramite SDI. Verificate lo schema sorgente e i requisiti del destinatario. Panoramica del paese: [Italia](italy.md).
{% endhint %}

| Proprietà | Valore |
| --- | --- |
| **Paese / Regione** | Italia |
| **Tipi di documento** | Fattura, nota di credito, fattura semplificata |
| **Formato** | XML (FatturaPA 1.2.x) |
| **Standard** | FatturaPA (SDI) |

FatturaPA è lo standard italiano di fatturazione elettronica reso obbligatorio dall'Agenzia delle Entrate. Da gennaio 2019 tutte le fatture tra operatori economici italiani devono essere trasmesse tramite il Sistema di Interscambio (SDI). DocBits elabora i documenti XML FatturaPA ed estrae tutti i campi di testata e di riga.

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

<figure><img src="../../../../../../.gitbook/assets/fatturapa-preview.png" alt="Anteprima di una fattura FatturaPA in DocBits"><figcaption><p>Anteprima predefinita di DocBits per una fattura italiana FatturaPA</p></figcaption></figure>

## Correlati

* [Documenti elettronici supportati](./)
