# Przewodnik po pliku transformacji EDI

Konfiguracja **TRANSFORMATION** konwertuje dane wejściowe EDI na ustrukturyzowany XML używany przez DocBits. Jest to arkusz stylów **XSLT**. Ten przewodnik jest przeznaczony dla osób utrzymujących format dokumentu elektronicznego; do zweryfikowania zmiany potrzebny jest reprezentatywny dokument EDI.

## Otwieranie transformacji

1. Przejdź do **Ustawienia → Przetwarzanie dokumentów → Typy dokumentów** i otwórz **E-dokument** dla typu dokumentu, który chcesz skonfigurować.
2. Rozwiń format **EDI**. Jego kroki są pokazane jako karty potoku. Wybierz kartę **Transformacja** (typ XSLT). Zrzuty ekranu pokazują typ dokumentu **Zamówienie zakupu**; kroki są takie same dla innych typów dokumentów.

<figure><img src="../../../../../../.gitbook/assets/site-all-edi-list-pl.png" alt="Lista formatu EDI z TRANSFORMATION XSLT nad PREVIEW i EXTRACTION PATHS"><figcaption>Wybierz krok Transformacja formatu EDI.</figcaption></figure>

## Odczyt arkusza stylów i wersji

Nagłówek pokazuje format i rozwijaną listę z jego wersjami; **Active** oznacza wersję aktualnie używaną. Arkusz stylów pojawia się w edytorze. Pokazany przykład używa `xsl:value-of` do kopiowania wartości, takich jak numer zamówienia (`//BEG/BEG03`) i data zamówienia, z danych wejściowych EDI do struktury XML `PURCHASE_ORDER`, z jednym `ORDER_LINE` na każdą pozycję `PO1`. Transformacja faktury działa tak samo, ale tworzy strukturę faktury. Twój dokument może używać innych ścieżek EDI. **Format** porządkuje źródło do czytania; nie aktywuje wersji. Jeśli edytujesz krok domyślny (Default), DocBits najpierw tworzy własną kopię dla Twojej organizacji.

<figure><img src="../../../../../../.gitbook/assets/site-all-edi-transformation-pl.png" alt="Edytor TRANSFORMATION XSLT pokazujący aktywną wersję i mapowanie zamówienia zakupu"><figcaption>Aktywna transformacja EDI zamówienia zakupu.</figcaption></figure>

**Edit** (lub ołówek na liście wersji) tworzy **wersję roboczą** do zmian. Przejrzyj i przetestuj wersję roboczą, zanim aktywujesz ją jej znacznikiem wyboru na liście. Aktywowana wersja zastępuje poprzednio aktywną. Ikona kosza usuwa niepotrzebną wersję roboczą; jest oferowana tylko dla nieaktywnych wersji roboczych, gdy istnieje więcej niż jedna wersja.

## Testowanie przed aktywacją

Wybierz **Dokument przykładowy**, czyli jeden z najnowszych dokumentów tego formatu albo wklejony identyfikator lub adres URL dokumentu, i kliknij **Uruchom wszystkie kroki**. Porównaj zwrócony wynik z oryginalnym dokumentem i oczekiwanymi polami XML.

<figure><img src="../../../../../../.gitbook/assets/dbdc-139-edi-transformation-panel-en.png" alt="Starszy widok panelu testowego transformacji z polem Document ID i przyciskiem Test"><figcaption>Przetestuj wybraną transformację na reprezentatywnym dokumencie EDI (starszy widok, zrzut ekranu w języku angielskim).</figcaption></figure>

Po transformacji DocBits używa [ścieżek ekstrakcji](edi-extraction-paths-file-guide.md) do mapowania wartości XML na pola. [Plik Preview](edi-preview-file-guide.md) określa czytelny sposób wyświetlania. Omówienie krok po kroku znajdziesz w [przewodniku wideo EDI](edi-videos.md).

## Typ dokumentu i aktywacja

* Plik specyficzny dla organizacji (Custom) ma pierwszeństwo przed domyślnym (Default) dla wykrytego formatu dokumentu elektronicznego.
* Sprawdź, który węzeł przekształconego XML dostarcza typ dokumentu (`invoice_type`); ścieżka zależy od formatu. Wygenerowany Podgląd nie dowodzi zapisanego typu dokumentu.
* **Zapisz** zapisuje wersję roboczą; po testach aktywuj ją znacznikiem wyboru. Zapis jest wyłączony, dopóki XSLT nie jest poprawnie sformułowanym XML.

Informacje o notach kredytowych wyświetlanych jako faktury (kody typów 381/261) znajdziesz w [przewodniku rozwiązywania problemów z klasyfikacją](../credit-note-recognized-as-invoice.md).
