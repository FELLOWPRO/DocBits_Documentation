---
description: Obsługa dokumentu elektronicznego URUGUAY E-NOTA CREDITO w DocBits
---

# 🇺🇾 URUGUAY E-NOTA CREDITO

{% hint style="info" %}
Użyj tego wpisu dla not kredytowych wystawianych w systemie CFE w Urugwaju. Pełną listę formatów Urugwaju, wersji i kontroli konfiguracji znajdziesz w przewodniku krajowym: [Urugwaj](uruguay.md).
{% endhint %}

| Właściwość          | Wartość                            |
| ------------------- | ---------------------------------- |
| **Kraj/Region**     | Urugwaj                            |
| **Typy dokumentów** | Nota kredytowa (e-Nota de Crédito) |
| **Format**          | XML                                |
| **Standard**        | e-Nota de Crédito (CFE Type 112)   |

Uruguay e-Nota de Crédito to elektroniczna nota kredytowa w systemie CFE, identyfikowana kodem typu 112. Służy do korygowania lub anulowania wcześniej wystawionych e-Factur i musi odwoływać się do dokumentu pierwotnego.

## Co DocBits z tym robi

DocBits rozpoznaje dokument jako notę kredytową (dedykowana klasyfikacja). Ekstrakcja pól, transformacja i podgląd korzystają ze współdzielonych ścieżek faktur; dla tego oznaczenia nie ma osobnego pakietu noty kredytowej. Zanim na tym polegasz, sprawdź na reprezentatywnym pliku, czy obowiązujące w Twojej organizacji mapowanie faktury lub noty kredytowej daje właściwe wartości (kwoty, podatek, odwołanie do pierwotnej e-Factury). Sama faktura jest opisana we wpisie [URUGUAY CFE](uruguay-cfe.md).

## Domyślny podgląd

<figure><img src="../../../../../../.gitbook/assets/uruguay-e-nota-credito-preview.png" alt="Podgląd faktury Uruguay E-Nota Credito w DocBits"><figcaption><p>Domyślny podgląd DocBits dla faktury Uruguay E-Nota Credito</p></figcaption></figure>

## Powiązane

* [Przewodnik krajowy: Urugwaj](uruguay.md)
* [URUGUAY CFE](uruguay-cfe.md)
* [Obsługiwane dokumenty elektroniczne](./)
