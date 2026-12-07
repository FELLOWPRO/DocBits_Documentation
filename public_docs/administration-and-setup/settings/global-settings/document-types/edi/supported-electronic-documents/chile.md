---
description: "Chile DTE ha voci per fatture, note di credito e guide di spedizione."
---

# Cile

Questa pagina elenca i formati di documento elettronico che DocBits ha configurato per questo paese (Cile), le etichette esatte dei formati da cercare nelle Impostazioni e i componenti di configurazione disponibili per ciascuno. Come verificare e provare un formato è descritto nella [panoramica](README.md#verificare-un-formato-nellorganizzazione).

[Tutti i paesi e ambito del supporto](README.md)

## Video esplicativo del paese

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_chile/v2/it.mp4" %}

[Sottotitoli (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_chile/v2/it.vtt)

## Varianti e limiti delle versioni

Chile DTE ha voci per fatture, note di credito e guide di spedizione.

**Sintassi:** XML

Selezionate il tipo di documento aziendale prima di verificare i campi. Fatture, note di credito e informazioni di consegna usano mappature diverse.

Le tabelle riflettono una verifica della configurazione di ottobre 2026. Elencano le regole e i componenti di configurazione disponibili, senza certificare ogni file, requisito legale o distribuzione in produzione. Vedere [come leggere la matrice dei componenti](README.md#leggere-la-matrice-dei-componenti-nelle-pagine-dei-paesi).

## Matrice delle regole e dei componenti esaminati

| Etichetta esatta del formato | Tipo di documento | Componenti disponibili (C / T / P / E) |
| --- | --- | --- |
| `CHILE DTE FACTURA` | `INVOICE` | C / T / P / E |
| `CHILE DTE GUIA DESPACHO` | `DELIVERY_NOTE` | C / T / P / E |
| `CHILE DTE NOTA CREDITO` | `CREDIT_NOTE` | C / T / P / E |

C = classificazione, T = Trasformazione, P = Anteprima, E = Percorsi di estrazione. Un trattino indica che per questo formato e questo tipo di documento non è stato rilevato alcun componente dedicato. Dettagli: [leggere la matrice dei componenti](README.md#leggere-la-matrice-dei-componenti-nelle-pagine-dei-paesi).

### Ulteriori etichette di configurazione

Queste etichette hanno voci di configurazione, ma nessuna regola di classificazione autonoma nel catalogo esaminato. Una famiglia generica o un’identificazione più precisa può selezionare un percorso compatibile. La loro sola presenza non dimostra il rilevamento automatico di quella pubblicazione o di quel profilo.

* `CHILE DTE`
* `CHILE FACTURA ELECTRONICA`

## Trovare la mappatura in DocBits

<figure><img src="../../../../../../.gitbook/assets/edocs-support-chile-it.png" alt="Elenco E-Doc nelle Impostazioni con CHILE DTE FACTURA e i relativi componenti di configurazione"><figcaption><p>Il formato rappresentativo nell’elenco E-Doc con i relativi componenti di configurazione. Le altre versioni sono elencate nella matrice.</p></figcaption></figure>

## Provare prima della messa in produzione

Provate un file sorgente rappresentativo prima di fare affidamento su un formato, come descritto in [Verificare un formato nell’organizzazione](README.md#verificare-un-formato-nellorganizzazione) e in [Verifiche di accettazione](README.md#verifiche-di-accettazione).

## Riferimento al formato correlato

* [🇨🇱 CHILE DTE](chile-dte.md)
