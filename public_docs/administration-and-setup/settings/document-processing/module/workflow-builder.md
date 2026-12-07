# Edytor przepływów pracy

### Przegląd

Ustawienie **Workflow Builder** aktywuje **DocFlow** dla Twojej organizacji. DocFlow to silnik przepływów pracy, który automatyzuje to, co dzieje się z Twoimi dokumentami — kierowanie, kroki zatwierdzania, warunki i działania następcze. Gdy to ustawienie jest włączone, projektant przepływów pracy DocFlow staje się dostępny, a dokumenty przechodzą przez tworzone przez Ciebie przepływy.

Jest to funkcja **oparta na subskrypcji** i **domyślnie wyłączona**.

### Co robi to ustawienie?

Włączenie przełącznika nie tylko zmienia ustawienie — uruchamia **subskrypcję DocFlow**. Pojawia się okno dialogowe, w którym wybierasz swój plan DocFlow (DocFlow Standard oraz opcjonalnie DocFlow Advanced). Ustawienie jest aktywowane dopiero po potwierdzeniu subskrypcji.

* **Włączone** — DocFlow jest aktywowany dla organizacji. Dokumenty są kierowane przez Twoje przepływy pracy, a projektant Workflow Builder jest dostępny do ich tworzenia i edycji.
* **Wyłączone** — DocFlow zostaje wyłączony, a powiązana subskrypcja anulowana. Dokumenty nie przechodzą już przez przepływy pracy.

{% hint style="info" %}
**Workflow Builder to główny przełącznik, który włącza lub wyłącza DocFlow dla całej organizacji.** Ponieważ zarządza subskrypcją, włączenie go otwiera okno wyboru planu, a wyłączenie anuluje aktywną subskrypcję DocFlow.
{% endhint %}

### Standard i Advanced

DocFlow oferuje dwa typy przepływów pracy, licencjonowane osobno (okno planu pokazuje dostępne subskrypcje):

| Plan | Typ przepływu pracy | Odpowiedni dla |
| --- | --- | --- |
| **DocFlow Standard** | Standard Workflow: liniowa reguła złożona z **When** (wyzwalacz), **And** (warunki) i **Then** (akcje). | Prostych automatyzacji, takich jak kierowanie lub powiadamianie. |
| **DocFlow Advanced** | Advanced Workflow: jawne połączenia, dzięki czemu sukces, fałszywy warunek i błąd mogą prowadzić różnymi ścieżkami. | Procesów z alternatywnymi ścieżkami. |

Projektanty opisano w [Workflow](../../../workflow/README.md). Cenę i warunki umowy planu sprawdź w oknie planu i w warunkach subskrypcji.

### Jak używać

1. Przejdź do **Ustawienia**.
2. Wybierz **Przetwarzanie dokumentów**.
3. Wybierz **Moduł** i otwórz **Document Integration**.
4. Otwórz sekcję **Typ dokumentu**.
5. Znajdź **Workflow Builder** i włącz przełącznik.
6. W oknie dialogowym wybierz swój plan DocFlow (Standard, opcjonalnie Advanced) i potwierdź. DocFlow zostaje aktywowany po utworzeniu subskrypcji.
7. Następnie zaprojektuj swoje przepływy pracy dla dokumentów w DocFlow — zobacz sekcję [Workflow](../../../workflow/README.md), jak je tworzyć.

### Przed wyłączeniem

Wyłączenie przełącznika anuluje subskrypcję DocFlow i zatrzymuje przepływy pracy dla całej organizacji. Dokumenty, które czekają na krok przepływu pracy (na przykład zatwierdzenie), nie są już obsługiwane przez ten przepływ, więc najpierw je zamknij lub przepisz. Przed wyłączeniem sprawdź, które przepływy pracy są aktywne, i uzgodnij zmianę z osobami, które na nich polegają.

### Kiedy używać tej funkcji

* **Zautomatyzowane procesy dokumentowe**: Gdy dokumenty muszą przechodzić przez zdefiniowane kroki, takie jak przegląd, zatwierdzenie lub kierowanie.
* **Przepływy pracy zespołu**: Gdy w obsłudze dokumentu uczestniczy kilka osób lub ról.
* **Pozostaw wyłączone**, jeśli Twoja organizacja nie korzysta z DocFlow / przepływów pracy dokumentów (wyłączenie anuluje również subskrypcję DocFlow).
