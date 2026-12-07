---
description: Obsługa dokumentów elektronicznych PERU CPE w DocBits (UBL 2.0, UBL 2.1 i Factura Electrónica)
---

# 🇵🇪 PERU CPE

Skorzystaj z tej strony, gdy peruwiańscy dostawcy wysyłają elektroniczne dowody płatności (CPE) jako XML UBL. DocBits odczytuje XML i używa go do podglądu oraz pól faktury. Strona obejmuje wpisy CPE, CPE UBL 2.0, CPE UBL 2.1 i Factura Electrónica.

{% hint style="info" %}
Sprawdź, jaką wersję UBL i jaką strukturę dokumentu deklaruje Twój plik, i porównaj to z poniższymi wpisami. Odczyt pliku nie przesyła niczego do SUNAT, a pomyślnie odczytany plik nie jest dowodem, że SUNAT go zaakceptował.
{% endhint %}

| Właściwość | Wartość |
| ---------- | ------- |
| **Kraj/Region** | Peru |
| **Typy dokumentów** | Faktura, Nota kredytowa, Nota debetowa |
| **Format** | UBL XML (2.0 i 2.1) |
| **Standard** | CPE (Comprobante de Pago Electrónico) |

## Wpisy i wersje

| Dokładne oznaczenie formatu | Znaczenie | Typy dokumentów |
| --- | --- | --- |
| `PERU CPE` | Wpis ogólny. CPE to peruwiański standard elektronicznego dowodu płatności regulowany przez SUNAT; DocBits obsługuje wersje UBL 2.0 i 2.1 używane do fakturowania elektronicznego w Peru. | Faktura, Nota kredytowa, Nota debetowa |
| `PERU CPE UBL 2.0` | Wcześniejszy format oparty na UBL. SUNAT przeszedł na UBL 2.1, ale wiele istniejących dokumentów nadal używa tej wersji. | Faktura, Nota kredytowa, Nota debetowa |
| `PERU CPE UBL 2.1` | Obecny format. Używa OASIS UBL 2.1 z peruwiańskimi rozszerzeniami dla identyfikacji RUC, obliczania IGV (VAT) oraz potrąceń detracción/retención. | Faktura, Nota kredytowa, Nota debetowa |
| `PERU FACTURA ELECTRONICA` | Elektroniczny dokument faktury w systemie SUNAT CPE (kod typu dokumentu 01, Factura), z serią, numerem kolejnym i podpisem elektronicznym. | Faktura |

## Jak DocBits to obsługuje

Dla faktur każdy wpis ma klasyfikację, transformację, podgląd i ścieżki ekstrakcji. [Przewodnik: Peru](peru.md) zawiera dokładną listę komponentów konfiguracji. Aby ustalić, który wpis ma zastosowanie, odczytaj z pliku przestrzeń nazw, schemat lub identyfikator dostosowania oraz zadeklarowaną wersję. Mapowanie możesz sprawdzić lub nadpisać w **Ustawienia → Przetwarzanie dokumentów → Typy dokumentów → E-Doc**; ustawienia Twojej organizacji mają pierwszeństwo przed wartościami domyślnymi.

## Ograniczenia

* Noty kredytowe i debetowe są wymienione jako typy dokumentów wpisów CPE. Lista reguł zawiera tylko wpisy faktur, dlatego przed poleganiem na nich przetestuj reprezentatywne noty kredytowe i debetowe.

## Domyślny podgląd

<figure><img src="../../../../../../.gitbook/assets/peru-cpe-preview.png" alt="Podgląd faktury Peru CPE w DocBits"><figcaption><p>Domyślny podgląd DocBits dla faktury Peru CPE</p></figcaption></figure>

## Powiązane

* [Obsługiwane dokumenty elektroniczne](./)
* [Przewodnik: Peru](peru.md)
