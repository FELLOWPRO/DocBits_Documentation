---
description: "Uruguay CFE ha voci generiche, 24 e 25. Sono elencate anche E-Factura ed E-Nota Credito."
---

# Uruguay

Questa pagina elenca i formati di documento elettronico configurati in DocBits per l’Uruguay, le etichette esatte da cercare nelle impostazioni e i componenti di configurazione disponibili per ciascuno. Come verificare e provare un formato è descritto nella [panoramica](README.md#verificare-un-formato-nellorganizzazione).

[Tutti i paesi e ambito del supporto](README.md)

## Video esplicativo del paese

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_uruguay/v2/it.mp4" %}

[Sottotitoli (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_uruguay/v2/it.vtt)

## Varianti e limiti delle versioni

Uruguay CFE ha voci generiche, 24 e 25. Sono elencate anche E-Factura ed E-Nota Credito.

**Sintassi:** XML

Le voci per le note di credito non hanno insiemi di componenti di estrazione dedicati nello stato esaminato. Conferma la versione CFE e la mappatura effettivamente utilizzata per fatture o note di credito.

Le tabelle riflettono una verifica della configurazione di ottobre 2026. Elencano le regole e i componenti di configurazione disponibili; non certificano ogni file, requisito legale o distribuzione in produzione. Vedi [come leggere la matrice dei componenti](README.md#leggere-la-matrice-dei-componenti-nelle-pagine-dei-paesi).

## Matrice delle regole e dei componenti esaminati

| Etichetta esatta del formato | Tipo di documento | Componenti disponibili (C / T / P / E) |
| --- | --- | --- |
| `URUGUAY E-FACTURA` | `CREDIT_NOTE` | C / — / — / — |
| `URUGUAY E-NOTA CREDITO` | `CREDIT_NOTE` | C / — / — / — |
| `URUGUAY CFE` | `INVOICE` | C / T / P / E |
| `URUGUAY CFE 24` | `INVOICE` | C / T / P / E |
| `URUGUAY CFE 25` | `INVOICE` | C / T / P / E |
| `URUGUAY E-FACTURA` | `INVOICE` | C / T / P / E |

C = classificazione, T = Transformation, P = Preview, E = Extraction Paths. Un trattino indica che per questo formato e questo tipo di documento non è stato riportato alcun componente dedicato. Dettagli: [leggere la matrice dei componenti](README.md#leggere-la-matrice-dei-componenti-nelle-pagine-dei-paesi).

## Trovare la mappatura in DocBits

<figure><img src="../../../../../../.gitbook/assets/edocs-support-uruguay-it.png" alt="Elenco E-Doc nelle impostazioni con URUGUAY CFE 25 e i relativi componenti di configurazione"><figcaption><p>Il formato rappresentativo nell’elenco E-Doc con i relativi componenti di configurazione. Le altre versioni sono elencate nella matrice.</p></figcaption></figure>

## Prova prima della messa in produzione

Prova un file sorgente rappresentativo prima di fare affidamento su un formato, come descritto in [Verificare un formato nell’organizzazione](README.md#verificare-un-formato-nellorganizzazione) e nelle [Verifiche di accettazione](README.md#verifiche-di-accettazione).

## Riferimento al formato correlato

* [🇺🇾 URUGUAY CFE](uruguay-cfe.md)
* [🇺🇾 URUGUAY E-NOTA CREDITO](uruguay-e-nota-credito.md)
