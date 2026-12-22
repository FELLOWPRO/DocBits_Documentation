---
description: "Rozróżnianie zdarzeń, warunków, kolejności wykonywania, testów i aktywacji workflow."
---

# Kiedy uruchamia się mój workflow?

Workflow wymaga powodu uruchomienia i pasujących warunków. **Typ dokumentu to Faktura** wybiera dokumenty; nie oznacza to, że każda zmiana faktury automatycznie rozpocznie kolejne wykonanie.

<figure><img src="../../.gitbook/assets/workflow-execution-pl-v3.png" alt="Przykłady poglądowe: liniowa sekwencja standardowa wykonuje działania tylko po spełnieniu warunków; w przeciwnym razie ta sekwencja się zatrzymuje. Zaawansowany węzeł warunku może korzystać z osobno skonfigurowanych ścieżek wyników. Ścieżka jest kontynuowana tylko wtedy, gdy istnieje połączenie. Pominięto opcjonalne rozgałęzienia standardowe; nie jest to zrzut interfejsu DocBits."><figcaption>Przykłady poglądowe: liniowa sekwencja standardowa wykonuje działania tylko po spełnieniu warunków; w przeciwnym razie ta sekwencja się zatrzymuje. Zaawansowany węzeł warunku może korzystać z osobno skonfigurowanych ścieżek wyników. Ścieżka jest kontynuowana tylko wtedy, gdy istnieje połączenie. Pominięto opcjonalne rozgałęzienia standardowe; nie jest to zrzut interfejsu DocBits.</figcaption></figure>

## Od zdarzenia do działania

1. Sprawdź organizację, uprawnienia i moduł Workflow, a w razie potrzeby także dostęp Advanced.
2. Określ powód: przetwarzanie dokumentu, jawne wywołanie ręczne lub obsługiwany wyzwalacz zdarzenia. Używaj tylko wyzwalaczy rzeczywiście dostępnych w katalogu danej wersji.
3. W Standard Workflow muszą być spełnione When i wszystkie warunki And. Fałszywy warunek zatrzymuje tę liniową sekwencję kart.
4. W Advanced Workflow ścieżkę wyznaczają wejście i połączone wyjścia wyników. Fałszywy warunek And może kontynuować przez pomarańczowe wyjście; czerwone obsługuje błąd oceny.
5. Sprawdź wynik we właściwym miejscu: odpowiedzi testowej, zapisanym wykonaniu, dokumencie lub systemie odbiorcy.

**Start** jest wejściem ręcznym. Pakiet używa When dla Faktury oraz dokładnego numeru szkoleniowego, aby spełnić wymagania obecnego interfejsu. Zaimportuj go jako nieaktywny i testuj ręcznie. Udany test ręczny nie potwierdza automatycznego uruchamiania przez zdarzenia dokumentu.

## Zapis, test i aktywacja

| Stan | Znaczenie |
| --- | --- |
| Lokalny szkic | Kopia w przeglądarce nie zastępuje zapisu na serwerze. |
| Zapisany | Konfiguracja istnieje. Aktywację sprawdź osobno: zapis nowej reguły może już ją włączyć. |
| Test Advanced | Ocenia bieżący graf, również niezapisane zmiany. Działania na dokumentach są symulowane. |
| Aktywny | Reguła może zostać uwzględniona przy właściwym zdarzeniu. To zdarzenie przetestuj osobno. |

Test Manager i okno testu Advanced to różne powierzchnie wykonania. Samo porównanie statusu nie potwierdza przypisania, powiadomienia ani odbioru eksportu. Przed użyciem prawdziwych dokumentów sprawdź skutki wybranej metody testowania.

## Wiele workflow i powtórzenia

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-order/v1/pl.mp4" %}

**Film:** Kolejność wykonywania Workflows · 1:53 · [Napisy (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-order/v1/pl.vtt)

<details>

<summary>Transkrypcja</summary>

**Niższe numery idą pierwsze** · [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-order/v1/pl.mp4#t=0.25)

Gdy dokument osiąga status, uruchamia się każdy aktywny pasujący Workflow, jeden po drugim. Kolumna Kolejność wykonywania przepływu pracy ustala kolejność: niższe numery idą pierwsze.

**Edycja kolejności wykonywania** · [0:19](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-order/v1/pl.mp4#t=19.816)

Aby to zmienić, otwórz akcje Workflow i wybierz Edytuj kolejność wykonywania przepływu pracy. Wpisz liczbę od zera do tysiąca. Nowe Workflows zaczynają od pięciuset, a Workflows z tą samą liczbą działają alfabetycznie.

**Każdy Workflow widzi, co zrobiły poprzednie** · [0:41](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-order/v1/pl.mp4#t=41.85)

Kolejność ma znaczenie, bo każdy Workflow pracuje na tym, co zostawiły poprzednie. Późniejszy Workflow widzi pola ustawione przez wcześniejszy. Karty działają od razu, także gdy przypisują lub eksportują dokument. Tylko karty przypisania sekwencyjnego, karta eksportu z kolejką i prompty DocOperatora czekają, aż skończy się ostatni Workflow. A gdy Workflow skończy się niespełnionym warunkiem lub błędem, kolejne i tak działają.

**Najpierw przygotuj, potem decyduj** · [1:19](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-order/v1/pl.mp4#t=79.25)

Prosty schemat: Workflows, które przygotowują dane, na przykład ustawiają pola, dostają niskie numery, a te, które sprawdzają, kierują lub zatwierdzają dokument, wyższe. Zostaw odstępy, żeby nowe Workflows zmieściły się pomiędzy.

</details>

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-limits/v1/pl.mp4" %}

**Film:** Limity wykonywania Workflows · 1:05 · [Napisy (WebVTT)](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-limits/v1/pl.vtt)

<details>

<summary>Transkrypcja</summary>

**Osiągnięto limit wykonania** · [0:00](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-limits/v1/pl.mp4#t=0.25)

Workflow może działać na tym samym dokumencie tylko ograniczoną liczbę razy. Gdy Workflow osiągnie ten limit, Dzienniki przepływu pracy dokumentu pokazują to u góry.

**Czerwona ikona oznacza Workflow** · [0:17](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-limits/v1/pl.mp4#t=17.183)

Każdy przebieg Workflow, który osiągnął limit, ma tę czerwoną ikonę obok nazwy. Najedź na nią, aby zobaczyć powód.

**Na Workflow i dokument** · [0:30](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-limits/v1/pl.mp4#t=30.116)

Limit liczy przebiegi jednego Workflow na jednym dokumencie. Po jego osiągnięciu ten Workflow jest pomijany dla tego dokumentu, a wszystkie inne Workflows nadal działają.

**Dowiedz się, dlaczego działał tak często** · [0:45](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/workflow-limits/v1/pl.mp4#t=45.85)

Gdy Workflow osiągnie limit, sprawdź w jego dziennikach, dlaczego działał tak często. Sprawdź na przykład, czy zmienia coś, co uruchamia go ponownie, i zawęź jego warunki, aby działał tylko wtedy, kiedy powinien.

</details>

Niższe wartości **kolejności wykonywania** są realizowane wcześniej. Na przykład workflow 100 przygotowuje pole, a 200 je sprawdza. Stosuj różne wartości i potwierdź faktycznie odczytane dane w nowym wykonaniu. Położenie karty Advanced na płótnie nie wyznacza kolejności.

**Change Status to → Trigger Workflows** może zainicjować kolejne wykonanie. **Run Workflow** wywołuje wybrany workflow. Oba mechanizmy wymagają świadomych warunków; żaden nie gwarantuje jednokrotnego wykonania. Ogranicz zadania i eksport przez stan procesu biznesowego i jawnie przetestuj drugie uruchomienie. Sam znacznik zakończenia nie chroni ogólnie przed równoczesnym podwójnym przetwarzaniem.

Przejdź do [przykładu Advanced](workflow-learning-path/advanced-workflow-case-study.md), [pakietu szkoleniowego](workflow-learning-path/workflow-training-kit.md) i [diagnostyki](workflow-learning-path/workflow-troubleshooting.md).

## WF-01: Ćwiczenie i odbiór

Zapisz zdarzenie, filtr, aktywność i wersję. Sprawdź dwa wykonania oraz kolejność 100/200 z rzeczywiście odczytanym polem. Oddziel oczekiwane żądanie od zaobserwowanego wykonania.

[Ścieżka nauki](workflow-learning-path/README.md)
