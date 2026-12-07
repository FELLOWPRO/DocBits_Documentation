---
description: "Supporto in DocBits per il documento elettronico KSEF (generico, FA2 e FA3)"
---

# 🇵🇱 KSEF

Usate questa pagina quando fornitori polacchi inviano fatture come XML KSeF. DocBits legge l’XML e lo usa per l’anteprima e per i campi della fattura. Questa pagina riguarda la voce KSeF generica e le versioni di schema FA(2) e FA(3).

{% hint style="info" %}
FA(2) e FA(3) usano strutture diverse: verificate quindi quale schema usa il vostro file e provate la voce corrispondente. La lettura di un file non invia una fattura a KSeF e un file letto correttamente non dimostra che KSeF lo abbia accettato.
{% endhint %}

| Proprietà | Valore |
| --- | --- |
| **Paese / Regione** | Polonia |
| **Tipi di documento** | Fattura, nota di credito, fattura correttiva |
| **Formato** | XML |
| **Standard** | KSeF (Krajowy System e-Faktur) |

KSeF è il Sistema nazionale polacco di fatturazione elettronica, gestito dal Ministero delle Finanze e utilizzato dalle imprese polacche registrate ai fini IVA.

## Voci e versioni

| Etichetta esatta del formato | Schema | Tipi di documento |
| --- | --- | --- |
| `KSEF` | Voce generica | Fattura, nota di credito, fattura correttiva |
| `KSEF FA2` | FA(2), la seconda versione dello schema. Definisce la struttura XML delle fatture strutturate (faktury): dati di venditore e acquirente, righe articolo, aliquote IVA e condizioni di pagamento. | Fattura, fattura correttiva |
| `KSEF FA3` | FA(3), l’ultima versione dello schema. Aggiunge ulteriori tipi di documento, una gestione migliorata delle fatture correttive e regole di validazione aggiornate in linea con la normativa IVA polacca. | Fattura, fattura correttiva |

## Come lo gestisce DocBits

Ogni voce della tabella ha una propria regola con classificazione, trasformazione, anteprima e percorsi di estrazione per le fatture. I componenti di configurazione esatti sono elencati nella [guida Polonia](poland.md). Potete verificare o sostituire la mappatura in **Impostazioni → Elaborazione Documenti → Tipi di documento → E-Doc**; le impostazioni della vostra organizzazione hanno la precedenza su quelle predefinite.

## Limiti

* Provate fatture correttive rappresentative per lo schema che ricevete (FA(2) o FA(3)).

## Anteprima predefinita

<figure><img src="../../../../../../.gitbook/assets/ksef-preview.png" alt="Anteprima di una fattura KSeF FA(3) in DocBits"><figcaption><p>Anteprima predefinita di DocBits di una fattura polacca KSeF FA(3)</p></figcaption></figure>

## Correlati

* [Documenti elettronici supportati](./)
* [Guida Polonia](poland.md)
