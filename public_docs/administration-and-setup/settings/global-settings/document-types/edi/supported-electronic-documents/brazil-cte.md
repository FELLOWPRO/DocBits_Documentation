---
description: Supporto in DocBits per il documento elettronico BRAZIL CT-E
---

# 🇧🇷 BRAZIL CT-E

<!-- edocs-country-scope -->

{% hint style="info" %}
**Prima di affidarti a questo formato.** Il Brasile ha diverse famiglie di documenti con schemi diversi: NF-e (merci, modello 55), NFC-e (vendita al dettaglio, modello 65), CT-e (trasporto, modello 57) e NFS-e (servizi). Scegli la pagina che corrisponde al codice modello o al namespace del tuo file. Panoramica del paese: [Brasile](brazil.md).
{% endhint %}

| Proprietà            | Valore                                                    |
| -------------------- | --------------------------------------------------------- |
| **Paese / Regione**  | Brasile                                                   |
| **Tipi di documento**| Fattura di trasporto (Conhecimento de Transporte Eletrônico) |
| **Formato**          | XML                                                       |
| **Standard**         | CT-e 3.0 (lettera di vettura / polizza di trasporto elettronica) |
| **Locale**           | `pt_BR`                                                   |

Il CT-e (Conhecimento de Transporte Eletrônico, `<mod>57</mod>`) è il documento di trasporto elettronico brasiliano emesso da aziende di logistica e spedizioni. Documenta il servizio di trasporto, il valore del carico, i comuni di origine e destinazione (`cMunIni` / `cMunFim`) e il prezzo del nolo (`vTPrest`). A differenza della NF-e, il CT-e utilizza `cteProc` come elemento radice e fa riferimento ai documenti NF-e collegati.

## Dove trovarlo

Apri **Impostazioni → Elaborazione dei documenti → Tipi di Documento**, seleziona il tipo di documento e apri **E-Doc**. Lì vedi i tre passaggi che DocBits esegue per questo formato (Transformation, Extraction paths, Preview). Vedi [Documenti elettronici e configurazione EDI](../README.md).

## Cosa fornisce DocBits

| Componente             | Stato        |
| ---------------------- | ------------ |
| Anteprima              | ✅ Supportato |
| Estrazione dei campi   | ✅ Supportato |
| Trasformazione         | ✅ Supportato |

Questi sono i passaggi che DocBits fornisce per questo formato. Non certificano una firma digitale né l\'accettazione da parte di un\'autorità fiscale o di una rete. Testa file rappresentativi dei tuoi partner commerciali prima dell\'avvio in produzione.

## Anteprima predefinita

<figure><img src="../../../../../../.gitbook/assets/brazil-cte-preview.png" alt="Anteprima del CT-e brasiliano in DocBits"><figcaption><p>Anteprima predefinita di DocBits per un documento BRAZIL CT-E</p></figcaption></figure>

## Mappatura dei campi

Le tabelle mostrano dove DocBits legge ciascun valore nel file XML (colonna XPath). Nella maggior parte dei casi servono solo la prima e l'ultima colonna: il campo DocBits e la sua nota.

### Campi di testata

| Campo DocBits   | XPath di origine                                       | Note                                  |
| --------------- | ------------------------------------------------------ | ------------------------------------- |
| `invoice_id`    | `//*[local-name()='ide']/*[local-name()='nCT']`        | Numero del CT-e                       |
| `invoice_date`  | `//*[local-name()='ide']/*[local-name()='dhEmi']`      | ISO 8601 con offset BRT               |
| `currency`      | Fisso: `BRL`                                           | Sempre real brasiliano                |
| `total_amount`  | `//*[local-name()='vPrest']/*[local-name()='vTPrest']` | Valore totale del servizio di trasporto |
| `net_amount`    | `//*[local-name()='vPrest']/*[local-name()='vRec']`    | Importo da ricevere                   |
| `tax_amount`    | `//*[local-name()='ICMS']//*[local-name()='vICMS']`    | ICMS sul servizio di trasporto        |
| `supplier_name` | `//*[local-name()='emit']/*[local-name()='xNome']`     | Nome del vettore (transportadora)     |
| `supplier_id`   | `//*[local-name()='emit']/*[local-name()='CNPJ']`      | CNPJ del vettore                      |
| `buyer_name`    | `//*[local-name()='dest']/*[local-name()='xNome']`     | Nome del destinatario (destinatário)  |
| `buyer_id`      | `//*[local-name()='dest']/*[local-name()='CNPJ']`      | CNPJ del destinatario                 |

> Il CT-e non include una tabella di righe articolo: il servizio di trasporto è un unico addebito a livello di documento.

## Regola di classificazione

DocBits riconosce i documenti BRAZIL CT-E tramite:

```
http://www.portalfiscal.inf.br/cte
```

nel namespace XML (elemento radice `<cteProc>`).

## Correlati

* [BRAZIL NF-E](brazil-nfe.md)
* [BRAZIL NFC-E](brazil-nfce.md)
* [BRAZIL NFS-E](brazil-nfse.md)
* [Documenti elettronici supportati](./)
