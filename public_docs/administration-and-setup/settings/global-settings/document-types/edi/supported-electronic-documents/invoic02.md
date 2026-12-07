---
description: "Supporto per documenti elettronici INVOIC02 in DocBits"
---

# INVOIC02

{% hint style="info" %}
**Prima di fare affidamento su questo formato.** Questa pagina riguarda solo il messaggio INVOIC (fattura). I messaggi di ordine, di risposta e di spedizione usano mappature diverse. DocBits legge il file; non fornisce un access point Peppol né un collegamento con i partner commerciali. Panoramica del paese: [Internazionale](international.md).
{% endhint %}

| Proprietà | Valore |
| --- | --- |
| **Paese / Regione** | Internazionale |
| **Tipi di documento** | Fattura |
| **Formato** | EDIFACT |
| **Standard** | UN/EDIFACT INVOIC D.02B |

INVOIC02 è un messaggio di fattura UN/EDIFACT basato sulla versione di directory D.02B. EDIFACT (Electronic Data Interchange for Administration, Commerce and Transport) è uno standard EDI molto diffuso nella logistica, nella vendita al dettaglio e nella produzione. DocBits analizza la struttura dei segmenti EDIFACT ed estrae i campi di intestazione, di riga e di riepilogo.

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

<figure><img src="../../../../../../.gitbook/assets/invoic02-preview.png" alt="Anteprima di una fattura INVOIC02 in DocBits"><figcaption><p>Anteprima predefinita DocBits per una fattura INVOIC02</p></figcaption></figure>

## Correlati

* [Documenti elettronici supportati](./)
