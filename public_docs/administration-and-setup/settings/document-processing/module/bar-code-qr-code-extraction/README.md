# Estrazione di codici a barre / QR

{% hint style="info" %}
**Correlato:** Per leggere manualmente un valore di codice a barre/QR durante la validazione di un documento e assegnarlo a un campo, vedi [Assegnazione tramite codice a barre](../barcode-assignment.md).
{% endhint %}

## **Panoramica**

Questo modulo estrae durante l'elaborazione le informazioni da **codici a barre e QR code** incorporati nei documenti. Un unico interruttore attiva l'estrazione per entrambi i tipi di codice. I valori estratti possono essere usati per l'abbinamento, la validazione e l'esportazione, per assegnare un valore a un campo e per dividere scansioni su più pagine in documenti separati.

## Come abilitare l'Estrazione di codici a barre / QR

Per abilitare la funzione, seguire questi passaggi:

1. **Aprire Impostazioni**:
   * Dalla dashboard, andare su **Impostazioni**.
   * Selezionare **Elaborazione documenti** (gruppo **Elaborazione documenti** della barra laterale) e poi **Modulo**.
2. **Abilitare la funzione**:
   * Scorrere fino all'opzione **Estrazione di codici a barre / QR**.
   *   Spostare il cursore per abilitare l'estrazione.\
       \


       <figure><img src="../../../../../.gitbook/assets/image (445).png" alt=""><figcaption></figcaption></figure>

## **Tipi di codice supportati**

DocBits supporta l'estrazione dei seguenti tipi di codice:

* **QR-CODE**
* **EAN-2**, **EAN-5**, **EAN-8**, **EAN-13**
* **UPC-A**, **UPC-E**
* **ISBN-10**, **ISBN-13**
* **COMPOSITE**
* **I25**&#x20;
* **DATABAR**, **DATABAR-EXP**
* **CODABAR**
* **CODE-39**, **CODE-93**, **CODE-128**
* **PDF-417**
* **SQ-CODE**

## Standard di QR code di pagamento

Oltre alla decodifica generica, DocBits riconosce **sette standard distinti di QR code di pagamento** e ne estrae automaticamente i campi nella risposta API del documento. Ogni standard ha un proprio prefisso di campo (ad esempio `swissqr_*`, `girocode_*`), così i valori sono disponibili per abbinamento, validazione ed esportazione senza decodifica manuale.

| # | Standard | Regione | Prefisso campo | Uso tipico |
|---|----------|---------|----------------|------------|
| 1 | [Swiss QR Bill](swiss-qr-code.md) | Svizzera | `swissqr_*` | Ogni fattura svizzera dal 2020 |
| 2 | [GiroCode (EPC069-12)](girocode.md) | DE, AT, NL, BE, FI | `girocode_*` | Pagamenti SEPA |
| 3 | [SPAYD / SPD](spayd.md) | CZ, parzialmente SK | `spayd_*` | Standard dell'Associazione Bancaria Ceca |
| 4 | [PagoPA](pagopa.md) | IT (PA) | `pagopa_*` | Obbligatorio sulle fatture della PA italiana |
| 5 | [URI di pagamento crypto](crypto-uris.md) | Globale (crypto) | `crypto_*` | Bitcoin, Lightning, Ethereum, Zcash, Litecoin |
| 6 | [EMVCo MPM](emvco-mpm.md) | BR, IN, SG, TH, MY, ID, PH, VN, HK e altri | `emvmpm_*` | Pix, UPI, PayNow, PromptPay, QRIS, QR Ph, VietQR, FPS |
| 7 | [ZATCA Fatoora](zatca-fatoora.md) | Arabia Saudita | `zatca_*` | Obbligatorio su ogni fattura KSA |

**La rilevazione è automatica.** Ogni stringa QR decodificata viene ispezionata per il suo prefisso magico (p. es. `SPC\n0200` per Swiss QR Bill v2.0 o `PAGOPA|002|` per PagoPA); solo gli standard riconosciuti vengono convertiti in campi strutturati.

## Assegnazione tramite codice a barre

L'assegnazione tramite codice a barre permette a chi valida di assegnare un valore di codice a barre estratto a un campo del documento, come PO Number o Invoice Number, durante la validazione dei campi. Ha un proprio interruttore in **Impostazioni → Elaborazione documenti → Modulo**. Vedi [Assegnazione tramite codice a barre](../barcode-assignment.md).

## Dividere i documenti per codice a barre / QR code

Puoi dividere un documento su più pagine in documenti separati ogni volta che una pagina riporta un codice a barre corrispondente.

1. Vai a **Impostazioni → Elaborazione documenti → Classificazione ed estrazione**.
2. Individua l'opzione **Document Splitting**.
3. In **Split**, seleziona **Split by Barcode / QR Code**.
4. In **Barcode Type**, scegli uno o più dei tipi di codice supportati elencati sopra.
5. In **Barcode Pattern**, definisci il pattern che attiva una divisione. Può essere una stringa fissa o un'espressione regolare, ad esempio `^INV\d{6}$` per riconoscere codici a barre come `INV123456`.

Durante l'elaborazione, ogni pagina che contiene un codice a barre corrispondente avvia un **nuovo documento**.
