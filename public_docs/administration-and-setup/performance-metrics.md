# Wskaźniki wydajności

Ile czasu mija od walidacji faktury do jej zatwierdzenia? Ile dokumentów przetworzyła w tym tygodniu usługa rozpoznawania tekstu? W raporcie można porównać czas między etapami procesu z czasem pracy poszczególnych usług.

<figure><img src="../.gitbook/assets/performance-metrics-business-pl-20261231.png" alt="Karta Widok biznesowy z wybranym okresem 30 dni oraz przyciskami Filtr i Wyczyść"><figcaption><p>Na karcie Widok biznesowy wybierz okres, dla którego chcesz porównać etapy przetwarzania.</p></figcaption></figure>

## Jak otworzyć raport

Potrzebujesz uprawnień administratora. Raport nie ma osobnej pozycji na pasku bocznym ustawień. Możesz go otworzyć na trzy sposoby.

1. Kliknij lupę u dołu lewego paska bocznego. Na [mapie witryny](../end-user-and-partner-section/end-user-section/sitemap.md) znajdź raport wydajności w ustawieniach zaawansowanych.
2. Otwórz [globalne szybkie wyszukiwanie](../end-user-and-partner-section/end-user-section/global-quick-search.md) skrótem **Ctrl+K**, a na komputerze Mac **Cmd+K**. Wyszukaj raport, wybierz go i naciśnij **Enter**.
3. W swoim środowisku DocBits otwórz ścieżkę `/settings/performance-metrics`. Poprzedni adres `/performance_report` również prowadzi do raportu.

## Ustawianie filtrów

| Element | Zastosowanie |
| --- | --- |
| **Jednostka czasu** | Wybierz **Ostatnie 7 dni**, **Ostatnie 30 dni** lub **Wybierz zakres czasu**. Aby ustawić własny okres, kliknij ikonę kalendarza, wybierz datę początkową i końcową i potwierdź przyciskiem **Ok**. |
| **Mikrousługa** | Tylko na karcie **Widok IT**. Wybierz usługę, na przykład optyczne rozpoznawanie znaków (OCR). Pozostaw pole puste, aby porównać wszystkie usługi. |
| **Grupy czasowe (tylko dla częstotliwości)** | Tylko na karcie **Widok IT**. Grupuj dokumenty według godzin, dni, tygodni lub miesięcy. Ustawienie dotyczy tylko wykresu częstotliwości przetwarzania. |
| **Filtr** | Kliknij ten przycisk po każdej zmianie filtrów, aby odświeżyć wykresy. |
| **Wyczyść** | Przywraca domyślne ustawienia filtrów. Dokumenty pozostają bez zmian. |

## Czas między etapami

Na karcie **Widok biznesowy** sprawdzisz, ile czasu upływa między kolejnymi etapami. Czas podano w godzinach, minutach i sekundach.

| Wykres | Jak odczytać dane |
| --- | --- |
| Średni czas | Porównaj czas od rozpoczęcia walidacji do osiągnięcia gotowości, od gotowości do zakończenia walidacji, od walidacji do zatwierdzenia, od drugiego poziomu akceptacji do zatwierdzenia oraz od zatwierdzenia do zakończenia procesu. |
| Średni czas w innych organizacjach | Porównaj te same etapy w innych organizacjach. Uwzględnij różnice w sposobie zatwierdzania dokumentów. |
| Podsumowanie | Minimum i maksimum pokazują najkrótszy i najdłuższy czas na każdym etapie. Wysokie maksimum przy niskiej średniej może wskazywać na pojedyncze opóźnienia. |

## Wydajność usług

<figure><img src="../.gitbook/assets/performance-metrics-it-pl-20261231.png" alt="Karta Widok IT z polami Mikrousługa i Grupy czasowe (tylko dla częstotliwości)"><figcaption><p>Na karcie Widok IT wybierz usługę i ustaw grupowanie według dni, aby porównać liczbę dokumentów w poszczególnych dniach.</p></figcaption></figure>

Na karcie **Widok IT** możesz porównać między innymi rozpoznawanie tekstu, wyodrębnianie danych i eksport.

| Wykres | Jak odczytać dane |
| --- | --- |
| Średni czas | Pokazuje, ile czasu dana usługa potrzebuje średnio na przetworzenie dokumentu. |
| Częstotliwość przetwarzania | Pokazuje liczbę dokumentów przetworzonych przez każdą usługę w danym przedziale czasu. Wybierz **1 dzień**, aby porównać dni miesiąca. |
| Podsumowanie | Porównaj najkrótszy i najdłuższy czas przetwarzania dla każdej usługi, aby wykryć nietypowe opóźnienia. |

Z menu w prawym górnym rogu każdego wykresu możesz pobrać grafikę w formacie SVG lub PNG oraz dane w formacie CSV.

## Jak znaleźć przyczynę opóźnienia

* Zacznij od karty **Widok biznesowy**. Jeśli między walidacją a zatwierdzeniem upływa dużo czasu, sprawdź, czy dokumenty czekają na ręczną weryfikację.
* Na karcie **Widok IT** wybierz ten sam okres. Porównaj czas działania OCR i wyodrębniania danych z liczbą przetworzonych dokumentów. Sam wzrost liczby dokumentów nie świadczy o awarii.
* Jeśli wykres jest pusty, wydłuż okres w polu **Jednostka czasu** i kliknij **Filtr**. Możesz też przywrócić ustawienia domyślne przyciskiem **Wyczyść**. Komunikat „Not Found” oznacza, że nie udało się pobrać danych. Nie oznacza to, że przetwarzanie trwało zero sekund. Zapisz identyfikator błędu, okres i nazwę karty dla działu wsparcia.

## Powiązane strony

* [Panel analityczny](analytics-dashboard/README.md) pokazuje czasy przetwarzania według dokumentu, dostawcy i typu dokumentu.
* [Rejestrowanie aktywności](settings/log-settings/README.md) opisuje filtrowanie i eksport zdarzeń.
* [Strona raportu](report-page.md) zawiera informacje o liczbie dokumentów, zmodyfikowanych polach i statystykach eksportu.
