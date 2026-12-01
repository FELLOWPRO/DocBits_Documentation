# Modele, ograniczenia i słownik pojęć

Ta strona wyjaśnia, czego Knowledge Assistant używa do czytania, wyszukiwania i odpowiadania, czego graf wiedzy nie potrafi oraz jakie pojęcia występują w tej sekcji.

## Czego używa

Knowledge Assistant współpracuje z modelami o różnych zadaniach. Udostępnia je platforma.

| Zadanie | Co robi |
| --- | --- |
| **Model osadzeń (embedding)** | Zamienia tekst na liczby, aby można było znajdować podobne fragmenty. Jest używany przy odczytywaniu dokumentów i przy Twoim pytaniu |
| **Model rerankingu** | Porządkuje znalezione fragmenty według tego, jak dobrze odpowiadają na pytanie |
| **Model czatu** | Pisze odpowiedź. Czyta też dokumenty, aby zaproponować typy połączeń grafu wiedzy |
| **Model wizyjny** | Odczytuje zdjęcia i obrazy w dokumentach |

Pytania o miejsce przetwarzania, zastosowany model językowy i umowy powierzenia przetwarzania danych są wyjaśniane dla Twojego środowiska, wiążąco, w Twojej ofercie. Ta dokumentacja nie składa na ten temat żadnych oświadczeń.

## Gdzie przechowywany jest graf wiedzy

Połączenia grafu wiedzy są przechowywane w tym samym systemie wyszukiwania co Twoje dokumenty (OpenSearch). Sprawdzanie typów połączeń ([Sprawdzanie typów połączeń](review-connection-types.md)) oraz źródła ([Wybór, skąd pochodzi połączenie](set-connection-source.md)) współpracują z tym magazynem. Jeśli baza wiedzy korzysta z innego magazynu grafów, sprawdzanie nie jest oferowane.

## Ograniczenia

* **Ukryte do zatwierdzenia.** Gdy włączona jest opcja **Find new connection types automatically**, nowe typy połączeń pojawiają się w wyszukiwaniu i na czacie dopiero po zatwierdzeniu przez kogoś.
* **Tylko nowe dokumenty.** Włączenie ustawienia i zapisanie reguły źródła dotyczą dokumentów odczytanych później. Istniejące połączenia się nie zmieniają.
* **Jedno źródło na dokument.** Dokument liczy się jako dokument, dokument DocBits, tabela lub strona wiki, nigdy jako dwa naraz.
* **Propozycje zależą od modelu.** To, jakie typy połączeń są proponowane, zależy od modelu językowego i Twoich dokumentów. Nazwy mogą się różnić między dokumentami („wystawia”, „wystawił”). Użyj **It is the same as …**, aby je połączyć.
* **Reguły według rodzaju elementu** zależą od rodzaju, który nazwie model. Są mniej dokładne niż reguły dla typów połączeń.
* **Rozmiar.** Sprawdzanie wyświetla najwyżej 100 najczęstszych typów na listę. Lista typów zatwierdzonych mieści najwyżej 50 typów.
* **Kto może decydować.** Tylko osoby, które mogą edytować bazę wiedzy, mogą sprawdzać i decydować.

## Słownik pojęć

| Pojęcie | Znaczenie |
| --- | --- |
| **Baza wiedzy** | Zbiór dokumentów, o które możesz zadawać pytania |
| **Graf wiedzy** | Rzeczy znalezione w dokumentach (elementy) i połączenia między nimi |
| **Element** | Jedna rzecz w grafie, na przykład firma, faktura lub zamówienie |
| **Rodzaj elementu** | Czym jest element, na przykład „Zamówienie” lub „Dostawca”. Można go użyć w regule źródła |
| **Połączenie** | Powiązanie dwóch elementów, na przykład „Mueller GmbH wystawia fakturę RE-2291” |
| **Typ połączenia** | Rodzaj połączenia, na przykład „wystawia” |
| **Zatwierdzony, odrzucony** | Decyzja dotycząca proponowanego typu połączenia. Typy odrzucone są ukryte i nie są proponowane ponownie |
| **Źródło** | Gdzie znaleziono połączenie: dokument, dokument DocBits, tabela lub wiki |
| **Podorganizacja** | Część Twojej organizacji w DocBits. Bazy wiedzy i dokumenty należą do podorganizacji. Zobacz [Co potrafi, a czego nie](https://docs.docbits.com/advanced-functions-and-tools/knowledge-assistant/what-it-can-and-cannot-do) |
| **CROSS** | Widok wszystkich podorganizacji. Jest tylko do odczytu, a czaty pozostają prywatne. Aby utworzyć bazę wiedzy lub wgrać dokumenty, najpierw wybierz podorganizację |
