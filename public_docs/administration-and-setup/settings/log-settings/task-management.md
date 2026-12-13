# Zarządzanie zadaniami

**Task Management** wymienia zaplanowane zadania w tle, które DocBits uruchamia automatycznie, na przykład cykliczne importy, porządkowanie i synchronizacje. Dla każdego zadania widzisz, kiedy ostatnio było uruchamiane, jak często działa i kiedy uruchomi się następnym razem. Możesz też uruchomić zadanie natychmiast. Użyj tej strony, gdy musisz sprawdzić, czy zadanie cykliczne działa zgodnie z harmonogramem, albo uruchomić je ponownie poza normalnym harmonogramem.

Strona jest dostępna dla administratorów pod adresem `/settings/log-settings`. Nie jest wymieniona w menu Settings, więc otwórz ją pod tym adresem lub z linku przekazanego przez pomoc techniczną DocBits.

<figure><img src="../../../.gitbook/assets/task_management_overview.png" alt="Przegląd Task Management"><figcaption></figcaption></figure>

## Lista zadań

| Kolumna | Znaczenie |
| --- | --- |
| **Task** | Nazwa zadania w tle. |
| **Ran for the last time** | Data i godzina ostatniego uruchomienia, w skonfigurowanym formacie daty. |
| **Interval** | Jak często zadanie działa, na przykład codziennie o stałej godzinie. |
| **Run next time** | Kiedy zadanie jest zaplanowane na następne uruchomienie. |
| **Start now** | Przycisk odświeżania uruchamia zadanie ponownie od razu. |

* **Wyszukiwanie**: wpisz w polu **Search Task**, aby znaleźć zadanie po nazwie.
* **Sortowanie**: użyj małych strzałek obok nagłówka kolumny, aby posortować listę.
* **Zmiana kolejności**: przeciągnij nagłówek kolumny, aby ją przenieść.
* **Stronicowanie**: wybierz **Tasks per Page** (10, 15, 20 lub 25) na dole i użyj elementów sterujących stron, aby poruszać się po liście.

## Ręczne uruchamianie zadania

Wybierz przycisk odświeżania w kolumnie **Start now**. DocBits potwierdza komunikatem, że zadanie zostało uruchomione ponownie, albo komunikatem o błędzie, jeśli nie udało się go uruchomić. Regularny harmonogram nie zmienia się.

{% hint style="warning" %}
Zadanie uruchomione ręcznie działa dla całej Twojej organizacji, dodatkowo do normalnego harmonogramu. Uruchamiaj zadanie tylko wtedy, gdy wiesz, co robi, i nie uruchamiaj tego samego zadania wielokrotnie, dopóki jeszcze trwa. Jeśli nie wiesz, które zadanie uruchomić, najpierw zapytaj pomoc techniczną DocBits.
{% endhint %}

**Powiązane instrukcje** · [Rejestrowanie aktywności](README.md)
