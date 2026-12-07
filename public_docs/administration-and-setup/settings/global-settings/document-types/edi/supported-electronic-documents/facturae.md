---
description: "Supporto in DocBits per il documento elettronico FACTURAE"
---

# 🇪🇸 FACTURAE

{% hint style="info" %}
**Prima di fare affidamento su questo formato.** Verificate lo spazio dei nomi e la versione dello schema. L’estrazione di un file XML firmato non verifica, di per sé, la firma o l’accettazione da parte di FACe. Panoramica del paese: [Spagna](spain.md).
{% endhint %}

| Proprietà | Valore |
| --- | --- |
| **Paese / Regione** | Spagna |
| **Tipi di documento** | Fattura, nota di credito, fattura correttiva |
| **Formato** | XML |
| **Standard** | Facturae |

Facturae è lo standard spagnolo di fatturazione elettronica obbligatorio per le transazioni tra imprese e pubblica amministrazione tramite il portale FACe (Punto General de Entrada de Facturas Electrónicas). DocBits supporta le versioni 3.2, 3.2.1 e 3.2.2. Tutte e tre condividono un’unica anteprima e lo stesso insieme di componenti, per cui sono descritte in questa pagina.

## Versioni

| Versione | Che cos’è | Tipi di documento |
| --- | --- | --- |
| Facturae 3.2 | Una versione molto diffusa dello standard. Definisce la struttura XML delle fatture, compresa l’identificazione di venditore e acquirente, le righe articolo, i dettagli dell’IVA e i requisiti della firma digitale. | Fattura, nota di credito, fattura correttiva |
| Facturae 3.2.1 | Un aggiornamento di manutenzione con correzioni allo schema XML, regole di validazione migliorate e ulteriori categorie fiscali richieste dalla normativa fiscale spagnola. | Fattura, nota di credito, fattura correttiva |
| Facturae 3.2.2 | Gestione fiscale aggiornata per la compatibilità con il SII (Suministro Inmediato de Información) e supporto migliorato per le fatture correttive. | Fattura, nota di credito, fattura correttiva |

Verificate lo spazio dei nomi e la versione dello schema del file per capire quale versione utilizza.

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

<figure><img src="../../../../../../.gitbook/assets/spain-facturae-preview.png" alt="Anteprima di una fattura Facturae in DocBits"><figcaption><p>Anteprima predefinita di DocBits per una fattura spagnola Facturae</p></figcaption></figure>

## Correlati

* [Spagna](spain.md)
* [Documenti elettronici supportati](./)
