# Ekstrakcja kodów kreskowych / QR

{% hint style="info" %}
**Powiązane:** Aby podczas walidacji dokumentu ręcznie odczytać wartość kodu kreskowego/QR i przypisać ją do pola, zobacz [Przypisanie na podstawie kodu kreskowego](../barcode-assignment.md).
{% endhint %}

## **Przegląd**

Ten moduł wyodrębnia podczas przetwarzania informacje z **kodów kreskowych i kodów QR** osadzonych w dokumentach. Jeden przełącznik aktywuje ekstrakcję dla obu rodzajów kodów. Wyodrębnione wartości można wykorzystać do dopasowania, walidacji i eksportu, do przypisania wartości do pola oraz do dzielenia wielostronicowych skanów na osobne dokumenty.

## Jak włączyć Ekstrakcję kodów kreskowych / QR

Aby włączyć funkcję, wykonaj następujące kroki:

1. **Otwórz Ustawienia**:
   * Na pulpicie wybierz **Ustawienia**.
   * Wybierz **Przetwarzanie dokumentów** (grupa na pasku bocznym **Przetwarzanie dokumentów**), następnie **Moduł** i otwórz **Document Integration**.
2. **Włącz funkcję**:
   * Na karcie **Document Type** znajdź opcję **Bar-Code/QR Code extraction**.
   *   Ustaw przełącznik na włączony. Pojawi się pole **Select**; wybierz typy kodów, które DocBits ma odczytywać.\
       \


       <figure><img src="../../../../../.gitbook/assets/image (445).png" alt=""><figcaption></figcaption></figure>

## **Obsługiwane typy kodów**

DocBits obsługuje ekstrakcję następujących typów kodów:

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

## Standardy płatniczych kodów QR

Oprócz ogólnego dekodowania kodów QR, DocBits rozpoznaje **siedem odrębnych standardów płatniczych kodów QR** i automatycznie wyodrębnia ich pola płatności do odpowiedzi API dokumentu. Każdy standard ma własny prefiks pola (na przykład `swissqr_*`, `girocode_*`), więc wartości są dostępne do dopasowania, walidacji i eksportu bez ręcznego dekodowania.

| # | Standard | Region | Prefiks pola | Typowe zastosowanie |
|---|----------|--------|--------------|---------------------|
| 1 | [Szwajcarski QR Bill](swiss-qr-code.md) | Szwajcaria | `swissqr_*` | Każda szwajcarska faktura od 2020 |
| 2 | [GiroCode (EPC069-12)](girocode.md) | DE, AT, NL, BE, FI | `girocode_*` | Płatności SEPA |
| 3 | [SPAYD / SPD](spayd.md) | CZ, częściowo SK | `spayd_*` | Standard Czeskiego Stowarzyszenia Banków |
| 4 | [PagoPA](pagopa.md) | IT (administracja publiczna) | `pagopa_*` | Obowiązkowy na fakturach PA we Włoszech |
| 5 | [Kryptowalutowe URI płatności](crypto-uris.md) | Globalnie (krypto) | `crypto_*` | Bitcoin, Lightning, Ethereum, Zcash, Litecoin |
| 6 | [EMVCo MPM](emvco-mpm.md) | BR, IN, SG, TH, MY, ID, PH, VN, HK i inne | `emvmpm_*` | Pix, UPI, PayNow, PromptPay, QRIS, QR Ph, VietQR, FPS |
| 7 | [ZATCA Fatoora](zatca-fatoora.md) | Arabia Saudyjska | `zatca_*` | Obowiązkowy na każdej fakturze KSA |

**Wykrywanie jest automatyczne.** Każdy zdekodowany ciąg QR jest sprawdzany pod kątem jego magicznego prefiksu (np. `SPC\n0200` dla szwajcarskiego QR Bill v2.0 lub `PAGOPA|002|` dla PagoPA); tylko rozpoznane standardy są analizowane do pól strukturalnych.

## Przypisanie na podstawie kodu kreskowego

Przypisanie na podstawie kodu kreskowego (Barcode Assignment) pozwala walidatorom przypisać wyodrębnioną wartość kodu kreskowego do pola dokumentu, takiego jak numer zamówienia lub numer faktury, podczas walidacji pól. Ma własny przełącznik w **Ustawienia → Przetwarzanie dokumentów → Moduł**. Zobacz [Przypisanie na podstawie kodu kreskowego](../barcode-assignment.md).

## Dzielenie dokumentów według kodu kreskowego / QR

Wielostronicowy dokument możesz podzielić na osobne dokumenty za każdym razem, gdy strona zawiera pasujący kod kreskowy.

1. Przejdź do **Ustawienia → Przetwarzanie dokumentów → Classification and Extraction**.
2. Znajdź opcję **Document Splitting**.
3. W polu **Split** wybierz **Split by Barcode / QR Code**.
4. W polu **Barcode Type** wybierz jeden lub więcej obsługiwanych typów kodów wymienionych powyżej.
5. W polu **Barcode Pattern** zdefiniuj wzorzec, który wyzwala podział. Może to być stały ciąg lub wyrażenie regularne, na przykład `^INV\d{6}$` dla kodów takich jak `INV123456`.

Podczas przetwarzania każda strona zawierająca pasujący kod kreskowy rozpoczyna **nowy dokument**.
