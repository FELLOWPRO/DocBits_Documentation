---
description: "PINT A-NZ ha voci di regole per fatture e note di credito condivise con l’Australia."
---

# Nuova Zelanda

Questa guida mostra quali formati di fattura elettronica DocBits ha configurato per questo paese (Nuova Zelanda), quali versioni e sintassi coprono le voci e dove trovarle nelle impostazioni. Indica che cosa verificare prima di provare una fattura elettronica in arrivo da questo paese.

[Tutti i paesi e ambito del supporto](./)

## Varianti e limiti delle versioni

PINT A-NZ ha voci di regole per fatture e note di credito condivise con l’Australia.

**Sintassi:** UBL XML

L’etichetta della famiglia attiva non ha un numero di pubblicazione PINT fisso. Verificate gli identificatori di personalizzazione e di profilo; la consegna tramite rete è un’integrazione separata.

## Formati e componenti

Ogni formato della tabella ha configurati tutti e quattro i componenti (riconoscimento, Trasformazione, Anteprima e Percorsi di estrazione). Il tipo di documento è il tipo con cui viene cercata la configurazione. Una Trasformazione può comunque classificare una nota di credito tramite una mappatura di fattura: provate quindi una nota di credito e verificate il tipo di documento memorizzato.

| Formato | Tipo di documento |
| --- | --- |
| `PINT A-NZ` | Nota di credito |
| `PINT A-NZ` | Fattura |

## Video di presentazione

Questo breve video illustra la scelta del formato e la configurazione per questo paese (Nuova Zelanda).

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_new_zealand/v2/it.mp4" %}

## Verificare un formato nell’organizzazione

Conservate l’XML originale (o il PDF con il relativo XML incorporato) e leggetene la versione o il profilo dichiarati. Aprite poi **Impostazioni → Elaborazione Documenti → Tipi di documento → Fattura → E-Doc** e cercate l’etichetta esatta del formato indicata nella tabella qui sopra. La procedura generale, compresi i test e l’attivazione sicura, è descritta in [Verificare un formato nell’organizzazione](README.md#verificare-un-formato-nellorganizzazione). Il significato dei componenti è spiegato in [Leggere correttamente la matrice di supporto](README.md#leggere-correttamente-la-matrice-di-supporto).
