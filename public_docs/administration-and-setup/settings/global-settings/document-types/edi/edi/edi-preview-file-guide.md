# Przewodnik po pliku podglądu EDI

Plik **PREVIEW** określa, w jaki sposób ustrukturyzowany dokument EDI jest wyświetlany do czytania. W DocBits jest to konfiguracja **XSLT**, odrębna od mapowania JSON **EXTRACTION PATHS**. Skorzystaj z tego przewodnika, jeśli utrzymujesz formaty dokumentów elektronicznych w swojej organizacji.

## Znajdowanie pliku Preview

1. Przejdź do **Ustawienia → Przetwarzanie dokumentów → Typy dokumentów** i otwórz **E-dokument** dla odpowiedniego typu dokumentu.
2. Rozwiń format elektroniczny, na przykład **EDI**.
3. Wybierz kartę **Podgląd** (typ XSLT). Ta karta to plik arkusza stylów; aby go przetestować, użyj **Dokument przykładowy** i **Uruchom wszystkie kroki** na stronie szczegółów (patrz poniżej).

<figure><img src="../../../../../../.gitbook/assets/site-all-edi-list-pl.png" alt="Lista EDI z osobnymi wierszami PREVIEW XSLT i EXTRACTION PATHS JSON"><figcaption>Wybierz krok Podgląd (XSLT) formatu EDI.</figcaption></figure>

## Edytor i wersje

Nagłówek strony szczegółów pokazuje format i rozwijaną listę wersji. **Active** oznacza wersję aktualnie używaną. Edytor zawiera arkusz stylów XSLT. Jego HTML i CSS kontrolują układ i wygląd; XSLT wstawia wartości z ustrukturyzowanego dokumentu. **Format** porządkuje źródło do czytania i nie aktywuje wersji.

<figure><img src="../../../../../../.gitbook/assets/site-all-edi-preview-pl.png" alt="Szczegóły PREVIEW XSLT z aktywną wersją, arkuszem stylów i przyciskiem Format"><figcaption>Arkusz stylów PREVIEW i jego wersje.</figcaption></figure>

**Edit** (lub ołówek na liście wersji) tworzy **wersję roboczą** do edycji. Po sprawdzeniu zmian aktywuj wersję roboczą jej znacznikiem wyboru na liście. Aktywowana wersja zastępuje poprzednio aktywną. Ikoną kosza usuwaj tylko niepotrzebną wersję roboczą. **Zapisz** jest wyłączone, dopóki arkusz stylów nie jest poprawnie sformułowanym XML.

## Testowanie podglądu

Wybierz **Dokument przykładowy** i kliknij **Uruchom wszystkie kroki**. Sprawdź wyświetlany dokument, aby ocenić, czy etykiety, wartości i wiersze tabeli są czytelne.

<figure><img src="../../../../../../.gitbook/assets/dbdc-138-edi-preview-panel-en.png" alt="Starszy widok panelu testowego Preview XSLT z polem Document ID i przyciskiem Test"><figcaption>Przed aktywacją przetestuj wybraną wersję Preview na prawdziwym dokumencie przykładowym (starszy widok, zrzut ekranu w języku angielskim).</figcaption></figure>

Informacje o mapowaniu pól na XML znajdziesz w [przewodniku po ścieżkach ekstrakcji](edi-extraction-paths-file-guide.md). Krok konwersji źródła opisuje [przewodnik po transformacji](edi-transformation-file-guide.md). [Przewodnik wideo EDI](edi-videos.md) zawiera omówienie krok po kroku.
