---
description: Obsługa dokumentów elektronicznych FACTURX w DocBits
---

# 🇫🇷 FACTURX

{% hint style="info" %}
**Zanim oprzesz się na tym formacie.** Znacznik XML 1p0 i Factur-X XMP Version 1.0 nie określają wydania publikacji. Zachowaj ogólne oznaczenie, gdy wydanie jest nieznane. Przegląd kraju: [Francja](france.md).
{% endhint %}

| Właściwość           | Wartość                  |
| -------------------- | ------------------------ |
| **Kraj / Region**    | Francja / Niemcy         |
| **Typy dokumentów**  | Faktura, nota kredytowa  |
| **Format**           | CII (osadzony w PDF/A-3) |
| **Standard**         | Factur-X                 |
| **Oparty na**        | EN 16931                 |

Factur-X to francuski hybrydowy format e-faktury, odpowiednik niemieckiego ZUGFeRD: plik PDF/A-3 z danymi faktury osadzonymi jako XML CII. Zharmonizowany CII Guideline ID może identyfikować rodzinę i profil, mimo że kilka wydań używa tego samego znacznika 1p0. Factur-X XMP Version 1.0 jest znacznikiem schematu, a nie publikacją taką jak 1.08 czy 1.09. ZUGFeRD XMP może deklarować swoją wersję. Gdy brakuje miarodajnych metadanych, zachowaj ogólny wynik rozpoznania rodziny i potwierdź oryginalny plik z nadawcą.

## Wersje

| Wersja | Czym jest |
| --- | --- |
| Factur-X (ogólny) | Używaj, gdy nie można ustalić wydania na podstawie pliku. |
| Factur-X 1.0.05 / ZUGFeRD 2.1 | Równoważne wydania opublikowane w 2020 r. Pierwsza wspólnie opublikowana wersja, która zapewniła interoperacyjność między francuskim i niemieckim ekosystemem e-fakturowania. Profile: Minimum, Basic WL, Basic, EN 16931, Extended. |
| Factur-X 1.0.07.2 / ZUGFeRD 2.3.2 | Równoważne wydania opublikowane w listopadzie 2024 r. Poprawki i aktualizacje reguł biznesowych, ulepszona walidacja Schematron i zgodność ze specyfikacją CII D22B. |
| [Factur-X 1.09 / ZUGFeRD 2.5](facturx-1-09-zugferd-2-5.md) | Równoważne wydania. Ma własną stronę z listą profili i uwagami dotyczącymi testów. |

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

<figure><img src="../../../../../../.gitbook/assets/facturx-preview.png" alt="Podgląd faktury Factur-X w DocBits"><figcaption><p>Domyślny podgląd DocBits dla francuskiej faktury Factur-X</p></figcaption></figure>

## Powiązane

* [Francja](france.md)
* [Factur-X 1.09 / ZUGFeRD 2.5](facturx-1-09-zugferd-2-5.md)
* [Konfiguracja ZUGFeRD](../zugferd/)
* [Obsługiwane dokumenty elektroniczne](./)
