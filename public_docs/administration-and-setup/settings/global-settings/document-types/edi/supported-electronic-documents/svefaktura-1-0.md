---
description: Obsługa dokumentu elektronicznego SVEFAKTURA 1.0 w DocBits
---

# 🇸🇪 SVEFAKTURA 1.0

Skorzystaj z tej strony, gdy szwedzcy dostawcy nadal przesyłają pliki Svefaktura 1.0. DocBits odczytuje UBL XML i wykorzystuje go do podglądu oraz pól faktury.

{% hint style="info" %}
Svefaktura 1.0 to starszy format. Odróżniaj go od [Peppol BIS Billing 3.0](peppol-bis-3-0.md) i sprawdź, którego profilu oczekuje odbiorca.
{% endhint %}

| Właściwość          | Wartość        |
| ------------------- | -------------- |
| **Kraj/Region**     | Szwecja        |
| **Typy dokumentów** | Faktura        |
| **Format**          | UBL XML        |
| **Standard**        | Svefaktura 1.0 |

Svefaktura 1.0 to szwedzki format e-fakturowania oparty na UBL, utrzymywany przez Szwedzkie Stowarzyszenie Władz Lokalnych i Regionów (SFTI). Chociaż nowsze szwedzkie e-fakturowanie przeszło na Peppol BIS, Svefaktura 1.0 nadal jest używana i obsługiwana przy przetwarzaniu starszych dokumentów.

## Jak DocBits to obsługuje

DocBits ma dedykowany wpis formatu dla tego standardu (dokładne oznaczenie: `SVEFAKTURA 1.0`). Dla faktur dostępne są klasyfikacja, transformacja, podgląd i ścieżki ekstrakcji. [Przewodnik: Szwecja](sweden.md) wymienia dokładne komponenty konfiguracji. Mapowanie możesz sprawdzić lub nadpisać w **Ustawienia → Przetwarzanie dokumentów → Typy dokumentów → E-Doc**; ustawienia Twojej organizacji mają pierwszeństwo przed domyślnymi.

## Domyślny podgląd

<figure><img src="../../../../../../.gitbook/assets/svefaktura-1-0-preview.png" alt="Podgląd faktury Svefaktura 1.0 w DocBits"><figcaption><p>Domyślny podgląd DocBits dla szwedzkiej faktury Svefaktura 1.0</p></figcaption></figure>

## Powiązane

* [Obsługiwane dokumenty elektroniczne](./)
* [Przewodnik: Szwecja](sweden.md)
* [Peppol BIS 3.0](peppol-bis-3-0.md)
