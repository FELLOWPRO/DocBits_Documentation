---
description: "Supporto per documenti elettronici OIOUBL 2.1 in DocBits"
---

# 🇩🇰 OIOUBL 2.1

Usate questa pagina quando fornitori danesi inviano file OIOUBL 2.1. DocBits legge l’XML UBL e lo usa per l’anteprima e per i campi della fattura.

{% hint style="info" %}
OIOUBL e [Peppol BIS](peppol-bis-3-0.md) sono profili distinti. La sola sintassi UBL non indica che un file sia OIOUBL: verificate quindi l’identificatore del profilo nel file.
{% endhint %}

| Proprietà | Valore |
| --- | --- |
| **Paese / Regione** | Danimarca |
| **Tipi di documento** | Fattura, nota di credito, sollecito, estratto conto |
| **Formato** | UBL 2.1 XML |
| **Standard** | OIOUBL 2.1 |

OIOUBL 2.1 è la versione attuale dello standard danese per la fatturazione elettronica. Basato su OASIS UBL 2.1, estende lo standard internazionale con regole di business specifiche per la Danimarca e le liste di codici richieste dal settore pubblico danese.

## Come lo gestisce DocBits

DocBits dispone di una voce di formato dedicata a questo standard (etichetta esatta: `OIOUBL 2.1`). Per le fatture sono disponibili classificazione, trasformazione, anteprima e percorsi di estrazione. I componenti di configurazione esatti sono elencati nella [guida Danimarca](denmark.md). Potete verificare o sostituire la mappatura in **Impostazioni → Elaborazione Documenti → Tipi di documento → E-Doc**; le impostazioni della vostra organizzazione hanno la precedenza su quelle predefinite.

## Limiti

* Note di credito: nell’elenco delle regole questo formato non ha una voce separata per le note di credito. Una trasformazione può classificare una nota di credito tramite la mappatura delle fatture: provate quindi una nota di credito rappresentativa prima di fare affidamento su di essa.
* Sollecito (Reminder) ed estratto conto (Statement) sono tipi di documento dello standard OIOUBL. Nell’elenco delle regole esiste solo una voce per le fatture: provate quindi questi tipi di documento prima di fare affidamento su di essi.

## Anteprima predefinita

<figure><img src="../../../../../../.gitbook/assets/denmark-oioubl-preview.png" alt="Anteprima di una fattura OIOUBL 2.1 in DocBits"><figcaption><p>Anteprima predefinita DocBits per una fattura OIOUBL 2.1 della Danimarca</p></figcaption></figure>

## Correlati

* [Documenti elettronici supportati](./)
* [Guida Danimarca](denmark.md)
* [Denmark OIOUBL](denmark-oioubl.md)
