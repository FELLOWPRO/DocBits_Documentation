# Ekran walidacji

[Biblioteka filmów](../../../video-library.md) · Użytkownicy · 1:26 · [Rozdziały i napisy](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/invoice-validation-customer/v1/pl.html) · [Transkrypcja](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/invoice-validation-customer/v1/pl.txt)

Porównaj tekst OCR z oryginałem i znajdź regułę, która oznaczyła pole.

[Pierwsza faktura w 15 minut](../../../practice/first-invoice.md) · [Kontrola pól nagłówka: skąd pochodzą dane](header-field-check.md) · [Logi wykonania reguł](../../../administration-and-setup/settings/global-settings/document-types/rule-execution-logs.md)

## Poprawianie i zapisywanie faktury jako osoba sprawdzająca

Porównaj oryginalną fakturę z polami i trzema pozycjami, popraw numer faktury, zapisz i wczytaj ponownie, aby sprawdzić zachowaną wartość. Nagranie wykorzystuje syntetyczną fakturę elektroniczną oraz zwykłe konto osoby sprawdzającej. Zapis tej korekty jest odrębny od uczenia ekstrakcji, zatwierdzania i eksportu.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/invoice-validation-customer/v1/pl.mp4" %}

[Obejrzyj z napisami](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/invoice-validation-customer/v1/pl.html)

## Sprawdź fakturę i zakończ weryfikację

Przejdź od panelu do przekazania faktury dalej: porównaj dostawcę, daty, numer, kwoty i walutę z oryginałem oraz odczytaj komunikat o wymaganym polu. Wybierz numer bezpośrednio na dokumencie, potwierdź powiązanie i zachowaj regułę odczytu przyciskiem **Zapisz zasady**. W tym przykładzie sprawdzona faktura zostaje następnie przekazana do zatwierdzenia. Dostępne działania zależą od uprawnień i procesu w Twojej firmie.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/invoice-review-customer/v2/pl.mp4" %}

## Otwieranie i obsługa ekranu walidacji

Otwórz dokument z panelu. W widoku **Walidacja pola** porównaj edytowalne pola z oryginałem widocznym obok. Typ dokumentu i skonfigurowany układ określają dostępne pola, tabele i przyciski. Przesuń separator, aby powiększyć obszar pól lub dokumentu.

W dokumentach wielostronicowych używaj nawigacji po stronach, a do małego tekstu — powiększenia. Strzałki na dole przełączają dokumenty i są odrębne od nawigacji po stronach.

### Pochodzenie dokumentu

Przed sprawdzaniem dat i kwot skontroluj **Pochodzenie dokumentu**. Określa ono interpretację formatów dat i liczb; nie tłumaczy dokumentu ani nie zmienia języka interfejsu. Wybierz pochodzenie zgodne z dokumentem i porównaj wartości z oryginałem.

Zmiana pochodzenia otwiera okno potwierdzenia. Po kontynuowaniu przetwarzanie dokumentu rozpoczyna się ponownie. Po jego zakończeniu sprawdź ponownie odczytane wartości.

## Poprawianie pola i uczenie DocBits miejsca odczytu

Jeśli numer faktury został odczytany nieprawidłowo:

1. Wybierz pole **Numer faktury**.
2. Kliknij dwukrotnie pełny numer na oryginale lub zaznacz obszar, który go zawiera.
3. Sprawdź proponowane przypisanie pola i zatwierdź je znacznikiem wyboru, gdy pojawi się monit.
4. Sprawdź wartość i podświetlony obszar źródłowy. Powtórz zaznaczenie, jeśli numer jest niepełny lub przypisany do niewłaściwego pola.
5. Zapisz dokument. Aby zachować uczenie ekstrakcji, użyj także **Zapisz zasady** i potwierdź okno dialogowe.

<figure><img src="../../../.gitbook/assets/validation-source-selection-pl-2026.png" alt="Numer zaznaczony na oryginale i jego przypisanie do pola. Potwierdź przypisanie przed zapisaniem reguły."><figcaption><p>Numer zaznaczony na oryginale i jego przypisanie do pola. Potwierdź przypisanie przed zapisaniem reguły.</p></figcaption></figure>

{% hint style="info" %}
Wpisanie nowej wartości poprawia ten dokument, ale nie tworzy powiązania z obszarem źródłowym wymaganego do tego uczenia. Zaznacz wartość na oryginale, potwierdź przypisanie i zapisz regułę, aby móc wykorzystać ją w dokumentach, które DocBits przypisuje do tego samego układu. Zwykle pochodzą one od tego samego dostawcy. Uczenie na podstawie obrazu nie jest dostępne dla dokumentów odczytanych bezpośrednio jako dane e-faktury.
{% endhint %}

### Przyciski w okienku wartości pola

Zaznaczenie obszaru na dokumencie otwiera małe okienko z okrągłymi przyciskami nad zaznaczeniem. Najedź na przycisk, aby odczytać, co robi: usuwa odczytaną wartość, czyści ją lub potwierdza przypisanie. Podpowiedź pojawia się po krótkiej chwili i używa tego samego sformułowania co nazwa dostępna przycisku.

## Zapis dokumentu, reguł i przekazanie dalej

| Działanie | Skutek |
| --- | --- |
| **Zapisz** — dyskietka nad polami | Zapisuje zmiany w bieżącym dokumencie. Samo zapisanie nie zatwierdza go ani nie eksportuje. |
| **Zapisz zasady** | Zachowuje reguły ekstrakcji na podstawie dokumentu i przypisań do obszarów źródłowych. Jest to odrębne od zapisu wartości. |
| **Eksport**, zatwierdzenie lub inne skonfigurowane działanie | Po odpowiednich kontrolach przekazuje dokument do następnego skonfigurowanego etapu. Działanie i nowy status zależą od procesu oraz uprawnień. |

W filmie sprawdzona faktura jest przekazywana do zatwierdzenia. Przycisk **Eksport** nie gwarantuje, że faktura dotarła już do docelowego systemu ERP. Sprawdź nowy status w panelu i ewentualne błędy przetwarzania.

## Pola wymagane i komunikaty walidacji

Czerwona ramka lub ikona ostrzeżenia wskazuje pole wymagające uwagi. Odczytaj komunikat: może brakować wymaganej wartości, ekstrakcja może wymagać kontroli albo skonfigurowany test zakończył się błędem. Sama obecność wartości nie potwierdza poprawności pola.

Porównaj dostawcę, numer, daty, kwoty i walutę z oryginałem. Przy sumach sprawdź odpowiednie pola nagłówka i pozycje. Usuń przyczynę wskazaną w komunikacie przed przekazaniem dalej.

Niektóre komunikaty pochodzą z reguły o ważności **Ostrzeżenie**. Nie znikają same: wybierz **Uznawać** pod polem, aby potwierdzić wartość, a komunikat zastępuje informacja **Potwierdzono. Zmiana wartości powoduje ponowne żądanie.** Jeśli wartość zostanie później zmieniona, ostrzeżenie wraca i trzeba je potwierdzić ponownie. Pole z błędem twardym trzeba natomiast poprawić — nie ma dla niego przycisku.

Jeśli zapis lub eksport wstrzymują wyłącznie ostrzeżenia, ekran pokazuje tekst ostrzeżenia pola w pomarańczowym komunikacie z przyciskiem **Uznawać** i przewija do tego pola. Ten sam przycisk potwierdza jednocześnie wszystkie pola z ostrzeżeniami, podobnie jak link pod polem. Rzeczywisty błąd nadal daje czerwony komunikat **Jedno lub więcej pól wymaga walidacji.**

Kontrole zależą od typu dokumentu i konfiguracji organizacji; zobacz [Kontrole automatyczne](automatic-checks-on-the-validation-screen.md).

## Korzystanie z asystenta

Przycisk **Asystent** nad polami pokazuje otwarte problemy walidacji. Otwórz go i wybierz **Przejdź do pola**, aby sprawdzić wskazane pole. Pytania i sugestie AI zależą od włączenia asystenta w organizacji oraz Twoich uprawnień. Jeśli są niedostępne, przeczytaj komunikat w panelu. Sugestie zmieniają formularz: sprawdź je i zapisz dokument, aby zachować zmiany.

## Wybór danych podstawowych

Pola ze skonfigurowanym wyszukiwaniem mogą korzystać z danych dostawców, zamówień lub innych danych podstawowych. Otwórz wyszukiwanie przy polu, zawęź wyniki i wybierz właściwy rekord. Wybór może uzupełnić kilka powiązanych pól: sprawdź je również. Wartości pochodzą z danych podstawowych i mogą różnić się od wydrukowanego tekstu. Zobacz [Dane fuzzy](fuzzy-data.md).

### Pola tylko do odczytu

Pole tylko do odczytu nie udostępnia kontrolki wyszukiwania. Tryb tylko do odczytu może wynikać z zablokowanego dokumentu, uprawnień do pól lub samej konfiguracji pola. Takie pole zachowuje wartość zapisaną przez regułę lub układ, więc sprawdź tę wartość, zamiast szukać jej ponownie.

## Pozycje faktury na ekranie walidacji: sprawdzanie wyodrębnionej tabeli <a id="review-line-items"></a>

Tabela na ekranie walidacji pokazuje pozycje faktury, które DocBits odczytał z dokumentu. Porównaj wiersze, opisy, ilości, ceny i kwoty z oryginałem.

<figure><img src="../../../.gitbook/assets/ai-table-overview-pl.png" alt="Obszar tabeli z kartami Wyodrębniona tabela AI i Wyodrębniona tabela oraz czterema pozycjami"><figcaption><p>Obszar tabeli: u góry karty, poniżej nagłówki kolumn i jeden wiersz na pozycję.</p></figcaption></figure>

### Karty nad tabelą

* **Wyodrębniona tabela AI:** tabela odczytana przez AI. Otwiera się jako pierwsza, gdy dokument ma tabelę AI. Jeśli karta jest wyszarzona z podpowiedzią *Tabela AI wyłączona: używana jest niestandardowo wytrenowana tabela.*, ten dokument nie ma tabeli AI: utworzyły ją zapisane reguły albo AI żadnej nie zwróciła.
* **Wyodrębniona tabela:** klasyczna tabela z wytrenowanych reguł tabeli.
* **Numer zamówienia:** pozycje zamówienia, jeśli układ zawiera tabelę zamówień.

To, które karty się pojawiają, zależy od włączonych metod ekstrakcji i układu. Pusta lub nieobecna karta sama w sobie nie wyjaśnia problemu ekstrakcji; zobacz [Która ścieżka ekstrakcji została użyta?](../../../overview-and-basics/faq/document-processing/which-extraction-path-was-used.md).

### Poprawianie tabeli za pomocą paska narzędzi

Kliknij komórkę, aby zmienić jej wartość. W tabeli AI znak **x** na początku wiersza usuwa ten wiersz. Ikony tabeli znajdują się na pasku u dołu ekranu; najedź kursorem na ikonę, aby odczytać jej nazwę.

| Ikona (podpowiedź) | Zastosowanie | Dostępność |
| --- | --- | --- |
| **Przejdź do widoku ekstrakcji tabeli** | Otwiera trening tabeli dla tego dokumentu. | Zawsze |
| **Dodaj puste kolumny mapowane** | Dodaje skonfigurowane kolumny, których AI nie wypełniła, aby można było wpisać wartości. | Tabela AI |
| **Pokaż kolumny niemapowane** / **Ukryj kolumny niemapowane** | Pokazuje lub ukrywa kolumny nieprzypisane do skonfigurowanej kolumny. | Każda tabela |
| **Ekstrakcja tabeli bloków dla tego dostawcy** | Wyłącza ekstrakcję tabeli dla układu tego dokumentu. Czyści też jego tabelę. | Zawsze |
| **Usuń tabelę** | Czyści tabelę w edytorze. | Tabela AI |
| **Dodaj nową kolumnę tabeli** | Dodaje własną kolumnę. | Tabela AI, tylko administratorzy |
| **Dodaj nowy wiersz tabeli** | Dodaje pusty wiersz. | Tabela AI |
| **Ignoruj walidację tabeli** | Ignoruje kontrole tabeli w tym dokumencie. | Zawsze |
| **Przywróć kolumnę tabeli** | Przywraca usunięte kolumny. | Tabela AI |

Jeśli ekstrakcja tabeli jest wyłączona dla układu, pasek pokazuje *Ekstrakcja tabeli jest wyłączona* i ikonę **Odblokuj dostawcę** zamiast tych ikon.

Te zmiany dotyczą bieżącego dokumentu; zapisz go, aby je zachować. Wielokrotne wykorzystanie treningu tabel, tagi AI i trening pól nagłówka to odrębne operacje. Zobacz [Kolumny i poprawki](../ai-table/columns-and-corrections.md), [Tagi tabel AI](../ai-table/ai-table-tags.md) i [Trening tabel](../../../administration-and-setup/setup/document-training/training-line-fields-table-training/README.md). Jak sprawić, by AI ponownie odczytała tabelę, opisuje [Ponowne wyodrębnianie tabeli AI](../ai-table/README.md#re-extract-the-ai-table).

### Symbole w tabeli

* **Czerwony wykrzyknik w komórce lub na początku wiersza:** wartość lub wiersz nie przechodzi kontroli. Najedź na niego kursorem, aby przeczytać komunikat.
* **Zielony znacznik lub trójkąt ostrzegawczy w komórce:** wyszukiwanie znalazło lub nie znalazło pasującego rekordu danych podstawowych.
* **Mały symbol obok nazwy kolumny w tabeli AI:** pokazuje, jak AI dopasowała kolumnę. Widzisz go tylko wtedy, gdy masz dostęp do analiz.
* **Szkolenie zastosowane** lub **Brak zastosowanego szkolenia** pod tabelą AI: informuje, czy ostatnie uruchomienie użyło zapisanego treningu.

### Co blokuje zatwierdzenie

Tabela wstrzymuje dokument w następujących przypadkach:

* Wymagana kolumna jest pusta w wierszu albo komórka wymagająca potwierdzenia nie została potwierdzona.
* Daty, liczby lub kwoty nie da się odczytać jako takiej wartości.
* Suma pozycji nie zgadza się z ilością, ceną jednostkową, opłatami i rabatem.
* Wypełniona kolumna nie jest przypisana, a kolumny nieprzypisane są pokazane. Przypisz kolumnę albo ukryj kolumny nieprzypisane.

Jeśli suma pozycji różni się od kwoty netto w nagłówku, ostrzeżenie może wstrzymać dokument, dopóki nie wybierzesz **Uznawać**.

**Ignoruj walidację tabeli** przepuszcza ten jeden dokument bez kontroli tabeli. Administrator może zrobić to samo dla całego typu dokumentu za pomocą **Pomiń walidację tabeli** w ustawieniach typu dokumentu. Komunikaty mogą nadal pojawiać się w wierszach, a kontrole nagłówka pozostają. Komunikaty i sposoby ich usunięcia opisuje [Rozwiązywanie problemów z ekstrakcją tabel](../../../overview-and-basics/faq/document-processing/table-extraction-troubleshoot.md).

Przed zastosowaniem nowej ekstrakcji AI przeczytaj potwierdzenie: istniejące powiązania z zamówieniami mogą zostać usunięte i trzeba je utworzyć ponownie.

## Podgląd dokumentu i współpraca

Najedź na ikonę, aby odczytać jej nazwę. Niektóre narzędzia zależą od modułów, typu dokumentu lub uprawnień.

| Narzędzie | Zastosowanie |
| --- | --- |
| **Szkło powiększające** i powiększenie | Oglądanie drobnych szczegółów oryginału. |
| **Otwórz obraz w nowym oknie** | Wyświetlenie tego samego obrazu w osobnym oknie, np. na drugim monitorze. Interfejs oznacza tę funkcję jako przeznaczoną dla Chrome. |
| **Skróty klawiaturowe** | Otwarcie pomocy; zobacz [Skróty klawiaturowe](keyboard-shortcuts.md). |
| **Zadania** | Tworzenie i śledzenie pracy wewnętrznej przypisanej osobie lub grupie. |
| **Strumień aktywności** | Przegląd zarejestrowanych działań na dokumencie. |
| **Historia zatwierdzeń** | Przegląd zatwierdzeń i odrzuceń, gdy funkcja jest włączona. |
| **Tryb adnotacji** | Dodawanie notatek na dokumencie, jeśli adnotacje są włączone. |
| **Merge / add pages** | Łączenie dokumentów lub dodawanie brakujących stron w dostępnym oknie. Przed potwierdzeniem sprawdź wybrane strony. |
| **Widok OCR** | Przegląd tekstu już rozpoznanego. Otwarcie widoku nie uruchamia nowej ekstrakcji OCR. Funkcja jest niedostępna dla niektórych dokumentów elektronicznych. |
| **Utwórz zgłoszenie** | Przygotowanie prośby o pomoc z kontekstem dokumentu i opisem problemu. Zadania wewnętrzne obsługiwane są osobno. |
| **Dzienniki skryptów** | Przegląd komunikatów skryptów dokumentu, gdy moduł jest aktywny. Jest to podgląd dzienników, a nie edytor skryptów. |

## Więcej opcji i ustawienia administratora

Dla faktur **Więcej opcji → Przepływ dokumentów** otwiera przebieg przetwarzania. Zależnie od dostępu i konfiguracji menu może zawierać także dzielenie dokumentów, skrót do szablonu układu oraz ustawienia ekstrakcji dla układu tego dokumentu.

**Użyj E-Textu, jeśli jest dostępny**, **Użyj ekstrakcji strukturalnej (AI)** i **Model sztucznej inteligencji** są ustawieniami ekstrakcji dla układu, który DocBits rozpoznał w tym dokumencie, a nie zwykłymi poprawkami pól. Zmieniać je mogą tylko uprawnieni administratorzy. Jeśli zmiana wymaga ponownego przetworzenia, postępuj zgodnie z potwierdzeniem restartu. Szablon układu konfiguruje formularz walidacji; nie zmienia wyglądu wydrukowanej faktury. Zobacz [Model AI dla dostawcy](supplier-specific-ai-model-for-field-and-table-extraction.md).

## Gdy nie można edytować lub kontynuować

Przeczytaj wyświetloną przyczynę: dokument może być zablokowany, tylko do odczytu, w innym stanie lub ograniczony Twoją rolą. Usuń przyczyny komunikatów walidacji i skonsultuj dostęp lub konfigurację z odpowiednią osobą albo administratorem. Jeśli błąd pozostaje, skorzystaj z [Rozwiązywania problemów](troubleshooting/README.md) lub przygotuj zgłoszenie z dokumentem i dokładnym komunikatem.

Informacje o organizacji stron znajdziesz w [Dzielenie pliku PDF i porządkowanie stron](../dashboard/manual-pdf-splitting.md).
