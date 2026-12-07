---
description: "Factur-X ha voci generiche e specifiche per pubblicazione, tra cui 1.0.05, 1.08 e 1.09. VRBL FR CIUS 1.0 è distinto."
---

# Francia

Questa guida mostra quali formati di fattura elettronica DocBits ha configurato per questo paese (Francia), quali versioni e sintassi coprono le voci e dove trovarle nelle impostazioni. Indica che cosa verificare prima di provare una fattura elettronica in arrivo da questo paese.

[Tutti i paesi e ambito del supporto](./)

## Varianti e limiti delle versioni

Factur-X ha voci generiche e specifiche per pubblicazione, tra cui 1.0.05, 1.08 e 1.09. VRBL FR CIUS 1.0 è distinto.

**Sintassi:** CII / PDF + XML

Il marcatore XML 1p0 e Factur-X XMP Version 1.0 non identificano una versione di pubblicazione. Mantenete l’etichetta generica quando la pubblicazione è sconosciuta.

## Formati e componenti

Ogni formato della tabella ha configurati tutti e quattro i componenti (riconoscimento, Trasformazione, Anteprima e Percorsi di estrazione). Il tipo di documento è il tipo con cui viene cercata la configurazione. Una Trasformazione può comunque classificare una nota di credito tramite una mappatura di fattura: provate quindi una nota di credito e verificate il tipo di documento memorizzato.

| Formato | Tipo di documento |
| --- | --- |
| `FACTURX` | Fattura |
| `FACTURX 1.0.05 - ZUGFERD 2.1` | Fattura |
| `FACTURX 1.0.05 BASIC` | Fattura |
| `FACTURX 1.0.05 EN16931` | Fattura |
| `FACTURX 1.0.05 EXTENDED` | Fattura |
| `FACTURX 1.08 - ZUGFERD 2.4` | Fattura |
| `FACTURX 1.09 - ZUGFERD 2.5` | Fattura |
| `VRBL FR CIUS 1.0` | Fattura |

<details>

<summary>Ulteriori etichette di configurazione</summary>

Queste etichette hanno voci di configurazione, ma nessuna regola di riconoscimento autonoma. Una famiglia generica o un’identificazione più precisa può selezionare un percorso compatibile. La loro sola presenza non dimostra il rilevamento automatico di quella pubblicazione o di quel profilo.

* `FACTURX 1.0.05 BASIC WL`
* `FACTURX 1.0.05 MINIMUM`
* `FACTURX 1.0.06 BASIC`
* `FACTURX 1.0.06 BASIC WL`
* `FACTURX 1.0.06 EN16931`
* `FACTURX 1.0.06 EXTENDED`
* `FACTURX 1.0.06 MINIMUM`
* `FACTURX 1.0.07 BASIC`
* `FACTURX 1.0.07 BASIC WL`
* `FACTURX 1.0.07 EN16931`
* `FACTURX 1.0.07 EXTENDED`
* `FACTURX 1.0.07 MINIMUM`
* `FACTURX 1.0.07.2 - ZUGFERD 2.3.2`
* `FACTURX 1.0.07.2 BASIC`
* `FACTURX 1.0.07.2 BASIC WL`
* `FACTURX 1.0.07.2 EN16931`
* `FACTURX 1.0.07.2 EXTENDED`
* `FACTURX 1.0.07.2 MINIMUM`
* `FACTURX 1.08 BASIC`
* `FACTURX 1.08 BASIC WL`
* `FACTURX 1.08 EN16931`
* `FACTURX 1.08 EXTENDED`
* `FACTURX 1.08 MINIMUM`
* `FACTURX 1.09 BASIC`
* `FACTURX 1.09 BASIC WL`
* `FACTURX 1.09 EN16931`
* `FACTURX 1.09 EXTENDED`
* `FACTURX 1.09 MINIMUM`

</details>

Per le regole sui numeri di versione di Factur-X e ZUGFeRD vedere [Factur-X / ZUGFeRD: non inventare una versione di pubblicazione](README.md#factur-x--zugferd-non-inventare-una-versione-di-pubblicazione).

## Video di presentazione

Questo breve video illustra la scelta del formato e la configurazione per questo paese (Francia).

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_france/v2/it.mp4" %}

## Verificare un formato nell’organizzazione

Conservate l’XML originale (o il PDF con il relativo XML incorporato) e leggetene la versione o il profilo dichiarati. Aprite poi **Impostazioni → Elaborazione Documenti → Tipi di documento → Fattura → E-Doc** e cercate l’etichetta esatta del formato indicata nella tabella qui sopra. La procedura generale, compresi i test e l’attivazione sicura, è descritta in [Verificare un formato nell’organizzazione](README.md#verificare-un-formato-nellorganizzazione). Il significato dei componenti è spiegato in [Leggere correttamente la matrice di supporto](README.md#leggere-correttamente-la-matrice-di-supporto).

## Riferimento al formato correlato

* [🇫🇷 FACTURX](facturx.md)
* [🇫🇷 FACTURX 1.09 - ZUGFERD 2.5](facturx-1-09-zugferd-2-5.md)
