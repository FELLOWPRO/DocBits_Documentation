# Przewodnik po pliku EDI Structure Descriptor

## 1. Przegląd

**Plik Structure Descriptor** to plik **JSON**, który określa, w jaki sposób powtarzające się segmenty EDI (na przykład `N1`–`N4`) są grupowane w ustrukturyzowane dane wyjściowe. To pierwszy etap przetwarzania EDI:

* **Dokładne parsowanie** powiązanych segmentów jako pojedynczych jednostek.
* **Spójne dane wyjściowe** dla [Transformation](../edi-transformation-file-guide.md) i systemów docelowych.

_Pełny przykład ze szczegółami segmentów znajdziesz w_ [_Przykład Structure Descriptor_](edi-structure-descriptor.md)_._

## 2. Dostęp i podstawowa edycja

#### **Otwieranie pliku**

1. W ustawieniach otwórz listę typów dokumentów. Znajdź zamówienie zakupu (`PURCHASE_ORDER`) i otwórz ustawienia e-dokumentu.

    <figure><img src="../../../../../../../.gitbook/assets/edi-structure-list-20270101-pl.png" alt="Konfiguracja EDI zamówienia zakupu z kartą JSON pod trzema etapami przetwarzania"><figcaption><p>Deskryptor znajduje się na dole po lewej stronie, pod kartą transformacji.</p></figcaption></figure>

2. Rozwiń **Międzynarodowe i inne**, a następnie **EDI**.
3. Pod trzema etapami przetwarzania otwórz kartę JSON **Deskryptor struktury**. W edytorze odpowiada jej czwarta zakładka.

#### **Zarządzanie wersjami roboczymi**

Otwórz listę wersji u góry strony. W tym przykładzie kliknij **v1**. DocBits używa wersji ze statusem **Aktywny**.

* Wybierz **Edytuj**, aby utworzyć wersję roboczą. Aktywna wersja pozostanie bez zmian.
* **Usuwanie wersji roboczych**: użyj ikony kosza 🗑️, aby usunąć nieużywane, nieaktywne wersje robocze.
* **Zapisz** jest wyłączone, dopóki JSON jest nieprawidłowy.
* **Aktywowanie zmian**: kliknij ikonę znacznika wyboru ✅ na wersji roboczej, aby zatwierdzić i opublikować zmiany.
  * <mark style="color:red;">**Uwaga**</mark>: aktywacja nowej wersji **automatycznie dezaktywuje** poprzednią.

<figure><img src="../../../../../../../.gitbook/assets/edi-structure-detail-20270101-pl.png" alt="Edytor JSON z aktywną wersją v1 i polami grupy N1"><figcaption><p>W tym przykładzie segmenty N1, N2, N3, N4 i PER należą do tej samej grupy.</p></figcaption></figure>

## 3. Test z dokumentem przykładowym (wynik parsowania)

Przed aktywacją zmian sprawdź, jak DocBits grupuje segmenty zamówienia.

#### Jak używać

1. W polu **Dokument przykładowy** wybierz przykładowe zamówienie `Beispielbestellung EDI` (`edi_purchase_order.edi`). Aby przetestować własne dane, prześlij plik EDI tego samego typu i wybierz go w tym polu.
2. Kliknij **Uruchom wszystkie kroki** i poczekaj na zakończenie przetwarzania.
3. Otwórz zakładkę **Przepływ** i wybierz węzeł **XML źródłowy** z lewej strony.

<figure><img src="../../../../../../../.gitbook/assets/edi-structure-preview-20270101-pl.png" alt="Schemat przepływu z wybranym węzłem źródłowego XML i początkiem przetworzonego pliku EDI pod diagramem"><figcaption><p>Źródłowy XML pokazuje grupy przed transformacją. XML DocBits pokazuje wynik transformacji.</p></figcaption></figure>

Znajdź `N1` w źródłowym XML. Jeśli w zamówieniu jest kilka adresów, sprawdź, czy segmenty `N2`, `N3` i `N4` należą do właściwego adresu.

## 4. Omówienie wideo

Przewodnik wideo dla tego typu pliku jest dostępny na [stronie Wideo.](../edi-videos.md)\
Skorzystaj z niego, aby prześledzić konfigurację, edycję i podgląd.

**Ryzyko:** aktywacja wersji roboczej natychmiast zastępuje aktywną wersję dla nowych dokumentów EDI. Przed aktywacją zweryfikuj zmiany w wersji roboczej przyciskiem **Uruchom wszystkie kroki**.
