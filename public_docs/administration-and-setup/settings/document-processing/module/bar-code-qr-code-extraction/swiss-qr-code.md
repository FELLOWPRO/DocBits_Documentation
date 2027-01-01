# Swiss QR Bill

{% hint style="info" %}
Questa pagina è un riferimento per i nomi dei campi estratti, che vengono restituiti nella risposta API del documento. È utile soprattutto per i partner di integrazione e per la mappatura dei campi nelle esportazioni e nella validazione.
{% endhint %}

## Panoramica

La **Swiss QR Bill** è lo standard nazionale di bollettino di pagamento che dal 30 giugno 2020 ha sostituito i tradizionali bollettini arancioni e rossi svizzeri. Ogni fattura nazionale svizzera — da fornitori di utenze, assicurazioni o partner commerciali — riporta oggi un codice Swiss QR Bill. DocBits decodifica questi codici automaticamente e rende disponibile ogni campo di pagamento tramite la risposta API.

### Panoramica della funzione

Le Swiss QR Bill seguono lo standard di pagamento **ISO 20022** e vengono emesse in due versioni: **v1.0** (primo rollout) e **v2.0** (attuale). L'estrattore DocBits supporta entrambe. I payload riconosciuti vengono decodificati in un insieme completo di campi — creditore, debitore, IBAN / QR-IBAN, importo, valuta, tipo di riferimento (QRR, SCOR o NON), messaggi strutturati e liberi, e schemi di pagamento alternativi.

**Esempio di controllo** — Se il bollettino indica 125,00 CHF, confronta separatamente l’importo (125,00) e la valuta (CHF) con i valori estratti. Controlla poi il riferimento e il conto del beneficiario prima di convalidare.

***

### Rilevazione

- Prefisso magico: `SPC\n0100` (v1.0) o `SPC\n0200` (v2.0)
- Conforme a ISO 20022
- Il parser espone inoltre `alt-schemes` (procedure di pagamento alternative) se presenti

### Campi estratti

Tutti i campi utilizzano il prefisso `swissqr_`:

| Campo | Descrizione |
|-------|-------------|
| `swissqr_account` | IBAN o QR-IBAN del creditore |
| `swissqr_creditor_name` | Nome del creditore |
| `swissqr_creditor_street` | Via / riga di indirizzo del creditore |
| `swissqr_creditor_city` | Città del creditore |
| `swissqr_creditor_postal_code` | CAP del creditore |
| `swissqr_creditor_country` | Paese del creditore (ISO 3166 alpha-2) |
| `swissqr_debtor_name` | Nome del debitore (se stampato) |
| `swissqr_debtor_street`, `swissqr_debtor_city`, `swissqr_debtor_postal_code`, `swissqr_debtor_country` | Indirizzo del debitore |
| `swissqr_amount` | Importo (decimale) |
| `swissqr_currency` | Valuta (ISO 4217) — tipicamente `CHF` o `EUR` |
| `swissqr_reference` | Riferimento strutturato (QRR o SCOR) |
| `swissqr_reference_type` | `QRR`, `SCOR` o `NON` |
| `swissqr_unstructured_message` | Testo libero di causale |
| `swissqr_bill_information` | Informazioni di fatturazione strutturate (S1 / Swico) |
| `swissqr_alt_schemes` | Procedure alternative (se presenti) |

### Esempio di risposta API

```json
{
  "swissqr_account": "CH4431999123000889012",
  "swissqr_creditor_name": "Robert Schneider AG",
  "swissqr_creditor_street": "Rue du Lac 1268",
  "swissqr_creditor_city": "Biel",
  "swissqr_creditor_postal_code": "2501",
  "swissqr_creditor_country": "CH",
  "swissqr_amount": 1949.75,
  "swissqr_currency": "CHF",
  "swissqr_reference": "210000000003139471430009017",
  "swissqr_reference_type": "QRR",
  "swissqr_unstructured_message": "Bill No. 3139 for services 2026"
}
```

### Come abilitare la funzione

Non è richiesta alcuna configurazione specifica dello standard. Il parsing è coperto dall'interruttore generale **Estrazione di codici a barre/codici QR** del modulo. Vedi [Come abilitare l'Estrazione di codici a barre / QR](README.md#come-abilitare-lestrazione-di-codici-a-barre-qr) per i passaggi e la [panoramica di tutti gli standard di QR code di pagamento](README.md#standard-di-qr-code-di-pagamento).

<figure><img src="../../../../../.gitbook/assets/swiss-qr-extraction-it-11643.png" alt="L’estrazione è attiva e QRCODE è tra i formati selezionati."><figcaption><p>Per le fatture QR svizzere, verifica che QRCODE sia selezionato. Mantieni gli altri formati utilizzati dal tuo gruppo.</p></figcaption></figure>
