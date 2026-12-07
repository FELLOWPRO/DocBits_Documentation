---
description: "Colombia Factura Electronica e Documento Soporte hanno voci separate."
---

# Colombia

Questa pagina elenca i formati di documento elettronico che DocBits ha configurato per questo paese (Colombia), le etichette esatte dei formati da cercare nelle Impostazioni e i componenti di configurazione disponibili per ciascuno. Come verificare e provare un formato è descritto nella [panoramica](README.md#verificare-un-formato-nellorganizzazione).

[Tutti i paesi e ambito del supporto](README.md)

## Video esplicativo del paese

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_colombia/v2/it.mp4" %}

[Sottotitoli (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_colombia/v2/it.vtt)

## Varianti e limiti delle versioni

Colombia Factura Electronica e Documento Soporte hanno voci separate.

**Sintassi:** UBL XML

La voce di classificazione delle note di credito non ha un insieme di componenti di estrazione dedicato nello stato esaminato. Confermate la mappatura effettivamente utilizzata anziché dedurre il supporto dalla voce per le fatture.

Le tabelle riflettono una verifica della configurazione di ottobre 2026. Elencano le regole e i componenti di configurazione disponibili, senza certificare ogni file, requisito legale o distribuzione in produzione. Vedere [come leggere la matrice dei componenti](README.md#leggere-la-matrice-dei-componenti-nelle-pagine-dei-paesi).

## Matrice delle regole e dei componenti esaminati

| Etichetta esatta del formato | Tipo di documento | Componenti disponibili (C / T / P / E) |
| --- | --- | --- |
| `COLOMBIA FACTURA ELECTRONICA` | `CREDIT_NOTE` | C / — / — / — |
| `COLOMBIA DOCUMENTO SOPORTE` | `INVOICE` | C / T / P / E |
| `COLOMBIA FACTURA ELECTRONICA` | `INVOICE` | C / T / P / E |

C = classificazione, T = Trasformazione, P = Anteprima, E = Percorsi di estrazione. Un trattino indica che per questo formato e questo tipo di documento non è stato rilevato alcun componente dedicato. Dettagli: [leggere la matrice dei componenti](README.md#leggere-la-matrice-dei-componenti-nelle-pagine-dei-paesi).

## Trovare la mappatura in DocBits

<figure><img src="../../../../../../.gitbook/assets/edocs-support-colombia-it.png" alt="Elenco E-Doc nelle Impostazioni con COLOMBIA FACTURA ELECTRONICA e i relativi componenti di configurazione"><figcaption><p>Il formato rappresentativo nell’elenco E-Doc con i relativi componenti di configurazione. Le altre versioni sono elencate nella matrice.</p></figcaption></figure>

## Provare prima della messa in produzione

Provate un file sorgente rappresentativo prima di fare affidamento su un formato, come descritto in [Verificare un formato nell’organizzazione](README.md#verificare-un-formato-nellorganizzazione) e in [Verifiche di accettazione](README.md#verifiche-di-accettazione).

## Riferimento al formato correlato

* [🇨🇴 COLOMBIA DIAN](colombia-dian.md)
