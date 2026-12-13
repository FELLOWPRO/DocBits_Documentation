# AI Model

## Przegląd

Ustawienie **AI Model** pozwala zdefiniować, który model AI jest domyślnie używany do **ekstrakcji pól** i **ekstrakcji tabel** podczas przetwarzania dokumentów.\
Wybór modelu wpływa na jakość ekstrakcji, czas przetwarzania i koszt tokenów. Opłaty zależą od warunków Twojej subskrypcji.

## Jak uzyskać dostęp

1.  Przejdź do **Settings** → **Document Processing** → **Classification and Extraction** → **General**

    <figure><img src="https://raw.githubusercontent.com/FELLOWPRO/DocBits_Documentation/refs/heads/main/public_docs/.gitbook/assets/site-complete-global-ai-model-options-en.png" alt="Sekcja Extraction w ustawieniach Classification and Extraction z otwartym menu AI Model"><figcaption><p><em>Ilustracja · angielski</em> — Menu <strong>AI Model</strong> w ustawieniach Extraction.</p></figcaption></figure>
2.  Rozwiń **Extraction** i znajdź ustawienie **AI Model**.



## Opcje modelu AI

Bieżące menu oferuje **Full**, **Fast**, **Nexus**, **Nexus Flash**, **Auto** i **Auto Nexus**. To nazwy poziomów produktu, a nie nazwy modeli dostawców. Dostępne opcje, modele bazowe i koszty tokenów mogą się zmieniać, dlatego aktualne opłaty sprawdzaj w warunkach subskrypcji.

| Opcja | Kiedy jej użyć |
| --- | --- |
| **Full** | Złożone układy, w których najważniejsza jest jakość ekstrakcji; sprawdź czas przetwarzania i koszt. |
| **Fast** | Codzienne dokumenty, w których liczy się szybkość; nazwa nie jest gwarancją dla każdego dokumentu. |
| **Nexus** | Poziom alternatywny; przed przełączeniem porównaj go na tej samej próbce dokumentów. |
| **Nexus Flash** | Szybszy wariant poziomu Nexus; sprawdź zarówno jakość, jak i opóźnienie na swoich układach. |
| **Auto** | DocBits wybiera poziom automatycznie; sprawdź wyniki i koszty. |
| **Auto Nexus** | Automatyczny wybór w ramach poziomów Nexus; sprawdź wyniki i koszty. |

Dokładne reguły wyboru opcji automatycznych nie są tu opisane. Przed zmianą modelu uruchom tę samą próbkę reprezentatywnych dokumentów dla każdego kandydata.

Gdy bieżący szablon ekstrakcji nie ma nadpisania, jego ustawienie modelu przechodzi na konfigurację organizacji. Nieustawiona wartość specyficzna dla dostawcy nie oznacza powszechnie Fast. Porównaj stałą próbkę przed zmianą modelu; sama zmiana modelu nie gwarantuje walidacji pól, uzgodnienia z zamówieniem, zatwierdzenia ani udanego eksportu.



## Tabela przypisań modeli AI

**Ekran walidacji** udostępnia punkt wejścia dla modelu specyficznego dla dostawcy. Jego nadpisanie jest zapisywane dla organizacji i bieżącego szablonu ekstrakcji (`tfidf_id`); nie aktualizuje bezwarunkowo każdego szablonu ani dokumentu historycznego należącego do tego samego dostawcy.\
\
Więcej informacji znajdziesz w odpowiedniej dokumentacji [tutaj](../../../../end-user-and-partner-section/end-user-section/validation-screen/supplier-specific-ai-model-for-field-and-table-extraction.md).

Tabela przypisań podsumowuje preferencje ekstrakcji związane z szablonem. Kolumny różnią się w zależności od wersji produktu; używaj bieżących nagłówków, aby sprawdzić powiązanie z dostawcą, model, opcje ekstrakcji i informacje audytowe:

* **Supplier ID** – Unikalny identyfikator dostawcy
* **AI Model** – Poziom skonfigurowany dla tego wpisu szablonu
* **Use Structured Extraction (AI)**, jeśli występuje – Preferencja ekstrakcji strukturalnej tego wpisu
* **E-Text** – Wskazuje, czy funkcja E-Text jest włączona
* **Created By / Modified By / Created On / Modified On** – Kto ustawił wpis i kiedy
* **Action** – Zawiera opcję usunięcia wpisu



### Usuwanie wpisu — usuwanie nadpisań szablonu

Zanim administrator usunie wpis, musi ustalić jego szablon ekstrakcji i wszystkie zawarte w nim preferencje. Usunięcie może usunąć kilka nadpisań szablonu, nie tylko ustawienie modelu:

1.  Kliknij trzy kropki w kolumnie **Action** obok wpisu dostawcy i wybierz **Delete**.


2.  Pojawi się okno potwierdzenia — potwierdź, że chcesz usunąć wpis.



Po usunięciu dalsze przetwarzanie odczytuje obowiązującą konfigurację organizacji i wartości zapasowe dla tego szablonu. Inne szablony powiązane z tym samym dostawcą mogą zachować własne nadpisania. Usunięcie nie przetwarza automatycznie dokumentów historycznych.

## Ustawienia i nadpisania

Structured Output to ustawienie niezależne od poziomu modelu. Zmień je w **More options** na dokumencie; potwierdzenie zapisuje nadpisanie i ponownie uruchamia ten dokument. Wskaźniki na liście ustawień są tylko do odczytu. Usunięcie wpisu preferencji może usunąć kilka nadpisań jednocześnie. Zobacz [Structured Output dla tabel](../../../../end-user-and-partner-section/end-user-section/ai-table/structured-output.md).
