---
description: Supporto documenti elettronici TEAPPSXML in DocBits
---

# 🇫🇮 TEAPPSXML

Usa questa pagina quando fornitori finlandesi inviano fatture come TEAPPSXML. DocBits legge l’XML e lo utilizza per l’anteprima e per i campi della fattura.

{% hint style="info" %}
La voce TEAPPSXML non indica una versione. Controlla la versione del file sorgente prima di fare affidamento sulla mappatura.
{% endhint %}

| Proprietà             | Valore                   |
| --------------------- | ------------------------ |
| **Paese / Regione**   | Finlandia                |
| **Tipi di documento** | Fattura, Nota di credito |
| **Formato**           | XML                      |
| **Standard**          | TEAPPSXML                |

TEAPPSXML è un formato finlandese di fattura in XML. È elencato accanto alle versioni Finvoice 1.3, 2.0, 2.01 e 3.0, che hanno voci proprie; vedi la guida Finlandia.

## Come DocBits gestisce il formato

DocBits dispone di una voce di formato dedicata per questo standard (etichetta esatta: `TEAPPSXML`). Per le fatture sono disponibili classificazione, transformation, preview ed extraction paths. La [guida Finlandia](finland.md) elenca i componenti di configurazione esatti. Puoi verificare o sostituire la mappatura in **Impostazioni → Elaborazione dei documenti → Tipi di Documento → E-Doc**; le impostazioni della tua organizzazione hanno la precedenza su quelle predefinite.

## Limiti

* Note di credito: l’elenco delle regole non contiene una voce separata per le note di credito per questo formato. Una transformation può classificare una nota di credito tramite la mappatura delle fatture: prova quindi una nota di credito rappresentativa prima di fare affidamento su di essa.

## Anteprima predefinita

<figure><img src="../../../../../../.gitbook/assets/finland-teappsxml-preview.png" alt="Anteprima fattura TEAPPSXML in DocBits"><figcaption><p>Anteprima DocBits predefinita per una fattura finlandese TEAPPSXML</p></figcaption></figure>

## Correlati

* [Documenti elettronici supportati](./)
* [Guida Finlandia](finland.md)
