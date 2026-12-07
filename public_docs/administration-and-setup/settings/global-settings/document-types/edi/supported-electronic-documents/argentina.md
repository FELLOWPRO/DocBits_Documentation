---
description: "Argentina AFIP e Factura Electronica sono etichette configurate."
---

# Argentina

Questa pagina elenca i formati di documento elettronico dell'Argentina che DocBits ha configurato, le etichette esatte da cercare nelle Impostazioni e quali componenti di configurazione esistono per ciascuno. Come verificare e testare un formato è descritto nella [panoramica](README.md#verificare-un-formato-nellorganizzazione).

[Tutti i paesi e ambito del supporto](README.md)

## Video esplicativo del paese

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_argentina/v2/it.mp4" %}

[Sottotitoli (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_argentina/v2/it.vtt)

## Varianti e limiti delle versioni

Argentina AFIP e Factura Electronica sono etichette configurate.

**Sintassi:** XML

La voce di classificazione delle note di credito non ha un insieme di componenti di estrazione dedicato nello stato esaminato. Verifica la mappatura effettiva e testa con un campione reale di nota di credito.

Le tabelle riflettono una verifica della configurazione di ottobre 2026. Elencano le regole e i componenti di configurazione disponibili, senza certificare ogni file, requisito legale o distribuzione in produzione. Vedi [come leggere la matrice dei componenti](README.md#leggere-la-matrice-dei-componenti-nelle-pagine-dei-paesi).

## Matrice delle regole e dei componenti esaminati

| Etichetta esatta del formato | Tipo di documento | Componenti disponibili (C / T / P / E) |
| --- | --- | --- |
| `ARGENTINA AFIP` | `CREDIT_NOTE` | C / — / — / — |
| `ARGENTINA AFIP` | `INVOICE` | C / T / P / E |
| `ARGENTINA FACTURA ELECTRONICA` | `INVOICE` | C / T / P / E |

C = classificazione, T = Transformation, P = Preview, E = Extraction Paths. Un trattino indica che non è stato riportato alcun componente dedicato per questo formato e questo tipo di documento. Dettagli: [leggere la matrice dei componenti](README.md#leggere-la-matrice-dei-componenti-nelle-pagine-dei-paesi).

## Trovare la mappatura in DocBits

<figure><img src="../../../../../../.gitbook/assets/edocs-support-argentina-it.png" alt="Elenco E-Doc nelle Impostazioni con ARGENTINA AFIP e i relativi componenti di configurazione"><figcaption><p>Il formato rappresentativo nell'elenco E-Doc con i relativi componenti di configurazione. Le altre versioni sono elencate nella matrice.</p></figcaption></figure>

## Testare prima dell'introduzione

Testa un file sorgente rappresentativo prima di affidarti a un formato, come descritto in [Verificare un formato nell'organizzazione](README.md#verificare-un-formato-nellorganizzazione) e nelle [verifiche di accettazione](../credit-note-recognized-as-invoice.md).

## Riferimento al formato correlato

* [🇦🇷 ARGENTINA AFIP](argentina-afip.md)
* [🇦🇷 ARGENTINA FACTURA ELECTRONICA](argentina-factura-electronica.md)
