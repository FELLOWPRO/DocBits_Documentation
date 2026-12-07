---
description: Obsługa dokumentu elektronicznego JP PINT w DocBits
---

# 🇯🇵 JP PINT

{% hint style="info" %}
**Zanim oprzesz się na tym formacie.** Samofakturowanie jest wariantem procesu biznesowego, a nie wyborem języka. Sprawdź identyfikator dostosowania i skonfigurowany wariant. Przegląd kraju: [Japonia](japan.md).
{% endhint %}

| Właściwość           | Wartość                                        |
| -------------------- | ---------------------------------------------- |
| **Kraj / Region**    | Japonia                                        |
| **Typy dokumentów**  | Faktura                                        |
| **Format**           | UBL 2.1 XML                                    |
| **Standard**         | JP PINT (Peppol International Model for Japan) |

JP PINT to japońskie wdrożenie międzynarodowego modelu faktury Peppol (PINT). Dostosowuje globalny standard Peppol do japońskich wymogów biznesowych, w tym do obsługi systemu faktur kwalifikowanych (適格請求書) wprowadzonego na mocy znowelizowanej ustawy o podatku konsumpcyjnym.

## Samofakturowanie

DocBits ma także wpis **JP PINT Self-Billing** dla wariantu samofakturowania. W samofakturowaniu nabywca wystawia fakturę w imieniu dostawcy, co jest dozwolone w określonych warunkach japońskiego prawa podatkowego. Wariant ma tę samą strukturę JP PINT z odwróconymi rolami stron i jest pokazywany w DocBits jako faktura samofakturowana (Self-Billed Invoice). Samofakturowanie jest wariantem procesu biznesowego, a nie wyborem języka: sprawdź identyfikator dostosowania w swoim pliku, aby ustalić, który wariant ma zastosowanie.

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

<figure><img src="../../../../../../.gitbook/assets/jp-pint-preview.png" alt="Podgląd faktury JP PINT w DocBits"><figcaption><p>Domyślny podgląd DocBits dla faktury JP PINT z Japonii</p></figcaption></figure>

## Powiązane

* [Japonia](japan.md)
* [Obsługiwane dokumenty elektroniczne](./)
