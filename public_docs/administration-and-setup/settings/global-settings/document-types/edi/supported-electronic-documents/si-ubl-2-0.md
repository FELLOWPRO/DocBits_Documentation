---
description: "Supporto documenti elettronici SI-UBL 2.0 in DocBits"
---

# 🇳🇱 SI-UBL 2.0

Usate questa pagina quando fornitori olandesi inviano fatture SI-UBL 2.0. DocBits legge l’XML UBL e lo usa per l’anteprima e per i campi della fattura.

{% hint style="info" %}
Un file UBL non è automaticamente SI-UBL 2.0. DocBits riconosce lo standard olandese dal suo identificatore di personalizzazione: verificate quindi tale identificatore nel file e la mappatura nazionale corrispondente.
{% endhint %}

| Proprietà | Valore |
| --- | --- |
| **Paese / Regione** | Paesi Bassi |
| **Tipi di documento** | Fattura, nota di credito |
| **Formato** | UBL 2.1 XML |
| **Standard** | SI-UBL 2.0 (Standaard Invoice - UBL) |

SI-UBL 2.0 è lo standard olandese di fatturazione elettronica basato su OASIS UBL 2.1. È gestito da NLCIUS (Netherlands Core Invoice Usage Specification) ed è allineato alla norma EN 16931. SI-UBL è ampiamente utilizzato nelle transazioni B2G e B2B olandesi, in particolare tramite la rete Peppol.

## Come lo gestisce DocBits

DocBits dispone di una voce di formato dedicata a questo standard (etichetta esatta: `SI-UBL 2.0`). Per le fatture sono disponibili classificazione, trasformazione, anteprima e percorsi di estrazione. I componenti di configurazione esatti sono elencati nella [guida Paesi Bassi](netherlands.md). Potete verificare o sostituire la mappatura in **Impostazioni → Elaborazione Documenti → Tipi di documento → E-Doc**; le impostazioni della vostra organizzazione hanno la precedenza su quelle predefinite.

## Limiti

* Note di credito: nell’elenco delle regole questo formato non ha una voce separata per le note di credito. Una trasformazione può classificare una nota di credito tramite la mappatura delle fatture: provate quindi una nota di credito rappresentativa prima di fare affidamento su di essa.

## Anteprima predefinita

<figure><img src="../../../../../../.gitbook/assets/si-ubl-2-0-preview.png" alt="Anteprima fattura SI-UBL 2.0 in DocBits"><figcaption><p>Anteprima DocBits predefinita per una fattura olandese SI-UBL 2.0</p></figcaption></figure>

## Correlati

* [Documenti elettronici supportati](./)
* [Guida Paesi Bassi](netherlands.md)
