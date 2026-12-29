---
description: "XRechnung ma trzynaście wersji od 1.0 do 3.0.2, każdą w CII i UBL (26 oznaczeń wersji i składni), plus osobne wpisy noty kredytowej CII dla trzech ostatnich wersji. ZUGFeRD obejmuje starsze profile oraz wpisy 2.5 dla CII i UBL."
---

# Niemcy

Ten przewodnik pokazuje, jakie formaty e-faktur DocBits skonfigurował dla kraju: Niemcy, jakie wersje i składnie obejmują wpisy oraz gdzie znaleźć je w ustawieniach. Wskazuje, co sprawdzić przed przetestowaniem przychodzącej e-faktury z tego kraju.

[Wszystkie kraje i zakres obsługi](README.md)

## Warianty i ograniczenia wersji

XRechnung ma trzynaście oznaczeń wersji od 1.0 do 3.0.2, każde w CII i UBL. ZUGFeRD obejmuje starsze profile oraz wpisy 2.5 dla CII i UBL.

**Składnia:** CII / UBL / PDF + XML

Składnia, wersja publikacji i profil to różne wybory. Nie wnioskuj o publikacji Factur-X na podstawie wspólnego znacznika 1p0.

## Formaty i komponenty

Każdy format w tabeli ma skonfigurowane wszystkie cztery komponenty (rozpoznanie, Transformation, Preview i Extraction Paths). Typ dokumentu to typ, pod którym wyszukiwana jest konfiguracja. Transformation może mimo to sklasyfikować notę kredytową za pomocą mapowania faktury, dlatego przetestuj notę kredytową i sprawdź zapisany typ dokumentu.

### XRechnung

XRechnung to niemiecki standard e-faktur dla organów publicznych i ich dostawców. Opiera się na EN 16931 i jest dostępny w dwóch składniach: **CII** i **UBL**. DocBits ma oznaczenie formatu dla każdej poniższej wersji w obu składniach (26 oznaczeń). Dla wersji 3.0, 3.0.1 i 3.0.2 format CII ma ponadto osobny wpis noty kredytowej, co daje łącznie 29 oznaczeń.

| Wersja | Czym jest | CII | UBL | Nota kredytowa CII | Uwaga praktyczna |
| --- | --- | --- | --- | --- | --- |
| 1.0 | Wczesne wydanie | Tak | Tak | - | Zachowane dla starszych dokumentów. |
| 1.1 | Wczesne wydanie | Tak | Tak | - | Zachowane dla starszych dokumentów. |
| 1.2 | Wczesne wydanie | Tak | Tak | - | Zachowane dla starszych dokumentów. |
| 1.2.1 | Wczesne wydanie | Tak | Tak | - | Zachowane dla starszych dokumentów. |
| 1.2.2 | Wczesne wydanie | Tak | Tak | - | Zachowane dla starszych dokumentów. |
| 2.0 | Gruntowna restrukturyzacja ze zaktualizowanymi regułami walidacji | Tak | Tak | - | Poprzednia generacja. |
| 2.0.1 | Wydanie z poprawkami błędów dla 2.0 | Tak | Tak | - | Poprzednia generacja. |
| 2.1 | Rozszerzone reguły walidacji Schematron | Tak | Tak | - | Poprzednia generacja. |
| 2.2 | Dodatkowe reguły biznesowe | Tak | Tak | - | Poprzednia generacja. |
| 2.3 | Dostosowanie do Peppol | Tak | Tak | - | Poprzednia generacja. |
| 3.0 | Obecna generacja, zgodna z najnowszymi aktualizacjami EN 16931 | Tak | Tak | Tak | Używaj dla nowych dokumentów, chyba że dostawca wysyła wcześniejszą wersję. |
| 3.0.1 | Wydanie utrzymaniowe 3.0 (poprawki, zaktualizowane reguły biznesowe i walidacja Schematron) | Tak | Tak | Tak | Ta sama rodzina co 3.0. |
| 3.0.2 | Wydanie utrzymaniowe 3.0 (poprawki, zaktualizowane reguły biznesowe i walidacja Schematron) | Tak | Tak | Tak | Ta sama rodzina co 3.0. |

Wersja użyta przez dostawcę jest zadeklarowana w pliku XML (identyfikator dostosowania). Szukając pasującego oznaczenia formatu, kieruj się wersją z pliku, a nie tą, której oczekujesz. Oznaczenie, którego szukasz w Ustawieniach, ma postać `XRECHNUNG <wersja> <CII lub UBL>`, na przykład `XRECHNUNG 3.0.2 UBL`.

Mapowanie pól i konfigurację opisują [przegląd XRechnung](../xrechnung/README.md) oraz [mapowanie pól XRechnung](../xrechnung/mapping-xrechnung-in-docbits/README.md).

#### Domyślne podglądy

<figure><img src="../../../../../../.gitbook/assets/xrechnung-cii-preview.png" alt="Domyślny podgląd DocBits faktury XRechnung w składni CII"><figcaption><p>Domyślny podgląd DocBits faktury XRechnung CII (układ podglądu jest taki sam dla wszystkich wersji).</p></figcaption></figure>

<figure><img src="../../../../../../.gitbook/assets/xrechnung-ubl-preview.png" alt="Domyślny podgląd DocBits faktury XRechnung w składni UBL"><figcaption><p>Domyślny podgląd DocBits faktury XRechnung UBL (układ podglądu jest taki sam dla wszystkich wersji).</p></figcaption></figure>

### Dokumenty zamówień XRechnung

| Format | Typ dokumentu |
| --- | --- |
| `XRECHNUNG ORDER` | Zamówienie zakupu |
| `XRECHNUNG ORDER RESPONSE` | Potwierdzenie zamówienia |

### ZUGFeRD i pozostałe

| Format | Typ dokumentu |
| --- | --- |
| `EDNA UTILITY CII` | Faktura |
| `ZUGFERD 1.0 BASIC` | Faktura |
| `ZUGFERD 1.0 COMFORT` | Faktura |
| `ZUGFERD 1.0 EXTENDED` | Faktura |
| `ZUGFERD 2.2` | Faktura |
| `ZUGFERD 2.3.2` | Faktura |
| `ZUGFERD 2.4` | Faktura |
| `ZUGFERD 2.5 CII` | Faktura |
| `ZUGFERD 2.5 UBL` | Faktura |

<details>

<summary>Dodatkowe oznaczenia konfiguracji</summary>

Te oznaczenia mają wpisy konfiguracji, ale nie mają samodzielnej reguły rozpoznawania. Ogólna rodzina lub doprecyzowanie tożsamości może wybrać zgodną ścieżkę. Sama ich obecność nie dowodzi automatycznego wykrywania tej publikacji lub profilu.

* `ZUGFERD 1.0`
* `ZUGFERD 2.1 BASIC`
* `ZUGFERD 2.1 BASIC WL`
* `ZUGFERD 2.1 EN16931`
* `ZUGFERD 2.1 EXTENDED`
* `ZUGFERD 2.1 MINIMUM`
* `ZUGFERD 2.2 BASIC`
* `ZUGFERD 2.2 BASIC WL`
* `ZUGFERD 2.2 EN16931`
* `ZUGFERD 2.2 EXTENDED`
* `ZUGFERD 2.2 MINIMUM`
* `ZUGFERD 2.3`
* `ZUGFERD 2.3 BASIC`
* `ZUGFERD 2.3 BASIC WL`
* `ZUGFERD 2.3 EN16931`
* `ZUGFERD 2.3 EXTENDED`
* `ZUGFERD 2.3 MINIMUM`
* `ZUGFERD 2.3.2 BASIC`
* `ZUGFERD 2.3.2 BASIC WL`
* `ZUGFERD 2.3.2 EN16931`
* `ZUGFERD 2.3.2 EXTENDED`
* `ZUGFERD 2.3.2 MINIMUM`
* `ZUGFERD 2.4 BASIC`
* `ZUGFERD 2.4 BASIC WL`
* `ZUGFERD 2.4 EN16931`
* `ZUGFERD 2.4 EXTENDED`
* `ZUGFERD 2.4 MINIMUM`
* `ZUGFERD 2.5 CII BASIC`
* `ZUGFERD 2.5 CII BASIC WL`
* `ZUGFERD 2.5 CII EN16931`
* `ZUGFERD 2.5 CII EXTENDED`
* `ZUGFERD 2.5 CII MINIMUM`
* `ZUGFERD 2.5 UBL BASIC`
* `ZUGFERD 2.5 UBL BASIC WL`
* `ZUGFERD 2.5 UBL EN16931`
* `ZUGFERD 2.5 UBL EXTENDED`
* `ZUGFERD 2.5 UBL MINIMUM`

</details>

Zasady dotyczące numerów wersji Factur-X i ZUGFeRD opisuje [Factur-X / ZUGFeRD: nie zakładaj wersji publikacji](README.md#factur-x--zugferd-nie-zakładaj-wersji-publikacji).

## Film objaśniający

Ten krótki film przedstawia wybór formatu i konfigurację dla kraju: Niemcy.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/edocs_country_germany/v2/pl.mp4" %}

## Sprawdź format w swojej organizacji

Zachowaj oryginalny plik XML (lub PDF z osadzonym XML) i odczytaj z niego zadeklarowaną wersję lub profil. Następnie otwórz **Ustawienia → Przetwarzanie dokumentów → Typy dokumentów → Faktura → E-Doc** i wyszukaj dokładne oznaczenie formatu z powyższej tabeli. Ogólną procedurę, w tym testowanie i bezpieczną aktywację, opisuje [Sprawdź format w swojej organizacji](README.md#sprawdź-format-w-swojej-organizacji). Co oznaczają komponenty, wyjaśnia [Jak prawidłowo odczytywać macierz obsługi](README.md#jak-prawidłowo-odczytywać-macierz-obsługi).

## Powiązana dokumentacja formatu

<details>

<summary>Strony szczegółowe dla poszczególnych formatów</summary>

* [🇩🇪 XRECHNUNG, wszystkie wersje od 1.0 do 3.0.2 (CII i UBL)](germany.md#xrechnung)
* [ZUGFeRD: przegląd i konfiguracja](../zugferd/README.md)
* [🇩🇪 ZUGFERD 1.0](zugferd-1-0.md)
* [🇩🇪 ZUGFERD 2.2](zugferd-2-2.md)
* [🇩🇪 ZUGFERD 2.3](zugferd-2-3.md)
* [🇩🇪 ZUGFERD 2.3.2](zugferd-2-3-2.md)
* [🇩🇪 ZUGFERD 2.5](zugferd-2-5.md)

</details>
