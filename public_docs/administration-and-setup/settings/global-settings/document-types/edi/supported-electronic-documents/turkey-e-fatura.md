---
description: Obsługa dokumentu elektronicznego TURKEY E-FATURA w DocBits
---

# 🇹🇷 TURKEY E-FATURA

Skorzystaj z tej strony, gdy otrzymujesz faktury e-Fatura od zarejestrowanych tureckich podatników. DocBits odczytuje UBL-TR XML i wykorzystuje go do podglądu oraz pól faktury.

{% hint style="info" %}
Wpis nie wskazuje konkretnego wydania UBL-TR, dlatego sprawdź profil i strukturę dokumentu pliku. Odczyt pliku niczego nie przesyła do GİB, a pomyślnie odczytany plik nie jest dowodem, że GİB go zaakceptował.
{% endhint %}

| Właściwość          | Wartość                                 |
| ------------------- | --------------------------------------- |
| **Kraj/Region**     | Turcja                                  |
| **Typy dokumentów** | Faktura, Nota kredytowa                 |
| **Format**          | UBL-TR XML                              |
| **Standard**        | e-Fatura (GİB - Revenue Administration) |
| **Odbiorca**        | Zarejestrowany podatnik e-Fatura        |

Turkey e-Fatura to podstawowy standard faktury elektronicznej wymagany przez GİB (Revenue Administration) w transakcjach B2B między zarejestrowanymi podatnikami. Faktury są wymieniane za pośrednictwem zarejestrowanych integratorów i platformy GİB. Format wykorzystuje UBL-TR, czyli zlokalizowaną turecką wersję UBL, z tureckimi polami do identyfikacji podatkowej TCKN/VKN.

## Jak DocBits to obsługuje

DocBits ma dedykowany wpis formatu dla tego standardu (dokładne oznaczenie: `TURKEY E-FATURA`). Dla faktur dostępne są klasyfikacja, transformacja, podgląd i ścieżki ekstrakcji. [Przewodnik: Turcja](turkey.md) wymienia dokładne komponenty konfiguracji. Mapowanie możesz sprawdzić lub nadpisać w **Ustawienia → Przetwarzanie dokumentów → Typy dokumentów → E-Doc**; ustawienia Twojej organizacji mają pierwszeństwo przed domyślnymi.

## Ograniczenia

* Noty kredytowe: lista reguł nie zawiera osobnego wpisu noty kredytowej dla tego formatu. Transformacja może sklasyfikować notę kredytową za pomocą mapowania faktury, dlatego przed poleganiem na tym przetestuj reprezentatywną notę kredytową.

## Domyślny podgląd

<figure><img src="../../../../../../.gitbook/assets/turkey-e-fatura-preview.png" alt="Podgląd faktury Turkey E-Fatura w DocBits"><figcaption><p>Domyślny podgląd DocBits dla faktury Turkey E-Fatura</p></figcaption></figure>

## Powiązane

* [Obsługiwane dokumenty elektroniczne](./)
* [Przewodnik: Turcja](turkey.md)
* [TURKEY E-ARSIV](turkey-e-arsiv.md)
