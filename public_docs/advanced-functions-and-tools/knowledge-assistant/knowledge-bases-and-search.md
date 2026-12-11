# Bazy wiedzy: co jest odczytywane i jak pytać

Tworząc bazę wiedzy, **nie** określasz, co asystent ma wyodrębnić. Nie ma listy pól ani szablonu wyodrębniania dla bazy wiedzy. Asystent odczytuje **cały tekst** każdego przesłanego dokumentu i na jego podstawie odpowiada. Ta strona wyjaśnia, co to oznacza przy tworzeniu bazy wiedzy i zadawaniu pytań.

## Co jest odczytywane automatycznie

| Treść | Sposób odczytu |
| --- | --- |
| Tekst w plikach PDF, Word, Markdown i tekstowych | Odczytywany w całości i dzielony na fragmenty. |
| Tabele w PDF i Excelu | Odczytywane **wiersz po wierszu**. |
| Zeskanowane PDF i zdjęcia | Odczytywane przez rozpoznawanie tekstu, następnie przeszukiwalne jak każdy inny tekst. |
| Krótkie podsumowanie dokumentu | Tworzone automatycznie po odczytaniu tekstu. |

O wszystko, co jest w dokumencie, można pytać, na przykład o numer dokumentu dostawy, zlecenie produkcyjne lub adres dostawy. Nie musisz z góry nazywać tych wartości.

{% hint style="info" %}
Wyodrębnianie **pól**, takich jak numer faktury, kwota czy dostawca, to inna funkcja: przetwarzanie dokumentów w DocBits. Sumy, listy i filtry obejmujące wiele dokumentów pochodzą z pulpitu DocBits, a nie z Asystenta wiedzy.
{% endhint %}

## Nazwa i opis przy tworzeniu bazy wiedzy

| Pole | Co robi |
| --- | --- |
| **Nazwa bazy wiedzy** | Wyświetlana na liście i w polu pytania, gdy wybierasz bazę wiedzy. |
| **Opis bazy wiedzy** | Opcjonalny. Asystent widzi pierwsze 240 znaków, gdy musi wybrać spośród kilku baz wiedzy. **Nie** zmienia tego, co jest odczytywane ani znajdowane. |

Pusty opis jest w porządku, dopóki sam wybierasz bazę wiedzy (patrz niżej). Jeśli Twoja organizacja ma kilka baz wiedzy, napisz jedną linijkę o tym, czym są dokumenty, na przykład „Dokumenty dostawy i potwierdzenia zamówień od Pfaudler, 2025”.

## Pytanie o konkretny numer lub nazwę

1. **Wybierz bazę wiedzy** w polu pytania (przycisk **@**), aby asystent przeszukiwał tylko ją.
2. **Wpisz wartość dokładnie tak, jak występuje w dokumencie**, razem z rodzajem dokumentu i, jeśli ją znasz, z etykietą. Na przykład: „Jakie zlecenie produkcyjne i jaki numer dostawy są podane w dokumencie dostawy Pfaudler? Czy 9353939 to numer dostawy?”
3. **Otwórz źródło** pod odpowiedzią i potwierdź wartość w dokumencie.

Etykiety w pytaniu i w dokumencie nie muszą się zgadzać. Dokument dostawy może drukować „Lieferungsnr.”, a Ty piszesz „numer dostawy” albo „Belegnummer”; najbardziej pomaga podanie samego numeru.

## Jeśli asystent nie znajduje wartości, która jest w dokumencie

* Sprawdź, czy dokument ma w bazie wiedzy status **Completed**. Dokument, który jest jeszcze przetwarzany, nie jest jeszcze przeszukiwany.
* Wybierz bazę wiedzy dokumentu przyciskiem **@** zamiast przeszukiwać wszystkie bazy wiedzy.
* Wybierz **Rebuild Document** dla dokumentu, poczekaj na status **Completed** i zapytaj ponownie. Dokument zostanie odczytany i zaindeksowany od nowa.
* Jeśli odpowiedź nadal mówi, że nie może zweryfikować wartości, zgłoś pomocy technicznej **nazwę dokumentu i wartość**.

Zobacz też [Rozwiązywanie problemów](troubleshooting.md) i [Co potrafi, a czego nie](what-it-can-and-cannot-do.md).
