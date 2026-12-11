# Kredyty i rozliczenia

Company Brain zużywa kredyty przy imporcie dokumentów do bazy wiedzy. Ta strona wyjaśnia, jak kredyty są liczone.

## Co jest liczone

Każdy zaimportowany dokument zużywa kredyty według liczby stron:

* **1 strona = 1,00 kredytu.**
* Dokument zużywa co najmniej 1 kredyt, nawet jeśli ma mniej stron albo DocBits nie potrafi odczytać liczby stron.
* DocBits pobiera liczbę stron z dokumentu. Jeśli dokument jej nie zawiera, używa liczby stron, które przeszły rozpoznawanie tekstu, a w ostateczności liczy 1 stronę.
* Każdy zaimportowany dokument jest liczony raz. Powtórne zgłoszenie tego samego importu jest ignorowane.

Jeśli dokument wymagał rozpoznawania tekstu (skan lub zdjęcie), import jest księgowany pod własną metodą zużycia, **RAG import with OCR**. Obecnie obie metody liczą tak samo, 1,00 kredytu za stronę.

<!-- Beleg: doc2-api services/rag_usage.py (origin/dev): credit_used = max(1, pages) * Multiplikator der Methode (heute 1x); Methoden RAG_IMPORT und RAG_IMPORT_OCR; App DOC_RAG; Seitenzahl aus page_count, sonst ocr_page_count, sonst 1 (usagelog/pages.go, Deckel 100000). Stand: dev. Auf main/prod von doc2-api noch nicht vorhanden, vor Veröffentlichung für prod bestätigen. -->

## Czego tu nie liczymy

Ta strona dotyczy importu dokumentów. Zadawanie pytań na Czacie oraz uruchamianie agenta lub automatyzacji nie wchodzi w to liczenie. <!-- Verbrauch von Fragen/Läufen: nicht belegt, hier nicht behauptet. -->

## Sub-organizacje

Import jest księgowany dla organizacji, a gdy baza wiedzy należy do sub-organizacji, także dla tej sub-organizacji.

## Przykład

Baza wiedzy otrzymuje 12-stronicową umowę (cyfrowy PDF), 3-stronicowy zeskanowany list i 1-stronicowe zdjęcie dokumentu dostawy.

| Dokument | Strony | Metoda | Kredyty |
| --- | --- | --- | --- |
| Umowa | 12 | Import | 12,00 |
| Zeskanowany list | 3 | Import z OCR | 3,00 |
| Zdjęcie | 1 | Import z OCR | 1,00 |

Trzy importy zużywają 16,00 kredytów.

## Jak ograniczyć zużycie

* Przesyłaj tylko dokumenty, które należą do bazy wiedzy. Opis bazy wiedzy, który mówi, co do niej nie należy, pomaga współpracownikom.
* Dokument przesłany ponownie jest odrzucany i nie zużywa kredytów po raz drugi.
* Graf wiedzy i inne opcjonalne funkcje wykonują dodatkowe wywołania modelu podczas czytania dokumentów. Zobacz [Graf wiedzy](knowledge-graph.md).

<!-- Abschnitt "Wo der Verbrauch sichtbar ist" bewusst weggelassen: Anzeige der App DOC_RAG in der Verbrauchsübersicht (/credits/consumption) nicht geprüft. -->
