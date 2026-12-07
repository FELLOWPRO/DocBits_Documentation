# EMVCo MPM (QR prezentowany przez sprzedawcę)

{% hint style="info" %}
Ta strona jest odniesieniem do nazw wyodrębnianych pól, które są zwracane w odpowiedzi API dokumentu. Przydaje się głównie partnerom integracyjnym oraz przy mapowaniu pól w eksportach i walidacji.
{% endhint %}

## Przegląd

**EMVCo MPM** (Merchant-Presented Mode) to globalna specyfikacja kodów QR utrzymywana przez EMVCo — tę samą organizację stojącą za standardami kart chipowych i płatności zbliżeniowych. Jeden opakowujący TLV (Tag-Length-Value) jest współdzielony przez ponad tuzin krajowych systemów płatności natychmiastowych, więc jeden parser obsługuje **Pix** (Brazylia), **UPI** (Indie), **PayNow** (Singapur), **PromptPay** (Tajlandia), **QRIS** (Indonezja), **QR Ph** (Filipiny), **VietQR** (Wietnam), **FPS** (Hongkong), **DuitNow** (Malezja), **NETS** (Singapur) i wiele innych.

Te kody mają znaczenie tylko wtedy, gdy Twoje dokumenty faktycznie je zawierają; są rozpoznawane automatycznie, a w przeciwnym razie ignorowane.

### Przegląd funkcji

Każdy payload EMVCo MPM ma tę samą strukturę: zaczyna się od `000201` (Payload Format Indicator = 01) i kończy `6304<CRC>`, gdzie `<CRC>` to 4-znakowa szesnastkowa suma kontrolna CRC16-CCITT-FALSE. Wewnątrz tagi 26–51 zakodowane w TLV niosą szablony **Merchant Account Info** identyfikowane przez **pod-tag GUI** — to właśnie po tym tagu GUI DocBits wykrywa, do jakiego krajowego schematu należy QR. CRC jest walidowany, a wynik udostępniany jako wartość logiczna, dzięki czemu sprzedawcy mogą wykrywać zmanipulowane kody.

***

### Wykrywanie

- Magiczny kształt: zaczyna się od `000201` i kończy `6304<4-hex CRC16-CCITT-FALSE>`
- Ogólny dekoder TLV przechodzi przez każdy tag
- Schematy krajowe są identyfikowane przez **pod-tag GUI** w szablonach Merchant Account Info (tagi 26–51)

### Rozpoznane schematy krajowe

| Pod-tag GUI | Schemat | Kraj |
|-------------|---------|------|
| `br.gov.bcb.pix` | **Pix** | Brazylia |
| `UPI` | **UPI** | Indie |
| `SG.PAYNOW` | **PayNow / SGQR** | Singapur |
| `SG.COM.NETS` | **NETS** | Singapur |
| `HK.COM.HKICL.FPS` | **FPS** | Hongkong |
| `ID.CO.QRIS.WWW` | **QRIS** | Indonezja |
| `COM.BDO.QRPH` / `COM.BPI.QRPH` / `PH.PPMI.P2MEMV` | **QR Ph** | Filipiny |
| `COM.QRCODE.TELLUSBANGKOK` + AID `A000000677010111` | **PromptPay** | Tajlandia |
| `A000000727` | **VietQR** | Wietnam |

Nierozpoznane wartości GUI/AID są nadal parsowane — ekstraktor wraca do ogólnego zestawu pól EMVCo MPM.

### Wyodrębnione pola

Wszystkie pola używają prefiksu `emvmpm_`:

| Pole | Opis |
|------|------|
| `emvmpm_scheme` | Wykryty schemat krajowy (np. `pix`, `upi`, `paynow`, `qris`, `promptpay`, `vietqr`, `fps`, `qrph`, `nets`) lub `generic` |
| `emvmpm_merchant_name` | Nazwa sprzedawcy (tag 59) |
| `emvmpm_merchant_city` | Miasto sprzedawcy (tag 60) |
| `emvmpm_country_code` | Kod kraju ISO 3166 alpha-2 (tag 58) |
| `emvmpm_amount` | Kwota transakcji (dziesiętna, tag 54) |
| `emvmpm_currency` | Waluta alpha-3 (przekonwertowana z numerycznego kodu tag 53) |
| `emvmpm_additional_data` | Zagnieżdżony obiekt: numer rachunku, etykieta referencji, etykieta terminalu, cel transakcji (pod-tagi tag 62) |
| `emvmpm_crc16_valid` | Boolean — `true`, jeśli suma kontrolna CRC16 się zgadza |

### Przykładowa odpowiedź API (Pix)

```json
{
  "emvmpm_scheme": "pix",
  "emvmpm_merchant_name": "ACME COMERCIO LTDA",
  "emvmpm_merchant_city": "SAO PAULO",
  "emvmpm_country_code": "BR",
  "emvmpm_amount": 125.00,
  "emvmpm_currency": "BRL",
  "emvmpm_additional_data": {
    "reference_label": "PEDIDO-2026-0427"
  },
  "emvmpm_crc16_valid": true
}
```

### Jak włączyć

Nie jest wymagana konfiguracja specyficzna dla standardu. Analiza jest objęta ogólnym przełącznikiem modułu **Ekstrakcja kodów kreskowych / QR**. Kroki znajdziesz w [Jak włączyć Ekstrakcję kodów kreskowych / QR](README.md#jak-włączyć-ekstrakcję-kodów-kreskowych--qr), a przegląd wszystkich standardów w [Standardy płatniczych kodów QR](README.md#standardy-płatniczych-kodów-qr).
