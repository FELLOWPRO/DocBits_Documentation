# Przewodnik po pliku EDI Structure Descriptor

## 1. Przegląd

**Plik Structure Descriptor** to plik **JSON**, który określa, w jaki sposób powtarzające się segmenty EDI (na przykład `N1`–`N4`) są grupowane w ustrukturyzowane dane wyjściowe. To pierwszy etap przetwarzania EDI:

* **Dokładne parsowanie** powiązanych segmentów jako pojedynczych jednostek.
* **Spójne dane wyjściowe** dla [Transformation](../edi-transformation-file-guide.md) i systemów docelowych.

_Pełny przykład ze szczegółami segmentów znajdziesz w_ [_Przykład Structure Descriptor_](edi-structure-descriptor.md)_._

## 2. Dostęp i podstawowa edycja

#### **Otwieranie pliku**

1. Przejdź do **Ustawienia → Przetwarzanie dokumentów → Typy dokumentów** i otwórz **E-dokument** dla typu dokumentu, który chcesz skonfigurować (na przykład _Zamówienie zakupu_). Te pliki zwykle utrzymują administratorzy.

    <!-- dbdc-139-edi-sd-list-en.png --><figure><img src="https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/dbdc-139-edi-sd-list-en.png" alt="Starszy widok strony E-Doc z rozwiniętym formatem EDI i wierszem STRUCTURE DESCRIPTOR (JSON) widocznym nad TRANSFORMATION, PREVIEW i EXTRACTION PATHS"><figcaption><em>Ilustracja · angielski</em> — Otwórz E-Doc dla swojego typu dokumentu; format EDI zawiera listę plików konfiguracyjnych.</figcaption></figure>

2. Rozwiń format **EDI**. Jego kroki są pokazane jako karty potoku, a Structure Descriptor jest wymieniony razem z pozostałymi atrybutami formatu.
3. Wybierz **Structure Descriptor** (typ JSON), aby go otworzyć.

#### **Zarządzanie wersjami roboczymi**

Rozwijana lista **Wersja** w nagłówku wymienia wersje pliku. Wersja oznaczona jako **Active** to ta, której używa DocBits.

* **Utworzenie wersji roboczej**: kliknij **Edit** (lub ołówek ✏️ na liście), aby rozpocząć edycję. Samego aktywnego pliku nie można edytować bezpośrednio.
* **Usuwanie wersji roboczych**: użyj ikony kosza 🗑️, aby usunąć nieużywane, nieaktywne wersje robocze.
* **Zapisz** jest wyłączone, dopóki JSON jest nieprawidłowy.
* **Aktywowanie zmian**: kliknij ikonę znacznika wyboru ✅ na wersji roboczej, aby zatwierdzić i opublikować zmiany.
  * <mark style="color:red;">**Uwaga**</mark>: aktywacja nowej wersji **automatycznie dezaktywuje** poprzednią.

<!-- dbdc-139-edi-sd-detail-en.png --><figure><img src="https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/dbdc-139-edi-sd-detail-en.png" alt="Starszy widok edytora JSON Structure Descriptor z listą wersji po lewej stronie, wersją 1 oznaczoną jako Active i ikoną ołówka do utworzenia wersji roboczej"><figcaption><em>Ilustracja · angielski</em> — Plik Structure Descriptor z listą wersji; ikona ołówka tworzy wersję roboczą, którą można edytować.</figcaption></figure>

## 3. Test z dokumentem przykładowym (wynik parsowania)

Selektor **Dokument przykładowy** i **Uruchom wszystkie kroki** pozwalają sprawdzić, jak przesłany plik EDI jest parsowany przy użyciu aktualnie wyświetlanego pliku Structure Descriptor, przed aktywacją jakichkolwiek zmian.

#### Jak używać

* Prześlij plik EDI w standardowym procesie przesyłania.
* Otwórz plik **Structure Descriptor** w sposób opisany powyżej.
* W **Dokument przykładowy** wybierz przesłany plik z listy najnowszych dokumentów albo wklej jego identyfikator lub adres URL.

    <div align="left"><!-- dbdc-139-edi-sd-preview-en.png --><figure><img src="https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/dbdc-139-edi-sd-preview-en.png" alt="Starszy widok strony Structure Descriptor z otwartym panelem testowym, pokazującym pole Document Id i przycisk Test" width="560"><figcaption><em>Ilustracja · angielski</em> — Panel testowy w starszym widoku; obecnie wybierasz Dokument przykładowy i klikasz Uruchom wszystkie kroki.</figcaption></figure></div>

* Kliknij **Uruchom wszystkie kroki**.
* Wynikowe **strukturyzowane dane wyjściowe** są wyświetlane obok edytora.

Jest to szczególnie przydatne do debugowania mapowań i weryfikowania grupowania struktur w czasie rzeczywistym. Wymagany jest reprezentatywny dokument EDI w danym formacie; wyświetlany wynik zależy od przesłanego pliku.

## 4. Omówienie wideo

Przewodnik wideo dla tego typu pliku jest dostępny na [stronie Wideo.](../edi-videos.md)\
Skorzystaj z niego, aby prześledzić konfigurację, edycję i podgląd.

**Ryzyko:** aktywacja wersji roboczej natychmiast zastępuje aktywną wersję dla nowych dokumentów EDI. Przed aktywacją zweryfikuj zmiany w wersji roboczej przyciskiem **Uruchom wszystkie kroki**.
