# Wybór, skąd pochodzi połączenie

Graf wiedzy może czerpać swoje połączenia z różnych rodzajów źródeł. Czasem jeden rodzaj ma być jedyną prawdą. Przykład: **zamówienia** mają pochodzić wyłącznie z tabeli zamówień, którą eksportuje Twój dział zakupów, a nie ze zdania w wiadomości e-mail ani z faktury, która wspomina numer zamówienia. Możesz to powiedzieć asystentowi dla typu połączenia lub dla rodzaju elementu.

{% hint style="info" %}
Wszystkie przykłady na tej stronie wykorzystują **zmyślone dane demonstracyjne**. To nie są dane klientów ani obietnica wyników z Twoimi dokumentami.
{% endhint %}

## Cztery źródła

| Źródło | Czym jest |
| --- | --- |
| **Documents** | Pliki, które wgrano: PDF, Word, tekst, Markdown, zdjęcia odczytywane jako tekst |
| **DocBits documents** | Dokumenty skopiowane do bazy wiedzy z DocBits (import lub import automatyczny) |
| **Tables** | Pliki Excel i CSV (xlsx, xls, csv) |
| **Wiki** | Strony bazy wiedzy typu wiki |

## Ustawianie reguły dla typu połączenia

1. Otwórz kartę **Graph**, a następnie sprawdzanie (**N suggestions to review** lub **Manage connection types**).
2. Kliknij typ połączenia na liście **To review** lub **Approved**.
3. W sekcji **Where may this connection come from?** kliknij źródła, z których ten typ może być pobierany. Wybrane źródło jest wyróżnione.
4. Kliknij **Save source**.

Jeśli wybrane są wszystkie cztery źródła, typ **nie ma ograniczeń**. Do zapisania potrzebne jest co najmniej jedno źródło. Wiersz pod nazwą typu, na przykład **Only Tables**, pokazuje, że ustawiono regułę. Po zapisaniu zielony wiersz podaje typ i oferuje **Undo**.

<figure><img src="../../.gitbook/assets/ka-source-badges-en.png" alt="Typ połączenia z dopiskiem Only Tables i przykładowymi połączeniami, każde z plakietką Document lub Table i nazwą pliku"><figcaption><p>Każde przykładowe połączenie pokazuje, gdzie je znaleziono: plakietka Document lub Table i nazwa pliku. Typ ma dopisek Only Tables. Zrzut ekranu przedstawia interfejs w języku angielskim.</p></figcaption></figure>

## Reguła dotyczy nowych połączeń

{% hint style="warning" %}
Reguła dotyczy połączeń znalezionych **po** jej zapisaniu. Połączenia, które już istnieją, pozostają bez zmian. Na zrzucie ekranu pierwszy przykład, znaleziony w dokumencie, jest starszy niż reguła. Aby zastosować regułę do istniejących dokumentów, przetwórz je ponownie.
{% endhint %}

Połączenia znalezione w źródle, na które reguła nie zezwala, **nie są zapisywane**. Elementy, które były używane wyłącznie przez takie połączenie, są również pomijane. Reguła jest zachowywana, gdy zmieniasz ustawienia bazy wiedzy, i podąża za typem, gdy zmienisz jego nazwę.

## Reguła dla rodzaju elementu

Czasem łatwiej powiedzieć to dla całego **rodzaju elementu**, na przykład „Zamówienie”, niż dla każdego typu połączenia.

1. W sprawdzaniu otwórz sekcję **Source by kind of entry** (przycisk **Show**).
2. Wpisz rodzaj, na przykład **Zamówienie**.
3. Wybierz źródła i kliknij **Save rule**.

Od tego momentu asystent jest proszony o nazwanie rodzaju każdego znalezionego elementu. Elementy tego rodzaju, które pochodzą ze źródła niedozwolonego przez regułę, oraz połączenia, które ich dotyczą, są odrzucane. Aby zmienić regułę, kliknij jej nazwę na liście, zmień źródła i zapisz ponownie. **Remove** usuwa regułę. Można zapisać do 30 reguł według rodzaju elementu.

{% hint style="warning" %}
Rodzaj nazywa model językowy. Może pominąć rodzaj lub nazwać go inaczej, więc reguła nie obejmuje każdego elementu. Sprawdź wynik po odczytaniu nowych dokumentów. Reguła dla typu połączenia jest bardziej niezawodna niż reguła dla rodzaju elementu.
{% endhint %}

## Przykład krok po kroku: zamówienia tylko z tabeli

Dział zakupów eksportuje **Orders.csv** z kolumnami numer zamówienia, dostawca, artykuł i ilość. Faktury i wiadomości e-mail wspominają zamówienia w zdaniach takich jak „Zamówienie PO-7781 złożono u Mueller GmbH”.

1. Otwórz sprawdzanie i typ połączenia **placed with**. W dokumencie niemieckim asystent może nazwać go „bestellt bei”.
2. Wybierz tylko **Tables** i kliknij **Save source**.
3. Odczytaj dokumenty (nowe lub przetwórz istniejące ponownie).

W naszym teście ze zmyślonymi danymi wszystkie trzy połączenia tego typu znalezione później pochodziły z tabeli **Orders.csv**. To samo zdanie w fakturach i wiadomościach e-mail nie dało żadnego połączenia tego typu. Każde przykładowe połączenie pokazuje plakietkę **Table** i nazwę pliku, więc możesz to sprawdzić.

## Częste pytania

| Pytanie | Odpowiedź |
| --- | --- |
| Zapisano regułę, ale stare połączenia nadal są. | Reguła dotyczy nowych połączeń. Przetwórz dokumenty ponownie, aby ją zastosować. |
| Chcę usunąć ograniczenie. | Wybierz wszystkie źródła i zapisz. |
| Gdzie zobaczę, skąd pochodzi połączenie? | W sprawdzaniu. Każde przykładowe połączenie pokazuje swoje źródło jako plakietkę wraz z nazwą pliku. |
| Czy po wprowadzeniu reguły na obrazie grafu brakuje elementów? | Elementy znalezione wyłącznie przez połączenia odrzucone przez regułę nie są zapisywane. Wszystkie pozostałe zostają. |

Zobacz także [Sprawdzanie typów połączeń](review-connection-types.md).
