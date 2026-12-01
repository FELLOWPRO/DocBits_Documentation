# Sprawdzanie typów połączeń

Gdy Knowledge Assistant czyta Twoje dokumenty, może zbudować **graf wiedzy**: elementy, które znajduje (firmy, faktury, zamówienia, umowy), oraz **połączenia** między nimi, na przykład „dostawca wystawia fakturę”. Rodzaj połączenia, tutaj „wystawia”, nazywa się **typem połączenia**.

Gdy włączona jest opcja **Find new connection types automatically**, asystent proponuje także typy połączeń, których nikt wcześniej nie wymienił. Propozycja niczego nie zmienia, dopóki nie podejmiesz decyzji: jej połączenia pozostają **ukryte** i nie są używane w wyszukiwaniu ani na czacie. Każdy typ zatwierdzasz, zmieniasz lub odrzucasz, a swoje decyzje możesz cofnąć.

{% hint style="info" %}
Wszystkie przykłady na tej stronie wykorzystują **zmyślone dane demonstracyjne**: fikcyjne firmy, numery dokumentów i zamówienia. To nie są dane klientów.
{% endhint %}

## Włączanie

1. Otwórz bazę wiedzy i wybierz jej **ustawienia** (symbol koła zębatego obok kart **Documents** i **Graph**).
2. Otwórz **Knowledge Graph** i włącz **Find new connection types automatically**.

Ustawienie dotyczy dokumentów odczytywanych **od teraz**. Gdy jest wyłączone, połączenia są przejmowane bez sprawdzania, tak jak dotąd. Włączenie nie zmienia połączeń, które już istnieją.

## Otwieranie sprawdzania

Potrzebujesz prawa do **edytowania** bazy wiedzy. Otwórz kartę **Graph**. Obok wiersza „Showing all … entities” przycisk pokazuje **N suggestions to review**. Jeśli nic nie czeka na decyzję, widnieje na nim **Manage connection types**, więc nadal możesz przeglądać typy zatwierdzone i odrzucone.

<figure><img src="../../.gitbook/assets/ka-ontology-review-list-en.png" alt="Karta Graph bazy wiedzy z panelem Review connection types po prawej stronie: karty To review, Approved i Rejected oraz lista proponowanych typów połączeń z liczbą połączeń i jednym przykładem każdego"><figcaption><p>Panel Review connection types obok grafu. Każdy typ pokazuje liczbę połączeń i jeden przykład. Zrzut ekranu przedstawia interfejs w języku angielskim.</p></figcaption></figure>

## Trzy listy

| Lista | Co zawiera | Co oznacza dla wyszukiwania i czatu |
| --- | --- | --- |
| **To review** | Typy znalezione przez asystenta, o których nikt jeszcze nie zdecydował | Ich połączenia pozostają ukryte do czasu Twojej decyzji |
| **Approved** | Typy zatwierdzone przez Ciebie oraz typy już wpisane w ustawieniach bazy wiedzy | Widoczne wszędzie |
| **Rejected** | Typy odrzucone przez Ciebie | Ukryte. Nie są proponowane ponownie, dopóki ich nie przywrócisz |

Każda karta pokazuje swoją liczbę. Przy wielu typach pojawia się pole wyszukiwania. Każda lista pokazuje najwyżej 100 najczęstszych typów.

## Decyzja o proponowanym typie

Kliknij typ na liście **To review**. Zobaczysz przykładowe połączenia, każde z fragmentem dokumentu, w którym je znaleziono, i nazwą dokumentu. Wybierz jeden z trzech przycisków:

* **Approve.** Typ dołącza do zatwierdzonych. Jego połączenia stają się widoczne w wyszukiwaniu i na czacie.
* **Change …** Otwiera mały formularz z dwiema możliwościami:
  * **Give it another name.** Zatwierdza typ pod wybraną przez Ciebie nazwą. Przyszłe znaleziska pod starą nazwą trafiają automatycznie pod nową.
  * **It is the same as …** Oznacza, że typ znaczy to samo co istniejący już typ zatwierdzony (asystent wstępnie wybiera podobny, gdy go znajdzie). Połączenia przechodzą do tego typu, a przyszłe znaleziska też tam trafiają.
* **Reject.** Połączenia pozostają ukryte, a typ nie jest proponowany ponownie.

Po decyzji sprawdzanie przechodzi do następnego typu, więc listę możesz przejść jednym kliknięciem na typ.

Jeśli czeka wiele typów, **Approve all found more than once** zatwierdza jednym ruchem każdy typ, który ma co najmniej dwa połączenia. Przycisk pokazuje, ile typów obejmuje, zanim klikniesz.

## Cofanie

Po decyzji zielony wiersz informuje, co się stało, i oferuje **Undo**. Możesz też zmienić zdanie później z innej listy:

* W **Approved** wybierz **Change …**, aby zmienić nazwę typu lub połączyć go z innym zatwierdzonym typem, albo wybierz **Take approval back**. Typ wraca do **To review**, a jego połączenia są znów ukryte.
* W **Rejected** wybierz **Restore**. Typ wraca do **To review**.

<figure><img src="../../.gitbook/assets/ka-ontology-approve-undo-en.png" alt="Panel Review connection types z komunikatem, że typ został zatwierdzony i jest teraz widoczny w wyszukiwaniu i na czacie, z odnośnikiem Undo"><figcaption><p>Po decyzji panel pokazuje, co się zmieniło, i oferuje Undo. Zrzut ekranu przedstawia interfejs w języku angielskim.</p></figcaption></figure>

{% hint style="warning" %}
**Połączenia typów nie cofniesz jednym kliknięciem.** Po **It is the same as …** połączenia są przenoszone do drugiego typu. Jeśli masz wątpliwości, użyj **Give it another name** lub **Reject**; oba działania można cofnąć.
{% endhint %}

## Usuwanie na stałe

Odrzucony typ zachowuje swoje ukryte połączenia, aby można go było przywrócić. **Delete for good** na liście **Rejected** usuwa te połączenia na stałe, po potwierdzeniu, które podaje, ile połączeń zostanie usuniętych. Typ pozostaje odrzucony, dopóki go nie przywrócisz. To jedyny krok, którego nie można cofnąć.

<figure><img src="../../.gitbook/assets/ka-ontology-rejected-en.png" alt="Karta Rejected z jednym odrzuconym typem, jego przykładowym połączeniem i przyciskami Restore i Delete for good"><figcaption><p>Odrzucony typ z przyciskami Restore i Delete for good. Zrzut ekranu przedstawia interfejs w języku angielskim.</p></figcaption></figure>

## Co oznacza „ukryte”

Ukryte połączenia nie są używane, gdy asystent przeszukuje graf wiedzy, i nie wchodzą w skład odpowiedzi na Twoje pytania. Na obrazie grafu połączenia przeglądanego typu są rysowane **liniami przerywanymi**, aby było widać, którędy biegną. Ukryte połączenia są zachowywane; są tylko pomijane, dopóki ich nie zatwierdzisz.

## Częste pytania

| Pytanie | Odpowiedź |
| --- | --- |
| Opcja jest włączona, ale nie ma sugestii. | Ustawienie dotyczy dokumentów odczytywanych od teraz. Wgraj nowe dokumenty lub przetwórz istniejące ponownie. Sugestie pojawiają się, gdy asystent znajdzie typ połączenia, którego nie ma jeszcze na Twojej liście. |
| Dwa typy znaczą to samo („wystawia” i „wystawił”). | Otwórz jeden, wybierz **Change …**, a potem **It is the same as …**. |
| Typ został zatwierdzony przez pomyłkę. | Wybierz **Undo** w zielonym wierszu lub **Take approval back** na liście **Approved**. |
| Czy osoba bez prawa edycji widzi sprawdzanie? | Nie. Sprawdzanie jest przeznaczone dla osób, które mogą edytować bazę wiedzy. |
| Co dzieje się z odrzuconym typem, gdy przychodzą nowe dokumenty? | Nowe połączenia tego typu nie są zapisywane, a typ nie jest proponowany ponownie, dopóki go nie przywrócisz. |

Zobacz także [Wybór, skąd pochodzi połączenie](set-connection-source.md), aby zezwolić na typ połączenia tylko z określonych źródeł, oraz [Modele, ograniczenia i słownik pojęć](models-limits-glossary.md).
