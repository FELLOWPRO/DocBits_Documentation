# Korzystanie z panelu

<!-- touchless-admin-video-v2-20261104:start -->
**Rozdział filmu (wersja do oceny):** [Wybór i znacznik czasu danych](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/touchless-intelligence-preview-admin/v2/pl.html#chapter=01).
<!-- touchless-admin-video-v2-20261104:end -->

### Filtry

| Filtr                             | Co robi                                                                                                                                                                                                                        |
| --------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| **7D / 30D / 90D**                | Okres dla kluczowych wskaźników i kolejki. Domyślnie 30 dni                                                                                                                                                                    |
| **Document Type**                 | Zawęża wskaźniki Touchless i powiązaną analizę do jednego typu, na przykład INVOICE. Wyuczone propozycje reguł mają obecnie własny wybór; patrz poniżej                                                                        |
| **Segment field / Segment value** | Tylko jeśli Twoja organizacja prowadzi kilka procesów przez jeden typ dokumentu (na przykład zamówienia bezpośrednie, pośrednie i EAM w polu `order_type`). Wybierz pole, aby zobaczyć podział, wybierz wartość, aby zawęzić wszystko do niej |
| **Document ID**                   | Otwiera **Document Trace** dla jednego dokumentu                                                                                                                                                                               |

Wybrana u góry w DocBits **podorganizacja** zawęża kluczowe wskaźniki i kolejkę dostawców. Klastry problemów i analiza AI zawsze obejmują całą organizację.

Raport obejmuje dokumenty, które DocBits zarejestrował od włączenia Touchless Intelligence. Aby uwzględnić starsze dokumenty, zobacz [Uwzględnienie wcześniejszych dokumentów](touchless-earlier-documents.md).

### Typ dokumentu u góry a wyuczone propozycje reguł

Górny selektor i typ dokumentu w **Learned rule proposals** są w obecnie sprawdzanej implementacji niezależne. Sekcja ładuje własne dostępne typy i początkowo wybiera pierwszy wpis. Wybranie **ORDER_CONFIRMATION** u góry może więc pozostawić **INVOICE** wybrany poniżej. Te propozycje dotyczą faktur, a nie wybranych do wskaźników potwierdzeń zamówień.

Przed zastosowaniem reguły sprawdź typ pokazany wewnątrz tej sekcji. Jeśli nie ma tam pasującego typu, propozycje dla niego nie zostały ustalone. Sekcja używa też własnej podstawy danych, na przykład poprawionych dokumentów z ostatnich 60 dni, a nie automatycznie przejmuje okresu z nagłówka. Opisuje to obecne, rozdzielne elementy sterowania; nie twierdzi, że synchronizacja została wdrożona.

### Pięć kluczowych wskaźników

<figure><img src="../../../.gitbook/assets/touchless-outcome-cards-pl-20261126.png" alt="Cztery karty wyników Czysta bezdotykowa, Tylko zatwierdzenie, Interwencja ręczna i Wyjątki procesu pokazują duży udział procentowy, a poniżej liczbę dokumentów. Zakres diagnostyki jest piątą kartą."><figcaption><p>Cztery karty wyników i Zakres diagnostyki. Ten 30-dniowy raport testowy zawiera 54 wyjątki procesu i nie zawiera dokumentów w pozostałych kategoriach wyników.</p></figcaption></figure>

Pierwsze cztery karty to **oddzielne kategorie wyników**. Na każdej karcie duża wartość przedstawia udział tej kategorii we wszystkich zliczonych dokumentach, a mniejszy wiersz liczbę dokumentów. Cztery udziały dają łącznie 100%; nie należy dodawać do nich osobnego współczynnika łączonego.

| Karta | Co zlicza | Dodatkowe informacje |
| --- | --- | --- |
| **Czysta bezdotykowa** | Dokumenty zakończone bez interwencji ręcznej lub oddzielnego zatwierdzenia | Różnica w punktach procentowych względem celu touchless |
| **Tylko zatwierdzenie** | Dokumenty wymagające zatwierdzenia, ale żadnej innej korekty ręcznej | Tylko własny udział i liczba tej kategorii |
| **Interwencja ręczna** | Dokumenty wymagające korekty ręcznej lub innej interakcji użytkownika | Własny udział i liczba |
| **Wyjątki procesu** | Dokumenty, których nie można było zakończyć z powodu wyjątku przetwarzania lub integracji | Własny udział i liczba |
| **Zakres diagnostyki** | W ilu zablokowanych dokumentach znana jest **pierwsza przyczyna** blokady | Liczba dokumentów bez znanej przyczyny |

Osobne pole **Współczynnik touchless · Czysta bezdotykowa + Tylko zatwierdzenie** pod kartami łączy dwie pierwsze kategorie. Na przykład 60 dokumentów czystych bezdotykowych plus 15 dokumentów tylko z zatwierdzeniem spośród 100 daje **współczynnik touchless 75%**. Karta Tylko zatwierdzenie nadal pokazuje **15%**, a nie 75%.

* Karta pokazuje myślnik (—) zamiast **0%**, gdy nie ma nic do zmierzenia. Myślnik oznacza „brak danych”, a nie „zero”.
* **Zakres diagnostyki** = dokumenty ze znaną przyczyną blokady ÷ wszystkie zablokowane dokumenty. Przykład: 50 zablokowanych dokumentów, 10 z nieznaną przyczyną → 40 ÷ 50 = **80%**. Niska wartość oznacza, że nie rozumiemy jeszcze, dlaczego dokumenty się zatrzymują. Popraw ją przed usuwaniem poszczególnych przyczyn.
* **Kliknij kartę**, aby otworzyć listę dokumentów odpowiadających danej liczbie w nowej karcie. Karty z 0 dokumentami nie są klikalne. Zakres diagnostyki otwiera dokumenty bez znanej przyczyny.

### Współczynnik bezdotykowy w czasie

<figure><img src="../../../.gitbook/assets/touchless-report-trend-pl-20261104.png" alt="Trend raportu z wartościami Czysta bezdotykowa, łącznym Współczynnikiem touchless i przerywaną linią celu."><figcaption><p>Czysta bezdotykowa i łączny Współczynnik touchless w czasie. Przerywana linia oznacza cel.</p></figcaption></figure>

Wykres pokazuje **Czystą bezdotykową**, łączny **Współczynnik touchless** i **linię celu**. Współczynnik łączony obejmuje Czystą bezdotykową i Tylko zatwierdzenie, dlatego jest równy lub wyższy od współczynnika czystego bezdotykowego; nie dodawaj tych dwóch wartości. Każdy punkt ma własną liczbę kwalifikujących się zakończonych dokumentów, więc współczynnik dzienny nie jest automatycznie współczynnikiem całego okresu. Krótkie okresy pokazują punkty dzienne, a długie tygodniowe. Punkty oparte na niekompletnych najnowszych danych są oznaczone jako **Tymczasowy**.

**Przykład.** Po włączeniu automatycznego dopasowywania zamówień 1 października współczynnik czysty bezdotykowy rośnie w ciągu dwóch tygodni z 55% do 68%. Wykres pokazuje dzień zmiany krzywej, co pozwala zbadać ten moment. Samo powiązanie przed/po nie dowodzi, że to ustawienie spowodowało poprawę. Porównaj typ dokumentu, strukturę dostawców i inne zmiany.

### Gdzie touchless jest tracone najpierw

<figure><img src="../../../.gitbook/assets/touchless-blocking-stages-pl.png" alt="Wykres słupkowy zablokowanych dokumentów według pierwszego etapu i przyczyny blokady"><figcaption><p>Dokumenty zablokowane według etapu i przyczyny, na których zatrzymały się najpierw. Tutaj <strong>Field validation: Required field missing</strong> dotyczy największej liczby dokumentów (58), następnie <strong>Export mapping failed</strong> (46) i <strong>PO item mismatch</strong> (27). Przykładowa organizacja z danymi demonstracyjnymi; nazwy dostawców są fikcyjne.</p></figcaption></figure>

Wykres słupkowy **Zablokowanych dokumentów** według etapu procesu: **pierwszego** etapu, który zatrzymał dokument.

**Przykład.** Słupki: Supplier Identification 12, Field Validation 41, PO Line Match 7. Największy słupek wskazuje, że najpierw należy sprawdzić **Field Validation**. Brak wyodrębnionej wartości jest możliwą przyczyną; przed jej potwierdzeniem porównaj oryginalną fakturę, reguły pól i dostępne dane źródłowe.

#### Dlaczego dokumenty nie są bezdotykowe (kanał wydań Nova)

Organizacje w kanale wydań **Nova** widzą odpowiedź na to pytanie w rozwijanej liście zamiast wykresu słupkowego. Panel nosi nazwę **Dlaczego dokumenty nie są bezdotykowe** i znajduje się obok **Współczynnik bezdotykowy w czasie**.

<figure><img src="../../../.gitbook/assets/touchless-why-reasons-pl-20261126.png" alt="Rozwinięty obszar Walidacja z 32 dokumentami i przyczyną Nieudana walidacja faktury elektronicznej. Akcja Dokumenty otwiera odpowiedni panel boczny."><figcaption><p>Rozwiń obszar, aby zobaczyć jego przyczyny i otworzyć dokumenty odpowiadające przyczynie. Raport testowy zawiera również obszar Eksport i konfiguracja z 22 dokumentami.</p></figcaption></figure>

* Nagłówek podaje liczbę dokumentów objętych listą. Każdy wiersz to obszar pierwszej blokady z udziałem procentowym, liczbą dokumentów i paskiem. Wiersze są posortowane od największego.
* Kliknij wiersz, aby otworzyć jego przyczyny. Jednocześnie otwarty jest tylko jeden obszar; kliknij go ponownie, aby zamknąć. Pokazywanych jest pierwszych **pięć** przyczyn; wybierz **+N więcej**, aby zobaczyć pozostałe. Zamknięcie obszaru ponownie ogranicza listę do pięciu.
* **Poprawione bez blokady** to osobny obszar dokumentów poprawionych przez użytkownika, mimo że raport nie wykrył technicznej pierwszej blokady. Służy do badania możliwości poprawy procesów użytkowników i szkoleń, a nie szukania nieudanego etapu przetwarzania.
* Lista pochodzi z tych samych danych raportu co kluczowe wskaźniki. Przeglądarka nie przelicza liczb, więc suma w nagłówku i wiersze są zgodne.
* Jeśli instalacja nie przesyła jeszcze tych danych, panel to komunikuje zamiast pokazywać **0**. Pusta lista z komunikatem „nic nie zarejestrowano” oznacza, że w tym okresie nie utracono dokumentów; są to różne stany i pierwszego nie należy odczytywać jako dobrej wiadomości.

##### Dokumenty odpowiadające przyczynie

Wybierz **Dokumenty** przy przyczynie, aby otworzyć panel boczny bez opuszczania raportu. Nagłówek pokazuje przyczynę, obszar, okres i typ dokumentu.

<figure><img src="../../../.gitbook/assets/touchless-reason-documents-pl-20261126.png" alt="Panel boczny dokumentów przyczyny z wyszukiwaniem, opcją Otwórz na liście dokumentów, szczegółami dokumentów i podziałem na strony."><figcaption><p>Panel dokumentów przyczyny pokazuje 25 dokumentów na stronę. W tym przykładzie testowym Nieudana walidacja faktury elektronicznej ma 32 pasujące dokumenty.</p></figcaption></figure>

* **Wyszukuj** według dostawcy, nazwy pliku lub numeru dokumentu. Wyczyść wyszukiwanie, aby wrócić do wszystkich dokumentów przyczyny; komunikat o braku dopasowań nie oznacza, że przyczyna nie ma dokumentów.
* Tabela pokazuje **dokument, dostawcę, datę otrzymania, wynik, pierwszy zablokowany etap i krótki opis**. Wybierz wiersz lub nazwę dokumentu, aby otworzyć **Ślad dokumentu**. **Wstecz** ze śladu wraca do tej samej przyczyny, wyszukiwania i strony.
* Użyj **Poprzedni** i **Dalej**, aby przechodzić między stronami po **25 dokumentów**. Stopka pokazuje widoczny zakres, sumę i bieżącą stronę.
* **Otwórz na liście dokumentów** otwiera pełną listę w nowej karcie z zastosowanymi filtrami przyczyny, okresu raportu i typu dokumentu. Raport i panel boczny pozostają otwarte w pierwotnej karcie.
* Jeśli ładowanie nie powiedzie się, użyj **Spróbuj ponownie**. Pusty wynik i błąd ładowania to różne stany.

Kanał wydań **Vesta** zachowuje opisany powyżej wykres słupkowy. Jeśli strona pokazuje słupki, korzystasz z Vesty; jeśli rozwijaną listę, z Novy. Oba odpowiadają na to samo pytanie, więc pozostała część strony obowiązuje w obu przypadkach.

### Utknęło w potoku

**Utknęło w potoku** to powód, który spotkasz wśród pierwszych blokad. DocBits używa go, gdy dokument nie osiągnął stanu końcowego po **siedmiu dniach**. Taki dokument liczy się wtedy jako **wyjątek procesu**. Bez tej reguły niedokończony dokument pozostawałby **w toku** w nieskończoność i po cichu poprawiałby wskaźnik.

Odczytuj ten powód jako stwierdzenie o **procesie**, a nie o dostawcy: potok nie zakończył dokumentu.

* **Najczęściej musi zadziałać człowiek.** Dokument czekający w kolejce na osobę, na przykład *gotowy do walidacji*, *gotowy do przeglądu*, *zwalidowany, oczekuje na zatwierdzenie*, *oczekuje na drugie zatwierdzenie* lub *wstrzymany*, trafia do tego powodu po siedmiu dniach. Najpierw sprawdź kolejkę.
* **Oczekiwanie na ERP.** Dokument, który został wyeksportowany, ale nadal czeka na potwierdzenie z ERP, może po siedmiu dniach trafić do tego powodu również.
* **Zakończony dokument nie jest utknięty.** Dokument, który się zakończył lub został wyeksportowany bez dalszego oczekiwania, nigdy nie jest zgłaszany z tym powodem.

**Przykład.** Wykres słupkowy lub lista pokazuje **Utknęło w potoku** z 30 dokumentami. Otwórz **Dokumenty** dla tego powodu i posortuj według daty otrzymania. Jeśli większość czeka na zatwierdzenie, skróć ścieżkę zatwierdzania lub dodaj osobę zatwierdzającą. Nie zaczynaj od dostawcy.

### Możliwości u dostawców

<figure><img src="../../../.gitbook/assets/touchless-supplier-queue-pl.png" alt="Tabela Supplier opportunities z wolumenem, Pure Rate, Lost Documents, Root Cause, Recoverable, Expected Lift, Confidence i Status"><figcaption><p>Kolejka dostawców (skrócona do pierwszych czterech wierszy). Pierwszy dostawca ma 106 dokumentów, Pure Rate 38.7 % i 65 dokumentów możliwych do odzyskania, więc jego naprawa jest warta <strong>+21 pp</strong>. Przykładowa organizacja z danymi demonstracyjnymi; nazwy dostawców są fikcyjne.</p></figcaption></figure>

Kolejka odpowiada na pytanie **"Którego dostawcę naprawić najpierw?"**. Jest posortowana według dokumentów **Recoverable**, od największej liczby, po 25 wierszy na stronę.

| Kolumna                        | Znaczenie                                                                                                                                                 |
| ------------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Supplier Number / Supplier** | Dostawca. Dokumenty bez rozpoznanego dostawcy pojawiają się jako **No supplier identified (n documents)**                                                |
| **Volume**                     | Kwalifikujące się dokumenty dostawcy w okresie                                                                                                            |
| **Pure Rate**                  | Udział dokumentów czystego touchless. Zielony, jeśli na poziomie celu lub powyżej, czerwony, jeśli poniżej                                                |
| **Lost Documents**             | Dokumenty, które zakończyły się jako AP Assisted albo jako wyjątek procesu. Nie zawsze chodzi o człowieka: odrzucenie przez ERP lub dokument, który utknął na siedem dni, też się liczy |
| **Root Cause**                 | Kto odpowiada za naprawę: Configuration, ERP integration, Export, Extraction, Master data, Measurement, PO matching, User process, Validation lub Unknown  |
| **Recoverable**                | Utracone dokumenty, których przyczynę DocBits może naprawić: konfiguracja, dane podstawowe lub szablon dostawcy                                            |
| **Expected Lift**              | O ile **punktów procentowych** wzrósłby wskaźnik Twojej organizacji, gdyby każdy dokument tego dostawcy możliwy do odzyskania przeszedł touchless (**+x pp**) |
| **Confidence**                 | **High**, **Medium** lub **Low**: jak pewna jest diagnoza                                                                                                 |
| **Status**                     | New, Open, Investigating, In progress, Confirmed, Resolved, Dismissed. Dostawca ze zbyt małą liczbą dokumentów pokazuje **NEEDS\_DIAGNOSIS**              |

**Przykład.** Twoja organizacja ma w okresie 1,000 kwalifikujących się dokumentów. Dostawca A ma 40 dokumentów możliwych do odzyskania, dostawca B ma 90 utraconych dokumentów, ale tylko 10 możliwych do odzyskania (jego problem leży po jego stronie).

* Dostawca A: 40 ÷ 1,000 = **+4.0 pp oczekiwanego wzrostu**
* Dostawca B: 10 ÷ 1,000 = **+1.0 pp**, chociaż B ma więcej utraconych dokumentów

Kolejka stawia A przed B, ponieważ **oczekiwany wzrost** jest mierzony względem całej Twojej organizacji, a nie względem dostawcy. Dostawca z czterema złymi dokumentami nie może wyprzedzić dostawcy z czterystoma.

Użyj pola wyszukiwania ("Search supplier number or name"), aby znaleźć dostawcę. Kliknij wiersz, aby otworzyć **Supplier Diagnosis**.

### Widok dostawcy lub widok grup

Domyślnie kolejka ma jeden wiersz na dostawcę. Przełącznik **Supplier | Group** obok pola wyszukiwania to zmienia:

* **Supplier** wyświetla każdy klucz dostawcy tak, jak występuje na dokumentach. To ustawienie domyślne, działające jak kolejka przed powstaniem grafu.
* **Group** zwija klucze dostawców połączone przez DocBits w jeden wiersz. Wiersz grupowy podaje scalone nazwy w kolumnie **Members** i pokazuje je wszystkie w podpowiedzi.

Wiersz grupowy nie otwiera **Supplier Diagnosis**, ponieważ diagnoza działa na pojedynczym kluczu dostawcy. Wróć do **Supplier** i kliknij wybranego dostawcę. Dopóki DocBits nie zbuduje grafu dla Twojej organizacji, widok grup zwraca te same wiersze co widok dostawców, bez błędu.

### Porównaj dostawców

<figure><img src="../../../.gitbook/assets/touchless-compare-suppliers-pl.png" alt="Strona Compare suppliers z trzema dostawcami obok siebie i wykresem słupkowym ich wyników"><figcaption><p>Trzej dostawcy obok siebie: Pure Rate, Lost Documents i Recoverable, Root Cause, Expected Lift oraz wykres słupkowy wyników. Każde <strong>Open</strong> prowadzi do Supplier Diagnosis. Przykładowa organizacja z danymi demonstracyjnymi; nazwy dostawców są fikcyjne.</p></figcaption></figure>

Kliknij **Compare suppliers**, zaznacz **od dwóch do pięciu** dostawców (każdy jest wymieniony z liczbą zablokowanych dokumentów) i kliknij **Compare**.

Porównanie pokazuje dostawców obok siebie: **Pure rate**, **Lost documents**, **Recoverable**, **Root cause**, **Expected lift**, wykres słupkowy wyników oraz link do **Supplier Diagnosis** każdego z nich.

**Przykład.** Dostawcy A i B wysyłają ten sam układ faktury. B ma Pure Rate 80 %, A tylko 35 %. Diagnoza A sugeruje "Master data". Przed potwierdzeniem tej przyczyny porównaj oryginalne faktury, odczytane wartości i zaimportowane rekordy dostawców. Sama różnica wskaźników nie dowodzi, że układ jest poprawny ani że dane podstawowe A są niekompletne.

### Analiza z AI

Przycisk **Analyse n clusters with AI** analizuje klastry problemów o największym potencjale touchless (każdy z co najmniej minimalną liczbą dokumentów). Trwa to około 13 sekund na klaster i obejmuje **całą organizację**. Uruchomić go mogą tylko administratorzy.

W trakcie działania przy każdym klastrze widzisz **Queued**, **Running**, **Done**, **Already analysed** lub **Error**, z linkiem **Open cluster**. Jeśli AI jest wyłączone lub nieskonfigurowane w środowisku, przycisk jest nieaktywny wraz z powodem, a **wszystko inne na stronie nadal działa**.

## Ontology: jak DocBits grupuje dostawców

Obszar ma dwie karty: **Report** zawiera opisany powyżej panel, **Ontology** pokazuje graf dostawców używany przez widok grup w kolejce. Karta jest tylko do odczytu. Nie zmienia żadnego ustawienia ani dokumentu.

DocBits wyprowadza graf raz na noc z dokumentów przetworzonych przez Twoją organizację. Węzeł dostawcy nosi nazwę taką, jak wydrukowano ją na dokumencie; krawędź łączy nazwy, które DocBits odczytuje jako tę samą firmę, na przykład dlatego że pisownia różni się tylko nieznacznie albo że obie mają ten sam numer identyfikacji podatkowej. Obok tytułu widzisz wersję grafu i czas jego obliczenia. **Reload** ponownie pobiera bieżący graf.

Karta ma trzy części:

| Część | Zawartość |
| --- | --- |
| **Your suppliers, grouped** | Grupy i liczba pisowni w każdej z nich. Grupa z jedną pisownią też jest wymieniona. |
| **How it all connects** | Graf: dostawcy i grupy dostawców, obszary tematyczne, na których faktury utykają, konkretne przyczyny oraz pola, które ludzie muszą najczęściej poprawiać. |
| **Explanation** | Szczegóły wybranego węzła: **What this is based on** wymienia dowody, **Also written as** wymienia inne pisownie, które DocBits widział, a **fixed by DocBits** (z ikoną kłódki) oznacza węzeł utrzymywany przez samego DocBits, a nie przez Twoją organizację. |

Typy węzłów opisano na karcie prostym językiem: nazwa dostawcy to nazwa dokładnie taka, jak występuje na dokumentach, obszar tematyczny to miejsce, w którym faktury zwykle utykają i wymagają osoby, przyczyna to konkretna przyczyna nieudanego automatycznego przebiegu, a pole to pole dokumentu, które ludzie często muszą poprawić lub uzupełnić.

Pusty graf to normalny stan. Pokazuje **DocBits is still learning** z informacją, że przegląd jest budowany każdej nocy i pojawia się po następnym przebiegu. Tak wygląda młoda organizacja albo pominięty przebieg nocny; to nie błąd.

Graf działa także bez myszy: Tab przechodzi do grupy lub węzła, Enter lub Space wybiera go i wypełnia **Explanation**.

## Praca z Touchless Intelligence: rutyna

1. **Co tydzień**: otwórz kartę i sprawdź **wskaźnik** oraz **trend** względem celu.
2. Spójrz na **Diagnosis coverage**. Poniżej około 80 % najpierw dowiedz się, dlaczego dokumenty się zatrzymują.
3. Przeczytaj **Where touchless is lost first** (Vesta) lub **Why documents are not touchless** (Nova) i wybierz największy etap lub obszar.
4. Otwórz **Możliwości u dostawców**. Posortuj według **Expected lift** i weź pierwszego dostawcę ze statusem **RECOVERABLE**.
5. Przeczytaj **klastry problemów**, sprawdź **Missing evidence**, a następnie wykonaj **What to change**.
6. Usuń jedną potwierdzoną przyczynę. Dla obsługiwanej propozycji DocBits użyj podglądu i historii zmian. Korektę w Infor udokumentuj i zaimportuj osobno; nie tworzy ona automatycznie wpisu o zmianie ustawień DocBits.
7. Po dwóch tygodniach sprawdź wynik **przed/po**.

## Kto może to zobaczyć

* Karta jest częścią Analytics Dashboard. Twój administrator włącza ją dla organizacji. Jeśli karty brakuje, zapytaj administratora.
* **Administratorzy organizacji** widzą ją zawsze.
* Inni użytkownicy widzą ją, gdy administrator przyznał ich roli kartę **Analytics dashboard** (**Settings → Roles**). Bez nadania dostęp mają tylko administratorzy.
* Niektóre działania są tylko dla administratorów: **AI analysis**, **applying and undoing a change**, **learned rule proposals** oraz **Consulting report**.

Jeśli nie masz uprawnień, strona pokazuje _Action not allowed, please contact the administrator_.

## Powiązane strony

* [Touchless Intelligence](./)
* [Wskaźniki i obliczenia](touchless-metrics.md)
* [Przykłady: cena i ilość](touchless-examples.md)
* [Diagnoza dostawcy i klastry problemów](touchless-supplier-diagnosis.md)
* [Diagnoza dopasowania PO](touchless-po-matching-diagnosis.md)
* [Ślad dokumentu](touchless-document-trace.md)
* [Propozycje zmian i raporty](touchless-change-proposals.md)
* [Wyjaśnianie i poprawa Touchless przez MCP](touchless-mcp.md)

<!-- Documentation review 2026-11-04: extraction quality vs process outcomes; KPI and terminal-outcome definitions checked against DocBits_API c51f350c728acb8ac964098d15f7b006bce273f4, module/automation_intelligence/kpi.py and bucket.py. Existing native screenshots retained and checked separately from illustrative examples. -->
<!-- Completion review 2026-11-04: owned synthetic PO examples, MCP schema/read evidence, human-action classification, KPI labels and screenshot proof limits. -->
