---
description: "Obejrzyj pięć rozdziałów z polską narracją o Advanced Workflows i Workflow Logs, z plikami napisów i transkrypcjami."
---

# Filmy Advanced Workflow

Dowiedz się, jak zbudować, przetestować i zdiagnozować Advanced Workflow. Każdy rozdział ma polską narrację; czasy trwania podano poniżej.

Pierwszy rozdział przedstawia Piotra, a następnie pokazuje jego działania w rzeczywistym projektancie DocBits. Dwa kolejne rozdziały również korzystają z prawdziwych szkiców demonstracyjnych DocBits. Podgląd wyszukiwania wykonania pokazuje rzeczywiste przetwarzanie dokumentów i elementy sterujące logami z pustymi wynikami. Rozdział diagnostyki nadal korzysta z oznaczonych schematów dydaktycznych. Pełne opisy elementów sterujących znajdziesz w [przewodniku Advanced Workflows](README.md), [Toolbar & Canvas](toolbar-and-canvas.md), [Nodes](nodes.md), [Variables](variables.md) i [Validation & Testing](validation-and-testing.md).

Pliki napisów w formacie WebVTT są dostępne pod każdym filmem. Otwórz rozwijaną transkrypcję, aby przeczytać wyjaśnienie bez odtwarzania filmu.

| Rozdział | Czas trwania |
| --- | --- |
| [1. Edytor i płótno](#builder-and-canvas) | 3:14 |
| [2. Węzły i ścieżki](#nodes-and-routes) | 1:44 |
| [3. Zmienne, testy i aktywacja](#variables-tests-and-activation) | 1:56 |
| [4. Znajdź właściwe wykonanie](#find-the-relevant-execution) | 1:57 |
| [5. Śledź węzły i diagnozuj](#trace-nodes-and-diagnose) | 1:45 |

## Edytor i płótno {#builder-and-canvas}

Poznaj Piotra i śledź jego wyjaśnienia w rzeczywistym polskim interfejsie DocBits. Sprawdź Workflow Dashboard, Workflow List i License, zanim otworzy niezapisany szkic w projektancie. Obserwuj, jak nadaje nazwę wersji roboczej, konfiguruje kontrolę kwoty faktury i dwie akcje, rozmieszcza karty, łączy obie ścieżki oraz sprawdza opcje testu z dokumentem i Custom Data. Konto demonstracyjne blokuje walidację, ponieważ nie ma subskrypcji Advanced Workflow; workflow pozostaje niezapisany i nieaktywny.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/pl.mp4" %}

[Otwórz film](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/pl.mp4) · [Napisy (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/pl.vtt) · [Transkrypcja (tekst)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_canvas-admin/v7/pl.txt) · 3:14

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

Zarządzam tutaj DocBits. Pokażę, jak buduję kontrolę kwoty faktury i łączę jej dwie ścieżki.

**Sprawdź dostęp**

Zaczynam na Workflow Dashboard i otwieram Workflow List. Następnie sprawdzam License. Workflow i Advanced Workflow wymagają aktywnego dostępu. Po włączeniu obu opcji New Workflow oferuje Advanced Workflow. To konto dokumentacyjne nie ma aktywnej subskrypcji workflow, dlatego film kontynuuje z niezapisanym podglądem w projektancie.

**Nazwij workflow**

Pracuję w prawdziwym projektancie DocBits. Najpierw nadaję tej wersji roboczej czytelną nazwę. Sprawdzimy kwotę faktury, a potem dwie proste akcje pokażą możliwe ścieżki. Ta demonstracja pozostaje niezapisana.

**Skonfiguruj kontrolę kwoty**

Otwieram Add i wybieram And. W kategorii Document Field wybieram warunek Docfield. Ustawiam pole na łączną kwotę. Następnie wybieram Greater Than. I wpisuję tysiąc. Użyjcie własnego klucza pola dokumentu. Kwota równa dokładnie tysiąc nie przechodzi tego porównania.

**Dodaj akcję Approval**

Teraz dodaję kartę Then z Document Field. Akcja ustawia pole dokumentu. Używam przykładowego klucza approval_route i wpisuję Approval. To oznacza ścieżkę. Rzeczywisty proces zatwierdzania wymaga własnych akcji biznesowych.

**Dodaj akcję Standard**

Dodaję drugą kartę Then z tą samą akcją. Akcja ustawia pole dokumentu. Używam przykładowego klucza approval_route. Tym razem przykładowe pole otrzymuje wartość Standard. Obie karty są skonfigurowane. Nadal potrzebują połączeń, które określą, która akcja się wykona.

**Rozmieść karty**

Przeciągam karty, aby układ był czytelny. Obie akcje umieszczam po prawej stronie. Warunek znajduje się pośrodku, a Start po lewej. Przeniesienie karty zmienia jej położenie. Nie tworzy połączenia.

**Połącz ścieżki**

Przeciągam od wyjścia Start do wejścia warunku. Ścieżka sukcesu prowadzi do Approval przez niebieskie połączenie. Pomarańczowa ścieżka niespełnionego warunku prowadzi do Standard. Czerwone wyjście błędu jest osobnym wyjściem dla błędów oceny. Tutaj pozostaje niepołączone. W produkcyjnym workflow ustalcie sposób obsługi takich błędów.

**Przygotuj testy**

Przycisk Test na pasku narzędzi otwiera Select Test Document. Mogę wybrać dokument demonstracyjny albo przygotować kompletne Custom Data. Przetestujcie kwoty większe, mniejsze i równe dokładnie tysiąc. Sprawdźcie też brakującą kwotę. To konto nie ma subskrypcji Advanced Workflow. Pokazuję przygotowanie testu, a nie wykonany wynik.

**Walidacja, zapis i aktywacja**

Znajduję Validate, aby sprawdzić połączenia i ustawienia kart. To konto blokuje walidację, ponieważ subskrypcja jest niedostępna. Na koncie z dostępem zapisałbym jawnie na serwer. Następnie osobno sprawdziłbym aktywację. Przed pierwszym zapisem przełącznik jest wyłączony. Wskaźnik automatycznego szkicu dotyczy lokalnej kopii w przeglądarce. Nie oznacza, że workflow jest zapisany lub aktywny.

</details>

## Węzły i ścieżki {#nodes-and-routes}

Śledź połączony szkic demonstracyjny w rzeczywistym projektancie DocBits. Zobacz ścieżki sukcesu, niespełnionego warunku i błędu, a następnie połącz dwa węzły źródłowe z Wait ALL, Wait ANY i OR. Przykładowe akcje zapisują wartości demonstracyjne, aby rozpoznać ścieżki.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_logic/v2/pl.mp4" %}

[Otwórz film](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_logic/v2/pl.mp4) · [Napisy (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_logic/v2/pl.vtt) · 1:44

<details>
<summary>Transkrypcja</summary>

Start to ręczne wejście. When definiuje wyzwalacz zdarzenia. Żadne z nich nie przyjmuje połączeń wejściowych. And sprawdza warunek. Then wykonuje akcję. Oba kreatory korzystają z tego samego katalogu kart. Notatki wyjaśniają projekt i nie wykonują go.

Przeciągnij wyjście do następnego wejścia. W projektancie niebieski oznacza sukces, pomarańczowy niespełniony warunek, a czerwony błąd. And ma trzy wyniki. Then ma sukces i błąd. Widoki wykonania pokazują sukces na zielono.

Sprawdź, czy faktura przekracza próg. Połącz niebieski z zatwierdzaniem, pomarańczowy ze zwykłym przetwarzaniem, a czerwony z obsługą błędów. Fałszywy warunek może kontynuować połączoną ścieżką. Nie zatrzymuje wszystkich gałęzi.

Wait ALL łączy gałęzie. Każde źródło musiało wybrać ścieżkę połączoną z bramką. Połącz oba wymagane sprawdzenia i następną akcję. Niewybrana ścieżka nie może dostarczyć wymaganego wyniku.

Wait ANY i OR łączą gałęzie, gdy co najmniej jedno źródło wybierze połączoną ścieżkę. OR wymaga dwóch różnych węzłów źródłowych. Te bramki nie tworzą wykluczających się wyborów ani nie anulują innych akcji. Przetestuj cały graf.

Utrzymuj węzły przetwarzania osiągalne od wejścia. Unikaj cykli i połączeń wejściowych do węzłów wejściowych. Dodaj akcję Then. Zweryfikuj zmienione ścieżki. Importowane węzły Delay wymagają dodatniego czasu trwania. Bieżące menu Add nie oferuje Delay.

</details>

## Zmienne, testy i aktywacja {#variables-tests-and-activation}

Śledź połączony workflow faktur w rzeczywistym projektancie DocBits. Otwórz Variables, porównaj typy i formularz odwołania do dokumentu, znajdź Validate, przygotuj testy z dokumentem lub Custom Data oraz zidentyfikuj Save i aktywację. Sceny testowe pokazują konfigurację przykładowych danych; nie przedstawiają wykonanego wyniku.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_testing/v3/pl.mp4" %}

[Otwórz film](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_testing/v3/pl.mp4) · [Napisy (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflows_testing/v3/pl.vtt) · 1:56

<details>
<summary>Transkrypcja</summary>

Otwórz Variables ikoną nawiasów klamrowych. Wybierz Text, Number, Yes or No lub Document. Wyszukiwanie znajduje nazwy zmiennych. Zmienna Document przechowuje odwołanie ustawiane przez dedykowaną akcję workflow. Ten formularz nie przyjmuje wartości dokumentu.

Wybierz unikalną nazwę, typ i wartość początkową. Tworzenie, edycja i usuwanie zmiennych zapisują się natychmiast dla organizacji. Inne workflow mogą współdzielić te wartości. Zapisanie lub odrzucenie płótna nie cofa zmian zmiennych.

Wybierz Validate. Przejrzyj błędy i ostrzeżenia nad płótnem. Kliknij komunikat, aby przejść do jego węzła. Sprawdź akcje, połączenia wejściowe, uchwyty, cykle i scalenia. Walidacja struktury nie dowodzi, że dane wykonania są poprawne.

Odtwarzanie na pasku narzędzi otwiera Select Test Document. Wybierz dokument, Custom Data lub Test Without Document dla niezależnych kart. Odtwarzanie od Start uruchamia bezpośrednio. Testy używają bieżącego płótna, wraz z niezapisanymi zmianami, i symulują działania destrukcyjne.

Przygotuj oddzielne testy dla kwot powyżej, poniżej i równych dokładnie tysiąc oraz dla brakujących danych. Po uruchomieniu sprawdź komunikaty i czasy węzłów: zielony sukces, pomarańczowy fałsz, czerwony błąd, szary pominięcie. Ponownie przetestuj poprawki; używaj Test Manager do powtarzalnych scenariuszy.

Automatyczny zapis przechowuje lokalny szkic w przeglądarce mniej więcej co trzydzieści sekund po zmianach. Zapisz jawnie na serwerze. Przełącznik aktywacji jest niedostępny przed pierwszym zapisem. Sprawdź stan włączenia na Workflow List, zanim oczekujesz automatycznego wykonania.

</details>

## Znajdź właściwe wykonanie {#find-the-relevant-execution}

{% hint style="info" %}
Wersja testowa: rzeczywiste ekrany DocBits z akcjami dokumentu, Document Flow, czasami kroków, pustymi Workflow Logs oraz filtrami statusu i daty. Dokument demonstracyjny nie ma zapisanego wykonania Advanced Workflow. Ta wersja testowa nie obejmuje wierszy wykonań, stronicowania ani diagnostyki węzłów.
{% endhint %}

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflow_logs_search/v3/pl.mp4" %}

[Otwórz film](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflow_logs_search/v3/pl.mp4) · [Napisy (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflow_logs_search/v3/pl.vtt) · 1:57

<details>
<summary>Transkrypcja</summary>

**Zacznij od dokumentu**

Na Dashboard dokumentów otwórz menu akcji i wybierz Document flow. Rzeczywista historia przetwarzania pokazuje import i OCR. Otwórz krok, aby sprawdzić czas oczekiwania i przetwarzania. Te kroki przetwarzania są odrębne od węzłów Advanced Workflow.

**Odczytaj rzeczywiste liczniki**

Tutaj są Workflow Logs tego samego dokumentu. Niebieski to suma, czerwony błędy, żółty niespełnione warunki, a zielony sukcesy. Ten dokument demonstracyjny nie ma zapisanych wykonań workflow. Dlatego wszystkie cztery liczniki pokazują zero.

**Sprawdź kolumny wykonań**

Tabela ma kolumny: nazwa workflow, czas utworzenia, czas trwania i wynik. Rozróżniaj powtarzające się wykonania na podstawie znacznika czasu. Ta wersja testowa nie ma wiersza wykonania do otwarcia. Pusta lista sama w sobie nie dowodzi błędu wykonania.

**Otwórz filtry statusu**

Ikona strojenia otwiera rzeczywiste menu filtrów. Wybierz sortowanie według nazwy lub czasu utworzenia oraz porządek rosnący albo malejący. Status oferuje sukces, niespełniony warunek i błąd. Interfejs pokazany tutaj to rzeczywisty ekran DocBits.

**Wybierz daty i wyczyść filtry**

Użyj pól początku i końca lub kalendarza, aby wybrać okres. Daty używają roku, miesiąca i dnia. Apply żąda wyników. Clear filters resetuje wybór. Wyszukiwanie wyczyść oddzielnie. W tej wersji nazwy miesięcy w kalendarzu pozostają angielskie.

**Podgląd: nadal brakuje zapisanego wykonania**

Ta wersja testowa pozwala sprawdzić nawigację po dokumentach, szczegóły przetwarzania i elementy sterujące logami. Nadal potrzeba zapisanego wykonania Advanced Workflow, aby pokazać rzeczywiste wiersze, stronicowanie, ścieżki i komunikaty węzłów. Te wyniki nie są symulowane w tym filmie.

</details>

## Śledź węzły i diagnozuj {#trace-nodes-and-diagnose}

Rozwiń wykonanie zaawansowane, wybierz węzły, rozróżnij fałszywe warunki, błędy i pominięte węzły, sprawdź wyniki łączenia, a następnie popraw, przetestuj i zweryfikuj workflow.

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflow_logs_diagnosis/v2/pl.mp4" %}

[Otwórz film](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflow_logs_diagnosis/v2/pl.mp4) · [Napisy (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/advanced_workflow_logs_diagnosis/v2/pl.vtt) · 1:45

<details>
<summary>Transkrypcja</summary>

Rozwiń wiersz workflow. Wykonanie zaawansowane pokazuje graf po lewej i komunikaty po prawej. Standardowe workflow pokazują sekwencję kart. Dostępne dane wykonania opisują tamto uruchomienie, które może różnić się od bieżącego projektanta.

Przesuń lub powiększ, a następnie kliknij węzeł. Card Logs pokazuje jego komunikaty. Węzły sterujące, w tym Wait ALL i Wait ANY, mogą pokazywać komunikaty na poziomie węzła. Odczytuj komunikat razem z wybranym węzłem i znacznikiem czasu wykonania.

Zielony oznacza sukces, pomarańczowy fałszywy warunek, czerwony błąd, a szary pominięcie. Pominięty węzeł nie został wykonany. Zanim zmienisz ten węzeł, sprawdź, czy wybrano inną gałąź albo czy brakowało wymaganego wejścia do połączenia.

Śledź rzeczywistą ścieżkę od wejścia. W przypadku fałszywej kontroli kwoty sprawdź pomarańczowy. W przypadku błędu odczytaj komunikat i sprawdź czerwony. Obsługa błędu może odnieść sukces, a całe wykonanie nadal zgłasza pierwotny błąd.

Dla Wait ALL sprawdź każde źródło i połączony wynik. Dla ANY lub OR znajdź pasujące źródło. Dwa uchwyty jednego źródła nie są niezależnymi zatwierdzeniami. Pomarańczowy wynik warunku może być zamierzony.

Zapisz nazwę workflow, odwołanie dokumentu, znacznik czasu, węzeł i dokładny komunikat. Popraw konfigurację lub dane, a następnie przetestuj powtarzalny scenariusz. Zapisz i sprawdź aktywację. Porównaj nowe wykonanie ze starym uruchomieniem. Wcześniejsze dzienniki nadal opisują wcześniejsze zachowanie.

</details>

Kontynuuj z [przewodnikiem Advanced Workflows](README.md) lub [Workflow Logs](../workflow-logs.md).
