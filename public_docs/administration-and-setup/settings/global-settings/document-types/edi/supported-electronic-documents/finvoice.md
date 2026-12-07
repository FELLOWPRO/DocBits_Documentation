---
description: Obsługa dokumentów elektronicznych Finvoice (1.3, 2.0, 2.01 i 3.0) w DocBits
---

# 🇫🇮 FINVOICE

{% hint style="info" %}
**Zanim oprzesz się na tym formacie.** Przed wybraniem mapowania sprawdź wersję źródłową. Oznaczenie TEAPPSXML nie podaje wydania. Przegląd kraju: [Finlandia](finland.md).
{% endhint %}

| Właściwość           | Wartość                                |
| -------------------- | -------------------------------------- |
| **Kraj / Region**    | Finlandia                              |
| **Typy dokumentów**  | Faktura, Nota kredytowa (zob. wersje)  |
| **Format**           | XML (koperta SOAP do wersji 2.01)      |
| **Standard**         | Finvoice 1.3, 2.0, 2.01, 3.0           |

Finvoice to fiński standard e-fakturowania utrzymywany przez Finance Finland. Definiuje ustrukturyzowany format XML do fakturowania między fińskimi bankami a ich klientami korporacyjnymi. DocBits obsługuje cztery wersje. Mają one wspólny podgląd i ten sam zestaw komponentów, dlatego opisano je na tej stronie.

## Wersje

| Wersja | Czym jest | Typy dokumentów | Format |
| --- | --- | --- | --- |
| Finvoice 1.3 | Wcześniejsza wersja. Używa koperty komunikatu SOAP. | Faktura | XML (koperta SOAP) |
| Finvoice 2.0 | Ulepszona obsługa warunków płatności, szczegółów dostawy i raportowania VAT w UE. Zachowuje model transportu oparty na SOAP, używany przez fińskie sieci bankowe. | Faktura, Nota kredytowa | XML (koperta SOAP) |
| Finvoice 2.01 | Wydanie utrzymaniowe, które poprawiło problemy ze schematem w wersji 2.0 oraz dodało odwołania do załączników i scenariusze fakturowania inicjowanego przez nabywcę. | Faktura, Nota kredytowa | XML (koperta SOAP) |
| Finvoice 3.0 | Wprowadza zgodność z normą europejską EN 16931, zachowując wsteczną zgodność z fińską infrastrukturą bankową. Obsługuje fakturowanie krajowe i transgraniczne. | Faktura, Nota kredytowa | XML |

Przed wybraniem mapowania sprawdź wersję zadeklarowaną w swoim pliku.

## Gdzie to znaleźć

Otwórz **Ustawienia → Przetwarzanie dokumentów → Typy dokumentów**, wybierz typ dokumentu i otwórz **E-Doc**. Zobaczysz tam trzy kroki, które DocBits wykonuje dla tego formatu (Transformation, Extraction Paths, Preview). Zobacz [Dokumenty elektroniczne i konfiguracja EDI](../README.md).

## Co zapewnia DocBits

| Komponent        | Status         |
| ---------------- | -------------- |
| Podgląd          | ✅ Obsługiwane |
| Ekstrakcja pól   | ✅ Obsługiwane |
| Transformacja    | ✅ Obsługiwane |

Są to kroki, które DocBits udostępnia dla tego formatu. Nie poświadczają one podpisu cyfrowego ani akceptacji przez organ podatkowy lub sieć. Przed uruchomieniem produkcyjnym przetestuj reprezentatywne pliki od własnych partnerów handlowych.

## Domyślny podgląd

<figure><img src="../../../../../../.gitbook/assets/finland-finvoice-preview.png" alt="Podgląd faktury Finvoice w DocBits"><figcaption><p>Domyślny podgląd DocBits dla fińskiej faktury Finvoice</p></figcaption></figure>

## Powiązane

* [Finlandia](finland.md)
* [Obsługiwane dokumenty elektroniczne](./)
