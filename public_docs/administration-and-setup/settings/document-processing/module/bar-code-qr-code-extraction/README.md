# Bar-Code / QR-Code-Extraktion

## **Überblick**

Dieses Modul extrahiert bei der Verarbeitung Informationen aus **Barcodes und QR-Codes**, die in Dokumenten eingebettet sind. Ein Schalter aktiviert die Extraktion für beide Code-Arten. Die extrahierten Werte können für Abgleich, Validierung und Export genutzt werden, um einem Feld einen Wert zuzuordnen und um mehrseitige Scans in einzelne Dokumente aufzuteilen.

{% hint style="info" %}
**Verwandt:** Um beim Validieren eines Dokuments einen Barcode-/QR-Wert manuell auszulesen und einem Feld zuzuordnen, siehe [Barcode-Zuordnung](../barcode-assignment.md).
{% endhint %}

## So aktivieren Sie die Bar-Code / QR-Code-Extraktion

Folgen Sie diesen Schritten, um die Funktion zu aktivieren:

1. **Einstellungen öffnen**:
   * Gehen Sie vom Dashboard zu **Einstellungen**.
   * Wählen Sie **Modul** (Seitenleistengruppe **Dokumentenverarbeitung**) und öffnen Sie **Document Integration**.
2. **Funktion aktivieren**:
   * Suchen Sie auf der Karte **Document Type** die Option **Bar-Code/QR Code extraction**.
   * Schalten Sie den Schieberegler ein. Danach erscheint das Feld **Select**; wählen Sie die Code-Typen, die DocBits lesen soll.

   <figure><img src="../../../../../.gitbook/assets/image (445).png" alt="Die Option Bar-Code/QR Code extraction auf der Karte Document Type"><figcaption></figcaption></figure>

## **Unterstützte Code-Typen**

DocBits unterstützt die Extraktion der folgenden Code-Typen:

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

## Payment-QR-Code-Standards

Über die allgemeine QR-Decodierung hinaus erkennt DocBits **sieben eigenständige Payment-QR-Code-Standards** und extrahiert deren Zahlungsfelder automatisch in die Dokumenten-API-Antwort. Jeder Standard liefert ein eigenes Feldpräfix (zum Beispiel `swissqr_*`, `girocode_*`), sodass die Werte ohne manuelles Dekodieren für Abgleich, Validierung und Export zur Verfügung stehen.

| # | Standard | Region | Feldpräfix | Typischer Einsatz |
|---|----------|--------|------------|-------------------|
| 1 | [Swiss QR Bill](swiss-qr-code.md) | Schweiz | `swissqr_*` | Jede Schweizer Rechnung seit 2020 |
| 2 | [GiroCode (EPC069-12)](girocode.md) | DE, AT, NL, BE, FI | `girocode_*` | SEPA-Zahlungen |
| 3 | [SPAYD / SPD](spayd.md) | CZ, teilweise SK | `spayd_*` | Standard der tschechischen Bankenvereinigung |
| 4 | [PagoPA](pagopa.md) | IT (öffentliche Verwaltung) | `pagopa_*` | Pflicht auf italienischen PA-Rechnungen |
| 5 | [Krypto-Payment-URIs](crypto-uris.md) | Weltweit (Krypto) | `crypto_*` | Bitcoin, Lightning, Ethereum, Zcash, Litecoin |
| 6 | [EMVCo MPM](emvco-mpm.md) | BR, IN, SG, TH, MY, ID, PH, VN, HK u. a. | `emvmpm_*` | Pix, UPI, PayNow, PromptPay, QRIS, QR Ph, VietQR, FPS |
| 7 | [ZATCA Fatoora](zatca-fatoora.md) | Saudi-Arabien | `zatca_*` | Pflicht auf jeder KSA-Rechnung |

**Die Erkennung erfolgt automatisch.** Jeder dekodierte QR-String wird auf sein Magic-Präfix geprüft (z. B. `SPC\n0200` für Swiss QR Bill v2.0 oder `PAGOPA|002|` für PagoPA); nur erkannte Standards werden in strukturierte Felder überführt.

## Barcode-Zuordnung

Mit der Barcode-Zuordnung weisen Prüfer bei der Feldvalidierung einen extrahierten Barcode-Wert einem Dokumentfeld zu, etwa der Bestellnummer oder der Rechnungsnummer. Sie hat einen eigenen Schalter unter **Einstellungen → Modul** (Seitenleistengruppe **Dokumentenverarbeitung**). Siehe [Barcode-Zuordnung](../barcode-assignment.md).

## Dokumente nach Barcode / QR-Code trennen

Sie können ein mehrseitiges Dokument in einzelne Dokumente aufteilen, sobald eine Seite einen passenden Barcode trägt.

1. Öffnen Sie **Einstellungen → Dokumentenverarbeitung → Klassifizierung und Extraktion**.
2. Suchen Sie die Option **Document Splitting**.
3. Wählen Sie bei **Split** die Option **Split by Barcode / QR Code**.
4. Wählen Sie bei **Barcode Type** einen oder mehrere der oben aufgeführten unterstützten Code-Typen.
5. Legen Sie bei **Barcode Pattern** das Muster fest, das eine Trennung auslöst. Das kann eine feste Zeichenfolge oder ein regulärer Ausdruck sein, zum Beispiel `^INV\d{6}$` für Barcodes wie `INV123456`.

Bei der Verarbeitung beginnt jede Seite mit einem passenden Barcode ein **neues Dokument**.
