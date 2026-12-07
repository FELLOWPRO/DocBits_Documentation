---
description: Obsługa dokumentu elektronicznego TURKEY E-ARSIV w DocBits
---

# 🇹🇷 TURKEY E-ARSIV

Skorzystaj z tej strony, gdy otrzymujesz faktury e-Arşiv z Turcji. DocBits odczytuje UBL-TR XML i wykorzystuje go do podglądu oraz pól faktury.

{% hint style="info" %}
Wpis nie wskazuje konkretnego wydania UBL-TR, dlatego sprawdź profil i strukturę dokumentu pliku. Odczyt pliku niczego nie przesyła do GİB, a pomyślnie odczytany plik nie jest dowodem, że GİB go zaakceptował.
{% endhint %}

| Właściwość          | Wartość                                       |
| ------------------- | --------------------------------------------- |
| **Kraj/Region**     | Turcja                                        |
| **Typy dokumentów** | Faktura archiwalna                            |
| **Format**          | UBL-TR XML                                    |
| **Standard**        | e-Arşiv Fatura (GİB - Revenue Administration) |
| **Odbiorca**        | Niezarejestrowany w systemie e-Fatura         |

Turkey e-Arşiv (e-Archive) służy do faktur wystawianych odbiorcom, którzy nie są zarejestrowani w tureckim systemie e-Fatura. Faktury e-Arşiv są przechowywane na platformie GİB (Gelir İdaresi Başkanlığı) i mogą być dostarczane odbiorcom w formie PDF lub papierowej. DocBits przetwarza format UBL-TR XML.

## Jak DocBits to obsługuje

DocBits ma dedykowany wpis formatu dla tego standardu (dokładne oznaczenie: `TURKEY E-ARSIV`). Dla faktur dostępne są klasyfikacja, transformacja, podgląd i ścieżki ekstrakcji. [Przewodnik: Turcja](turkey.md) wymienia dokładne komponenty konfiguracji. Mapowanie możesz sprawdzić lub nadpisać w **Ustawienia → Przetwarzanie dokumentów → Typy dokumentów → E-Doc**; ustawienia Twojej organizacji mają pierwszeństwo przed domyślnymi.

## Domyślny podgląd

<figure><img src="../../../../../../.gitbook/assets/turkey-e-arsiv-preview.png" alt="Podgląd faktury Turkey E-Arsiv w DocBits"><figcaption><p>Domyślny podgląd DocBits dla faktury Turkey E-Arsiv</p></figcaption></figure>

## Powiązane

* [Obsługiwane dokumenty elektroniczne](./)
* [Przewodnik: Turcja](turkey.md)
* [TURKEY E-FATURA](turkey-e-fatura.md)
