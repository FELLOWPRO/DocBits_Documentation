---
description: "Supporto in DocBits per il documento elettronico PERU CPE (UBL 2.0, UBL 2.1 e Factura Electrónica)"
---

# 🇵🇪 PERU CPE

Usate questa pagina quando fornitori peruviani inviano comprovanti di pagamento elettronici (CPE) come XML UBL. DocBits legge l’XML e lo usa per l’anteprima e per i campi della fattura. Questa pagina riguarda le voci CPE, CPE UBL 2.0, CPE UBL 2.1 e Factura Electrónica.

{% hint style="info" %}
Verificate quale versione UBL e quale struttura di documento dichiara il vostro file e confrontatele con le voci riportate di seguito. La lettura di un file non invia nulla alla SUNAT e un file letto correttamente non dimostra che la SUNAT lo abbia accettato.
{% endhint %}

| Proprietà | Valore |
| --- | --- |
| **Paese / Regione** | Perù |
| **Tipi di documento** | Fattura, nota di credito, nota di debito |
| **Formato** | UBL XML (2.0 e 2.1) |
| **Standard** | CPE (Comprobante de Pago Electrónico) |

## Voci e versioni

| Etichetta esatta del formato | Significato | Tipi di documento |
| --- | --- | --- |
| `PERU CPE` | Voce generica. CPE è lo standard peruviano del comprovante di pagamento elettronico regolamentato dalla SUNAT; DocBits supporta le versioni UBL 2.0 e 2.1 usate per la fatturazione elettronica in Perù. | Fattura, nota di credito, nota di debito |
| `PERU CPE UBL 2.0` | Il formato precedente basato su UBL. La SUNAT è passata a UBL 2.1, ma molti documenti esistenti usano ancora questa versione. | Fattura, nota di credito, nota di debito |
| `PERU CPE UBL 2.1` | Il formato attuale. Usa OASIS UBL 2.1 con estensioni peruviane per l’identificazione RUC, il calcolo dell’IGV (IVA) e le ritenute detracción/retención. | Fattura, nota di credito, nota di debito |
| `PERU FACTURA ELECTRONICA` | Il tipo di documento fattura elettronica all’interno del sistema CPE della SUNAT (codice tipo documento 01, Factura), con serie, numero progressivo e firma elettronica. | Fattura |

## Come lo gestisce DocBits

Per le fatture ogni voce dispone di classificazione, trasformazione, anteprima e percorsi di estrazione. I componenti di configurazione esatti sono elencati nella [guida Perù](peru.md). Per decidere quale voce si applica, leggete nel file lo spazio dei nomi, lo schema o l’identificatore di personalizzazione e la versione dichiarata. Potete verificare o sostituire la mappatura in **Impostazioni → Elaborazione Documenti → Tipi di documento → E-Doc**; le impostazioni della vostra organizzazione hanno la precedenza su quelle predefinite.

## Limiti

* Le note di credito e di debito sono indicate come tipi di documento delle voci CPE. L’elenco delle regole contiene solo voci per le fatture: provate quindi note di credito e di debito rappresentative prima di fare affidamento su di esse.

## Anteprima predefinita

<figure><img src="../../../../../../.gitbook/assets/peru-cpe-preview.png" alt="Anteprima fattura Peru CPE in DocBits"><figcaption><p>Anteprima predefinita di DocBits di una fattura peruviana CPE</p></figcaption></figure>

## Correlati

* [Documenti elettronici supportati](./)
* [Guida Perù](peru.md)
