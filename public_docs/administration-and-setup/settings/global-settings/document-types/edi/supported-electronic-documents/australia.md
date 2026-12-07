---
description: "PINT A-NZ ha voci di regole per fatture e note di credito condivise con la Nuova Zelanda."
---

# Australia

Usa questa guida per vedere quali formati di fattura elettronica DocBits ha configurato per l'Australia, quali versioni e sintassi coprono le voci e dove trovarli nelle impostazioni. Indica cosa controllare prima di testare una fattura elettronica in arrivo da l'Australia.

[Tutti i paesi e ambito del supporto](README.md)

## Varianti e limiti delle versioni

PINT A-NZ ha voci di regole per fatture e note di credito condivise con la Nuova Zelanda.

**Sintassi:** UBL XML

L’etichetta della famiglia attiva non ha un numero di pubblicazione PINT fisso. Verificate gli identificatori di personalizzazione e di profilo; la consegna tramite rete è un’integrazione separata.

## Formati e componenti

Ogni formato nella tabella ha tutti e quattro i componenti configurati (riconoscimento, Transformation, Preview ed Extraction Paths). Il tipo di documento è il tipo con cui viene cercata la configurazione. Una Transformation può comunque classificare una nota di credito tramite una mappatura Invoice, quindi testa una nota di credito e controlla il tipo di documento memorizzato.

| Formato | Tipo di documento |
| --- | --- |
| `PINT A-NZ` | Nota di credito |
| `PINT A-NZ` | Fattura |

## Video

Questo breve video illustra la scelta del formato e la configurazione per l'Australia.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_australia/v2/it.mp4" %}

## Verificare un formato nell'organizzazione

Conserva l'XML originale (o il PDF con il relativo XML incorporato) e leggine la versione o il profilo dichiarati. Poi apri **Impostazioni → Elaborazione dei documenti → Tipi di Documento → Fattura → E-Doc** e cerca l'etichetta esatta del formato dalla tabella qui sopra. La procedura generale, compresi il test e l'attivazione sicura, è descritta in [Verificare un formato nell'organizzazione](README.md#verificare-un-formato-nellorganizzazione). Il significato dei componenti è spiegato in [Leggere correttamente la matrice di supporto](README.md#leggere-correttamente-la-matrice-di-supporto).

## Riferimento al formato correlato

* [🇦🇺 AUNZ PINT](aunz-pint.md)
* [🇦🇺 AUNZ PINT SELF-BILLING](aunz-pint-self-billing.md)
* [🇦🇺 PINT A-NZ](pint-a-nz.md)
