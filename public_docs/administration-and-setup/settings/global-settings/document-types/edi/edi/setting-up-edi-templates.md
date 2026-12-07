---
hidden: true
---

# Konfiguracja atrybutów EDI

Szablon EDI w DocBits składa się z maksymalnie czterech plików dla jednego formatu E-Doc typu dokumentu. Zarządzasz nimi wszystkimi w **Ustawienia → Przetwarzanie dokumentów → Typy dokumentów → E-dokument**: otwórz grupę formatu (na przykład **EDI**), a każdy plik jest pokazany jako karta z plakietkami **Default** lub **Custom**, jego typem (JSON lub XSLT), wersją i datą.

<figure><img src="../../../../../../.gitbook/assets/setting-up-edi-templates-list-en-20261010.png" alt="Starszy widok strony ustawień E-Doc z listą czterech plików szablonu EDI dla typu dokumentu PURCHASE_ORDER: Structure Descriptor, Transformation, Preview i Extraction Paths"><figcaption><p>Pliki szablonu EDI typu dokumentu na stronie ustawień E-Doc (zrzut ekranu w języku angielskim).</p></figcaption></figure>

Kliknij kartę, aby otworzyć jej edytor. Strona szczegółów pokazuje w nagłówku rozwijaną listę **Wersja** (używana wersja jest oznaczona **Active**), selektor **Dokument przykładowy**, **Uruchom wszystkie kroki**, edytor i **Zapisz**. W widoku kodu możesz ponownie wyrównać wcięcia przyciskiem **Format**. Edycja pliku domyślnego (Default) najpierw tworzy własną kopię Twojej organizacji jako wersję roboczą; aby wersja zaczęła działać, aktywuj ją z rozwijanej listy wersji.

| Plik | Typ | Cel | Szczegóły |
| :--- | :--- | :--- | :--- |
| Structure Descriptor | JSON | Grupuje powtarzające się segmenty EDI; DocBits tworzy następnie pośredni XML. | [Przewodnik](edi-structure-descriptor-file-guide/README.md) |
| Transformacja | XSLT | Mapuje pośredni XML na ustrukturyzowany XML używany przez DocBits. Nie jest to bezpośrednia operacja z JSON na XML. | [Przewodnik](edi-transformation-file-guide.md) |
| Ścieżki ekstrakcji | JSON | Wyrażenia XPath mapujące wynikowy XML na pola DocBits i kolumny tabel. | [Przewodnik](edi-extraction-paths-file-guide.md) |
| Podgląd | XSLT | Czytelne wyświetlanie dokumentu; konfigurowane osobno. | [Przewodnik](edi-preview-file-guide.md) |

<figure><img src="../../../../../../.gitbook/assets/setting-up-edi-templates-transformation-en-20261010.png" alt="Edytor szablonu Transformation dla formatu EDI typu dokumentu PURCHASE_ORDER z listą wersji ze znacznikiem Active, edytorem kodu XSLT oraz przyciskami Format i Save"><figcaption><p>Edytor Transformacji (XSLT) z listą wersji po lewej stronie (zrzut ekranu w języku angielskim).</p></figcaption></figure>

<figure><img src="../../../../../../.gitbook/assets/setting-up-edi-templates-extraction-paths-en-20261010.png" alt="Edytor szablonu Extraction Paths dla formatu EDI typu dokumentu PURCHASE_ORDER z plikiem JSON zawierającym ścieżki ekstrakcji pól i tabel"><figcaption><p>Edytor Ścieżek ekstrakcji (JSON) ze ścieżkami pól i tabel (zrzut ekranu w języku angielskim).</p></figcaption></figure>

## Testuj przed aktywacją

Otwórz szablon, który chcesz sprawdzić, wybierz **Dokument przykładowy** i kliknij **Uruchom wszystkie kroki**. Wynik pokazuje dane wyjściowe wybranej wersji, dzięki czemu możesz zweryfikować je na reprezentatywnej wiadomości. Przetestuj pola, wiersze i kwoty na prawdziwych przykładach i zwaliduj wersję roboczą przed aktywacją. Pełny obraz znajdziesz w [przeglądzie ustawień EDI](README.md).
