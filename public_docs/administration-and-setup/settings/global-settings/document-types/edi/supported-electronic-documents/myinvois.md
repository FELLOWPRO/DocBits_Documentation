---
description: "Supporto per documenti elettronici MYINVOIS in DocBits"
---

# 🇲🇾 MYINVOIS

Usate questa pagina quando fornitori malesi inviano documenti MyInvois come XML UBL 2.1. DocBits legge l’XML e ne compila i campi della fattura.

{% hint style="info" %}
DocBits legge il percorso XML di questo formato. La piattaforma nazionale accetta anche JSON, ma ciò non significa che l’importazione JSON sia disponibile in questa mappatura DocBits. La lettura di un file non invia nulla all’LHDN e un file letto correttamente non dimostra che l’LHDN lo abbia accettato.
{% endhint %}

| Proprietà | Valore |
| --- | --- |
| **Paese / Regione** | Malesia |
| **Tipi di documento** | Fattura, nota di credito, nota di addebito, fattura autofatturata |
| **Formato** | UBL 2.1 XML |
| **Standard** | MyInvois (LHDN - Lembaga Hasil Dalam Negeri) |

MyInvois è il sistema malese di fatturazione elettronica, gestito dall’Inland Revenue Board (LHDN). Richiede che le fatture siano trasmesse al portale MyInvois per la validazione, dove ricevono un identificativo univoco. Il sistema usa UBL 2.1; per le date di introduzione attuali relative alle dimensioni della vostra azienda consultate gli annunci dell’LHDN.

## Come lo gestisce DocBits

DocBits dispone di una voce di formato dedicata a questo standard (etichetta esatta: `MYINVOIS`). Fatture e note di credito hanno ciascuna una propria voce di regola con classificazione, trasformazione, anteprima e percorsi di estrazione. I componenti di configurazione esatti sono elencati nella [guida Malesia](malaysia.md). Potete verificare o sostituire la mappatura in **Impostazioni → Elaborazione Documenti → Tipi di documento → E-Doc**; le impostazioni della vostra organizzazione hanno la precedenza su quelle predefinite.

## Anteprima predefinita

<figure><img src="../../../../../../.gitbook/assets/myinvois-preview.png" alt="Anteprima di una fattura MyInvois in DocBits"><figcaption><p>Anteprima predefinita DocBits per una fattura MyInvois della Malesia</p></figcaption></figure>

## Correlati

* [Documenti elettronici supportati](./)
* [Guida Malesia](malaysia.md)
