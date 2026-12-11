# Esempi di Fatture Elettroniche

[Controllare le fatture elettroniche con le regole KoSIT](../../../../document-processing/e-documents/validation-rules/README.md)

{% embed url="https://youtu.be/li8KjWO18eU" %}
DocBits Tutorial sulla fatturazione elettronica: elaborazione XRechnung e ZUGFeRD/Factur-X, convalida dei dati e automazione dei flussi di lavoro
{% endembed %}

Questa pagina mostra l'aspetto di una fattura elettronica dopo che DocBits l'ha elaborata ed esportata verso i sistemi di destinazione: il sistema di gestione documentale (IDM), Infor ERP / SAP e Infor M3. Per ogni formato qui sotto trovi un file di esempio da scaricare e le schermate del risultato. Le schermate sono esempi storici dei sistemi esterni; la lingua e il layout dell'interfaccia possono differire dalla tua installazione e i tuoi campi dipendono dalla configurazione di esportazione. Per la mappatura dei campi dei formati XRechnung CII, vedi la [panoramica XRechnung](../xrechnung/README.md).

| Formato | Sintassi | File di esempio | Schermate di esportazione |
| :--- | :--- | :--- | :--- |
| XRechnung 1.2 | UBL | `Xrechung_1-2_example.xml` | [XRechnung 1.2](xrechnung-1.2.md) |
| XRechnung 2.0 | UBL | `INVOICE_ubl2-0.xml` | [XRechnung 2.0](xrechnung-2.0.md) |
| XRechnung 2.1 | UBL | non disponibile | più sotto in questa pagina |
| XRechnung 2.2 | UBL | `INVOICE_ubl2-2.xml` | più sotto in questa pagina |
| XRechnung 2.3 | UBL | `INVOICE_ubl2-3.xml` | più sotto in questa pagina |
| XRechnung 3.0 | UBL | `INVOICE_ubl3-0.xml` | più sotto in questa pagina |
| XRechnung Cross Industry Invoice | CII | `INVOICE_uncefact.xml` | più sotto in questa pagina |
| FacturX | CII (PDF con XML incorporato) | `extended.xml`, `Basic.xml` | più sotto in questa pagina |

## XRechnung 1.2 e 2.0

File di esempio **XRechnung UBL 1.2**:

{% file src="../../../../../../.gitbook/assets/Xrechung_1-2_example.xml" %}

[Come viene esportato il file (1.2)](xrechnung-1.2.md)

File di esempio **XRechnung UBL 2.0**:

{% file src="../../../../../../.gitbook/assets/INVOICE_ubl2-0.xml" %}

[Come viene esportato il file (2.0)](xrechnung-2.0.md)

## XRechnung 2.1

Per questa versione non è disponibile alcun file di esempio.

**Esportazioni verso il sistema di gestione documentale (IDM):**

<figure><img src="../../../../../../.gitbook/assets/image (174).png" alt="Vista documento di Infor IDM con la scheda Attributes che mostra i campi della fattura, i dati del fornitore e l'anteprima PDF di una fattura di esempio"><figcaption><p>Vista documento di Infor IDM con la scheda Attributes che mostra i campi della fattura, i dati del fornitore e l'anteprima PDF di una fattura di esempio</p></figcaption></figure>

**Esportato verso Infor ERP / SAP:**

<figure><img src="../../../../../../.gitbook/assets/image2-1.png" alt="Modulo Infor della fattura di acquisto ricevuta per una fattura di esempio con dati generali, date, importi e una scheda delle righe fiscali"><figcaption><p>Modulo Infor della fattura di acquisto ricevuta per una fattura di esempio con dati generali, date, importi e una scheda delle righe fiscali</p></figcaption></figure>

**Esportato verso Infor M3:**

<figure><img src="../../../../../../.gitbook/assets/image (172).png" alt="Elenco fatture fornitore APS450 con la fattura di esempio esportata, importo 1514,87 EUR"><figcaption><p>Elenco fatture fornitore APS450 con la fattura di esempio esportata, importo 1514,87 EUR</p></figcaption></figure>

## XRechnung 2.2

File di esempio:

{% file src="../../../../../../.gitbook/assets/INVOICE_ubl2-2.xml" %}

**Esportazioni verso il sistema di gestione documentale (IDM):**

<figure><img src="../../../../../../.gitbook/assets/image (161).png" alt="Vista documento di Infor IDM della fattura esportata con anteprima PDF e scheda Attributes con numero fattura, date e totali"><figcaption><p>Vista documento di Infor IDM della fattura esportata con anteprima PDF e scheda Attributes con numero fattura, date e totali</p></figcaption></figure>

**Esportato verso Infor ERP / SAP:**

<figure><img src="../../../../../../.gitbook/assets/image2-2.png" alt="Fattura di acquisto ricevuta in Infor ERP / SAP con dati della fattura, importi e la scheda Tax Lines by External Invoice"><figcaption><p>Fattura di acquisto ricevuta in Infor ERP / SAP con dati della fattura, importi e la scheda Tax Lines by External Invoice</p></figcaption></figure>

**Esportato verso Infor M3:**

<figure><img src="../../../../../../.gitbook/assets/image (178).png" alt="Riga dell'elenco fatture fornitore di Infor M3 per un fornitore di esempio con importo 357,00 EUR"><figcaption><p>Riga dell'elenco fatture fornitore di Infor M3 per un fornitore di esempio con importo 357,00 EUR</p></figcaption></figure>

## XRechnung 2.3

File di esempio:

{% file src="../../../../../../.gitbook/assets/INVOICE_ubl2-3.xml" %}

**Esportazioni verso il sistema di gestione documentale (IDM):**

<figure><img src="../../../../../../.gitbook/assets/image (176).png" alt="Documento IDM con la scheda degli attributi che mostra numero fattura, date, ordine d'acquisto, importi netto, imposta e totale e il fornitore di esempio accanto all'anteprima della fattura"><figcaption><p>Documento IDM con la scheda degli attributi che mostra numero fattura, date, ordine d'acquisto, importi netto, imposta e totale e il fornitore di esempio accanto all'anteprima della fattura</p></figcaption></figure>

**Esportato verso Infor ERP / SAP:**

<figure><img src="../../../../../../.gitbook/assets/image2-3.png" alt="Fattura di acquisto ricevuta in Infor ERP / SAP con dati della fattura, date, importi di 8.980,00 EUR e una riga fiscale per il codice fiscale 004"><figcaption><p>Fattura di acquisto ricevuta in Infor ERP / SAP con dati della fattura, date, importi di 8.980,00 EUR e una riga fiscale per il codice fiscale 004</p></figcaption></figure>

**Esportato verso Infor M3:**

<figure><img src="../../../../../../.gitbook/assets/image (179).png" alt="Riga dell'elenco fatture fornitore di Infor M3 per una fattura di esempio di un fornitore di esempio, importo 10686,20 EUR, tipo 20-Supplier invoice"><figcaption><p>Riga dell'elenco fatture fornitore di Infor M3 per una fattura di esempio di un fornitore di esempio, importo 10686,20 EUR, tipo 20-Supplier invoice</p></figcaption></figure>

## XRechnung 3.0

File di esempio:

{% file src="../../../../../../.gitbook/assets/INVOICE_ubl3-0.xml" %}

**Esportazioni verso il sistema di gestione documentale (IDM):**

<figure><img src="../../../../../../.gitbook/assets/image (175).png" alt="Vista documento IDM con il PDF della fattura generato e la scheda Attributes con numero fattura, date, importi e valuta"><figcaption><p>Vista documento IDM con il PDF della fattura generato e la scheda Attributes con numero fattura, date, importi e valuta</p></figcaption></figure>

**Esportato verso Infor ERP / SAP:**

<figure><img src="../../../../../../.gitbook/assets/image (186).png" alt="Fattura di acquisto ricevuta in Infor ERP / SAP con dati della fattura, importi e una riga fiscale per la Germania"><figcaption><p>Fattura di acquisto ricevuta in Infor ERP / SAP con dati della fattura, importi e una riga fiscale per la Germania</p></figcaption></figure>

**Esportato verso Infor M3:**

<figure><img src="../../../../../../.gitbook/assets/image (162).png" alt="Riga dell'elenco fatture fornitore di Infor M3 con numero fattura fornitore, beneficiario, nome del fornitore, importo in EUR e date"><figcaption><p>Riga dell'elenco fatture fornitore di Infor M3 con numero fattura fornitore, beneficiario, nome del fornitore, importo in EUR e date</p></figcaption></figure>

## XRechnung Cross Industry Invoice

File di esempio:

{% file src="../../../../../../.gitbook/assets/INVOICE_uncefact.xml" %}

**Esportazioni verso il sistema di gestione documentale (IDM):**

<figure><img src="../../../../../../.gitbook/assets/image (155).png" alt="Attributi del documento Infor per una fattura di esempio con i valori estratti da DocBits"><figcaption><p>Attributi del documento Infor per una fattura di esempio con i valori estratti da DocBits</p></figcaption></figure>

**Esportato verso Infor ERP / SAP:**

<figure><img src="../../../../../../.gitbook/assets/image (156).png" alt="Fattura di acquisto ricevuta in Infor ERP / SAP con dati della fattura, importi e una riga fiscale"><figcaption><p>Fattura di acquisto ricevuta in Infor ERP / SAP con dati della fattura, importi e una riga fiscale</p></figcaption></figure>

**Esportato verso Infor M3:**

<figure><img src="../../../../../../.gitbook/assets/image (157).png" alt="Riga della griglia Infor per una fattura di esempio con importo, nome del fornitore e ID di correlazione"><figcaption><p>Riga della griglia Infor per una fattura di esempio con importo, nome del fornitore e ID di correlazione</p></figcaption></figure>

## FacturX

File di esempio: profilo Extended e Basic.

{% file src="../../../../../../.gitbook/assets/extended.xml" %}

{% file src="../../../../../../.gitbook/assets/Basic.xml" %}

### Extended

**Esportazioni verso il sistema di gestione documentale (IDM):**

<figure><img src="../../../../../../.gitbook/assets/facturx_extended_idm_export.png" alt="Esportazione IDM FacturX Extended"><figcaption><p>Esportazione IDM FacturX Extended</p></figcaption></figure>

**Esportato verso Infor ERP / SAP:**

<figure><img src="../../../../../../.gitbook/assets/facturx_extended_infor_ln_export.png" alt="Esportazione Infor ERP / SAP FacturX Extended"><figcaption><p>Esportazione Infor ERP / SAP FacturX Extended</p></figcaption></figure>

**Esportato verso Infor M3:**

<figure><img src="../../../../../../.gitbook/assets/facturx_extended_infor_m3_export.png" alt="Esportazione Infor M3 FacturX Extended"><figcaption><p>Esportazione Infor M3 FacturX Extended</p></figcaption></figure>

### Basic

**Esportazioni verso il sistema di gestione documentale (IDM):**

<figure><img src="../../../../../../.gitbook/assets/facturx_basic_idm_export.png" alt="Esportazione IDM FacturX Basic"><figcaption><p>Esportazione IDM FacturX Basic</p></figcaption></figure>

**Esportato verso Infor ERP / SAP:**

<figure><img src="../../../../../../.gitbook/assets/facturx_basic_infor_ln_export.png" alt="Esportazione Infor ERP / SAP FacturX Basic"><figcaption><p>Esportazione Infor ERP / SAP FacturX Basic</p></figcaption></figure>

**Esportato verso Infor M3:**

<figure><img src="../../../../../../.gitbook/assets/facturx_basic_infor_m3_export.png" alt="Esportazione Infor M3 FacturX Basic"><figcaption><p>Esportazione Infor M3 FacturX Basic</p></figcaption></figure>
