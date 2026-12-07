---
description: Obsługa dokumentu elektronicznego URUGUAY CFE w DocBits
---

# 🇺🇾 URUGUAY CFE

Skorzystaj z tej strony, gdy urugwajscy dostawcy wysyłają elektroniczne dokumenty podatkowe (CFE) jako XML. DocBits odczytuje XML i wykorzystuje go do podglądu oraz pól faktury. Ta strona obejmuje wpis ogólny CFE, wersje schematu 24 i 25 oraz e-Factura.

{% hint style="info" %}
Potwierdź wersję schematu CFE swojego pliku i użyj odpowiedniego wpisu. Odczyt pliku niczego nie przesyła do DGI, a pomyślnie odczytany plik nie jest dowodem, że DGI go zaakceptowało.
{% endhint %}

| Właściwość          | Wartość                                                        |
| ------------------- | -------------------------------------------------------------- |
| **Kraj/Region**     | Urugwaj                                                        |
| **Typy dokumentów** | e-Faktura, e-Paragon (e-Ticket), Nota kredytowa, Nota debetowa |
| **Format**          | XML                                                            |
| **Standard**        | CFE (Comprobante Fiscal Electrónico)                           |

Typ dokumentu noty kredytowej ma własną stronę: [Uruguay e-Nota Crédito](uruguay-e-nota-credito.md).

## Wpisy i wersje

| Dokładne oznaczenie formatu | Znaczenie                                                                                                                                                                                                                           | Typy dokumentów                                                |
| --------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------- |
| `URUGUAY CFE`               | Wpis ogólny. CFE to urugwajski standard elektronicznego dokumentu podatkowego regulowany przez DGI (Dirección General Impositiva). Obejmuje e-Factura (typ 111), e-Ticket (typ 101) oraz ich warianty not kredytowych i debetowych. | e-Faktura, e-Paragon (e-Ticket), Nota kredytowa, Nota debetowa |
| `URUGUAY CFE 24`            | Wersja schematu 24. Używana przez wiele istniejących dokumentów; zawiera pola wymagane przez DGI, takie jak CAE (Código de Autorización Electrónico).                                                                               | e-Faktura, Nota kredytowa                                      |
| `URUGUAY CFE 25`            | Wersja schematu 25, z zaktualizowanymi regułami walidacji i wymaganiami dotyczącymi pól dla dokumentów przesyłanych do DGI.                                                                                                         | e-Faktura, Nota kredytowa                                      |
| `URUGUAY E-FACTURA`         | Typ dokumentu elektronicznej faktury w ramach CFE (typ 111), używany do formalnych transakcji B2B między podmiotami zarejestrowanymi w RUT.                                                                                         | e-Faktura                                                      |

## Jak DocBits to obsługuje

Dla faktur każdy wpis ma klasyfikację, transformację, podgląd i ścieżki ekstrakcji. [Przewodnik: Urugwaj](uruguay.md) wymienia dokładne komponenty konfiguracji. Mapowanie możesz sprawdzić lub nadpisać w **Ustawienia → Przetwarzanie dokumentów → Typy dokumentów → E-Doc**; ustawienia Twojej organizacji mają pierwszeństwo przed domyślnymi.

## Ograniczenia

* Noty kredytowe: dla `URUGUAY E-FACTURA` i `URUGUAY E-NOTA CREDITO` lista reguł zawiera dla not kredytowych tylko wpis klasyfikacji. Nie zgłoszono dedykowanego komponentu transformacji, podglądu ani ekstrakcji dla not kredytowych. Może obowiązywać mapowanie współdzielone lub zapasowe, dlatego przed poleganiem na tym przetestuj reprezentatywną notę kredytową.

## Domyślny podgląd

<figure><img src="../../../../../../.gitbook/assets/uruguay-cfe-preview.png" alt="Podgląd faktury Uruguay CFE w DocBits"><figcaption><p>Domyślny podgląd DocBits dla faktury Uruguay CFE</p></figcaption></figure>

## Powiązane

* [Obsługiwane dokumenty elektroniczne](./)
* [Przewodnik: Urugwaj](uruguay.md)
* [Uruguay e-Nota Crédito](uruguay-e-nota-credito.md)
