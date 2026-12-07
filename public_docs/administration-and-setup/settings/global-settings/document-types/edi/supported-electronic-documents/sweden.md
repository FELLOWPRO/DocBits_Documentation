---
description: "Svefaktura 1.0 è la voce svedese indicata."
---

# Svezia

Usa questa guida per vedere quali formati di fattura elettronica DocBits ha configurato per la Svezia, quali versioni e sintassi coprono le voci e dove trovarle nelle impostazioni. Indica che cosa controllare prima di provare una fattura elettronica in arrivo da questo paese.

[Tutti i paesi e ambito del supporto](README.md)

## Varianti e limiti delle versioni

Svefaktura 1.0 è la voce svedese indicata.

**Sintassi:** XML

Tieni questa famiglia precedente distinta da Peppol BIS Billing 3.0. Verifica quale profilo si aspetta il destinatario.

## Formati e componenti

Ogni formato della tabella ha configurati tutti e quattro i componenti (riconoscimento, Transformation, Preview ed Extraction Paths). Il tipo di documento è il tipo con cui viene cercata la configurazione. Una Transformation può comunque classificare una nota di credito tramite una mappatura Fattura: prova quindi una nota di credito e controlla il tipo di documento memorizzato.

| Formato | Tipo di documento |
| --- | --- |
| `SVEFAKTURA 1.0` | Fattura |

## Video dimostrativo

Questo breve video illustra la scelta del formato e la configurazione per la Svezia.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_sweden/v2/it.mp4" %}

## Verificare un formato nell’organizzazione

Conserva l’XML originale (o il PDF con il relativo XML incorporato) e leggi la versione o il profilo dichiarati. Poi apri **Impostazioni → Elaborazione dei documenti → Tipi di Documento → Fattura → E-Doc** e cerca l’etichetta esatta del formato indicata nella tabella qui sopra. La procedura generale, compresi la prova e l’attivazione sicura, è descritta in [Verificare un formato nell’organizzazione](README.md#verificare-un-formato-nellorganizzazione). Il significato dei componenti è spiegato in [Leggere correttamente la matrice di supporto](README.md#leggere-correttamente-la-matrice-di-supporto).

## Riferimento al formato correlato

* [🇸🇪 SVEFAKTURA 1.0](svefaktura-1-0.md)
