# Barcode / QR-Code Extractie

{% hint style="info" %}
**Gerelateerd:** Om tijdens het valideren van een document handmatig een barcode-/QR-waarde uit te lezen en aan een veld toe te wijzen, zie [Barcodetoewijzing](../barcode-assignment.md).
{% endhint %}

## **Overzicht**

Deze module extraheert tijdens de verwerking informatie uit **barcodes en QR-codes** die in documenten zijn ingesloten. Eén schakelaar activeert de extractie voor beide soorten codes. De geëxtraheerde waarden kunnen worden gebruikt voor matching, validatie en export, om een waarde aan een veld toe te wijzen en om scans van meerdere pagina's in afzonderlijke documenten te splitsen.

## Hoe Barcode / QR-Code Extractie In te Schakelen

Volg deze stappen om de Barcode / QR-Code Extractie functie in te schakelen:

1. **Navigeer naar Instellingen**:
   * Ga vanuit het Dashboard naar **Instellingen**.
   * Selecteer **Documentverwerking** (zijbalkgroep **Documentverwerking**) en kies vervolgens **Module**.
2. **Schakel de Functie In**:
   * Scroll naar beneden om de optie **Barcode / QR-Code Extractie** te vinden.
   *   Gebruik de schuifregelaar om Barcode / QR-Code Extractie in te schakelen.
       

       <figure><img src="../../../../../.gitbook/assets/image (443) (1).png" alt=""><figcaption></figcaption></figure>

## **Ondersteunde Code Typen**

DocBits ondersteunt extractie van de volgende code typen:

* **QR-CODE**
* **EAN-2**, **EAN-5**, **EAN-8**, **EAN-13**
* **UPC-A**, **UPC-E**
* **ISBN-10**, **ISBN-13**
* **COMPOSITE**
* **I25**
* **DATABAR**, **DATABAR-EXP**
* **CODABAR**
* **CODE-39**, **CODE-93**, **CODE-128**
* **PDF-417**
* **SQ-CODE**

## Betalings-QR-code Standaarden

Naast de generieke QR-decodering herkent DocBits **zeven afzonderlijke betalings-QR-codestandaarden** en extraheert hun betalingsvelden automatisch in de API-respons van het document. Elke standaard levert een eigen veldprefix (bijvoorbeeld `swissqr_*`, `girocode_*`), zodat de waarden zonder handmatig decoderen beschikbaar zijn voor matching, validatie en export.

| # | Standaard | Regio | Veldprefix | Typisch gebruik |
|---|-----------|-------|------------|-----------------|
| 1 | [Zwitserse QR Bill](swiss-qr-code.md) | Zwitserland | `swissqr_*` | Elke Zwitserse factuur sinds 2020 |
| 2 | [GiroCode (EPC069-12)](girocode.md) | DE, AT, NL, BE, FI | `girocode_*` | SEPA-betalingen |
| 3 | [SPAYD / SPD](spayd.md) | CZ, gedeeltelijk SK | `spayd_*` | Standaard van de Tsjechische Bankiersvereniging |
| 4 | [PagoPA](pagopa.md) | IT (overheid) | `pagopa_*` | Verplicht op Italiaanse PA-facturen |
| 5 | [Crypto-betalings-URIs](crypto-uris.md) | Wereldwijd (crypto) | `crypto_*` | Bitcoin, Lightning, Ethereum, Zcash, Litecoin |
| 6 | [EMVCo MPM](emvco-mpm.md) | BR, IN, SG, TH, MY, ID, PH, VN, HK e.a. | `emvmpm_*` | Pix, UPI, PayNow, PromptPay, QRIS, QR Ph, VietQR, FPS |
| 7 | [ZATCA Fatoora](zatca-fatoora.md) | Saoedi-Arabië | `zatca_*` | Verplicht op elke KSA-factuur |

**Detectie is automatisch.** Elke gedecodeerde QR-string wordt gecontroleerd op zijn magische prefix (bijv. `SPC\n0200` voor Zwitserse QR Bill v2.0 of `PAGOPA|002|` voor PagoPA); alleen herkende standaarden worden omgezet in gestructureerde velden.

## Barcodetoewijzing

Met Barcodetoewijzing kunnen validators tijdens de veldvalidatie een geëxtraheerde barcodewaarde aan een documentveld toewijzen, zoals PO Number of Invoice Number. De functie heeft een eigen schakelaar onder **Settings → Document Processing → Module**. Zie [Barcodetoewijzing](../barcode-assignment.md).

## Documenten splitsen op barcode / QR-code

U kunt een document van meerdere pagina's in afzonderlijke documenten splitsen wanneer een pagina een overeenkomende barcode bevat.

1. Ga naar **Settings → Document Processing → Classification and Extraction**.
2. Zoek de optie **Document Splitting**.
3. Selecteer bij **Split** de optie **Split by Barcode / QR Code**.
4. Kies bij **Barcode Type** een of meer van de hierboven genoemde ondersteunde codetypen.
5. Definieer bij **Barcode Pattern** het patroon dat een splitsing activeert. Dit kan een vaste tekenreeks of een reguliere expressie zijn, bijvoorbeeld `^INV\d{6}$` voor barcodes zoals `INV123456`.

Tijdens de verwerking start elke pagina die een overeenkomende barcode bevat een **nieuw document**.
