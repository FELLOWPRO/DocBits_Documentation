# Mappatura dei campi ZUGFeRD + Swiss QR Code

## Panoramica

Molte fatture svizzere sono PDF che contengono sia dati XML ZUGFeRD sia un Swiss QR Code. DocBits legge entrambe le fonti e le unisce, in modo che i dati di pagamento come IBAN, importo e riferimento di pagamento siano completi anche quando l’XML lascia un campo vuoto. I valori provenienti dall’XML non vengono mai sovrascritti.

Usa questa pagina per capire quale fonte compila quale campo e che cosa controllare se un campo di pagamento manca o proviene da una fonte inattesa.

## Prerequisiti

* Attiva **Impostazioni → Elaborazione dei documenti → Modulo → Bar-Code / QR Code Extraction**. Senza questa opzione DocBits non legge il codice QR e utilizza solo l’XML ZUGFeRD. Vedi [Bar-Code / QR Code Extraction](../../../document-processing/module/bar-code-qr-code-extraction/README.md).
* La fattura deve essere un PDF con XML ZUGFeRD incorporato e una Swiss QR Bill. Per il codice QR vedi [Swiss QR Bill](../../../document-processing/module/bar-code-qr-code-extraction/swiss-qr-code.md).

## Come funziona

1. **Estrazione dell’XML ZUGFeRD:** DocBits estrae prima i campi dall’XML ZUGFeRD incorporato.
2. **Rilevamento del Swiss QR Code:** il servizio barcode rileva e analizza il Swiss QR Code.
3. **Unione:** i campi vuoti vengono compilati con i dati del Swiss QR. I campi che hanno già un valore vengono preservati.
4. **Tracciabilità:** i dati completi del codice QR vengono memorizzati con il documento in `qr_code_data`, così puoi verificare da dove proviene un valore.

## Tabella di mappatura dei campi

### Mappatura dei campi Swiss QR Code → DocBits

| Campo Swiss QR | Campo DocBits | Descrizione |
| :--- | :--- | :--- |
| IBAN | `supplier_iban` | IBAN del creditore (ad es. CH9300762011...) |
| Amount | `total_amount` | Importo del pagamento (ad es. 1234.56) |
| Currency | `currency` | Codice valuta (CHF o EUR) |
| Reference | `payment_reference` / `esr_reference` | Riferimento QR o numero ESR |
| Creditor.Name | `supplier_name` | Nome dell’azienda fornitrice |
| Creditor.AddressLine1 | `supplier_address` | Indirizzo (via) |
| Creditor.PostalCode | `supplier_plz` | Codice postale |
| Creditor.City | `supplier_city` | Città |
| Creditor.Country | `supplier_country` | Codice paese (CH) |
| Debtor.Name | `company_name` | Nome dell’azienda destinataria |
| Debtor.AddressLine1 | `company_street` | Indirizzo del destinatario |
| Debtor.PostalCode | `company_plz` | Codice postale del destinatario |
| Debtor.City | `company_city` | Città del destinatario |

## Esempio: fattura di esempio

### Documento di input

*   **PDF**: fattura con XML ZUGFeRD 1.0 incorporato + codice a barre Swiss QR Code

### Dati estratti dal Swiss QR Code

<details>

<summary>Mostra i dati QR estratti (tecnico)</summary>

```json
{
  "supplier_iban": "CH9300762011623852957",
  "amount_to_pay": 1234.56,
  "currency": "CHF",
  "esr_reference": "210000000003139471430009017",
  "supplier_name": "Sample Company GmbH",
  "supplier": {
    "name": "Sample Company GmbH",
    "address_line_1": "Musterstrasse",
    "address_line_2": "123",
    "postal_code": "8000",
    "city": "Zürich",
    "country": "CH"
  },
  "recipient": {
    "name": "Demo Customer AG",
    "address_line_1": "Beispielweg 45",
    "postal_code": "3000",
    "city": "Bern",
    "country": "CH"
  }
}
```

</details>

### Risultati dell’estrazione dei campi

La colonna **Metodo** mostra come è stato ottenuto ciascun valore (vedi i codici sotto).

| Campo | Valore | Fonte | Metodo |
| :--- | :--- | :--- | :--- |
| `supplier_iban` | CH9300762011623852957 | ZUGFeRD XML | ED |
| `total_amount` | 1234.56 | ZUGFeRD XML | ED |
| `currency` | CHF | ZUGFeRD XML | ED |
| `supplier_name` | Sample Company GmbH | ZUGFeRD XML | ED |
| `supplier_address` | Musterstrasse 123 | ZUGFeRD XML | ED |
| `payment_reference` | 210000000003139471430009017 | Swiss QR | SWISS_QR |
| `supplier_plz` | 8000 | Swiss QR | SWISS_QR |
| `supplier_city` | Zürich | Swiss QR | SWISS_QR |

## Codici dei metodi di estrazione

Ogni campo estratto registra come è stato ottenuto il suo valore:

| Codice metodo | Descrizione |
| :--- | :--- |
| **ED** | Documento elettronico: il valore proviene dall’XML strutturato (ZUGFeRD, XRechnung, Peppol). |
| **SWISS_QR** | Il valore proviene dal Swiss QR Code. |
| **OCR** | Il valore è stato letto dalla pagina stampata tramite riconoscimento del testo. |
| **ML** | Il valore è stato trovato dall’estrazione con machine learning. |

## Priorità di unione

1.  **L’XML ZUGFeRD** ha la priorità massima (dati strutturati e affidabili)
2.  **Il Swiss QR Code** compila i campi vuoti (accuratezza garantita per i dati di pagamento)
3.  **OCR/ML** vengono usati per i campi non presenti nelle fonti elettroniche

## Varianti di Swiss QR Code supportate

*   Formato Swiss QR Bill (ISO 20022)
*   Formato QR-IBAN (inizia con 30, 31)
*   Formato IBAN standard
*   Con/senza riferimento strutturato (QRR, SCOR)
