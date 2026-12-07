---
description: "Supporto per documenti elettronici KOREA NTS in DocBits"
---

# 🇰🇷 KOREA NTS

Usate questa pagina quando ricevete documenti fiscali coreani nella struttura XML del National Tax Service (NTS). DocBits legge l’XML come dati strutturati e lo usa per l’anteprima e per i campi della fattura.

{% hint style="info" %}
DocBits legge il file, lo mostra nell’anteprima e compila i campi della fattura. Non invia nulla alla piattaforma fiscale coreana e un file letto correttamente non dimostra che la piattaforma fiscale coreana lo abbia accettato. Korea NTS e [Korea E-Tax Invoice](korea-e-tax-invoice.md) sono voci separate senza numero di pubblicazione: confrontate quindi la struttura XML del file con la voce.
{% endhint %}

| Proprietà | Valore |
| --- | --- |
| **Paese / Regione** | Corea del Sud |
| **Tipi di documento** | Fattura fiscale, ricevuta di cassa |
| **Formato** | XML |
| **Standard** | NTS (National Tax Service) |

Korea NTS indica il più ampio sistema di documenti elettronici del National Tax Service, che comprende fatture fiscali, ricevute di cassa e altri documenti di natura fiscale. DocBits elabora i documenti NTS ed estrae tutti i campi standard, inclusi i numeri di registrazione aziendale, i valori di fornitura e gli importi delle imposte.

## Come lo gestisce DocBits

DocBits dispone di una voce di formato dedicata a questo standard (etichetta esatta: `KOREA NTS`). Per le fatture sono disponibili classificazione, trasformazione, anteprima e percorsi di estrazione. I componenti di configurazione esatti sono elencati nella [guida Corea del Sud](korea.md). Potete verificare o sostituire la mappatura in **Impostazioni → Elaborazione Documenti → Tipi di documento → E-Doc**; le impostazioni della vostra organizzazione hanno la precedenza su quelle predefinite.

## Limiti

* La voce non ha un numero di pubblicazione. Confrontate la struttura XML effettiva del file e provate documenti rappresentativi.

## Anteprima predefinita

<figure><img src="../../../../../../.gitbook/assets/korea-nts-preview.png" alt="Anteprima di una fattura Korea NTS in DocBits"><figcaption><p>Anteprima predefinita DocBits per una fattura Korea NTS</p></figcaption></figure>

## Correlati

* [Documenti elettronici supportati](./)
* [Guida Corea del Sud](korea.md)
* [Korea E-Tax Invoice](korea-e-tax-invoice.md)
