# Pasek narzędzi i Kanwa

## Film: Edytor i płótno

Poznaj Piotra i śledź jego wyjaśnienia w rzeczywistym polskim interfejsie DocBits. Sprawdza pulpit, listę workflow i licencję, a następnie otwiera niezapisany szkic w projektancie. Krok po kroku nadaje nazwę workflow, konfiguruje kontrolę kwoty oraz dwie akcje, rozmieszcza karty i łączy obie ścieżki. Następnie pokazuje przygotowanie testów z dokumentem lub własnymi danymi. Konto demonstracyjne nie ma subskrypcji Advanced Workflow i blokuje walidację; szkic pozostaje niezapisany i nieaktywny.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/pl.mp4" %}

[Otwórz film](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/pl.mp4) · [Napisy (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/pl.vtt) · [Transkrypcja (tekst)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/pl.txt) · 3:15

| W tym filmie | Początek |
| --- | --- |
| Poznaj administratora | [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/pl.mp4#t=0) |
| Sprawdź dostęp | [0:04](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/pl.mp4#t=4) |
| Nazwij workflow | [0:29](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/pl.mp4#t=29) |
| Skonfiguruj kontrolę kwoty | [0:42](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/pl.mp4#t=42) |
| Dodaj akcję Approval | [1:08](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/pl.mp4#t=68) |
| Dodaj akcję Standard | [1:29](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/pl.mp4#t=89) |
| Rozmieść karty | [1:49](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/pl.mp4#t=109) |
| Połącz ścieżki | [2:04](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/pl.mp4#t=124) |
| Przygotuj testy | [2:28](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/pl.mp4#t=148) |
| Walidacja, zapis i aktywacja | [2:49](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/pl.mp4#t=169) |

<details>
<summary>Transkrypcja</summary>

**Poznaj administratora**

Zarządzam DocBits. Zbudujemy kontrolę kwoty faktury.

**Sprawdź dostęp**

Zaczynam od pulpitu workflow i otwieram listę. Następnie sprawdzam licencję. Workflow i Advanced Workflow wymagają aktywnego dostępu. Po włączeniu obu uprawnień opcja Nowy workflow oferuje Advanced Workflow. To konto dokumentacyjne nie ma aktywnej licencji workflow. Dlatego pracuję dalej na niezapisanym podglądzie w projektancie.

**Nazwij workflow**

Pracuję w prawdziwym projektancie DocBits. Najpierw nadaję wersji roboczej czytelną nazwę. Sprawdzimy kwotę faktury i pokażemy dwie możliwe ścieżki za pomocą prostych akcji. Ta demonstracja pozostanie niezapisana.

**Skonfiguruj kontrolę kwoty**

Otwieram menu dodawania i wybieram kartę warunku. W kategorii Pole dokumentu wybieram warunek Docfield. Wpisuję pole total_amount. Następnie wybieram porównanie większe niż. I wpisuję tysiąc. Użyjcie klucza pola ze swojego dokumentu. Kwota równa dokładnie tysiąc nie spełnia tego porównania.

**Dodaj akcję Approval**

Teraz dodaję kartę akcji z kategorii Pole dokumentu. Akcja ustawia wartość pola dokumentu. Używam przykładowego klucza approval_route. I wpisuję wartość Approval. To oznacza ścieżkę. Rzeczywisty proces zatwierdzania wymaga odpowiednich akcji biznesowych.

**Dodaj akcję Standard**

Dodaję drugą kartę z tą samą akcją. Akcja ustawia wartość pola dokumentu. Używam przykładowego klucza approval_route. Tym razem przykładowe pole otrzymuje wartość Standard. Obie karty są skonfigurowane. Potrzebują jeszcze połączeń, które określą wykonywaną akcję.

**Rozmieść karty**

Przeciągam karty, aby układ był czytelny. Obie akcje umieszczam po prawej stronie. Warunek znajduje się pośrodku, a Start po lewej. Przeniesienie karty zmienia jej położenie. Nie tworzy połączenia.

**Połącz ścieżki**

Przeciągam od wyjścia Start do wejścia warunku. Ścieżka sukcesu prowadzi do Approval przez niebieskie połączenie. Pomarańczowa ścieżka niespełnionego warunku prowadzi do Standard. Czerwone wyjście błędu jest osobnym wyjściem dla błędów oceny. Tutaj pozostaje niepołączone. W produkcyjnym workflow ustalcie sposób obsługi takich błędów.

**Przygotuj testy**

Przycisk testu na pasku otwiera wybór dokumentu testowego. Mogę wybrać dokument demonstracyjny albo przygotować kompletne dane niestandardowe. Przetestujcie kwoty większe, mniejsze i równe tysiąc. Sprawdźcie też brakującą kwotę. To konto nie ma licencji Advanced Workflow. Pokazuję przygotowanie testu, a nie wykonany wynik.

**Walidacja, zapis i aktywacja**

Walidacja sprawdza połączenia i ustawienia kart. Tutaj brak licencji blokuje walidację. Na koncie z dostępem zapisałbym workflow bezpośrednio na serwerze. Następnie osobno sprawdziłbym aktywację. Przed pierwszym zapisem przełącznik jest wyłączony. Wskaźnik automatycznego szkicu dotyczy lokalnej kopii w przeglądarce. Nie oznacza, że workflow jest zapisany lub aktywny.

</details>

[Zobacz wszystkie pięć rozdziałów](videos.md)

Pasek narzędzi Zaawansowanego Workflow biegnie wzdłuż dolnej krawędzi kanwy i daje wszystko, czego potrzebujesz do budowania, nawigowania i zarządzania przepływem.

## Elementy sterujące paska narzędzi

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced-workflow-designer/v1/pl.mp4" %}

**Film:** Projektant Advanced Workflow: karty i ścieżki · 3:00 · [Napisy (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced-workflow-designer/v1/pl.vtt)

<details>

<summary>Transkrypcja</summary>

**Zacznij nowy Workflow** · [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced-workflow-designer/v1/pl.mp4#t=0.25)

Otwórz Panel przepływu pracy i wybierz Nowy przepływ pracy.

**Wybierz Zaawansowany przepływ pracy** · [0:07](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced-workflow-designer/v1/pl.mp4#t=7.983)

Wybierz Zaawansowany przepływ pracy. Projektant otwiera się z węzłem Start, od którego wszystko się zaczyna.

**Gdy, I oraz Następnie** · [0:20](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced-workflow-designer/v1/pl.mp4#t=20.016)

Dodawaj karty przez menu Dodaj lub prawym kliknięciem na obszarze roboczym. Trzy kategorie kart to Gdy, I oraz Następnie.

**Gdy: warunek wyzwalający** · [0:34](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced-workflow-designer/v1/pl.mp4#t=34.383)

Karta Gdy to warunek wyzwalający. Decyduje, kiedy Workflow się uruchamia, na przykład dla określonego typu dokumentu.

**I: dodatkowy warunek** · [0:47](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced-workflow-designer/v1/pl.mp4#t=47.983)

Karty I dodają kolejne warunki. Sprawdzają dokument, na przykład jego status. Wynikiem jest sukces albo niespełniony warunek.

**Następnie: karta akcji** · [1:01](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced-workflow-designer/v1/pl.mp4#t=61.716)

Karty Następnie to karty akcji. Zmieniają dokument, na przykład ustawiają pole lub zatwierdzają dokument.

**Przeciągnij, aby połączyć** · [1:13](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced-workflow-designer/v1/pl.mp4#t=73.05)

Aby połączyć dwie karty, przeciągnij od uchwytu po prawej stronie jednej karty do wejścia po lewej stronie następnej.

**Niebieska: Sukces** · [1:24](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced-workflow-designer/v1/pl.mp4#t=84.45)

Niebieska jest ścieżka sukcesu. Ma ją każda karta. Przebieg idzie nią, gdy karta się zakończy.

**Pomarańczowa: Niespełniony warunek** · [1:36](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced-workflow-designer/v1/pl.mp4#t=96.25)

Pomarańczowa jest ścieżka niespełnionego warunku. Mają ją tylko karty I. Przebieg idzie nią, gdy warunek nie jest spełniony.

**Czerwona: Błąd** · [1:50](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced-workflow-designer/v1/pl.mp4#t=110.85)

Czerwona jest ścieżka błędu. Mają ją karty I oraz Następnie. Przebieg idzie nią, gdy karta zakończy się błędem.

**If-else z obsługą błędów** · [2:02](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced-workflow-designer/v1/pl.mp4#t=122.183)

Razem te ścieżki tworzą if-else z obsługą błędów. Sukces uruchamia jedną akcję, niespełniony warunek inną, a błąd wyjście awaryjne, na przykład zadanie dla osoby.

**Jedna ścieżka na status** · [2:19](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced-workflow-designer/v1/pl.mp4#t=139.516)

Dla kilku przypadków połącz karty Status dokumentu przez ich pomarańczowe ścieżki. Każda karta sprawdza jeden status, więc każdy status ma własną ścieżkę.

**Ścieżka do karty i od niej** · [2:34](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced-workflow-designer/v1/pl.mp4#t=154.05)

Kliknij kartę, aby podświetlić jej ścieżkę wykonania: karty, przez które dokument do niej dochodzi, i karty, które mogą po niej nastąpić. Reszta jest przyciemniona. Tutaj do zadania prowadzi tylko droga od karty Gdy, przez czerwoną ścieżkę błędu karty Status dokumentu.

</details>

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-notes/v1/pl.mp4" %}

**Film:** Opisy i notatki Workflow · 1:38 · [Napisy (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-notes/v1/pl.vtt)

<details>

<summary>Transkrypcja</summary>

**Objaśnij swój Workflow** · [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-notes/v1/pl.mp4#t=0.25)

Workflow z kilkoma gałęziami łatwiej utrzymać, gdy sam się objaśnia. Projektant ma do tego dwa narzędzia: opis całego Workflow i notatki na obszarze roboczym.

**Opisz cały Workflow** · [0:17](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-notes/v1/pl.mp4#t=17.183)

Wybierz Edytuj opis na pasku narzędzi i napisz w jednym lub dwóch zdaniach, do czego służy Workflow. Opis zapisuje się razem z Workflow.

**Dodaj notatkę** · [0:31](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-notes/v1/pl.mp4#t=31.716)

Aby objaśnić jeden krok, kliknij prawym przyciskiem obszar roboczy, otwórz menu Dodaj i wybierz Notatka. Pojawi się ona w miejscu kliknięcia.

**Kliknij dwukrotnie, aby pisać** · [0:45](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-notes/v1/pl.mp4#t=45.45)

Kliknij notatkę dwukrotnie, aby w niej pisać, do pięciuset znaków. Gdy skończysz, kliknij obok.

**Przesuń i powiększ** · [0:57](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-notes/v1/pl.mp4#t=57.416)

Przeciągnij notatkę obok kart, które objaśnia, i pociągnij jej prawy dolny róg, aby ją powiększyć.

**Nadaj notatkom kolor** · [1:08](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-notes/v1/pl.mp4#t=68.816)

Kliknij notatkę prawym przyciskiem, aby zmienić kolor. Kolory grupują notatki, na przykład niebieski dla objaśnień, czerwony dla otwartych pytań.

**Notatki nigdy się nie wykonują** · [1:23](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-notes/v1/pl.mp4#t=83.983)

Notatki są tylko dla ludzi. Nie są połączone z żadną kartą i nigdy się nie wykonują, więc nie zmieniają działania Workflow.

</details>

- Kliknij **+ Dodać**, aby otworzyć menu [węzłów](nodes.md).
- Strzałkami cofniesz lub ponowisz zmianę. Przyciski powiększania i pomniejszania zmieniają skalę płótna.
- Wypełnij pole **Nazwa przepływu pracy**. Możesz też dodać opis.
- Otwórz panel [zmiennych](variables.md), aby zdefiniować wartości używane w przepływie.
- W pomocy znajdziesz skróty klawiszowe. W artykule [Walidacja i testowanie](validation-and-testing.md) sprawdzisz, jak przetestować przepływ na dokumencie.
- Włącz przyciąganie do siatki, aby wyrównać węzły. Minimapa ułatwia poruszanie się po dużych przepływach.
- Zapisz przepływ. Wskaźnik automatycznego zapisu pokazuje, kiedy system ostatnio zapisał zmiany.

## Skróty klawiszowe

Przypadkowo usunięty węzeł możesz przywrócić skrótem **⌘ + Z** na Macu lub **Ctrl + Z** w systemach Windows i Linux. Jeśli edytujesz tekst, najpierw kliknij puste miejsce na płótnie. Skrót zadziała wtedy w przepływie.

Film pokazuje, jak kopiować, przenosić i przywracać węzły. Na końcu zobaczysz, jak sprawdzić strukturę przepływu i otworzyć okno wyboru dokumentu testowego.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/episodes/settings-assistant/workflow-shortcuts/4dec204b04b3/pl.mp4" %}

[Obejrzyj w bibliotece filmów · 1:13](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/pl/db9d4d09a52e3dad/index.html?v=short-workflow-shortcuts) · [Polskie napisy (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/episodes/settings-assistant/workflow-shortcuts/4dec204b04b3/pl.vtt)

Naciśnij **?**, aby otworzyć pomoc ze skrótami klawiszowymi. Naciśnij **Esc**, aby wrócić do płótna.

<figure><img src="../../../.gitbook/assets/workflow-shortcuts-help-pl-20261231.png" alt="Skróty klawiszowe w edytorze przepływu pracy na Macu." width="560"><figcaption><p>Symbol ⌘ oznacza klawisz Command na Macu. W systemach Windows i Linux użyj klawisza Ctrl.</p></figcaption></figure>

| Czynność | Mac | Windows i Linux |
|---|---|---|
| Cofnij | ⌘ + Z | Ctrl + Z |
| Ponów | ⌘ + Shift + Z | Ctrl + Shift + Z |
| Kopiuj zaznaczenie | ⌘ + C | Ctrl + C |
| Wklej | ⌘ + V | Ctrl + V |
| Powiel zaznaczenie | ⌘ + D | Ctrl + D |
| Zaznacz wszystkie węzły | ⌘ + A | Ctrl + A |
| Dodaj węzeł do zaznaczenia lub usuń go z zaznaczenia | ⌘ + lewy przycisk myszy | Ctrl + lewy przycisk myszy |
| Zaznacz obszar | Shift + przeciągnięcie | Shift + przeciągnięcie |
| Usuń zaznaczone węzły | Backspace lub Delete | Delete |
| Sprawdź poprawność przepływu | ⌘ + Shift + V | Ctrl + Shift + V |
| Otwórz okno testu | ⌘ + Shift + T | Ctrl + Shift + T |
| Zapisz przepływ | ⌘ + S | Ctrl + S |

Kliknij prawym przyciskiem myszy puste miejsce na płótnie, aby otworzyć menu dodawania węzłów. Kliknięcie pustego miejsca lewym przyciskiem myszy anuluje zaznaczenie.

**Co potwierdza walidacja?** W tym przykładzie pierwszy węzeł sprawdza, czy dokument jest fakturą, a drugi go zatwierdza. Zielony komunikat potwierdza poprawność struktury przepływu.

<figure><img src="../../../.gitbook/assets/workflow-shortcuts-validate-pl-20261231.png" alt="Zielony komunikat „Przepływ pracy jest prawidłowy”." width="356"><figcaption><p>Aby sprawdzić wynik, otwórz okno Wybierz dokument testowy i wybierz dokument.</p></figcaption></figure>

Jeśli pojawi się komunikat **Nazwa przepływu pracy jest wymagana**, wpisz co najmniej trzy znaki w polu **Nazwa przepływu pracy** i ponownie zapisz przepływ.

<figure><img src="../../../.gitbook/assets/workflow-shortcuts-save-pl-20261231.png" alt="Komunikat informujący, że nazwa przepływu musi mieć co najmniej trzy znaki." width="356"><figcaption><p>Wersja robocza pokazana w filmie nie została zapisana, ponieważ nie miała nazwy.</p></figcaption></figure>

## Następne kroki

- Buduj przepływ za pomocą [Węzłów](nodes.md) i [Zmiennych](variables.md).
