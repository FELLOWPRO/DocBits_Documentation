# Trenowanie modelu

Sama strona nosi tytuł **Train Model**. Mogą ją otworzyć tylko administratorzy.

<figure><img src="../../../../../.gitbook/assets/s150-docbits_model_training_overview-pl.png" alt="Strona trenowania modelu typu dokumentu Faktura z metrykami próbek, akcjami Import, Trenuj model i Test klasyfikacji oraz listą dokumentów treningowych"><figcaption><p>Strona trenowania modelu pokazuje metryki próbek, akcje Import, Trenuj model i Test klasyfikacji oraz listę dokumentów treningowych.</p></figcaption></figure>

## Przegląd

Trenowanie modelu uczy DocBits rozpoznawania Twoich dokumentów. Administratorzy importują przykładowe dokumenty PDF, uruchamiają trening, a następnie sprawdzają na nowych dokumentach, czy DocBits przypisuje właściwy typ dokumentu i pochodzenie. Kiedy trening się opłaca, opisuje [Przeznaczenie i zastosowanie](purpose-and-use-model-training.md).

Strona jest pojedynczym widokiem: nie ma kart, historii treningów ani panelu stanu.

Otwórz stronę w **Ustawienia → Przetwarzanie dokumentów → Typy dokumentów** i wybierz **Szkolenie modelowe** na karcie typu dokumentu.

## Najważniejsze funkcje i opcje

1. **Przegląd metryk** (nad listą):
   * **Próbka**: liczba zaimportowanych dokumentów przykładowych na liście poniżej.
   * **Eksportowano**: liczba dokumentów przetworzonych przez Twoją organizację, które DocBits zebrał automatycznie jako przykłady treningowe (na przykład wyeksportowane lub ręcznie poprawione dokumenty tego typu). Wyświetlana tylko wtedy, gdy wartość jest większa od zera.
   * **Company Σ**: wszystkie przykłady treningowe tego typu dokumentu w Twojej organizacji: zaimportowane próbki oraz zebrane automatycznie. Wyświetlana tylko wtedy, gdy wartość jest większa od zera.
   * **Overall Σ**: ta sama liczba dla tego typu dokumentu we wszystkich organizacjach na platformie. To licznik ogólnoplatformowy, a nie liczba Twoich własnych dokumentów. Wyświetlana tylko wtedy, gdy wartość jest większa od zera.
2. **Opcje treningu i testowania**:
   * **Import**: dodaje dokumenty przykładowe do listy treningowej. Akceptowane są tylko pliki PDF. Zob. [Import przykładowych dokumentów do trenowania modelu](import-data-model-training.md).
   * **Trenuj model**: uruchamia trening modelu klasyfikacji całej Twojej organizacji, a nie tylko tego typu dokumentu. Wykorzystuje zaimportowane próbki oraz przykłady treningowe zebrane automatycznie przez DocBits. Trening działa w tle i może potrwać kilka minut. DocBits pokazuje komunikat po jego uruchomieniu i sprawdza postęp mniej więcej co 10 sekund; po 30 minutach strona informuje, że trening nadal trwa, ale kontynuowany jest on na serwerze. Jeśli trening się nie powiedzie, pojawia się komunikat o błędzie.
   * **Test klasyfikacji**: sprawdza, jaki typ dokumentu i jakie pochodzenie DocBits przypisuje jednemu przesłanemu dokumentowi PDF. Zob. [Testowanie modelu](testing-the-model.md).
3. **Lista dokumentów treningowych**:
   * **Name**: nazwa pliku każdego zaimportowanego dokumentu treningowego.
   * **Actions** (menu z trzema kropkami w każdym wierszu): **Delete** natychmiast usuwa dokument z listy, bez potwierdzenia, i nie można tego cofnąć. Zob. [Zarządzanie danymi treningowymi](manage-training-data.md).

## Wymagania i ograniczenia

* Stronę mogą otworzyć tylko administratorzy.
* **Trenuj model** i **Test klasyfikacji** są zawsze dostępne; nie ma minimalnej liczby zaimportowanych dokumentów. Wyniki są jednak sensowne tylko przy dostatecznej liczbie zróżnicowanych próbek.
* Dokumentu, który już jest na liście, nie można zaimportować ponownie.
* Trening dotyczy całej organizacji i obowiązuje tylko **nowe** dokumenty. Dokumenty już sklasyfikowane nie są klasyfikowane ponownie.
* Nie ma wycofywania: nowy trening zastępuje poprzedni model i nie ma wersji modelu, do których można wrócić. Jeśli wyniki się pogorszą, popraw listę treningową i wytrenuj ponownie.
* DocBits trenuje model również automatycznie co godzinę, także na podstawie wyeksportowanych i ręcznie poprawionych dokumentów, więc model zmienia się, nawet jeśli nie klikniesz **Trenuj model**. Kliknięcie przycisku tylko przyspiesza wejście zmiany w życie.
* Import i trening zmieniają sposób, w jaki DocBits rozpoznaje nowe dokumenty. Po każdym treningu sprawdź efekt za pomocą **Test klasyfikacji** na kilku prawdziwych dokumentach.

## Typowe problemy

| Problem | Co zrobić |
| --- | --- |
| Import jest odrzucany jako „invalid file type” | Można importować tylko pliki PDF. Najpierw przekonwertuj inne formaty. |
| Import jest odrzucany jako „already uploaded” | Dokument jest już na liście treningowej. Wybierz inne dokumenty. |
| Komunikat informuje, że trening nadal trwa | Trening trwa w tle. Poczekaj kilka minut, a następnie uruchom **Test klasyfikacji**. |
| Test klasyfikacji pokazuje **Failed** | Znaleziony typ dokumentu nie zgadza się z tym typem dokumentu. Wynik pokazuje tylko plakietkę **Failed**, bez znalezionego typu ani ocen. Zaimportuj więcej i bardziej zróżnicowanych próbek tego typu, wytrenuj ponownie i przetestuj jeszcze raz. Zob. [Najlepsze praktyki](best-practices.md). |
