---
description: Supporto documenti elettronici TAIWAN EGUI in DocBits
---

# 🇹🇼 TAIWAN EGUI

Usa questa pagina quando ricevi fatture uniformi governative di Taiwan (eGUI) in formato XML. DocBits legge l’XML e lo utilizza per l’anteprima e per i campi della fattura.

{% hint style="info" %}
La voce copre eGUI come famiglia unica, senza numero di versione. Controlla lo schema XML effettivo del tuo file e prova fatture elettroniche rappresentative.
{% endhint %}

| Proprietà             | Valore                                       |
| --------------------- | -------------------------------------------- |
| **Paese / Regione**   | Taiwan                                       |
| **Tipi di documento** | Fattura (Uniform Invoice), Nota di credito   |
| **Formato**           | XML                                          |
| **Standard**          | eGUI (Electronic Government Uniform Invoice) |

Taiwan eGUI è il sistema elettronico della fattura uniforme governativa (Government Uniform Invoice) gestito dal Ministero delle Finanze. È uno standard di fatturazione elettronica obbligatorio per tutte le transazioni commerciali a Taiwan, con fatture archiviate sulla piattaforma governativa e identificate da un formato di numero fattura univoco.

## Come DocBits gestisce il formato

DocBits dispone di una voce di formato dedicata per questo standard (etichetta esatta: `TAIWAN EGUI`). Per le fatture sono disponibili classificazione, transformation, preview ed extraction paths. La [guida Taiwan](taiwan.md) elenca i componenti di configurazione esatti. Puoi verificare o sostituire la mappatura in **Impostazioni → Elaborazione dei documenti → Tipi di Documento → E-Doc**; le impostazioni della tua organizzazione hanno la precedenza su quelle predefinite.

## Limiti

* Note di credito: l’elenco delle regole non contiene una voce separata per le note di credito per questo formato. Una transformation può classificare una nota di credito tramite la mappatura delle fatture: prova quindi una nota di credito rappresentativa prima di fare affidamento su di essa.

## Anteprima predefinita

<figure><img src="../../../../../../.gitbook/assets/taiwan-egui-preview.png" alt="Anteprima fattura Taiwan eGUI in DocBits"><figcaption><p>Anteprima DocBits predefinita per una fattura Taiwan eGUI</p></figcaption></figure>

## Correlati

* [Documenti elettronici supportati](./)
* [Guida Taiwan](taiwan.md)
