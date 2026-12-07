---
description: "Supporto documenti elettronici PHILIPPINES EIS in DocBits"
---

# 🇵🇭 PHILIPPINES EIS

Usate questa pagina quando ricevete documenti dal sistema filippino di fatturazione elettronica (Electronic Invoicing System, EIS). DocBits legge il payload XML e lo usa per l’anteprima e per i campi della fattura.

{% hint style="info" %}
La voce non ha un numero di pubblicazione. Verificate lo schema del payload e il tipo di documento prima di fare affidamento su questa voce EIS generica. La lettura di un file non invia nulla al BIR e un file letto correttamente non dimostra che il BIR lo abbia accettato.
{% endhint %}

| Proprietà | Valore |
| --- | --- |
| **Paese / Regione** | Filippine |
| **Tipi di documento** | Fattura, Ricevuta ufficiale |
| **Formato** | XML |
| **Standard** | EIS (Electronic Invoicing System - BIR) |

Philippines EIS è il sistema di fatturazione elettronica (Electronic Invoicing System) gestito dal Bureau of Internal Revenue (BIR). Mira a digitalizzare la fatturazione e il rilascio di ricevute per le imprese filippine e richiede la trasmissione elettronica dei dati di vendita al sistema del BIR per il monitoraggio della conformità fiscale.

## Come lo gestisce DocBits

DocBits dispone di una voce di formato dedicata a questo standard (etichetta esatta: `PHILIPPINES EIS`). Per le fatture sono disponibili classificazione, trasformazione, anteprima e percorsi di estrazione. I componenti di configurazione esatti sono elencati nella [guida Filippine](philippines.md). Potete verificare o sostituire la mappatura in **Impostazioni → Elaborazione Documenti → Tipi di documento → E-Doc**; le impostazioni della vostra organizzazione hanno la precedenza su quelle predefinite.

## Limiti

* Note di credito: nell’elenco delle regole questo formato non ha una voce separata per le note di credito. Una trasformazione può classificare una nota di credito tramite la mappatura delle fatture: provate quindi una nota di credito rappresentativa prima di fare affidamento su di essa.
* Per questa voce è documentato solo il percorso XML. I payload JSON non sono descritti come supportati.

## Anteprima predefinita

<figure><img src="../../../../../../.gitbook/assets/philippines-eis-preview.png" alt="Anteprima fattura Philippines EIS in DocBits"><figcaption><p>Anteprima DocBits predefinita per una fattura Philippines EIS</p></figcaption></figure>

## Correlati

* [Documenti elettronici supportati](./)
* [Guida Filippine](philippines.md)
