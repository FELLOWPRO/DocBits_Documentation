---
description: "Facturae ha voci generiche, 3.2, 3.2.1 e 3.2.2."
---

# Spagna

Usa questa guida per vedere quali formati di fattura elettronica DocBits ha configurato per la Spagna, quali versioni e sintassi coprono le voci e dove trovarle nelle impostazioni. Indica che cosa controllare prima di provare una fattura elettronica in arrivo da questo paese.

[Tutti i paesi e ambito del supporto](README.md)

## Varianti e limiti delle versioni

Facturae ha voci generiche, 3.2, 3.2.1 e 3.2.2.

**Sintassi:** XML

Controlla lo spazio dei nomi e la versione dello schema. L’estrazione di un file XML firmato non verifica, di per sé, la firma né l’accettazione da parte di FACe.

## Formati e componenti

Ogni formato della tabella ha configurati tutti e quattro i componenti (riconoscimento, Transformation, Preview ed Extraction Paths). Il tipo di documento è il tipo con cui viene cercata la configurazione. Una Transformation può comunque classificare una nota di credito tramite una mappatura Fattura: prova quindi una nota di credito e controlla il tipo di documento memorizzato.

| Formato | Tipo di documento |
| --- | --- |
| `FACTURAE` | Fattura |
| `FACTURAE 3.2` | Fattura |
| `FACTURAE 3.2.1` | Fattura |
| `FACTURAE 3.2.2` | Fattura |

## Video dimostrativo

Questo breve video illustra la scelta del formato e la configurazione per la Spagna.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_spain/v2/it.mp4" %}

## Verificare un formato nell’organizzazione

Conserva l’XML originale (o il PDF con il relativo XML incorporato) e leggi la versione o il profilo dichiarati. Poi apri **Impostazioni → Elaborazione dei documenti → Tipi di Documento → Fattura → E-Doc** e cerca l’etichetta esatta del formato indicata nella tabella qui sopra. La procedura generale, compresi la prova e l’attivazione sicura, è descritta in [Verificare un formato nell’organizzazione](README.md#verificare-un-formato-nellorganizzazione). Il significato dei componenti è spiegato in [Leggere correttamente la matrice di supporto](README.md#leggere-correttamente-la-matrice-di-supporto).

## Riferimento al formato correlato

* [🇪🇸 FACTURAE](facturae.md)
