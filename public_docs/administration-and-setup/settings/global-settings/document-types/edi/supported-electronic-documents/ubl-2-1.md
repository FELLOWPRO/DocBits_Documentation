---
description: Obsługa dokumentu elektronicznego UBL 2.1 w DocBits
---

# UBL 2.1

Skorzystaj z tej strony dla ogólnych plików UBL 2.1, które nie należą do standardu specyficznego dla kraju. DocBits odczytuje UBL XML i wykorzystuje go do podglądu oraz pól dokumentu.

{% hint style="info" %}
UBL 2.1 to składnia, a nie profil krajowy. Jeśli plik zawiera identyfikator profilu krajowego lub Peppol, użyj odpowiedniego wpisu, takiego jak [Peppol BIS 3.0](peppol-bis-3-0.md), [OIOUBL 2.1](oioubl-2-1.md) lub [SI-UBL 2.0](si-ubl-2-0.md). Odczyt pliku nie łączy z siecią Peppol; punkt dostępowy (access point) to osobne połączenie.
{% endhint %}

| Właściwość          | Wartość                                            |
| ------------------- | -------------------------------------------------- |
| **Kraj/Region**     | Międzynarodowo                                     |
| **Typy dokumentów** | Faktura, Nota kredytowa, Zamówienie, Awizo wysyłki |
| **Format**          | UBL 2.1 XML                                        |
| **Standard**        | OASIS UBL 2.1 (Universal Business Language)        |

UBL 2.1 (Universal Business Language) to otwarty standard OASIS dla dokumentów biznesowych. Stanowi podstawę wielu krajowych standardów e-fakturowania, w tym Peppol BIS, XRechnung (wariant UBL), OIOUBL i SI-UBL. DocBits przetwarza ogólne faktury UBL 2.1, które nie pasują do żadnego standardu specyficznego dla danego kraju.

Dla UBL 2.1 istnieją następujące wpisy:

| Dokładne oznaczenie formatu | Typ dokumentu                    |
| --------------------------- | -------------------------------- |
| `UBL 2.1`                   | Faktura                          |
| `UBL 2.1 CREDITNOTE`        | Nota kredytowa                   |
| `UBL 2.1 ORDER`             | Zamówienie zakupu                |
| `UBL 2.1 ORDER RESPONSE`    | Odpowiedź na zamówienie          |
| `UBL 2.1 DESPATCH ADVICE`   | Awizo wysyłki (dokument dostawy) |

## Jak DocBits to obsługuje

DocBits ma dedykowany wpis formatu dla tego standardu (dokładne oznaczenie: `UBL 2.1`). Dla każdego typu dokumentu UBL istnieją osobne wpisy (zob. tabelę wyżej). [Przewodnik: Międzynarodowe](international.md) wymienia dokładne komponenty konfiguracji. Mapowanie możesz sprawdzić lub nadpisać w **Ustawienia → Przetwarzanie dokumentów → Typy dokumentów → E-Doc**; ustawienia Twojej organizacji mają pierwszeństwo przed domyślnymi.

## Domyślny podgląd

<figure><img src="../../../../../../.gitbook/assets/ubl-2-1-preview.png" alt="Podgląd faktury UBL 2.1 w DocBits"><figcaption><p>Domyślny podgląd DocBits dla faktury UBL 2.1</p></figcaption></figure>

## Powiązane

* [Obsługiwane dokumenty elektroniczne](./)
* [Przewodnik: Międzynarodowe](international.md)
