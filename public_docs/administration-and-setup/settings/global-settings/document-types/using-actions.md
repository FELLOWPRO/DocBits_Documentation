# Korzystanie z akcji

Menu **Actions** podtypu oferuje także **Copy** i **Delete**. Otwórz je w **Settings → Document Processing → Document Types → Document Sub Types**, w wierszu podtypu. Pozostałe pozycje (**Fields**, **Layout Builder**, **Scripts**) opisano w [Konfigurowanie podtypów](configure-subtypes.md).

## Kopiowanie podtypu

Użyj **Copy**, gdy nowy podtyp ma wyjść od istniejącego, na przykład jako drugi wariant dostawcy z niewielkimi różnicami.

1. W wierszu podtypu otwórz **Actions** i wybierz **Copy**.
2. W oknie **Clone Sub Document Type** zachowaj proponowaną nazwę (kończy się na `_copy`) albo wpisz bardziej czytelną.
3. Wybierz **Save**, aby utworzyć kopię, lub **Cancel**, aby wyjść bez tworzenia.

Kopia zaczyna z polami, ustawieniami pól i układami oryginału. Skrypty **nie** są kopiowane; dołącz je do kopii ponownie w **Scripts**. Tytuł kopii jest początkowo taki sam jak jej nazwa, więc jeśli chcesz inną nazwę wyświetlaną, zmień ją w **Edit**. Zmiany w kopii nie zmieniają oryginału.

## Usuwanie podtypu

1. W wierszu podtypu otwórz **Actions** i wybierz **Delete**.
2. Potwierdź komunikat **Are you sure?** przyciskiem **Delete**.

{% hint style="warning" %}
Usunięcie usuwa tylko sam podtyp; nadrzędny typ dokumentu i jego dokumenty nie są usuwane. Usuwaj podtyp tylko wtedy, gdy nie jest już potrzebny, i sprawdź wcześniej, czy nadal korzystają z niego dokumenty lub dostawcy. W interfejsie nie ma cofania; jeśli chcesz tylko coś wypróbować, użyj **Copy** i pracuj na kopii.
{% endhint %}
