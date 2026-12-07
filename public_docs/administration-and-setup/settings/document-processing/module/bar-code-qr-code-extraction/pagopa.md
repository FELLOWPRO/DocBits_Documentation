# PagoPA

{% hint style="info" %}
Questa pagina è un riferimento per i nomi dei campi estratti, che vengono restituiti nella risposta API del documento. È utile soprattutto per i partner di integrazione e per la mappatura dei campi nelle esportazioni e nella validazione.
{% endhint %}

## Panoramica

**PagoPA** è lo standard QR code di pagamento della Pubblica Amministrazione italiana. Ogni fattura emessa da un ente della PA italiana (comuni, università, sanità, autorità fiscali) riporta un codice QR PagoPA. DocBits decodifica il payload e restituisce i quattro campi di pagamento obbligatori nella risposta API del documento.

### Panoramica della funzione

I payload PagoPA sono compatti e rigidamente strutturati: esattamente **sei segmenti separati da pipe** su un'unica riga (i due segmenti di prefisso `PAGOPA|002` seguiti da quattro campi di dati). Gli importi sono codificati in **centesimi** (intero) e vengono automaticamente convertiti in euro decimali dall'estrattore. Gli zeri iniziali del `codice_avviso` (avviso di pagamento a 18 cifre) sono preservati — non deve mai essere interpretato come intero, poiché è un identificativo a larghezza fissa.

***

### Rilevazione

- Prefisso magico: `PAGOPA|002|`
- Esattamente **quattro campi di dati** dopo il prefisso `PAGOPA|002|`: `PAGOPA|002|<codice_avviso>|<fiscal_code_creditor>|<amount_cents>|<auth>`
- **Solo EUR** — nessun'altra valuta è valida secondo la specifica

### Campi estratti

Tutti i campi utilizzano il prefisso `pagopa_`:

| Campo | Descrizione |
|-------|-------------|
| `pagopa_codice_avviso` | Avviso di pagamento a 18 cifre — zeri iniziali preservati (stringa) |
| `pagopa_fiscal_code_creditor` | Codice fiscale del creditore a 11 cifre (stringa) |
| `pagopa_amount_cents` | Importo in centesimi (intero) |
| `pagopa_amount` | Importo in euro (decimale, derivato da `pagopa_amount_cents`) |
| `pagopa_auth` | Indicatore auth/versione opzionale dal payload |

### Esempio di risposta API

```json
{
  "pagopa_codice_avviso": "301234567890123456",
  "pagopa_fiscal_code_creditor": "80012345678",
  "pagopa_amount_cents": 12050,
  "pagopa_amount": 120.50
}
```

### Come abilitare la funzione

Non è richiesta alcuna configurazione specifica dello standard. Il parsing è coperto dall'interruttore generale **Estrazione di codici a barre / QR** del modulo. Vedi [Come abilitare l'Estrazione di codici a barre / QR](README.md#come-abilitare-lestrazione-di-codici-a-barre--qr) per i passaggi e la [panoramica di tutti gli standard di QR code di pagamento](README.md#standard-di-qr-code-di-pagamento).
