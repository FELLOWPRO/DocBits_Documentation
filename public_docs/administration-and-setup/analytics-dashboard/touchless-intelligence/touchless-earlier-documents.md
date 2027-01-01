# Uwzględnienie wcześniejszych dokumentów

DocBits zapisuje wynik Touchless **w trakcie przetwarzania dokumentu**. Dokument zakończony przed włączeniem Touchless Intelligence nie ma jeszcze wyniku, więc brakuje go we wszystkich wartościach raportu. Opisane tutaj skanowanie odtwarza te wyniki z historii dokumentów, dzięki czemu raport obejmuje także okres sprzed włączenia funkcji.

Potrzebujesz tego tylko raz. Po skanowaniu każdy nowy dokument otrzymuje wynik na bieżąco.

## Uruchomienie skanowania

Administrator uruchamia je w ustawieniach, a nie w raporcie:

1. Otwórz **Settings → Document Processing → Module → Dashboards & Analytics**.
2. Upewnij się, że **Analytics dashboard** jest włączony. Karta skanowania pojawia się tylko wtedy, gdy jest włączony.
3. Na karcie **Uwzględnij wcześniejsze dokumenty w raporcie Touchless** wybierz **Skanuj wcześniejsze dokumenty**.

<figure><img src="../../../.gitbook/assets/touchless-earlier-documents-status-pl.png" alt="Skanowanie wcześniejszych dokumentów ze stanem Jeszcze nie uruchomiono"><figcaption><p>Skanowanie jeszcze się nie rozpoczęło. Jeśli widzisz tylko stan, poproś administratora o uruchomienie skanowania w ustawieniach modułu.</p></figcaption></figure>

Skanowanie obejmuje **ostatnie 12 miesięcy**. Tylko odczytuje historię dokumentów i dodaje dane raportu. Nie zmienia żadnego dokumentu ani ustawienia. Jeśli nie masz uprawnień do uruchomienia skanowania, DocBits odpowiada komunikatem **Nie masz uprawnień do rozpoczęcia skanowania.**

## Co widać w trakcie

| Wyświetlany tekst | Znaczenie |
| --- | --- |
| **Jeszcze nie uruchomiono** | Skanowanie nigdy nie zostało uruchomione. |
| **Łów…** | Dokumenty są odczytywane. Pasek i wartość procentowa pokazują postęp, a wiersz taki jak **1 200 z 4 000 zeskanowanych dokumentów** podaje liczby. |
| **Przeskanowano – obliczenie wyników** | Wszystkie dokumenty zostały odczytane. Wiersz **120 dokumentów jest nadal obliczanych** odlicza w dół, gdy wyprowadzane są wartości raportu. |
| **Zakończony** | Gotowe. Wiersz **3 wcześniejsze dokumenty są częścią raportu** podaje, ile dokumentów dodano. |
| **Anulowane – dokumenty już zeskanowane pozostają zachowane** | Wybrano **Anuluj skanowanie**. Nic, co zostało już zeskanowane, nie przepada. |
| **Przestało odpowiadać – możesz zacząć od nowa** | Skanowanie zatrzymało się, na przykład z powodu ponownego uruchomienia usługi. Wybierz **Kontynuuj skanowanie**. |
| **Niezaliczony** | Skanowania nie udało się ukończyć. Wybierz **Kontynuuj skanowanie**, aby spróbować ponownie. |

**Anuluj skanowanie** jest dostępne, gdy skanowanie trwa. **Kontynuuj skanowanie** pojawia się po anulowaniu, błędzie lub zatrzymaniu, dopóki brakuje dokumentów, i wznawia pracę od miejsca, w którym skanowanie się zakończyło. Gdy każdy dokument z 12 miesięcy ma już wynik, nie ma czego uruchamiać.

Jeśli pojawi się wiersz **Nie udało się zeskanować 12 dokumentów**, DocBits nie mógł odtworzyć wyniku tych dokumentów. Są liczone osobno i nie zatrzymują skanowania. Jeśli liczba jest duża, skontaktuj się z pomocą techniczną DocBits i podaj tę liczbę.

## Jak odtwarzany jest wynik

DocBits odtwarza zapisaną historię każdego dokumentu według **tych samych reguł, które oceniają dokument bieżący**. Dokument odtworzony i dokument bieżący są więc przypisywane do wyników (Pure touchless, tylko zatwierdzenie, interwencja ręczna, wyjątki procesu) według jednego zestawu reguł. DocBits zapisuje odtworzony wynik z oznaczeniem, że jest odtworzony, aby można go było odróżnić od obserwacji na żywo.

### Czego historia nie pokazuje

* **Poprawki, która nigdy nie zmieniła statusu.** Jeśli osoba poprawiła pole lub tabelę, a status dokumentu się nie zmienił, historia nie zawiera żadnego śladu. Taki dokument może wyglądać na bezdotykowy, choć nie był.
* **Dokumentów bez użytecznej historii.** Dla nich DocBits używa użytkownika, który zapisał dokument jako ostatni. Błędne przypuszczenie może tu tylko sprawić, że dokument zostanie policzony jako dotknięty, nigdy jako bezdotykowy.

Wartości z okresu odtworzonego traktuj jako **dobre oszacowanie, a nie dokładną liczbę**. Wartości z okresu po skanowaniu są dokładne, ponieważ są zapisywane na bieżąco. Porównując okres przed włączeniem funkcji i po nim, zaznacz, że wcześniejsza część jest odtworzona.

## Odczyt raportu po skanowaniu

Po stanie **Zakończony** wybierz w raporcie **90D**. Wcześniejsze dokumenty są wtedy uwzględnione we wskaźnikach kluczowych i w trendzie. Dokument zakończony dawno temu i policzony jako **wyjątek procesu** z powodem **Utknęło w potoku** jest wyjaśniony w sekcji „Utknęło w potoku” na stronie [Korzystanie z panelu](touchless-dashboard.md).

## Powiązane strony

* [Touchless Intelligence](.)
* [Korzystanie z panelu](touchless-dashboard.md)
* [Wskaźniki i obliczenia](touchless-metrics.md)
