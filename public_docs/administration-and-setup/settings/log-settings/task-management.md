# Zarządzanie zadaniami

**Zarządzanie zadaniami** wymienia zaplanowane zadania w tle, które DocBits uruchamia automatycznie, na przykład cykliczne importy, porządkowanie i synchronizacje. Dla każdego zadania widzisz, kiedy ostatnio było uruchamiane, jak często działa i kiedy uruchomi się następnym razem. Możesz też uruchomić zadanie natychmiast. Użyj tej strony, gdy musisz sprawdzić, czy zadanie cykliczne działa zgodnie z harmonogramem, albo uruchomić je ponownie poza normalnym harmonogramem.

Strona jest dostępna dla administratorów pod adresem `/settings/log-settings`. Nie jest wymieniona w menu Ustawienia, więc otwórz ją pod tym adresem lub z linku przekazanego przez pomoc techniczną DocBits.

<figure><img src="../../../.gitbook/assets/admin-task-list-0102-pl.png" alt="Pole wyszukiwania i pięć kolumn listy zadań ze strzałkami sortowania"><figcaption><p>Porównaj czas ostatniego i następnego uruchomienia. Interwał wskazuje, jak często zadanie jest wykonywane.</p></figcaption></figure>

## Lista zadań

| Kolumna | Znaczenie |
| --- | --- |
| **Zadanie** | Nazwa zadania w tle. |
| **Ostatni czas biegu** | Data i godzina ostatniego uruchomienia, w skonfigurowanym formacie daty. |
| **Interwał** | Jak często zadanie działa, na przykład codziennie o stałej godzinie. |
| **Następny czas wykonania** | Kiedy zadanie jest zaplanowane na następne uruchomienie. |
| **Wykonać** | Przycisk odświeżania uruchamia zadanie ponownie od razu. |

* **Wyszukiwanie**: wpisz w polu **Szukaj**, aby znaleźć zadanie po nazwie.
* **Sortowanie**: użyj małych strzałek obok nagłówka kolumny, aby posortować listę.
* **Zmiana kolejności**: przeciągnij nagłówek kolumny, aby ją przenieść.
* **Stronicowanie**: wybierz **Zadania na stronę** (10, 15, 20 lub 25) na dole i użyj elementów sterujących stron, aby poruszać się po liście.

## Ręczne uruchamianie zadania

Wybierz przycisk odświeżania w kolumnie **Wykonać**. DocBits potwierdza komunikatem, że zadanie zostało uruchomione ponownie, albo komunikatem o błędzie, jeśli nie udało się go uruchomić. Regularny harmonogram nie zmienia się.

{% hint style="warning" %}
Zadanie uruchomione ręcznie działa dla całej Twojej organizacji, dodatkowo do normalnego harmonogramu. Uruchamiaj zadanie tylko wtedy, gdy wiesz, co robi, i nie uruchamiaj tego samego zadania wielokrotnie, dopóki jeszcze trwa. Jeśli nie wiesz, które zadanie uruchomić, najpierw zapytaj pomoc techniczną DocBits.
{% endhint %}

**Powiązane instrukcje** · [Rejestrowanie aktywności](README.md)
