# Wykrywanie duplikatów

## Wykrywaj duplikaty i podejmuj świadomą decyzję

<figure><picture><source srcset="../../../../../.gitbook/assets/intro-process-02-dubletten-pl-dark-20261029.png" media="(prefers-color-scheme: dark)"><img src="../../../../../.gitbook/assets/intro-process-02-dubletten-pl-light-20261029.png" alt="Wykrywaj duplikaty i podejmuj świadomą decyzję"></picture><figcaption><p>Wykrywaj duplikaty i podejmuj świadomą decyzję</p></figcaption></figure>

Wykrywanie duplikatów chroni przed dwukrotną zapłatą lub zaksięgowaniem tego samego dokumentu, na przykład gdy dostawca wysyła fakturę e-mailem, a potem jeszcze pocztą. DocBits porównuje wybrane przez Ciebie pola z innymi dokumentami tego samego typu w określonym oknie czasowym i oznacza dopasowania. Oznaczony dokument nie jest automatycznie archiwizowany ani blokowany: użytkownik porównuje dokumenty i podejmuje decyzję. Blokowanie eksportu duplikatów to osobny przełącznik.

## Otwieranie ustawień

1. Otwórz **Ustawienia → Przetwarzanie dokumentów → Typy dokumentów**.
2. Na karcie typu dokumentu, który chcesz skonfigurować, wybierz **ikonę koła zębatego**, aby otworzyć **Więcej ustawień**.
3. Rozwiń **Wykrywanie duplikatów**.

<figure><img src="../../../../../.gitbook/assets/dbdc665-duplicate-settings-off-pl-20261011.png" alt="Ustawienia faktury z otwartą sekcją Wykrywanie duplikatów i wyłączonymi przełącznikami wykrywania"><figcaption><p>Ustawienia faktury pokazują cztery osobne przełączniki. Selektory pól i interwału pojawiają się po włączeniu wykrywania.</p></figcaption></figure>

## Wybieranie kryteriów duplikatu

1. Włącz **Wykrywanie duplikatów dokumentów**. Pojawią się selektory **Pola wykrywania duplikatów** i **Interwał wykrywania duplikatów**.
2. Wybierz pola, które muszą się zgadzać. Dla faktury możesz wybrać **ID dostawcy** i **Numer faktury**. Wybierz pola, które identyfikują ten sam dokument w Twoim procesie. Zbyt mało pól (na przykład tylko **ID dostawcy**) powoduje oznaczanie wielu prawdziwych dokumentów jako duplikatów; zbyt wiele pól (na przykład z datą) sprawia, że prawdziwe duplikaty przechodzą, gdy jedna wartość zostanie odczytana inaczej.
3. Wybierz interwał: **1 miesiąc**, **3 miesiące (zalecane)**, **6 miesięcy** lub **1 rok**. Dłuższy interwał sprawdza szerszy zakres dat i może wydłużać ładowanie.

DocBits od razu zapisuje każdą zmianę. W przypadku faktur menu wyboru pól i interwału są widoczne, gdy włączona jest co najmniej jedna z opcji „Wykrywanie duplikatów dokumentów” i „Wykrywanie duplikatów faktur”. Menu znikają dopiero po wyłączeniu obu opcji.

<figure><img src="../../../../../.gitbook/assets/dbdc665-duplicate-settings-on-pl-20261011.png" alt="Wykrywanie duplikatów dokumentów włączone, widoczne selektory pól i interwału"><figcaption><p>Włącz wykrywanie, zanim wybierzesz pola porównania i interwał czasowy.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/duplicate-comparison-fields-0102-pl.png" alt="Lista pól porównania z zaznaczoną opcją Numer faktury oraz dostępnymi opcjami Data dostawy i Data zamówienia" width="350"><figcaption><p>Numer faktury jest już zaznaczony. Dodaj kolejne pole tylko wtedy, gdy jego wartość musi być taka sama w obu dokumentach.</p></figcaption></figure>

<figure><img src="../../../../../.gitbook/assets/dbdc665-duplicate-interval-options-pl-20261011.png" alt="Menu Interwał wykrywania duplikatów z opcjami jeden miesiąc, trzy miesiące, sześć miesięcy i jeden rok"><figcaption><p>Trzy miesiące są w menu oznaczone jako interwał zalecany.</p></figcaption></figure>

## Dodatkowe przełączniki dla faktur

Dla typu dokumentu **Faktura** sekcja oferuje dodatkowo trzy osobne przełączniki, każdy oznaczony jako **Zalecane**. Nie są one widoczne dla innych typów dokumentów. Włącz tylko zachowania, których wymaga Twój proces obsługi faktur.

| Przełącznik | Co się dzieje | Kiedy go używać |
| --- | --- | --- |
| **Wykrywanie duplikatów faktur** | Dla faktur, które są jeszcze w toku (gotowych do walidacji, oczekujących na zatwierdzenie lub oczekujących na eksport), wyszukiwane są powiązane faktury tego samego dostawcy i udostępniane do porównania. | Gdy użytkownicy podczas sprawdzania nowej faktury mają widzieć wcześniejsze faktury tego samego dostawcy. |
| **Blokuj eksport duplikatów dokumentów** | Dokument oznaczony jako duplikat nie może zostać wyeksportowany. Blokowany jest tylko późniejszy dokument, nie wcześniejszy. Eksport kończy się komunikatem, że dokument jest oznaczony jako duplikat, a ustawienia organizacji nie zezwalają na eksport duplikatów. | Gdy podwójne zaksięgowanie w ERP byłoby kosztowne. Użytkownicy muszą wtedy rozstrzygnąć duplikat (na przykład zarchiwizować go) przed eksportem, więc błędnie oznaczony dokument jest wstrzymany, dopóki ktoś nie podejmie decyzji. |
| **Zignoruj linię wolną od podatku** (domyślnie włączone) | Linie faktury wolne od podatku są pomijane podczas tworzenia linii podatkowych do eksportu. | Gdy Twój ERP oczekuje linii podatkowych tylko dla kwot opodatkowanych. Sprawdź testowy eksport, ponieważ brakująca linia podatkowa zmienia to, co jest księgowane. |

## Sprawdzanie oznaczonego dokumentu

Gdy DocBits znajdzie dopasowanie, wiersz dokumentu na **Pulpicie** pokazuje ikonę duplikatu. Wybierz ikonę, aby porównać pasujące rekordy w panelu bocznym. Ikona pojawia się tylko wtedy, gdy istnieje dopasowanie.

Gdy otworzysz oznaczony dokument, ostrzeżenie o duplikacie oferuje przyciski **View Duplicate** (pokaż duplikat), **Proceed Anyway** (kontynuuj mimo to) oraz — jeśli dokument nie został jeszcze zarchiwizowany — **Archive** (archiwizuj). Przejrzyj pasujące rekordy, zanim wybierzesz działanie. Listę dokumentów opisuje [przewodnik po Pulpicie](../../dashboard/README.md).
