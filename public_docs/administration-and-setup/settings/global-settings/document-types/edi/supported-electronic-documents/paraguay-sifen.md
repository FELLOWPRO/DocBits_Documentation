---
description: "Supporto in DocBits per il documento elettronico PARAGUAY SIFEN (DTE, SIFEN e SIFEN 150)"
---

# 🇵🇾 PARAGUAY SIFEN

Usate questa pagina quando fornitori paraguaiani inviano fatture elettroniche come XML. DocBits legge l’XML e lo usa per l’anteprima e per i campi della fattura. Questa pagina riguarda le voci DTE, SIFEN e SIFEN 150.

{% hint style="info" %}
Le tre voci non sono intercambiabili: verificate quindi quale corrisponde al vostro file. La lettura di un file non invia nulla a SIFEN e un file letto correttamente non dimostra che SIFEN lo abbia accettato.
{% endhint %}

| Proprietà | Valore |
| --- | --- |
| **Paese / Regione** | Paraguay |
| **Tipi di documento** | Fattura, nota di credito, nota di debito, ritenuta |
| **Formato** | XML |
| **Standard** | SIFEN (Sistema Integrado de Facturación Electrónica Nacional) / DTE (Documento Tributario Electrónico) |

## Voci e versioni

| Etichetta esatta del formato | Significato | Tipi di documento |
| --- | --- | --- |
| `PARAGUAY DTE` | Documento fiscale elettronico paraguaiano (DTE), regolamentato dalla Subsecretaría de Estado de Tributación (SET). Comprende fatture e note di credito elettroniche con identificazione fiscale RUC e categorie fiscali. | Fattura, nota di credito |
| `PARAGUAY SIFEN` | SIFEN è il sistema nazionale integrato di fatturazione elettronica gestito dalla SET. I documenti elettronici vengono trasmessi a SIFEN per la validazione e ricevono un codice di controllo univoco (CDC). | Fattura, nota di credito, nota di debito, ritenuta |
| `PARAGUAY SIFEN 150` | Versione 150 dello schema SIFEN, con regole di validazione e requisiti dei campi aggiornati. | Fattura, nota di credito |

## Come lo gestisce DocBits

Per le fatture ogni voce dispone di classificazione, trasformazione, anteprima e percorsi di estrazione. I componenti di configurazione esatti sono elencati nella [guida Paraguay](paraguay.md). Potete verificare o sostituire la mappatura in **Impostazioni → Elaborazione Documenti → Tipi di documento → E-Doc**; le impostazioni della vostra organizzazione hanno la precedenza su quelle predefinite.

## Limiti

* Note di credito: per `PARAGUAY DTE` e `PARAGUAY SIFEN` nell’elenco delle regole esiste solo una voce di classificazione per le note di credito, mentre `PARAGUAY SIFEN 150` non ne ha. Per le note di credito non è stato rilevato alcun componente dedicato di trasformazione, anteprima o estrazione. Può essere applicata una mappatura condivisa o di ripiego: provate quindi una nota di credito rappresentativa prima di fare affidamento su di essa.

## Anteprima predefinita

<figure><img src="../../../../../../.gitbook/assets/paraguay-sifen-preview.png" alt="Anteprima fattura Paraguay SIFEN in DocBits"><figcaption><p>Anteprima predefinita di DocBits di una fattura paraguaiana SIFEN</p></figcaption></figure>

## Correlati

* [Documenti elettronici supportati](./)
* [Guida Paraguay](paraguay.md)
