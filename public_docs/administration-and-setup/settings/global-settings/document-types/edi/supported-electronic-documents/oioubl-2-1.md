---
description: Obsługa dokumentu elektronicznego OIOUBL 2.1 w DocBits
---

# 🇩🇰 OIOUBL 2.1

Skorzystaj z tej strony, gdy duńscy dostawcy wysyłają pliki OIOUBL 2.1. DocBits odczytuje XML UBL i używa go do podglądu oraz pól faktury.

{% hint style="info" %}
OIOUBL i [Peppol BIS](peppol-bis-3-0.md) to osobne profile. Sama składnia UBL nie mówi, że plik jest OIOUBL, dlatego sprawdź identyfikator profilu w pliku.
{% endhint %}

| Właściwość           | Wartość                                                 |
| -------------------- | ------------------------------------------------------- |
| **Kraj / Region**    | Dania                                                   |
| **Typy dokumentów**  | Faktura, Nota kredytowa, Wezwanie do zapłaty, Wyciąg    |
| **Format**           | UBL 2.1 XML                                             |
| **Standard**         | OIOUBL 2.1                                              |

OIOUBL 2.1 to aktualna wersja duńskiego standardu e-fakturowania. Oparty na OASIS UBL 2.1, rozszerza standard międzynarodowy o duńskie reguły biznesowe i listy kodów wymagane przez duński sektor publiczny.

## Jak DocBits to obsługuje

DocBits ma dla tego standardu dedykowany wpis formatu (dokładne oznaczenie: `OIOUBL 2.1`). Dla faktur dostępne są klasyfikacja, transformacja, podgląd i ścieżki ekstrakcji. [Przewodnik: Dania](denmark.md) zawiera dokładną listę komponentów konfiguracji. Mapowanie możesz sprawdzić lub nadpisać w **Ustawienia → Przetwarzanie dokumentów → Typy dokumentów → E-Doc**; ustawienia Twojej organizacji mają pierwszeństwo przed wartościami domyślnymi.

## Ograniczenia

* Noty kredytowe: lista reguł nie zawiera osobnego wpisu noty kredytowej dla tego formatu. Transformacja może sklasyfikować notę kredytową za pomocą mapowania faktury, dlatego przed poleganiem na niej przetestuj reprezentatywną notę kredytową.
* Przypomnienie (Reminder) i wyciąg (Statement) to typy dokumentów standardu OIOUBL. Lista reguł zawiera wpis tylko dla faktur, dlatego przetestuj te typy dokumentów, zanim na nich oprzesz proces.

## Domyślny podgląd

<figure><img src="../../../../../../.gitbook/assets/denmark-oioubl-preview.png" alt="Podgląd faktury OIOUBL 2.1 w DocBits"><figcaption><p>Domyślny podgląd DocBits dla faktury OIOUBL 2.1 z Danii</p></figcaption></figure>

## Powiązane

* [Obsługiwane dokumenty elektroniczne](./)
* [Przewodnik: Dania](denmark.md)
* [Denmark OIOUBL](denmark-oioubl.md)
