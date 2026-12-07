---
description: Supporto documenti elettronici URUGUAY CFE in DocBits
---

# 🇺🇾 URUGUAY CFE

Usa questa pagina quando fornitori uruguaiani inviano documenti fiscali elettronici (CFE) in formato XML. DocBits legge l’XML e lo utilizza per l’anteprima e per i campi della fattura. Questa pagina riguarda la voce CFE generica, le versioni dello schema 24 e 25 ed e-Factura.

{% hint style="info" %}
Conferma la versione dello schema CFE del tuo file e usa la voce corrispondente. La lettura di un file non invia nulla alla DGI e un file letto correttamente non è una prova che la DGI lo abbia accettato.
{% endhint %}

| Proprietà             | Valore                                               |
| --------------------- | ---------------------------------------------------- |
| **Paese / Regione**   | Uruguay                                              |
| **Tipi di documento** | e-Fattura, e-Ticket, Nota di credito, Nota di debito |
| **Formato**           | XML                                                  |
| **Standard**          | CFE (Comprobante Fiscal Electrónico)                 |

Il tipo di documento nota di credito ha una pagina propria: [Uruguay e-Nota Crédito](uruguay-e-nota-credito.md).

## Voci e versioni

| Etichetta esatta del formato | Significato | Tipi di documento |
| --- | --- | --- |
| `URUGUAY CFE` | Voce generica. CFE è lo standard uruguaiano del documento fiscale elettronico regolamentato dalla DGI (Dirección General Impositiva). Copre e-Factura (tipo 111), e-Ticket (tipo 101) e le relative varianti di nota di credito e di debito. | e-Fattura, e-Ticket, Nota di credito, Nota di debito |
| `URUGUAY CFE 24` | Versione 24 dello schema. Utilizzata da molti documenti esistenti; include i campi richiesti dalla DGI, come il CAE (Código de Autorización Electrónico). | e-Fattura, Nota di credito |
| `URUGUAY CFE 25` | Versione 25 dello schema, con regole di convalida e requisiti sui campi aggiornati per i documenti inviati alla DGI. | e-Fattura, Nota di credito |
| `URUGUAY E-FACTURA` | Il tipo di documento fattura elettronica all’interno di CFE (tipo 111), utilizzato per le transazioni B2B formali tra soggetti registrati con RUT. | e-Fattura |

## Come DocBits gestisce il formato

Per le fatture, ogni voce dispone di classificazione, transformation, preview ed extraction paths. La [guida Uruguay](uruguay.md) elenca i componenti di configurazione esatti. Puoi verificare o sostituire la mappatura in **Impostazioni → Elaborazione dei documenti → Tipi di Documento → E-Doc**; le impostazioni della tua organizzazione hanno la precedenza su quelle predefinite.

## Limiti

* Note di credito: per `URUGUAY E-FACTURA` e `URUGUAY E-NOTA CREDITO` l’elenco delle regole contiene solo una voce di classificazione per le note di credito. Per le note di credito non è stato riportato alcun componente dedicato di transformation, preview o extraction. Può essere applicata una mappatura condivisa o di riserva: prova quindi una nota di credito rappresentativa prima di fare affidamento su di essa.

## Anteprima predefinita

<figure><img src="../../../../../../.gitbook/assets/uruguay-cfe-preview.png" alt="Anteprima fattura Uruguay CFE in DocBits"><figcaption><p>Anteprima DocBits predefinita per una fattura Uruguay CFE</p></figcaption></figure>

## Correlati

* [Documenti elettronici supportati](./)
* [Guida Uruguay](uruguay.md)
* [Uruguay e-Nota Crédito](uruguay-e-nota-credito.md)
