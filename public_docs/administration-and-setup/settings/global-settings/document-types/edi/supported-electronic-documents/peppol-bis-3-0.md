---
description: Obsługa dokumentu elektronicznego PEPPOL BIS 3.0 w DocBits
---

# 🇪🇺 PEPPOL BIS 3.0

Skorzystaj z tej strony, gdy dostawcy wysyłają faktury jako Peppol BIS Billing 3.0, powszechny europejski profil e-faktury. DocBits odczytuje XML UBL i używa go do podglądu oraz pól faktury.

{% hint style="info" %}
Odczyt pliku Peppol w DocBits nie łączy Cię z siecią Peppol. Odbieranie plików przez punkt dostępowy to osobne połączenie. Dla Niemiec zob. także [XRechnung](../xrechnung/). Faktury, zamówienia, odpowiedzi na zamówienia i awiza wysyłki Peppol mają osobne wpisy.
{% endhint %}

| Właściwość           | Wartość                        |
| -------------------- | ------------------------------ |
| **Kraj / Region**    | Unia Europejska / Międzynarodowe |
| **Typy dokumentów**  | Faktura, Nota kredytowa        |
| **Format**           | UBL 2.1 XML                    |
| **Standard**         | Peppol BIS Billing 3.0         |

Peppol BIS Billing 3.0 to europejski profil e-fakturowania używany w całej sieci Peppol. Opiera się na OASIS UBL 2.1 i wdraża normę europejską EN 16931 dotyczącą faktur elektronicznych. Peppol umożliwia transgraniczną wymianę faktur B2B i B2G za pośrednictwem certyfikowanych punktów dostępowych (Access Points).

Istnieją następujące wpisy Peppol:

| Dokładne oznaczenie formatu  | Typ dokumentu                    |
| ---------------------------- | -------------------------------- |
| `PEPPOL BIS 3.0`             | Faktura                          |
| `PEPPOL ORDER 3.0`           | Zamówienie zakupu                |
| `PEPPOL ORDER RESPONSE 3.0`  | Odpowiedź na zamówienie          |
| `PEPPOL DESPATCH ADVICE 3.0` | Awizo wysyłki (dokument dostawy) |

## Jak DocBits to obsługuje

DocBits ma dla tego standardu dedykowany wpis formatu (dokładne oznaczenie: `PEPPOL BIS 3.0`). Dla faktur dostępne są klasyfikacja, transformacja, podgląd i ścieżki ekstrakcji. [Przewodnik międzynarodowy](international.md) zawiera dokładną listę komponentów konfiguracji. Mapowanie możesz sprawdzić lub nadpisać w **Ustawienia → Przetwarzanie dokumentów → Typy dokumentów → E-Doc**; ustawienia Twojej organizacji mają pierwszeństwo przed wartościami domyślnymi.

## Ograniczenia

* Noty kredytowe: lista reguł nie zawiera osobnego wpisu noty kredytowej dla tego formatu. Transformacja może sklasyfikować notę kredytową za pomocą mapowania faktury, dlatego przed poleganiem na niej przetestuj reprezentatywną notę kredytową.
* Peppol BIS 3.0 to jeden z kilku profili opartych na UBL. Porównaj identyfikatory dostosowania i profilu w swoim pliku z wpisami [OIOUBL 2.1](oioubl-2-1.md), [SI-UBL 2.0](si-ubl-2-0.md) oraz ogólnym wpisem [UBL 2.1](ubl-2-1.md).

## Domyślny podgląd

<figure><img src="../../../../../../.gitbook/assets/peppol-bis-3-0-preview.png" alt="Podgląd faktury Peppol BIS 3.0 w DocBits"><figcaption><p>Domyślny podgląd DocBits dla faktury Peppol BIS 3.0</p></figcaption></figure>

## Powiązane

* [Obsługiwane dokumenty elektroniczne](./)
* [Przewodnik międzynarodowy](international.md)
* [Peppol BIS Billing 3.0](../peppol-bis-billing-3.0/)
