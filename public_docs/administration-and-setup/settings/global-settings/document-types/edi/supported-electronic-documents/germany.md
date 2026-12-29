---
description: "XRechnung ha tredici versioni da 1.0 a 3.0.2, ciascuna in CII e UBL (26 etichette di versione e sintassi), più voci separate di nota di credito CII per le ultime tre versioni. ZUGFeRD comprende profili precedenti e voci 2.5 CII e UBL."
---

# Germania

Questa guida mostra quali formati di fattura elettronica DocBits ha configurato per questo paese (Germania), quali versioni e sintassi coprono le voci e dove trovarle nelle impostazioni. Indica che cosa verificare prima di provare una fattura elettronica in arrivo da questo paese.

[Tutti i paesi e ambito del supporto](.)

## Varianti e limiti delle versioni

XRechnung ha tredici etichette di versione da 1.0 a 3.0.2, ciascuna in CII e UBL. ZUGFeRD comprende profili precedenti e voci 2.5 CII e UBL.

**Sintassi:** CII / UBL / PDF + XML

Sintassi, versione di pubblicazione e profilo sono scelte diverse. Non deducete una pubblicazione Factur-X dal marcatore condiviso 1p0.

## Formati e componenti

Ogni formato della tabella ha configurati tutti e quattro i componenti (riconoscimento, Trasformazione, Anteprima e Percorsi di estrazione). Il tipo di documento è il tipo con cui viene cercata la configurazione. Una Trasformazione può comunque classificare una nota di credito tramite una mappatura di fattura: provate quindi una nota di credito e verificate il tipo di documento memorizzato.

### XRechnung

XRechnung è lo standard tedesco per le fatture elettroniche destinate agli enti pubblici e ai loro fornitori. Si basa sulla EN 16931 ed è disponibile in due sintassi, **CII** e **UBL**. DocBits dispone di un’etichetta di formato per ogni versione elencata di seguito in entrambe le sintassi (26 etichette). Per le versioni 3.0, 3.0.1 e 3.0.2 il formato CII ha anche una voce separata per le note di credito, quindi in totale 29 etichette.

| Versione | Che cos’è | CII | UBL | Nota di credito CII | Nota pratica |
| --- | --- | --- | --- | --- | --- |
| 1.0 | Versione iniziale | Sì | Sì | - | Mantenuta per i documenti storici. |
| 1.1 | Versione iniziale | Sì | Sì | - | Mantenuta per i documenti storici. |
| 1.2 | Versione iniziale | Sì | Sì | - | Mantenuta per i documenti storici. |
| 1.2.1 | Versione iniziale | Sì | Sì | - | Mantenuta per i documenti storici. |
| 1.2.2 | Versione iniziale | Sì | Sì | - | Mantenuta per i documenti storici. |
| 2.0 | Profonda ristrutturazione con regole di validazione aggiornate | Sì | Sì | - | Generazione precedente. |
| 2.0.1 | Versione di correzione degli errori della 2.0 | Sì | Sì | - | Generazione precedente. |
| 2.1 | Regole di validazione Schematron potenziate | Sì | Sì | - | Generazione precedente. |
| 2.2 | Regole di business aggiuntive | Sì | Sì | - | Generazione precedente. |
| 2.3 | Allineamento a Peppol | Sì | Sì | - | Generazione precedente. |
| 3.0 | Generazione attuale, allineata agli ultimi aggiornamenti della EN 16931 | Sì | Sì | Sì | Da usare per i nuovi documenti, a meno che il fornitore non invii una versione precedente. |
| 3.0.1 | Versione di manutenzione della 3.0 (correzioni, regole di business aggiornate e validazione Schematron) | Sì | Sì | Sì | Stessa famiglia della 3.0. |
| 3.0.2 | Versione di manutenzione della 3.0 (correzioni, regole di business aggiornate e validazione Schematron) | Sì | Sì | Sì | Stessa famiglia della 3.0. |

La versione utilizzata dal fornitore è dichiarata all’interno dell’XML (identificatore di personalizzazione). Per cercare l’etichetta di formato corrispondente usate la versione presente nel file, non quella che vi aspettate. L’etichetta di formato da cercare nelle Impostazioni ha la forma `XRECHNUNG <version> <CII or UBL>`, ad esempio `XRECHNUNG 3.0.2 UBL`.

La mappatura dei campi e la configurazione sono descritte nella [panoramica XRechnung](../xrechnung/README.md) e in [Mappatura dei campi XRechnung](../xrechnung/mapping-xrechnung-in-docbits/README.md).

#### Anteprime predefinite

<figure><img src="../../../../../../.gitbook/assets/xrechnung-cii-preview.png" alt="Anteprima predefinita di DocBits di una fattura XRechnung in sintassi CII"><figcaption><p>Anteprima predefinita di DocBits di una fattura XRechnung CII (il layout dell’anteprima è lo stesso per tutte le versioni).</p></figcaption></figure>

<figure><img src="../../../../../../.gitbook/assets/xrechnung-ubl-preview.png" alt="Anteprima predefinita di DocBits di una fattura XRechnung in sintassi UBL"><figcaption><p>Anteprima predefinita di DocBits di una fattura XRechnung UBL (il layout dell’anteprima è lo stesso per tutte le versioni).</p></figcaption></figure>

### Documenti d’ordine XRechnung

| Formato | Tipo di documento |
| --- | --- |
| `XRECHNUNG ORDER` | Ordine di acquisto |
| `XRECHNUNG ORDER RESPONSE` | Conferma d’ordine |

### ZUGFeRD e altri

| Formato | Tipo di documento |
| --- | --- |
| `EDNA UTILITY CII` | Fattura |
| `ZUGFERD 1.0 BASIC` | Fattura |
| `ZUGFERD 1.0 COMFORT` | Fattura |
| `ZUGFERD 1.0 EXTENDED` | Fattura |
| `ZUGFERD 2.2` | Fattura |
| `ZUGFERD 2.3.2` | Fattura |
| `ZUGFERD 2.4` | Fattura |
| `ZUGFERD 2.5 CII` | Fattura |
| `ZUGFERD 2.5 UBL` | Fattura |

<details>

<summary>Ulteriori etichette di configurazione</summary>

Queste etichette hanno voci di configurazione, ma nessuna regola di riconoscimento autonoma. Una famiglia generica o un’identificazione più precisa può selezionare un percorso compatibile. La loro sola presenza non dimostra il rilevamento automatico di quella pubblicazione o di quel profilo.

* `ZUGFERD 1.0`
* `ZUGFERD 2.1 BASIC`
* `ZUGFERD 2.1 BASIC WL`
* `ZUGFERD 2.1 EN16931`
* `ZUGFERD 2.1 EXTENDED`
* `ZUGFERD 2.1 MINIMUM`
* `ZUGFERD 2.2 BASIC`
* `ZUGFERD 2.2 BASIC WL`
* `ZUGFERD 2.2 EN16931`
* `ZUGFERD 2.2 EXTENDED`
* `ZUGFERD 2.2 MINIMUM`
* `ZUGFERD 2.3`
* `ZUGFERD 2.3 BASIC`
* `ZUGFERD 2.3 BASIC WL`
* `ZUGFERD 2.3 EN16931`
* `ZUGFERD 2.3 EXTENDED`
* `ZUGFERD 2.3 MINIMUM`
* `ZUGFERD 2.3.2 BASIC`
* `ZUGFERD 2.3.2 BASIC WL`
* `ZUGFERD 2.3.2 EN16931`
* `ZUGFERD 2.3.2 EXTENDED`
* `ZUGFERD 2.3.2 MINIMUM`
* `ZUGFERD 2.4 BASIC`
* `ZUGFERD 2.4 BASIC WL`
* `ZUGFERD 2.4 EN16931`
* `ZUGFERD 2.4 EXTENDED`
* `ZUGFERD 2.4 MINIMUM`
* `ZUGFERD 2.5 CII BASIC`
* `ZUGFERD 2.5 CII BASIC WL`
* `ZUGFERD 2.5 CII EN16931`
* `ZUGFERD 2.5 CII EXTENDED`
* `ZUGFERD 2.5 CII MINIMUM`
* `ZUGFERD 2.5 UBL BASIC`
* `ZUGFERD 2.5 UBL BASIC WL`
* `ZUGFERD 2.5 UBL EN16931`
* `ZUGFERD 2.5 UBL EXTENDED`
* `ZUGFERD 2.5 UBL MINIMUM`

</details>

Per le regole sui numeri di versione di Factur-X e ZUGFeRD vedere [Factur-X / ZUGFeRD: non inventare una versione di pubblicazione](README.md#factur-x--zugferd-non-inventare-una-versione-di-pubblicazione).

## Video di presentazione

Questo breve video illustra la scelta del formato e la configurazione per questo paese (Germania).

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_germany/v2/it.mp4" %}

## Verificare un formato nell’organizzazione

Conservate l’XML originale (o il PDF con il relativo XML incorporato) e leggetene la versione o il profilo dichiarati. Aprite poi **Impostazioni → Elaborazione Documenti → Tipi di documento → Fattura → E-Doc** e cercate l’etichetta esatta del formato indicata nella tabella qui sopra. La procedura generale, compresi i test e l’attivazione sicura, è descritta in [Verificare un formato nell’organizzazione](README.md#verificare-un-formato-nellorganizzazione). Il significato dei componenti è spiegato in [Leggere correttamente la matrice di supporto](README.md#leggere-correttamente-la-matrice-di-supporto).

## Riferimento al formato correlato

<details>

<summary>Pagine di dettaglio per ciascun formato</summary>

* [🇩🇪 XRECHNUNG, all versions 1.0 to 3.0.2 (CII and UBL)](germany.md#xrechnung)
* [Panoramica e configurazione di ZUGFeRD](../zugferd/README.md)
* [🇩🇪 ZUGFERD 1.0](zugferd-1-0.md)
* [🇩🇪 ZUGFERD 2.2](zugferd-2-2.md)
* [🇩🇪 ZUGFERD 2.3](zugferd-2-3.md)
* [🇩🇪 ZUGFERD 2.3.2](zugferd-2-3-2.md)
* [🇩🇪 ZUGFERD 2.5](zugferd-2-5.md)

</details>
