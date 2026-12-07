---
description: "Supporto in DocBits per il documento elettronico Finvoice (1.3, 2.0, 2.01 e 3.0)"
---

# 🇫🇮 FINVOICE

{% hint style="info" %}
**Prima di fare affidamento su questo formato.** Verificate la versione sorgente prima di scegliere una mappatura. L’etichetta TEAPPSXML non indica una pubblicazione. Panoramica del paese: [Finlandia](finland.md).
{% endhint %}

| Proprietà | Valore |
| --- | --- |
| **Paese / Regione** | Finlandia |
| **Tipi di documento** | Fattura, nota di credito (vedere le versioni) |
| **Formato** | XML (busta SOAP fino alla versione 2.01) |
| **Standard** | Finvoice 1.3, 2.0, 2.01, 3.0 |

Finvoice è lo standard finlandese di fatturazione elettronica, gestito da Finance Finland. Definisce un formato XML strutturato per la fatturazione tra le banche finlandesi e i loro clienti aziendali. DocBits supporta quattro versioni. Condividono un’unica anteprima e lo stesso insieme di componenti, per cui sono descritte in questa pagina.

## Versioni

| Versione | Che cos’è | Tipi di documento | Formato |
| --- | --- | --- | --- |
| Finvoice 1.3 | Una versione precedente. Usa una busta di messaggio SOAP. | Fattura | XML (busta SOAP) |
| Finvoice 2.0 | Supporto migliorato per le condizioni di pagamento, i dettagli di consegna e la dichiarazione IVA UE. Mantiene il modello di trasporto basato su SOAP usato dalle reti bancarie finlandesi. | Fattura, nota di credito | XML (busta SOAP) |
| Finvoice 2.01 | Una versione di manutenzione che ha corretto problemi dello schema della 2.0 e ha aggiunto i riferimenti agli allegati e gli scenari di fatturazione avviata dall’acquirente. | Fattura, nota di credito | XML (busta SOAP) |
| Finvoice 3.0 | Introduce l’allineamento alla norma europea EN 16931 mantenendo la retrocompatibilità con l’infrastruttura bancaria finlandese. Supporta la fatturazione nazionale e transfrontaliera. | Fattura, nota di credito | XML |

Verificate la versione dichiarata nel file prima di scegliere una mappatura.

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

<figure><img src="../../../../../../.gitbook/assets/finland-finvoice-preview.png" alt="Anteprima di una fattura Finvoice in DocBits"><figcaption><p>Anteprima predefinita di DocBits per una fattura finlandese Finvoice</p></figcaption></figure>

## Correlati

* [Finlandia](finland.md)
* [Documenti elettronici supportati](./)
