---
description: Obsługa dokumentu elektronicznego MYINVOIS w DocBits
---

# 🇲🇾 MYINVOIS

Skorzystaj z tej strony, gdy malezyjscy dostawcy wysyłają dokumenty MyInvois jako UBL 2.1 XML. DocBits odczytuje XML i wypełnia na jego podstawie pola faktury.

{% hint style="info" %}
DocBits odczytuje ścieżkę XML tego formatu. Platforma krajowa przyjmuje także JSON, ale nie oznacza to, że import JSON jest dostępny w tym mapowaniu DocBits. Odczyt pliku nie przesyła niczego do LHDN, a pomyślnie odczytany plik nie jest dowodem, że LHDN go zaakceptował.
{% endhint %}

| Właściwość           | Wartość                                                                  |
| -------------------- | ------------------------------------------------------------------------ |
| **Kraj / Region**    | Malezja                                                                  |
| **Typy dokumentów**  | Faktura, Nota kredytowa, Nota debetowa, Faktura wystawiona przez nabywcę |
| **Format**           | UBL 2.1 XML                                                       |
| **Standard**         | MyInvois (LHDN - Lembaga Hasil Dalam Negeri)                             |

MyInvois to malezyjski system e-fakturowania prowadzony przez Urząd Skarbowy (LHDN). Wymaga przesyłania faktur do portalu MyInvois w celu walidacji, po której otrzymują one unikalny identyfikator. System używa UBL 2.1; aktualne terminy wdrożenia dla Twojej wielkości firmy sprawdź w komunikatach LHDN.

## Jak DocBits to obsługuje

DocBits ma dla tego standardu dedykowany wpis formatu (dokładne oznaczenie: `MYINVOIS`). Faktury i noty kredytowe mają każda własny wpis reguły z klasyfikacją, transformacją, podglądem i ścieżkami ekstrakcji. [Przewodnik: Malezja](malaysia.md) zawiera dokładną listę komponentów konfiguracji. Mapowanie możesz sprawdzić lub nadpisać w **Ustawienia → Przetwarzanie dokumentów → Typy dokumentów → E-Doc**; ustawienia Twojej organizacji mają pierwszeństwo przed wartościami domyślnymi.

## Domyślny podgląd

<figure><img src="../../../../../../.gitbook/assets/myinvois-preview.png" alt="Podgląd faktury MyInvois w DocBits"><figcaption><p>Domyślny podgląd DocBits dla faktury MyInvois z Malezji</p></figcaption></figure>

## Powiązane

* [Obsługiwane dokumenty elektroniczne](./)
* [Przewodnik: Malezja](malaysia.md)
