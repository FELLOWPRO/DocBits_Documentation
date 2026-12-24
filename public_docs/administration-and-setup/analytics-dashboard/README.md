# Panel Analityczny

## Przegląd

Panel Analityczny pokazuje, ile czasu dokumenty spędzają na każdym etapie od importu do eksportu. Możesz identyfikować wąskie gardła, porównywać organizacje, typy dokumentów i dostawców oraz porównywać swoje wyniki z DocBits Global Average.

Każdy dokument przechodzi przez wyraźne etapy:

**New** (zaimportowany) → **Running** (przetwarzanie) → **Ready for Validation** (oczekuje na przegląd użytkownika) → **Pending Approval** (oczekuje na zatwierdzenie) → **Export** (zakończony i wyeksportowany)

Na każdym etapie upływa czas — Panel Analityczny pokazuje dokładnie **ile** i **gdzie** skupić swoje usprawnienia.

### Dwa typy wąskich gardeł

Panel pomaga rozróżnić między:

* **Wąskie gardła systemowe** — jak długo DocBits jest zajęty automatycznym przetwarzaniem (OCR i ekstrakcja tekstu, klasyfikacja dokumentów, ekstrakcja pól, walidacja automatyczna). Można je optymalizować poprzez konfigurację i zasoby systemowe.
* **Wąskie gardła użytkownika** — czas spędzony na oczekiwaniu na ręczną walidację i zatwierdzenie (czas oczekiwania w kolejce, ręczna korekta danych, przegląd i walidacja, Workflow zatwierdzania). Można je optymalizować poprzez Workflow i alokację zasobów.

## Jak aktywować

Panel Analityczny jest sterowany ustawieniem modułu. Po włączeniu w lewym pasku bocznym pojawia się pozycja **Analytics Dashboard**.

1. Przejdź do **Settings → Document Processing → Module → Dashboard and Analytics**.
2. Włącz opcję **Analytics Dashboard**.

<mark style="color:red;">**Notatka**</mark>: Panel Analityczny wymaga **AI Dashboard Subscription**.

<mark style="color:red;">**Notatka**</mark>: Dostęp do Panelu Analitycznego jest ograniczony do użytkowników z uprawnieniami **administrator**.

## Typy przepływu

Wybierz właściwą perspektywę dla swojej analizy. Każdy typ przepływu daje inną perspektywę na te same dane.

| Typ przepływu        | Cel                                            | Kluczowe pytanie                                                    |
| -------------------- | ---------------------------------------------- | ------------------------------------------------------------------- |
| **Status**           | Śledzenie cyklu życia dokumentu od importu do eksportu | _"Jaki jest łączny czas moich dokumentów od importu do eksportu?"_ |
| **Processing**       | Analiza wydajności modułów technicznych        | _"Które kroki przetwarzania są wąskimi gardłami?"_                   |
| **User Interaction** | Punkty kontaktu z człowiekiem i czasy oczekiwania | _"Jak długo dokumenty oczekują na użytkowników?"_                |

Użyj przełącznika **Flow Type** u góry dashboardu, aby przełączać się między perspektywami.

<figure><img src="../../.gitbook/assets/s150-analytics_dashboard_flow_types-pl.png" alt="Widoki przetwarzania, interakcji użytkownika i statusów analizy."><figcaption><p>Widoki przetwarzania, interakcji użytkownika i statusów analizy.</p></figcaption></figure>

### Przepływ Status

Śledzi ścieżkę dokumentu od **New** do **Exported** — przydatne do analizy całego cyklu życia.

<figure><img src="../../.gitbook/assets/s150-analytics_dashboard_status_flow-pl.png" alt="Widok statusów analizy."><figcaption><p>Widok statusów analizy.</p></figcaption></figure>

### Przepływ Processing

Analizuje wydajność wszystkich **technicznych modułów przetwarzania** (OCR, klasyfikacja, ekstrakcja, walidacja) — przydatne do identyfikacji wąskich gardeł po stronie systemu.

<figure><img src="../../.gitbook/assets/s150-analytics_dashboard_flow_types-pl.png" alt="Widok przetwarzania z zagregowanymi krokami przepływu."><figcaption><p>Widok przetwarzania z zagregowanymi krokami przepływu.</p></figcaption></figure>

### Przepływ User Interaction

Skupia się na **punktach kontaktu z człowiekiem** — czas oczekiwania w kolejce, ręczna walidacja, przegląd i zatwierdzanie — przydatne do identyfikacji wąskich gardeł Workflow i obsady.

<figure><img src="../../.gitbook/assets/s150-analytics_dashboard_user_interaction_flow-pl.png" alt="Widok interakcji użytkownika bez danych dla wybranych filtrów."><figcaption><p>Widok interakcji użytkownika bez danych dla wybranych filtrów.</p></figcaption></figure>

## Opcje filtrów

Możesz łączyć wiele filtrów. Wykresy, karty i tabele aktualizują się w czasie rzeczywistym na podstawie aktywnych filtrów.

### Wyszukiwanie

Natychmiast zlokalizuj dowolny dokument według **nazwy** lub **unikalnego identyfikatora**.

<figure><img src="../../.gitbook/assets/s150-analytics_dashboard_filter_search-pl.png" alt="Analiza przefiltrowana według terminu Validation."><figcaption><p>Analiza przefiltrowana według terminu Validation.</p></figcaption></figure>

### Flow Steps

Wybierz konkretne kroki, aby zawęzić swoją analizę. Włączanie i wyłączanie kroków przelicza również metryki czasowe na pozostałych komponentach dashboardu.

<figure><img src="../../.gitbook/assets/s150-analytics_dashboard_filter_flow_steps-pl.png" alt="Filtr kroków przepływu nad panelem analitycznym."><figcaption><p>Filtr kroków przepływu nad panelem analitycznym.</p></figcaption></figure>

### Sub-Organization, Document Type, Supplier, Group

Porównaj wydajność między:

* **Sub-Organizations** — różne jednostki biznesowe lub najemcy
* **Document Types** — faktury, zamówienia zakupu, dowody dostawy itp.
* **Suppliers** — aby zidentyfikować, którzy dostawcy powodują najdłuższe czasy przetwarzania
* **Groups** — aby porównać wydajność między przypisanymi grupami użytkowników (dostępne dla typów przepływu **Status** i **User Interaction**)

<figure><img src="../../.gitbook/assets/s150-analytics_dashboard_filter_dimensions-pl.png" alt="Filtry analityczne dla kroków przepływu, sub-organizacji, typu dokumentu i dostawcy."><figcaption><p>Filtry analityczne dla kroków przepływu, sub-organizacji, typu dokumentu i dostawcy.</p></figcaption></figure>

<mark style="color:red;">**Notatka**</mark>: Filtr **Group** dotyczy tylko dokumentów, które są **przypisane bezpośrednio do grupy**. Dokumenty przypisane do pojedynczego użytkownika — nawet jeśli ten użytkownik jest członkiem grupy — **nie są** uwzględniane w wynikach filtra grupy.

### Only Exported Documents

Domyślnie włączone — w metrykach dashboardu uwzględniane są tylko dokumenty, które zakończyły eksport.

<mark style="color:red;">**Notatka**</mark>: Wyłączenie tej opcji może skutkować niedokładnymi wartościami średnimi, ponieważ w obliczeniach uwzględniane są również dokumenty, które nie zostały jeszcze zakończone.

<figure><img src="../../.gitbook/assets/s150-analytics_dashboard_only_exported_toggle-pl.png" alt="Przełącznik tylko eksportowanych dokumentów w analizie."><figcaption><p>Przełącznik tylko eksportowanych dokumentów w analizie.</p></figcaption></figure>

### Zakres czasu

Analizuj dowolny okres od **7 dni** do **pełnego roku** lub ustaw **niestandardowy zakres** za pomocą selektora dat.

<figure><img src="../../.gitbook/assets/s150-analytics_dashboard_filter_time_range-pl.png" alt="Niestandardowy zakres czasu w angielskim pasku filtrów analitycznych."><figcaption><p>Niestandardowy zakres czasu w angielskim pasku filtrów analitycznych.</p></figcaption></figure>

## Karty Flow Steps

Każda karta reprezentuje krok przepływu na podstawie wybranego **Flow Type**. Karty dostosowują się do Twojego wyboru — pokazując etapy cyklu życia dla _Status_, moduły przetwarzania dla _Processing_ lub punkty kontaktu z użytkownikiem dla _User Interaction_.

Każda karta wyświetla:

* Czasy **Min, Avg, Max** dla kroku
* Porównanie między **Twoim Avg Time** a **DocBits Global Average** (gdy przełącznik porównania jest włączony)
* Okrąg wyboru, aby **uwzględnić lub wykluczyć** krok z zagregowanych obliczeń czasowych używanych przez Average Time Chart, Time Trend Chart i Data Table

Przełącznik **Select All** w nagłówku pozwala uwzględnić lub wykluczyć wszystkie kroki jednocześnie.

<figure><img src="../../.gitbook/assets/s150-analytics_dashboard_flow_steps_card-pl.png" alt="Karty kroków przepływu z zagregowanymi czasami przetwarzania."><figcaption><p>Karty kroków przepływu z zagregowanymi czasami przetwarzania.</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/analytics_dashboard_step_toggle.png" alt="Przełącz kroki włącz/wyłącz"><figcaption></figcaption></figure>

### Compare with Global Average

Przełącznik **Compare with Global Average** kontroluje, czy DocBits Global Average jest wyświetlana na kartach i na wykresie. Po włączeniu średni czas na każdej karcie jest oznaczony kolorem:

* **Green** — Twój Avg Time jest równy lub niższy od Global Average
* **Orange** — Twój Avg Time jest do **+25%** powyżej Global Average
* **Red** — Twój Avg Time jest **+25%** lub więcej powyżej Global Average

<figure><img src="../../.gitbook/assets/s150-analytics_dashboard_global_average_comparison-pl.png" alt="Średni czas przetwarzania w porównaniu ze średnią globalną."><figcaption><p>Średni czas przetwarzania w porównaniu ze średnią globalną.</p></figcaption></figure>

## Average Time Chart

Wykres Average Time Chart wizualizuje, jak czas przetwarzania jest rozłożony dla wybranych kroków przepływu. Użyj selektora **Group By**, aby porównać między różnymi wymiarami:

* **Flow Steps** — zobacz, które kroki zużywają najwięcej czasu
* **Sub-Organization** — zidentyfikuj różnice między jednostkami biznesowymi
* **Document Type** — porównaj czasy przetwarzania między typami dokumentów
* **Supplier** — odkryj, którzy dostawcy mają najdłuższe czasy przetwarzania
* **Group** — porównaj między przypisanymi grupami użytkowników (tylko typy przepływu Status i User Interaction)

Gdy **Compare with Global Average** jest włączone, wykres wyświetla również DocBits Global Average do celów porównawczych.

<figure><img src="../../.gitbook/assets/analytics_dashboard_average_time_chart.png" alt="Average Time Chart"><figcaption></figcaption></figure>

## Top Documents

Karta **Top Documents** zawiera listę pojedynczych dokumentów pasujących do aktywnego zestawu filtrów, uszeregowaną według łącznego spędzonego czasu.

* Przełącznik **Sort order** — przełączanie między **malejącą** (najwolniejsze najpierw) i **rosnącą** (najszybsze najpierw).
* Lista rozwijana **Page size** i paginacja — przeglądanie zestawu wyników strona po stronie.
* **Hide / show** dokument za pomocą ikony oka obok niego — ukryte dokumenty są wykluczone ze wszystkich obliczeń czasowych w Dashboardzie.
* **Hide / show all** dokumenty w filtrze za pomocą ikony oka w nagłówku.
* **Kliknij dokument** (nazwa pliku lub pasek postępu), aby skopiować jego Document ID do schowka.

<figure><img src="../../.gitbook/assets/analytics_dashboard_top_documents.png" alt="Top Documents"><figcaption></figcaption></figure>

## Time Trend Chart

Śledź trendy wydajności w czasie i wykrywaj anomalie. Wykres Time Trend Chart pokazuje **Avg Time** aktualnie wybranych kroków przepływu i może być grupowany według:

* **Flow Steps** — jedna linia na wybrany krok
* **Sub-Organization**
* **Document Type**
* **Supplier**
* **Group** (dostępne dla typów przepływu **Status** i **User Interaction**)

Ułatwia to wykrycie nagłego skoku dla konkretnego dostawcy lub stopniowego wzrostu dla konkretnego typu dokumentu, zanim stanie się krytycznym problemem.

<figure><img src="../../.gitbook/assets/analytics_dashboard_time_trend.png" alt="Time Trend Chart"><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/analytics_dashboard_time_trend_grouped.png" alt="Time Trend Chart pogrupowany"><figcaption></figcaption></figure>

## Data Table

Data Table zapewnia pełny dostęp do wszystkich bazowych danych wierszy dla aktywnego zestawu filtrów.

* **Przeciągnij kolumny do panelu Hidden Columns** (po lewej stronie tabeli), aby usunąć je z widoku. Ukryte kolumny są używane do agregacji — czasy **Min / Max / Avg** są dynamicznie przeliczane na podstawie widocznych kolumn. Przeciągnij chip z powrotem do tabeli (lub kliknij ikonę **+**), aby przywrócić kolumnę.
* **Sortuj**, klikając nagłówki kolumn, i **zmień kolejność** kolumn przez przeciąganie i upuszczanie.
* **Download CSV** za pomocą przycisku w nagłówku karty — eksportowane są tylko aktualnie widoczne kolumny.

<figure><img src="../../.gitbook/assets/s150-analytics_dashboard_data_table-pl.png" alt="Tabela danych analitycznych z angielskimi nagłówkami kolumn; wartości dokumentów są ukryte."><figcaption><p>Tabela danych analitycznych z angielskimi nagłówkami kolumn; wartości dokumentów są ukryte.</p></figcaption></figure>

<figure><img src="../../.gitbook/assets/analytics_dashboard_data_table_hide_columns.png" alt="Ukryj kolumny, aby przeliczyć agregacje"><figcaption></figcaption></figure>

<figure><img src="../../.gitbook/assets/analytics_dashboard_data_table_export.png" alt="Eksportuj Data Table jako CSV"><figcaption></figcaption></figure>

## Touchless Intelligence

Karta **Touchless Intelligence** pokazuje, ile dokumentów przechodzi przez DocBits bez niczyjej ingerencji i dlaczego pozostałe się zatrzymują. Zobacz [Touchless Intelligence](touchless-intelligence/).
