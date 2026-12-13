# Ekran walidacji

[Biblioteka filmów](../../../video-library.md) · Użytkownicy · 1:26 · [Rozdziały i napisy](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/invoice-validation-customer/v1/pl.html) · [Transkrypcja](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/invoice-validation-customer/v1/pl.txt)

Porównaj tekst OCR z oryginałem i znajdź regułę, która oznaczyła pole.

[Pierwsza faktura w 15 minut](../../../practice/first-invoice.md) · [Kontrola pól nagłówka: skąd pochodzą dane](header-field-check.md) · [Logi wykonania reguł](../../../administration-and-setup/settings/global-settings/document-types/rule-execution-logs.md)

## Poprawianie i zapisywanie faktury jako osoba sprawdzająca

Porównaj oryginalną fakturę z polami i trzema pozycjami, popraw numer faktury, zapisz i wczytaj ponownie, aby sprawdzić zachowaną wartość. Nagranie wykorzystuje syntetyczną fakturę elektroniczną oraz zwykłe konto osoby sprawdzającej. Zapis tej korekty jest odrębny od uczenia ekstrakcji, zatwierdzania i eksportu.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/invoice-validation-customer/v1/pl.mp4" %}

[Obejrzyj z napisami](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/invoice-validation-customer/v1/pl.html)

## Sprawdź fakturę i zakończ weryfikację

Przejdź od panelu do przekazania faktury dalej: porównaj dostawcę, daty, numer, kwoty i walutę z oryginałem oraz odczytaj komunikat o wymaganym polu. Wybierz numer bezpośrednio na dokumencie, potwierdź powiązanie i zachowaj regułę odczytu przyciskiem **Save Rules**. W tym przykładzie sprawdzona faktura zostaje następnie przekazana do zatwierdzenia. Dostępne działania zależą od uprawnień i procesu w Twojej firmie.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/invoice-review-customer/v2/pl.mp4" %}

## Otwieranie i obsługa ekranu walidacji

Otwórz dokument z panelu. W widoku **Field Validation** porównaj edytowalne pola z oryginałem widocznym obok. Typ dokumentu i skonfigurowany układ określają dostępne pola, tabele i przyciski. Przesuń separator, aby powiększyć obszar pól lub dokumentu.

W dokumentach wielostronicowych używaj nawigacji po stronach, a do małego tekstu — powiększenia. Strzałki na dole przełączają dokumenty i są odrębne od nawigacji po stronach.

### Pochodzenie dokumentu

Przed sprawdzaniem dat i kwot skontroluj **Document Origin**. Określa ono interpretację formatów dat i liczb; nie tłumaczy dokumentu ani nie zmienia języka interfejsu. Wybierz pochodzenie zgodne z dokumentem i porównaj wartości z oryginałem.

Zmiana pochodzenia otwiera okno potwierdzenia. Po kontynuowaniu przetwarzanie dokumentu rozpoczyna się ponownie. Po jego zakończeniu sprawdź ponownie odczytane wartości.

## Poprawianie pola i uczenie DocBits miejsca odczytu

Jeśli numer faktury został odczytany nieprawidłowo:

1. Wybierz pole **Invoice number**.
2. Kliknij dwukrotnie pełny numer na oryginale lub zaznacz obszar, który go zawiera.
3. Sprawdź proponowane przypisanie pola i zatwierdź je znacznikiem wyboru, gdy pojawi się monit.
4. Sprawdź wartość i podświetlony obszar źródłowy. Powtórz zaznaczenie, jeśli numer jest niepełny lub przypisany do niewłaściwego pola.
5. Zapisz dokument. Aby zachować uczenie ekstrakcji, użyj także **Save Rules** i potwierdź okno dialogowe.

<figure><img src="../../../.gitbook/assets/validation-source-selection-pl-2026.png" alt="Numer zaznaczony na oryginale i jego przypisanie do pola. Potwierdź przypisanie przed zapisaniem reguły."><figcaption><p>Numer zaznaczony na oryginale i jego przypisanie do pola. Potwierdź przypisanie przed zapisaniem reguły.</p></figcaption></figure>

{% hint style="info" %}
Wpisanie nowej wartości poprawia ten dokument, ale nie tworzy powiązania z obszarem źródłowym wymaganego do tego uczenia. Zaznacz wartość na oryginale, potwierdź przypisanie i zapisz regułę, aby móc wykorzystać ją w pasujących dokumentach tego dostawcy. Uczenie na podstawie obrazu nie jest dostępne dla dokumentów odczytanych bezpośrednio jako dane e-faktury.
{% endhint %}

### Przyciski w okienku wartości pola

Zaznaczenie obszaru na dokumencie otwiera małe okienko z okrągłymi przyciskami nad zaznaczeniem. Najedź na przycisk, aby odczytać, co robi: usuwa odczytaną wartość, czyści ją lub potwierdza przypisanie. Podpowiedź pojawia się po krótkiej chwili i używa tego samego sformułowania co nazwa dostępna przycisku.

## Zapis dokumentu, reguł i przekazanie dalej

| Działanie | Skutek |
| --- | --- |
| **Save** — dyskietka nad polami | Zapisuje zmiany w bieżącym dokumencie. Samo zapisanie nie zatwierdza go ani nie eksportuje. |
| **Save Rules** | Zachowuje reguły ekstrakcji na podstawie dokumentu i przypisań do obszarów źródłowych. Jest to odrębne od zapisu wartości. |
| **Export**, zatwierdzenie lub inne skonfigurowane działanie | Po odpowiednich kontrolach przekazuje dokument do następnego skonfigurowanego etapu. Działanie i nowy status zależą od procesu oraz uprawnień. |

W filmie sprawdzona faktura jest przekazywana do zatwierdzenia. Przycisk **Export** nie gwarantuje, że faktura dotarła już do docelowego systemu ERP. Sprawdź nowy status w panelu i ewentualne błędy przetwarzania.

## Pola wymagane i komunikaty walidacji

Czerwona ramka lub ikona ostrzeżenia wskazuje pole wymagające uwagi. Odczytaj komunikat: może brakować wymaganej wartości, ekstrakcja może wymagać kontroli albo skonfigurowany test zakończył się błędem. Sama obecność wartości nie potwierdza poprawności pola.

Porównaj dostawcę, numer, daty, kwoty i walutę z oryginałem. Przy sumach sprawdź odpowiednie pola nagłówka i pozycje. Usuń przyczynę wskazaną w komunikacie przed przekazaniem dalej.

Niektóre komunikaty pochodzą z reguły o ważności **Warning**. Nie znikają same: wybierz **Acknowledge** pod polem, aby potwierdzić wartość, a komunikat zastępuje informacja **Acknowledged. Changing the value asks again.** Jeśli wartość zostanie później zmieniona, ostrzeżenie wraca i trzeba je potwierdzić ponownie. Pole z błędem twardym trzeba natomiast poprawić — nie ma dla niego przycisku.

Jeśli zapis lub eksport wstrzymują wyłącznie ostrzeżenia, ekran pokazuje tekst ostrzeżenia pola w pomarańczowym komunikacie z przyciskiem **Acknowledge** i przewija do tego pola. Ten sam przycisk potwierdza jednocześnie wszystkie pola z ostrzeżeniami, podobnie jak link pod polem. Rzeczywisty błąd nadal daje czerwony komunikat **One or more fields needs validation.**

Kontrole zależą od typu dokumentu i konfiguracji organizacji; zobacz [Kontrole automatyczne](automatic-checks-on-the-validation-screen.md).

## Korzystanie z asystenta

Przycisk **Assistant** nad polami pokazuje otwarte problemy walidacji. Otwórz go i wybierz **Go to field**, aby sprawdzić wskazane pole. Pytania i sugestie AI zależą od włączenia asystenta w organizacji oraz Twoich uprawnień. Jeśli są niedostępne, przeczytaj komunikat w panelu. Sugestie zmieniają formularz: sprawdź je i zapisz dokument, aby zachować zmiany.

## Wybór danych podstawowych

Pola ze skonfigurowanym wyszukiwaniem mogą korzystać z danych dostawców, zamówień lub innych danych podstawowych. Otwórz wyszukiwanie przy polu, zawęź wyniki i wybierz właściwy rekord. Wybór może uzupełnić kilka powiązanych pól: sprawdź je również. Wartości pochodzą z danych podstawowych i mogą różnić się od wydrukowanego tekstu. Zobacz [Dane fuzzy](fuzzy-data.md).

### Pola tylko do odczytu

Pole tylko do odczytu nie udostępnia kontrolki wyszukiwania. Tryb tylko do odczytu może wynikać z zablokowanego dokumentu, uprawnień do pól lub samej konfiguracji pola. Takie pole zachowuje wartość zapisaną przez regułę lub układ, więc sprawdź tę wartość, zamiast szukać jej ponownie.

## Sprawdzanie pozycji faktury

Jeśli układ zawiera tabele, porównaj wiersze, opisy, ilości, ceny i kwoty z dokumentem. **Extracted table** i **AI Extracted table** to różne widoki ekstrakcji. Ich dostępność zależy od włączonych metod i układu. Pusta lub nieobecna karta sama w sobie nie wyjaśnia przyczyny problemu ekstrakcji.

Popraw komórki oraz brakujące lub powielone wiersze za pomocą dostępnych narzędzi. Zmiany dotyczą bieżącego dokumentu. Wielokrotne wykorzystanie treningu tabel, tagi AI i trening pól nagłówka to odrębne operacje. Zobacz [Tagi tabel AI](../ai-table/ai-table-tags.md) i [Trening tabel](../../../administration-and-setup/setup/document-training/training-line-fields-table-training/README.md).

Przeczytaj ostrzeżenia o wymaganych kolumnach, obliczeniach pozycji i sumach. Przed nową ekstrakcją AI lub ponownym wyodrębnieniem tabeli przeczytaj potwierdzenie: istniejące powiązania z zamówieniami mogą wymagać usunięcia i odtworzenia.

## Podgląd dokumentu i współpraca

Najedź na ikonę, aby odczytać jej nazwę. Niektóre narzędzia zależą od modułów, typu dokumentu lub uprawnień.

| Narzędzie | Zastosowanie |
| --- | --- |
| **Magnify Glass** i powiększenie | Oglądanie drobnych szczegółów oryginału. |
| **Open image in new window** | Wyświetlenie tego samego obrazu w osobnym oknie, np. na drugim monitorze. Interfejs oznacza tę funkcję jako przeznaczoną dla Chrome. |
| **Keyboard shortcuts** | Otwarcie pomocy; zobacz [Skróty klawiaturowe](keyboard-shortcuts.md). |
| **Tasks** | Tworzenie i śledzenie pracy wewnętrznej przypisanej osobie lub grupie. |
| **Activity Stream** | Przegląd zarejestrowanych działań na dokumencie. |
| **Approval History** | Przegląd zatwierdzeń i odrzuceń, gdy funkcja jest włączona. |
| **Annotation mode** | Dodawanie notatek na dokumencie, jeśli adnotacje są włączone. |
| **Merge / add pages** | Łączenie dokumentów lub dodawanie brakujących stron w dostępnym oknie. Przed potwierdzeniem sprawdź wybrane strony. |
| **OCR view** | Przegląd tekstu już rozpoznanego. Otwarcie widoku nie uruchamia nowej ekstrakcji OCR. Funkcja jest niedostępna dla niektórych dokumentów elektronicznych. |
| **Create ticket** | Przygotowanie prośby o pomoc z kontekstem dokumentu i opisem problemu. Zadania wewnętrzne obsługiwane są osobno. |
| **Script Logs** | Przegląd komunikatów skryptów dokumentu, gdy moduł jest aktywny. Jest to podgląd dzienników, a nie edytor skryptów. |

## Więcej opcji i ustawienia administratora

Dla faktur **More options → Document Flow** otwiera przebieg przetwarzania. Zależnie od dostępu i konfiguracji menu może zawierać także dzielenie dokumentów, skrót do szablonu układu oraz preferencje ekstrakcji dostawcy.

**Use E-Text if available**, **Use Structured Extraction (AI)** i **AI Model** są ustawieniami ekstrakcji dostawcy, a nie zwykłymi poprawkami pól. Zmieniać je mogą tylko uprawnieni administratorzy. Jeśli zmiana wymaga ponownego przetworzenia, postępuj zgodnie z potwierdzeniem restartu. Szablon układu konfiguruje formularz walidacji; nie zmienia wyglądu wydrukowanej faktury. Zobacz [Model AI dla dostawcy](supplier-specific-ai-model-for-field-and-table-extraction.md).

## Gdy nie można edytować lub kontynuować

Przeczytaj wyświetloną przyczynę: dokument może być zablokowany, tylko do odczytu, w innym stanie lub ograniczony Twoją rolą. Usuń przyczyny komunikatów walidacji i skonsultuj dostęp lub konfigurację z odpowiednią osobą albo administratorem. Jeśli błąd pozostaje, skorzystaj z [Rozwiązywania problemów](troubleshooting/README.md) lub przygotuj zgłoszenie z dokumentem i dokładnym komunikatem.

Informacje o organizacji stron znajdziesz w [Dzielenie pliku PDF i porządkowanie stron](../dashboard/manual-pdf-splitting.md).
