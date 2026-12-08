---
hidden: true
---

# Konfiguracja atrybutów EDI

Szablon EDI w DocBits składa się z maksymalnie czterech plików dla jednego formatu E-Doc typu dokumentu. Zarządzasz nimi wszystkimi w **Ustawienia → Przetwarzanie dokumentów → Typy dokumentów → E-dokument**: otwórz grupę formatu (na przykład **EDI**), a każdy plik jest pokazany jako karta z plakietkami **Default** lub **Custom**, jego typem (JSON lub XSLT), wersją i datą.

<figure><img src="../../../../../../.gitbook/assets/edoc-edi-pipeline-20261207-pl.png" alt="Format EDI rozwinięty w administracji E-Doc z kartami Transformacja, Ścieżki ekstrakcji i Podgląd połączonymi strzałkami oraz Deskryptorem struktury poniżej, każdy z plakietkami Domyślny i typem"><figcaption><p>Trzy kroki formatu EDI i Deskryptor struktury.</p></figcaption></figure>

Kliknij kartę, aby otworzyć jej edytor. Strona szczegółów pokazuje w nagłówku rozwijaną listę **Wersja** (używana wersja jest oznaczona **Active**), selektor **Dokument przykładowy**, **Uruchom wszystkie kroki**, edytor i **Zapisz**. W widoku kodu możesz ponownie wyrównać wcięcia przyciskiem **Format**. Edycja pliku domyślnego (Default) najpierw tworzy własną kopię Twojej organizacji jako wersję roboczą; aby wersja zaczęła działać, aktywuj ją z rozwijanej listy wersji.

| Plik | Typ | Cel | Szczegóły |
| :--- | :--- | :--- | :--- |
| Structure Descriptor | JSON | Grupuje powtarzające się segmenty EDI; DocBits tworzy następnie pośredni XML. | [Przewodnik](edi-structure-descriptor-file-guide/README.md) |
| Transformacja | XSLT | Mapuje pośredni XML na ustrukturyzowany XML używany przez DocBits. Nie jest to bezpośrednia operacja z JSON na XML. | [Przewodnik](edi-transformation-file-guide.md) |
| Ścieżki ekstrakcji | JSON | Wyrażenia XPath mapujące wynikowy XML na pola DocBits i kolumny tabel. | [Przewodnik](edi-extraction-paths-file-guide.md) |
| Podgląd | XSLT | Czytelne wyświetlanie dokumentu; konfigurowane osobno. | [Przewodnik](edi-preview-file-guide.md) |

<figure><img src="../../../../../../.gitbook/assets/edoc-edi-transformation-code-20261207-pl.png" alt="Krok Transformacja formatu EDI na karcie Kod z listą wersji pokazującą v4 Aktywny, polem Dokument przykładowy i arkuszem stylów XSLT"><figcaption><p>Edytor Transformacji (XSLT) z listą wersji w nagłówku.</p></figcaption></figure>

<figure><img src="../../../../../../.gitbook/assets/edoc-edi-extraction-code-20261207-pl.png" alt="Krok Ścieżki ekstrakcji formatu EDI na karcie Kod z mapowaniem JSON pól i tabel"><figcaption><p>Edytor Ścieżek ekstrakcji (JSON) ze ścieżkami pól i tabel.</p></figcaption></figure>

## Testuj przed aktywacją

Otwórz szablon, który chcesz sprawdzić, wybierz **Dokument przykładowy** i kliknij **Uruchom wszystkie kroki**. Wynik pokazuje dane wyjściowe wybranej wersji, dzięki czemu możesz zweryfikować je na reprezentatywnej wiadomości. Przetestuj pola, wiersze i kwoty na prawdziwych przykładach i zwaliduj wersję roboczą przed aktywacją. Pełny obraz znajdziesz w [przeglądzie ustawień EDI](README.md).
