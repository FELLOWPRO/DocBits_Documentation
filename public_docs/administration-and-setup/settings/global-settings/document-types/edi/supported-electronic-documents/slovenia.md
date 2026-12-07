---
description: "e-SLOG 1.6 e 2.0 hanno voci separate."
---

# Slovenia

Questa guida mostra quali formati di fattura elettronica DocBits ha configurato per questo paese (Slovenia), quali versioni e sintassi coprono le voci e dove trovarle nelle impostazioni. Indica che cosa verificare prima di provare una fattura elettronica in arrivo da questo paese.

[Tutti i paesi e ambito del supporto](./)

## Varianti e limiti delle versioni

e-SLOG 1.6 e 2.0 hanno voci separate.

**Sintassi:** XML

Le due versioni hanno strutture XML diverse. Abbinate lo schema sorgente anziché scegliere una regola dal nome del file.

## Formati e componenti

Ogni formato della tabella ha configurati tutti e quattro i componenti (riconoscimento, Trasformazione, Anteprima e Percorsi di estrazione). Il tipo di documento è il tipo con cui viene cercata la configurazione. Una Trasformazione può comunque classificare una nota di credito tramite una mappatura di fattura: provate quindi una nota di credito e verificate il tipo di documento memorizzato.

| Formato | Tipo di documento |
| --- | --- |
| `E-SLOG 1.6` | Fattura |
| `E-SLOG 2.0` | Fattura |

## Video di presentazione

Questo breve video illustra la scelta del formato e la configurazione per questo paese (Slovenia).

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_slovenia/v2/it.mp4" %}

## Verificare un formato nell’organizzazione

Conservate l’XML originale (o il PDF con il relativo XML incorporato) e leggetene la versione o il profilo dichiarati. Aprite poi **Impostazioni → Elaborazione Documenti → Tipi di documento → Fattura → E-Doc** e cercate l’etichetta esatta del formato indicata nella tabella qui sopra. La procedura generale, compresi i test e l’attivazione sicura, è descritta in [Verificare un formato nell’organizzazione](README.md#verificare-un-formato-nellorganizzazione). Il significato dei componenti è spiegato in [Leggere correttamente la matrice di supporto](README.md#leggere-correttamente-la-matrice-di-supporto).

## Riferimento al formato correlato

* [eSLOG 1.6 e 2.0](../eslog-1.6-and-2.0.md)
