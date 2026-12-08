# Przewodnik po pliku podglądu EDI

Plik **PREVIEW** określa, w jaki sposób ustrukturyzowany dokument EDI jest wyświetlany do czytania. W DocBits jest to konfiguracja **XSLT**, odrębna od mapowania JSON **EXTRACTION PATHS**. Skorzystaj z tego przewodnika, jeśli utrzymujesz formaty dokumentów elektronicznych w swojej organizacji.

## Znajdowanie pliku Preview

1. Przejdź do **Ustawienia → Przetwarzanie dokumentów → Typy dokumentów** i otwórz **E-dokument** dla odpowiedniego typu dokumentu.
2. Rozwiń format elektroniczny, na przykład **EDI**.
3. Wybierz kartę **Podgląd** (typ XSLT). Ta karta to plik arkusza stylów; aby go przetestować, użyj **Dokument przykładowy** i **Uruchom wszystkie kroki** na stronie szczegółów (patrz poniżej).

<figure><img src="../../../../../../.gitbook/assets/edoc-edi-pipeline-20261207-pl.png" alt="Format EDI rozwinięty w administracji E-Doc z kartami Transformacja, Ścieżki ekstrakcji i Podgląd połączonymi strzałkami oraz Deskryptorem struktury poniżej, każdy z plakietkami Domyślny i typem"><figcaption><p>Trzy kroki formatu EDI i Deskryptor struktury.</p></figcaption></figure>

## Edytor i wersje

Nagłówek strony szczegółów pokazuje format i rozwijaną listę wersji. **Aktywny** oznacza wersję aktualnie używaną. Edytor zawiera arkusz stylów XSLT. Jego HTML i CSS kontrolują układ i wygląd; XSLT wstawia wartości z ustrukturyzowanego dokumentu. **Format** porządkuje źródło do czytania i nie aktywuje wersji.

<figure><img src="../../../../../../.gitbook/assets/edoc-edi-preview-code-20261207-pl.png" alt="Krok Podgląd formatu EDI na karcie Kod z listą wersji pokazującą v1 Aktywny, przyciskiem Redagować, komunikatem o możliwości przekształcenia kroku w szablon kreatora, przyciskiem Format i arkuszem stylów XSLT"><figcaption><p>Arkusz stylów PREVIEW i jego wersja.</p></figcaption></figure>

**Redagować** (lub ołówek na liście wersji) tworzy **wersję roboczą** do edycji. Po sprawdzeniu zmian aktywuj wersję roboczą jej znacznikiem wyboru na liście. Aktywowana wersja zastępuje poprzednio aktywną. Ikoną kosza usuwaj tylko niepotrzebną wersję roboczą. **Zapisz** jest wyłączone, dopóki arkusz stylów nie jest poprawnie sformułowanym XML.

## Testowanie podglądu

Wybierz **Dokument przykładowy** i kliknij **Uruchom wszystkie kroki**. Sprawdź wyświetlany dokument, aby ocenić, czy etykiety, wartości i wiersze tabeli są czytelne.

Informacje o mapowaniu pól na XML znajdziesz w [przewodniku po ścieżkach ekstrakcji](edi-extraction-paths-file-guide.md). Krok konwersji źródła opisuje [przewodnik po transformacji](edi-transformation-file-guide.md). [Przewodnik wideo EDI](edi-videos.md) zawiera omówienie krok po kroku.
