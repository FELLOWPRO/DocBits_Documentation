# Aktywacja i zarządzanie skryptami

## Film instruktażowy: zarządzanie skryptami

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/doc-config-manage-scripts/v4/pl.mp4" %}
Zarządzanie skryptami typu dokumentu
{% endembed %}

Film pokazuje listę skryptów z filtrowaniem i sortowaniem, włączanie i wyłączanie skryptów, kopiowanie, historię wersji oraz usuwanie z potwierdzeniem.

Administratorzy używają **Scripts** do zarządzania regułami przetwarzania dla typu dokumentu. Ten przewodnik pokazuje, gdzie znaleźć skrypty, jak je włączać lub wyłączać oraz jak bezpiecznie zmienić opublikowany skrypt.

## Znajdź skrypt

**Wymagania wstępne:** moduł **Document Script** musi być włączony dla Twojej organizacji (w przeciwnym razie łącze **Scripts** nie jest wyświetlane), a edytor wymaga konta administratora. Bez dostępu edytor pokazuje kartę **No access**.

1. Otwórz **Settings → Document Processing → Document Types**.
2. Dla typu dokumentu, którym chcesz zarządzać, wybierz **Scripts**. Strona wyświetla listę skryptów tego typu dokumentu. Listę możesz też otworzyć z ikony skryptów na ekranie walidacji.
3. Szukaj według nazwy, typu dokumentu, podtypu dokumentu lub wyzwalacza albo zawęź listę, używając opcji **All**, **Active** i **Inactive** (z licznikami).
4. Otwórz okno **filter**, aby filtrować według **Document type**, **Trigger event** i zakresu dat **Modified from / to**. **Apply** stosuje filtr, **Clear** go resetuje.

<figure><img src="../../../../../.gitbook/assets/scripts-filter-popover-20261207-pl.png" alt="Okno filtra listy skryptów z polami Wydarzenie wyzwalające, Zmodyfikowano z i Zmodyfikowano do oraz przyciskami Wyczyść Filtry i Zastosuj"><figcaption><p>Okno filtra: wydarzenie wyzwalające i zakres dat modyfikacji.</p></figcaption></figure>
5. Wybierz kolejność sortowania przyciskami sortowania: **Execution order** (domyślnie), **A-Z**, **Z-A**, ostatnio zmodyfikowane najpierw lub najstarsze najpierw.

Każda karta pokazuje nazwę skryptu, jego kolejność wykonania jako numerowaną etykietę, wyzwalacz, wersję, kto go utworzył i ostatnio zmodyfikował oraz status. Plakietka **Standard** oznacza skrypt domyślny dostarczany przez DocBits: jest tylko do odczytu i nie można go usunąć. Ikona ołówka otwiera edytor; ikona kopiowania duplikuje skrypt (okno proponuje nazwę „<nazwa> (Copy)”); ikona kosza usuwa skrypt po potwierdzeniu. **New** otwiera edytor dla nowego skryptu. Gdy nie ma jeszcze żadnego skryptu, strona pokazuje **No scripts yet** z przyciskiem tworzenia.

### Praca na kilku skryptach naraz

Zaznacz kilka kart, aby pokazać pasek wyboru. Oferuje on **Activate**, **Deactivate**, **Copy** i **Delete** dla wszystkich zaznaczonych skryptów; usuwanie prosi o potwierdzenie („Delete Multiple Scripts?”) i pomija skrypty **Standard**. Na pasku widoczny jest przycisk **Export**, ale eksport nie jest jeszcze dostępny.

<figure><img src="../../../../../.gitbook/assets/core2170-script-execution-order-list-pl.png" alt="Lista skryptów typu dokumentu posortowana według kolejności wykonania; każda karta pokazuje obok nazwy numerowaną etykietę z kolejnością wykonania"><figcaption><p>Numerowana etykieta na każdej karcie to kolejność wykonania skryptu.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/dbdc658-script-scripts-list-inactive-pl-20261011.png" alt="Lista skryptów dla typu dokumentu Faktura z nieaktywnym przykładem dokumentacji oraz filtrami Wszystko, Aktywny i Nieaktywny"><figcaption><p>Sprawdź status po prawej stronie karty skryptu, zanim coś zmienisz.</p></figcaption></figure>

## Ustawianie kolejności wykonania

Użyj **Execution order**, aby kontrolować kolejność skryptów, które mają **ten sam wyzwalacz**: niższe liczby są uruchamiane jako pierwsze. Skrypty z różnymi wyzwalaczami są uruchamiane w kolejności etapów przetwarzania (na przykład **After Extraction** przed **Before Validation**), niezależnie od swoich numerów. Skrypty z wyzwalaczem **All** są uruchamiane po skryptach z konkretnymi wyzwalaczami.

1. Otwórz skrypt w edytorze.
2. Wpisz liczbę całkowitą w polu **Execution order**, od 0 wzwyż. Pozostaw pole puste, aby zachować 0.
3. Zapisz skrypt. Litery, liczby dziesiętne i liczby ujemne są odrzucane z komunikatem błędu przy polu i nic nie zostaje zapisane.

Jeśli zmienisz kolejność wykonania, a następnie aktywujesz wersję, DocBits najpierw zapisuje skrypt i aktywuje wersję dopiero wtedy, gdy ten zapis się powiedzie.

## Włączanie lub wyłączanie skryptu

Użyj przełącznika **Active/Inactive** na karcie skryptu. Zmiana jest zapisywana natychmiast; liczniki listy aktualizują się, aby pokazać wynik. Skrypt nieaktywny nadal można przeglądać i edytować, ale nie jest uruchamiany podczas przetwarzania dokumentów.

**Sprawdź status po utworzeniu skryptu.** Po zapisaniu nowego skryptu spójrz na przełącznik **Active/Inactive** na jego karcie i przełącz go na **Inactive**, jeśli skrypt to tylko szkic lub przykład testowy.

## Zmiana istniejącego skryptu

1. Wybierz kartę skryptu lub jej ikonę ołówka. Opublikowana wersja jest tylko do odczytu, więc nie można jej bezpośrednio nadpisywać.
2. W **Version History** wybierz ikonę ołówka przy wersji, którą chcesz zmienić. Spowoduje to utworzenie **Draft** na podstawie tej wersji.
3. Edytuj wersję roboczą i wybierz ikonę **Save**. Przed zapisaniem sprawdź nazwę, typ dokumentu, wyzwalacz i kod.
4. Przetestuj zmieniony skrypt, przetwarzając reprezentatywne dokumenty w środowisku testowym (edytor nie ma przycisku **Test**). Gdy będzie gotowy, wybierz ikonę znacznika przy wersji roboczej w **Version History**, aby uczynić tę wersję aktywną. DocBits ostrzega, że niezapisane zmiany zostaną utracone, gdy aktywujesz inną wersję.
5. Wróć do listy Scripts i sprawdź przełącznik **Active/Inactive** na karcie. Wersja oznaczona w Version History jako **ACTIVE** wskazuje wybraną wersję; przełącznik na karcie steruje tym, czy skrypt jest uruchamiany.

<figure><img src="../../../../../.gitbook/assets/dbdc658-script-script-published-version-pl-20261011.png" alt="Opublikowana wersja skryptu wyświetlana jako tylko do odczytu z komunikatem o sklonowaniu jej jako wersji roboczej"><figcaption><p>Opublikowanej wersji nie można edytować bezpośrednio. Użyj ołówka w Version History, aby utworzyć wersję roboczą.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/script-editor-version-history-20261207-pl.png" alt="Edytor skryptu z otwartym panelem Historia wersji, w którym widać wersje v2 (aktywna) i v1 (zatwierdzona)"><figcaption><p>Panel Historia wersji w edytorze skryptu: aktywna wersja jest oznaczona jako AKTYWNY, starsza jako ZATWIERDZONY.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/dbdc658-script-script-editable-draft-pl-20261011.png" alt="Edytowalna wersja robocza w Version History obok aktualnie aktywnej wersji skryptu"><figcaption><p>Zapisz i sprawdź wersję roboczą, zanim stanie się wersją aktywną.</p></figcaption></figure>

### Version History

**Show Version History** otwiera listę wszystkich wersji skryptu. Każda wersja pokazuje swój status (**DRAFT**, **ACTIVE** lub **APPROVED**), użytkownika i poniższe akcje; użyj **Load more**, aby zobaczyć starsze wersje.

* **Mark as Active** (ikona znacznika): czyni wersję aktywną.
* **Restore Version**: przywraca starszą wersję. Nie jest oferowane dla wersji aktywnej ani zatwierdzonej.
* **Create Draft** (ikona ołówka): tworzy edytowalną wersję roboczą z danej wersji.
* **Delete Draft**: usuwa wersję roboczą. Jest oferowane tylko dla wersji roboczych i tylko wtedy, gdy skrypt ma więcej niż jedną wersję.

Gdy aktywujesz inną wersję, DocBits ostrzega, że niezapisane zmiany zostaną utracone. **Undo Unsaved Changes** na pasku narzędzi odrzuca Twoje niezapisane edycje.

Przykłady skryptów i dostępne funkcje opisuje strona [Skrypty w DocBits](scripting-in-docbits/README.md).
