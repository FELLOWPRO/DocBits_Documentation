# Rule Execution Logs

**Rule Execution Logs** pokazują, co Twoje reguły zrobiły z dokumentem. Dla każdej oceny reguły, która zapisuje swoje wykonanie, log przechowuje wynik, dokument, regułę i przyczynę. Użyj go, aby dowiedzieć się, dlaczego reguła walidacji zadziałała lub milczała, dlaczego reguła transformacji zmieniła wartość lub została pominięta oraz dlaczego reguła wyboru układu wybrała układ lub go nie wybrała.

Ta sama strona obsługuje trzy rodzaje reguł:

* [Własne reguły walidacji](custom-validation-rules.md)
* [Reguły transformacji](transformation-rules/README.md)
* [Reguły wyboru układu](layout-manager/layout-selection-rules.md)

## Kiedy reguła jest logowana

Reguła zapisuje wpisy w logu tylko wtedy, gdy jej opcja **Log execution** jest włączona. Opcja jest ustawiana dla każdej reguły osobno i jest **domyślnie wyłączona**, więc nowa reguła nie zostawia śladu, dopóki jej nie włączysz. Po włączeniu zapisywana jest każda ocena tej reguły, także te, w których reguła nie miała zastosowania. Dla reguł uruchamianych dla każdego wiersza tabeli może być zapisany jeden wpis na wiersz.

{% hint style="warning" %}
Włącz **Log execution** na czas analizy reguły i potem wyłącz je ponownie. Tabela logów stale rośnie z każdą oceną. Nie znaleźliśmy automatycznego okresu przechowywania ani czyszczenia tych wpisów, a strona nie oferuje usuwania. Reguła logowana na stałe przy typie dokumentu o dużym wolumenie tworzy bardzo wiele wpisów.
{% endhint %}

## Otwieranie logów

1. Otwórz **Settings → Document Processing → Document Types**.
2. Na karcie typu dokumentu wybierz **Logs**.

Łącze **Logs** pojawia się na karcie tylko wtedy, gdy dla typu dokumentu aktywna jest co najmniej jedna z funkcji reguł: Manage Layouts, Custom Validation Rules lub Transformation Rules. Włączasz je w **More Settings** typu dokumentu (ikona koła zębatego). Logi zawsze należą do jednego typu dokumentu: każde wyszukiwanie jest ograniczone do typu dokumentu danej strony.

Administratorzy mają drugą drogę z **Pulpitu**. Akcja wiersza **Rule Execution Logs** dokumentu otwiera tę samą listę w oknie pełnoekranowym. Dokument i jego typ są już wypełnione, wyszukiwanie jest ustawione na **Document**, a typ reguły na **Validation**; zmień typ reguły, aby zobaczyć inne reguły dla tego samego dokumentu. Akcja jest widoczna tylko wtedy, gdy dla typu dokumentu aktywna jest jedna z funkcji reguł.

<figure><img src="../../../../.gitbook/assets/rule-execution-logs-dashboard-dialog-20261207-pl.png" alt="Okno Rejestry wykonywania reguł otwarte z Pulpitu dla wybranego dokumentu"><figcaption><p>Rejestry wykonywania reguł otwarte z wiersza dokumentu na Pulpicie: dokument i jego typ są już wypełnione.</p></figcaption></figure>

Strona jest tylko do odczytu. Nie pozwala eksportować, zmieniać ani usuwać wpisów.

## Wyszukiwanie i filtrowanie

<figure><img src="../../../../.gitbook/assets/rule-execution-logs-page-20261207-pl.png" alt="Strona Rejestry wykonywania reguł z filtrami wyszukiwania nad tabelą wpisów logu"><figcaption><p>Strona Rejestry wykonywania reguł: filtry u góry, poniżej jeden wiersz na każdą ocenę. Dopóki nie wyszukasz, tabela podpowiada, co wpisać.</p></figcaption></figure>

Nagłówek pokazuje tytuł, typ dokumentu i, po prawidłowym wyszukiwaniu, liczbę wpisów logu. Przycisk odświeżania ponownie wczytuje listę.

DocBits nie wyświetla od razu wszystkich wpisów typu dokumentu. Najpierw określasz, czego szukasz.

| Filtr | Co robi |
| --- | --- |
| **Find by** | Wybiera sposób wyszukiwania: **Rule key**, **Rule ID** lub **Document**. |
| Pole wyszukiwania | Wpisz wartość. Jego etykieta zależy od **Find by** (klucz reguły, ID reguły lub ID dokumentu). Wyszukiwanie rozpoczyna się chwilę po zakończeniu pisania. Wartość jest wymagana. |
| **Rule Type** | **All**, **Validation**, **Transformation** lub **Layout selection**. Przy wyszukiwaniu według **Document** pole **Rule Type** jest wymagane. |
| **Outcome** | Ogranicza listę do jednego wyniku, na przykład **failed**. Zobacz tabelę wyników poniżej. |
| **Executed** | **All**, **Executed** lub **Not executed**. |
| **From Date** / **Do tej pory** | Ogranicza listę według czasu oceny. Oba dni są wliczone w całości, od 00:00:00 do 23:59:59 UTC. Jeśli **From Date** jest późniejsza niż data końcowa, strona pokazuje błąd. |

Dopóki nie wpiszesz wartości, tabela pokazuje, czego brakuje, na przykład *Search for a rule key, rule ID or document* lub *Choose a rule type*. Jeśli nic nie pasuje, pokazuje *No rule execution logs found*.

## Wyniki

**Outcome** zależy od rodzaju reguły. Filtr oferuje wszystkie wartości, niezależnie od typu reguły.

| Typ reguły | Wyniki |
| --- | --- |
| Validation | **passed**, **failed**, **skipped** |
| Transformation | **applied**, **no_change**, **skipped** |
| Layout selection | **matched**, **not_matched** |

**Executed** informuje, czy logika reguły została uruchomiona. Reguła, której warunek **Applies when** wyklucza dokument, jest logowana jako niewykonana.

## Tabela

Najnowsze wpisy są na początku. Tabela nie jest sortowalna i nie ma filtrów kolumn. Możesz wyświetlać 10, 25 (domyślnie) lub 50 wpisów na stronę.

| Kolumna | Znaczenie |
| --- | --- |
| **Executed At** | Kiedy reguła została oceniona. |
| **Outcome** | Wynik, pokazany jako kolorowa etykieta. |
| **Rule** | Klucz reguły i typ reguły. |
| **Scope** | Gdzie działa reguła, na przykład pole nagłówka lub kolumna tabeli. |
| **Document ID** | Dokument i jego typ. Ukryta przy wyszukiwaniu według dokumentu, ponieważ każdy wiersz należy do tego samego dokumentu. |
| **Row** | Wiersz tabeli, dla reguł uruchamianych dla każdego wiersza. |
| **Severity** | Waga reguły, dla reguł walidacji. |

## Szczegóły wpisu

Wybierz wiersz, aby otworzyć szczegóły po prawej stronie.

<figure><img src="../../../../.gitbook/assets/rule-execution-log-detail.png" alt="Szczegóły wpisu logu pominiętej reguły transformacji ze śladem warunku w Log Details"><figcaption><p>Szczegóły wpisu. Ślad pokazuje, że reguła oczekiwała <code>abcd</code>, a w dokumencie znalazła <code>911892112</code>.</p></figcaption></figure>

Szczegóły zawierają pola: **outcome**, **executed**, **rule_type**, **rule_key**, **rule_id**, **doc_id**, **doc_type**, **scope**, **target_field**, **row_index**, **severity**, **created_on** i **created_by**. Wpisy zapisane przez sam silnik reguł pokazują jako twórcę **Rule engine**.

**Log Details** pokazuje pełny rekord jako JSON. Jeśli reguła ma warunek **Applies when**, rekord zawiera **ślad warunku**: jedną pozycję na linię warunku z operatorem, polem, wartością oczekiwaną, rzeczywistą wartością dokumentu i informacją, czy linia została spełniona. Jak go czytać, opisano w sekcji [Odczyt śladu warunku w logach](rule-conditions-applies-when.md#odczyt-sladu-warunku-w-logach).

## Typowe pytania

| Pytanie | Jak znaleźć odpowiedź |
| --- | --- |
| Dlaczego na dokumencie pokazano błąd walidacji? | Wyszukaj według **Document**, wybierz **Rule Type** **Validation**, ogranicz **Outcome** do **failed** i otwórz wpis. |
| Dlaczego reguła nie zadziałała? | Ustaw **Executed** na **Not executed** lub **Outcome** na **skipped** i przeczytaj ślad warunku. |
| Czy moja transformacja cokolwiek zmieniła? | Wyszukaj według **Rule key** i porównaj **applied** oraz **no_change**. |
| Który układ został wybrany? | Wybierz **Rule Type** **Layout selection** i sprawdź, która reguła pokazuje **matched**. |

## Powiązane strony

* [Własne reguły walidacji](custom-validation-rules.md)
* [Reguły transformacji](transformation-rules/README.md)
* [Warunki reguł (Applies when)](rule-conditions-applies-when.md)
* [Reguły wyboru układu](layout-manager/layout-selection-rules.md)

**Która reguła oznaczyła pole?** · [Diagnostyka](../../../../practice/50-cases.md#set-6) · [Starszy konsultant · sprawdzanie reguły](../../../../practice/50-cases.md#chat-3)
