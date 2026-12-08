# Kolumny tabeli

Kolumny tabeli określają, jakie kolumny ma tabela pozycji dokumentu danego typu: co DocBits wyodrębnia do każdej kolumny, co użytkownik widzi na ekranie walidacji oraz co jest wysyłane do systemu ERP podczas eksportu.

**Gdzie:** Settings → Document Processing → Document Types → karta typu dokumentu → łącze **Tables** (strona nosi tytuł *Table columns*). Mogą ją otworzyć tylko administratorzy. Ta strona konfiguruje kolumny tabeli pozycji, a nie kolumny pulpitu.

<figure><img src="../../../../../.gitbook/assets/table-columns-use-ai-20261207-pl.png" alt="Lista Kolumny tabeli typu dokumentu Faktura z otwartą listą Użyj sztucznej inteligencji przy kolumnie, oferującą Domyślne, Tak i Nie"><figcaption><p>Lista Kolumny tabeli. Lista Użyj sztucznej inteligencji przy kolumnie oferuje Domyślne, Tak i Nie.</p></figcaption></figure>

## Co widzisz

Każdy wiersz to jedna kolumna jednej tabeli. Lista pokazuje:

| Kolumna | Znaczenie |
|---|---|
| **Column name** | Nazwa techniczna, generowana z tytułu (wielkie litery, podkreślenia). Używana w skryptach, mapowaniach eksportu i API. Nie można jej później zmienić. |
| **Title** | Etykieta wyświetlana na ekranie walidacji. Kliknij tytuł, aby edytować go w miejscu, lub użyj ikony tłumaczenia w kolumnie *Actions* (*Update translation key*). |
| **Column Type** | Amount, STRING, Date, Number lub BOOLEAN. Określa walidację i formatowanie. |
| **Table name** | Tabela, do której należy kolumna, na przykład `INVOICE_TABLE`. |
| **Is Required** | Dokumentu nie można zatwierdzić, dopóki ta kolumna jest pusta w którymkolwiek wierszu. |
| **Read Only** | Użytkownicy widzą wartość, ale nie mogą jej edytować. |
| **Hidden** | Kolumna nie jest ani wyświetlana, ani eksportowana. Służy do wyłączania domyślnych kolumn, których nie potrzebujesz. |
| **Use AI** | Wybór trzech stanów: Domyślne przejmuje wybór AI typu dokumentu, Tak jawnie żąda kolumny, a Nie wyklucza ją ze schematu bazowego. To niezależne od Wymagana, Tylko do odczytu i Ukryta. Zobacz [Use AI: Domyślne, Tak lub Nie](editing-and-deleting-columns.md#use-ai-domyslne-tak-lub-nie). |
| **Actions** | Ikona tłumaczenia: otwiera okno *Update translation key*. Ikona informacji: skąd pochodzi wyświetlana etykieta (Twoje tłumaczenie, wartość domyślna, klucz). Menu z trzema kropkami: *Delete*, tylko dla kolumn utworzonych przez Twoją organizację; kolumny domyślne można jedynie ukryć. |

Nad listą znajduje się **pole wyszukiwania**, które filtruje wiersze (przeszukuje wszystkie komórki). Kolumny listy można zmieniać kolejnością przeciągnij i upuść; ta kolejność jest zapisywana tylko w Twojej przeglądarce. Dwa przyciski:

* **Create new table**: druga tabela pozycji dla danego typu dokumentu (na przykład tabela opłat obok tabeli pozycji towarowych). Okno prosi o *Table name*: jest zapisywana wielkimi literami, może zawierać litery, cyfry, myślnik i podkreślenie (bez spacji) i musi być unikalna.
* **Add new table column**: otwiera okno opisane w [Dodawanie nowej kolumny](adding-a-new-column.md).

## Kolumny domyślne i własne kolumny

Każdy typ dokumentu jest dostarczany z zestawem kolumn domyślnych (dla faktur: numer pozycji, opis, ilość, cena jednostkowa, kwota całkowita, podatek, …). Należą one do DocBits, a nie do Twojej organizacji, więc nie można ich usunąć, można je jedynie ukryć. Kolumny dodane przez Ciebie należą do Twojej organizacji i można je usunąć.

{% hint style="info" %}
**Zmiany dotyczą tylko nowych dokumentów.** Kolumna, którą dodasz, ukryjesz lub usuniesz, pojawi się w dokumentach przesłanych lub zrestartowanych po zmianie. Dokumenty znajdujące się już na pulpicie zachowują tabelę w takiej postaci, w jakiej została wyodrębniona. Zrestartuj dokument, aby zastosować nową konfigurację.
{% endhint %}

## Powiązane strony

* [Cel i zastosowanie](purpose-and-use.md): gdzie widoczne są kolumny tabeli
* [Dodawanie nowej kolumny](adding-a-new-column.md)
* [Edytowanie i usuwanie kolumn](editing-and-deleting-columns.md)
* [Najlepsze praktyki](best-practices-2.md)
* [Rozwiązywanie problemów](troubleshooting-1.md)
* [Structured Output dla tabel](../../../../../end-user-and-partner-section/end-user-section/ai-table/structured-output.md): jak AI używa kolumn
* [Training Line Fields / Table Training](../../../../setup/document-training/training-line-fields-table-training/README.md): naucz DocBits, gdzie znajduje się tabela dostawcy
* [AI Table](../../../../../end-user-and-partner-section/end-user-section/ai-table/README.md): co użytkownik widzi na ekranie walidacji
