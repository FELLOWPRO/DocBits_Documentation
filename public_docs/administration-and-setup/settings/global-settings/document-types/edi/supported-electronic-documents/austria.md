---
description: "ebInterface 4.3, 5.0, 6.0 e 6.1 hanno voci separate."
---

# Austria

Usa questa guida per vedere quali formati di fattura elettronica DocBits ha configurato per l'Austria, quali versioni e sintassi coprono le voci e dove trovarli nelle impostazioni. Indica cosa controllare prima di testare una fattura elettronica in arrivo da l'Austria.

[Tutti i paesi e ambito del supporto](README.md)

## Varianti e limiti delle versioni

ebInterface 4.3, 5.0, 6.0 e 6.1 hanno voci separate.

**Sintassi:** XML

Abbinate lo spazio dei nomi XML alla versione configurata. Uno spazio dei nomi diverso può richiedere un’altra mappatura.

## Formati e componenti

Ogni formato nella tabella ha tutti e quattro i componenti configurati (riconoscimento, Transformation, Preview ed Extraction Paths). Il tipo di documento è il tipo con cui viene cercata la configurazione. Una Transformation può comunque classificare una nota di credito tramite una mappatura Invoice, quindi testa una nota di credito e controlla il tipo di documento memorizzato.

| Formato | Tipo di documento |
| --- | --- |
| `EBINTERFACE 4.3` | Fattura |
| `EBINTERFACE 5.0` | Fattura |
| `EBINTERFACE 6.0` | Fattura |
| `EBINTERFACE 6.1` | Fattura |

## Video

Questo breve video illustra la scelta del formato e la configurazione per l'Austria.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_austria/v2/it.mp4" %}

## Verificare un formato nell'organizzazione

Conserva l'XML originale (o il PDF con il relativo XML incorporato) e leggine la versione o il profilo dichiarati. Poi apri **Impostazioni → Elaborazione dei documenti → Tipi di Documento → Fattura → E-Doc** e cerca l'etichetta esatta del formato dalla tabella qui sopra. La procedura generale, compresi il test e l'attivazione sicura, è descritta in [Verificare un formato nell'organizzazione](README.md#verificare-un-formato-nellorganizzazione). Il significato dei componenti è spiegato in [Leggere correttamente la matrice di supporto](README.md#leggere-correttamente-la-matrice-di-supporto).

## Riferimento al formato correlato

* [🇦🇹 AUSTRIA EBINTERFACE](austria-ebinterface.md)
