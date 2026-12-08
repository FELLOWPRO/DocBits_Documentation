# Dodawanie i edytowanie typów dokumentów

Administratorzy mogą utworzyć niestandardowy typ dokumentu lub zmienić ustawienia istniejącego. Otwórz **Ustawienia → Przetwarzanie dokumentów → Typy dokumentów** (grupa w menu bocznym **Przetwarzanie dokumentów**). Strona oddziela wbudowane **Domyślne typy dokumentów** od **Niestandardowych typów dokumentów**.

<figure><img src="../../../../.gitbook/assets/doctypes-activation-20261207-pl.png" alt="Strona Typy dokumentów: sekcja Domyślne typy dokumentów z kartą Faktura, która pokazuje przełączniki Aktywować i Ekstrakcja, koło zębate Więcej ustawień oraz linki Układy, Pola, Tabele, Zasady walidacji, Zasady transformacji, Skrypty, Szkolenie modelowe, E-dokument, Podtypy dokumentów i Dzienniki; pozostałe karty pokazują mniej linków"><figcaption><p>Z karty typu dokumentu otworzysz ustawienie, które chcesz zmienić. Karta Faktura ma najwięcej linków, ponieważ ma włączone zasady walidacji i transformacji.</p></figcaption></figure>

## Tworzenie niestandardowego typu dokumentu

1. Przewiń do sekcji **Niestandardowe typy dokumentów** i wybierz **+ Nowy**. Domyślnych typów dostarczanych przez DocBits nie można usunąć; dla nowej kategorii utwórz typ niestandardowy.
2. W sekcji **Tworzyć** podaj czytelną **Nazwę**. Wybierz **Dostępny stół**, jeśli ten typ dokumentu ma zawierać tabele pozycji. Wybierz **Automatyczny** do szkolenia modelu na przykładowych dokumentach albo **Wyrażenie regularne** do rozpoznawania opartego na wzorcach. **Opis** oraz wybór między **Automatyczny** a **Wyrażenie regularne** sterują tylko krokami kreatora; opis nie jest zapisywany w typie dokumentu.
3. Wybierz **Następny**, aby utworzyć typ dokumentu i kontynuować konfigurację. **Następny zapisuje nowy typ już w tym momencie**; nie jest to tylko podgląd. Unikaj wpisywania nazwy testowej w organizacji produkcyjnej.
4. Dla opcji **Automatyczny** wgraj co najmniej **10 przykładowych dokumentów** przed kontynuowaniem. Dla **Wyrażenia regularnego** utwórz co najmniej **dwa wzorce**. Wymagania te wynikają z obecnego procesu tworzenia. Szczegóły szkolenia opisuje sekcja [Szkolenie modelu](model-training/README.md).
5. W sekcji **Pola i grupy** utwórz potrzebne grupy (karta **Grupy**) i co najmniej jedno pole (karta **Pola**). Jeśli wybrano **Dostępny stół**, przejdź do kroku tabeli (karty **Tabele** i **Kolumny**) i skonfiguruj tabelę. Wybierz **Zakończ**, gdy wymagana konfiguracja jest gotowa.
6. Włącz **Aktywować** na karcie nowego typu. **Nowy typ dokumentu jest domyślnie nieaktywny**; nie przetwarza żadnych dokumentów, dopóki go nie aktywujesz. Jeśli opuścisz kreator przed wybraniem **Zakończ**, już zapisany typ pozostaje na liście w stanie niekompletnym i nieaktywnym.

### Zasady nazewnictwa

* Nazwa jest wymagana i może zawierać litery, cyfry, spacje, myślniki i podkreślenia.
* DocBits zamienia spacje na podkreślenia, a nazwę na wielkie litery; **Tytuł** pozostaje taki, jak go wpisano.
* Nazwa musi być unikalna i nie może być taka sama jak domyślny typ dokumentu (na przykład Potwierdzenie zamówienia) ani jeden z Twoich własnych typów.
* Nazwy nie można zmienić po utworzeniu. Aby użyć innej nazwy, utwórz nowy typ.

<figure><img src="../../../../.gitbook/assets/dbdc180-custom-new-pl.png" alt="Sekcja Niestandardowe typy dokumentów z przyciskiem Nowy"><figcaption><p>Przycisk Nowy uruchamia kreatora niestandardowego typu dokumentu.</p></figcaption></figure>

<figure><img src="../../../../.gitbook/assets/doctypes-create-wizard-20261207-pl.png" alt="Strona Utwórz nowy typ dokumentu z krokami Tworzyć, Prześlij i Pola i grupy, polami Nazwa i Opis, polem wyboru Dostępny stół, przyciskami Automatyczny i Wyrażenie regularne oraz przyciskiem Następny"><figcaption><p>Pierwszy krok kreatora. Wybierz Automatyczny lub Wyrażenie regularne i wybierz Następny, co zapisuje nowy typ.</p></figcaption></figure>

## Edytowanie istniejącego typu dokumentu

Znajdź kartę typu w sekcji **Domyślne typy dokumentów** lub **Niestandardowe typy dokumentów**. Elementy na każdej karcie mają różne zadania:

| Element | Co robi |
| --- | --- |
| **Aktywować** | Włącza lub wyłącza przetwarzanie tego typu dokumentu. Przed zmianą sprawdź aktualny stan. |
| **Ekstrakcja** | Przełącza między trybami ekstrakcji **Flex** i **Fix**; nie włącza ani nie wyłącza typu dokumentu. Najedź kursorem na przełącznik, aby zobaczyć aktualny tryb. Można go zmieniać tylko dla niestandardowych typów dokumentów; dla typów domyślnych DocBits odrzuca zmianę z komunikatem o błędzie. |
| **Ustawienia** (koło zębate) | Otwiera **Więcej ustawień** dla tego typu dokumentu. |
| **Układy** | Otwiera układ walidacji. Zobacz [Nawigacja w Menedżerze Układów](layout-manager/navigating-the-layout-manager.md). |
| **Pola** | Otwiera konfigurację pól. Zobacz [Dodawanie i Edytowanie Pól](fields/adding-and-editing-fields.md). |
| **Tabele** | Otwiera kolumny tabeli dla tego typu dokumentu. |
| **Zasady walidacji** | Otwiera [niestandardowe reguły walidacji](custom-validation-rules.md) tego typu dokumentu. Widoczne, gdy menedżer reguł jest dostępny. |
| **Zasady transformacji** | Otwiera [zasady transformacji](transformation-rules/README.md) tego typu dokumentu. Widoczne, gdy menedżer reguł jest dostępny. |
| **Skrypty** | Otwiera skrypty przetwarzania, gdy ta funkcja jest dostępna. |
| **Szkolenie modelowe** | Otwiera dane treningowe i opcje modelu. |
| **E-dokument** | Otwiera ustawienia dokumentów elektronicznych, jeśli są dostępne. Zobacz [Dokumenty elektroniczne](edi/README.md). |
| **Podtypy dokumentów** | Otwiera ustawienia podtypów; zobacz [Podtypy Dokumentów](document-sub-types.md). |
| **Dzienniki** | Otwiera [Dzienniki wykonania reguł](rule-execution-logs.md) tego typu dokumentu, jeden wiersz na ocenioną regułę. Widoczne, gdy włączone jest Zarządzanie układami, Niestandardowe reguły walidacji lub Zasady transformacji. |

**Układy**, **Pola**, **Tabele**, **Szkolenie modelowe** i **Podtypy dokumentów** są zawsze widoczne; pozostałe linki zależą od funkcji włączonych w organizacji. Otwórz odpowiednią sekcję, wprowadź tam zamierzoną zmianę i sprawdź przykładowy dokument w widoku walidacji, zanim użyjesz zaktualizowanego typu w normalnym przetwarzaniu.

## Usuwanie niestandardowego typu dokumentu

Typy niestandardowe pokazują na karcie ikonę kosza; typy domyślne jej nie mają. Po potwierdzeniu okna **Czy na pewno?** przyciskiem **Usuń** typ zostaje usunięty wraz z grupami pól, polami, regułami walidacji pól, tabelami i kolumnami tabel. Istniejące dokumenty nie są zmieniane, a w interfejsie nie ma cofania. Zobacz [Typy dokumentów](README.md).
