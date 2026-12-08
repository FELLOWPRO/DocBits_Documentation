# Typy dokumentów

Typ dokumentu informuje DocBits, jaki rodzaj dokumentu przetwarza (na przykład fakturę lub potwierdzenie zamówienia) i w jaki sposób: które pola i kolumny tabeli są wyodrębniane, jak wartości są korygowane i sprawdzane, jaki układ widzi osoba weryfikująca i jakie skrypty są uruchamiane. Każdy typ dokumentu konfiguruje się osobno.

**Gdzie:** Ustawienia → Przetwarzanie dokumentów → Typy dokumentów (grupa w menu bocznym **Przetwarzanie dokumentów**). Potrzebujesz dostępu administratora.

{% embed url="https://youtu.be/pFz_6tvNlU4" %}
Typy dokumentów w DocBits: tworzenie, konfiguracja i przypisywanie ustawień przetwarzania
{% endembed %}

<figure><img src="../../../../.gitbook/assets/doctypes-activation-20261207-pl.png" alt="Strona Typy dokumentów z sekcją Domyślne typy dokumentów: karty Faktura, Nota kredytowa, Nota dostawy, Potwierdzenie zamówienia, Umowa i Całkowity podatek u źródła, każda z plakietką Standard, przełącznikami Aktywować i Ekstrakcja, kołem zębatym ustawień i linkami konfiguracyjnymi, takimi jak Układy, Pola, Tabele i Podtypy dokumentów"><figcaption><p>Strona Typy dokumentów. Każda karta zawiera przełączniki Aktywować i Ekstrakcja, koło zębate ustawień oraz linki konfiguracyjne opisane poniżej.</p></figcaption></figure>

## Przegląd

Strona Typy dokumentów zawiera listę wszystkich typów dokumentów rozpoznawanych i przetwarzanych przez DocBits. Jest podzielona na dwie sekcje:

* **Domyślne typy dokumentów**: Wstępnie skonfigurowane typy dostarczane przez DocBits (na przykład Faktura, Nota kredytowa, Nota dostawy, Potwierdzenie zamówienia, Zamówienie zakupu i Umowa; dokładna lista zależy od Twojej organizacji). Każda karta ma plakietkę **Standard**. Tych typów nie można usunąć. Typy niedostępne dla Twojej grupy użytkowników nie są wyświetlane.
* **Niestandardowe typy dokumentów**: Typy tworzone na potrzeby Twojej firmy. Karta typu niestandardowego dodatkowo pokazuje ikonę kosza do usunięcia typu. Nazwy typu niestandardowego nie można zmienić po jego utworzeniu.

<figure><img src="../../../../.gitbook/assets/doctypes-custom-overview-20261207-pl.png" alt="Sekcja Niestandardowe typy dokumentów z przyciskiem Nowy; każda karta niestandardowa pokazuje przełączniki Aktywować i Ekstrakcja, koło zębate ustawień oraz ikonę kosza"><figcaption><p>Sekcja Niestandardowe typy dokumentów. W odróżnieniu od typów domyślnych każda karta niestandardowa ma ikonę kosza.</p></figcaption></figure>

## Kontrolki na karcie typu dokumentu

Każda karta typu dokumentu pokazuje:

| Kontrolka | Opis |
|---------|-------------|
| **Aktywować** | Przełącznik włączający lub wyłączający ten typ dokumentu do przetwarzania. Zobacz [Aktywacja lub dezaktywacja typu dokumentu](activation.md). |
| **Ekstrakcja** | Przełącznik wybierający tryb ekstrakcji, **Flex** lub **Fix**. Nie włącza ani nie wyłącza ekstrakcji. Tryb można zmienić tylko dla niestandardowych typów dokumentów; dla typów domyślnych zmiana jest odrzucana z komunikatem o błędzie. |
| **Ustawienia** (ikona koła zębatego) | Otwiera [Więcej ustawień](more-settings/README.md) dla tego typu dokumentu, na przykład Niestandardowe reguły walidacji, Zasady transformacji i Wykrywanie duplikatów. |
| **Usuń** (ikona kosza, tylko typy niestandardowe) | Usuwa niestandardowy typ dokumentu po potwierdzeniu. Zobacz [Usuwanie niestandardowego typu dokumentu](#usuwanie-niestandardowego-typu-dokumentu). |

## Linki konfiguracyjne

Pod przełącznikami Aktywować i Ekstrakcja każda karta zawiera linki do obszarów konfiguracji danego typu dokumentu. **Układy**, **Pola**, **Tabele**, **Szkolenie modelowe** i **Podtypy dokumentów** są zawsze widoczne. **Zasady walidacji**, **Zasady transformacji**, **Skrypty**, **E-dokument** i **Dzienniki** pojawiają się tylko wtedy, gdy odpowiednia funkcja jest włączona dla typu lub organizacji, więc karta może pokazywać mniej linków niż na liście poniżej.

| Link | Co konfigurujesz | Przewodnik |
|------|--------------------|-------|
| **Układy** | Gdzie pola znajdują się na obrazie dokumentu w widoku walidacji. | [Menedżer układów](layout-manager/README.md) |
| **Pola** | Pola danych, które DocBits wyodrębnia z tego typu dokumentu. | [Pola](fields/README.md) |
| **Tabele** | Kolumny tabeli pozycji. | [Kolumny tabeli](table-columns/README.md) |
| **Zasady walidacji** | Własne reguły dla wartości, które muszą być poprawne, zanim dokument będzie mógł zostać wyeksportowany. | [Niestandardowe reguły walidacji](custom-validation-rules.md) |
| **Zasady transformacji** | Kroki korygujące wartości po ekstrakcji i przed walidacją. | [Reguły transformacji](transformation-rules/README.md) |
| **Skrypty** | Skrypty uruchamiane podczas przetwarzania dokumentu. | [Skrypty](script/README.md) |
| **Szkolenie modelowe** | Dane treningowe i model dla tego typu dokumentu. | [Trenowanie modelu](model-training/README.md) |
| **E-dokument** | Standardy dokumentów elektronicznych, takie jak XRechnung, ZUGFeRD, EDI i FatturaPA. | [E-dokumenty](edi/README.md) |
| **Podtypy dokumentów** | Podkategorie tego typu dokumentu, na przykład jedna na szablon dostawcy. | [Podtypy dokumentów](document-sub-types.md) |
| **Dzienniki** | Jeden wpis na każdą ocenę reguły walidacji, transformacji lub wyboru układu, wraz ze śladem warunków. | [Dzienniki](custom-validation-rules.md) |

## Niestandardowe reguły walidacji

Niestandardowe reguły walidacji to reguły, które **sam** piszesz dla jednego typu dokumentu. Sprawdzają wartości, których nie obejmują standardowe kontrole pól, na przykład numer NIP dostawcy wymagany tylko dla niemieckich faktur powyżej 250 EUR albo termin płatności, który nie może być wcześniejszy niż data faktury. Każda reguła ma warunek decydujący, czy w ogóle ma zastosowanie, sprawdzenie, które musi być prawdziwe, oraz poziom ważności decydujący, czy naruszenie blokuje dokument (Błąd), czy tylko wyświetla komunikat (Ostrzeżenie).

Dwie rzeczy, o których warto wiedzieć przed użyciem:

* Reguły włącza się **dla każdego typu dokumentu**, a nie dla całej organizacji. Otwórz koło zębate na karcie, otwórz panel **Niestandardowe reguły walidacji** i włącz przełącznik. Karta pokaże wtedy link **Zasady walidacji**.
* Gdy przełącznik jest włączony, wbudowane kontrole kwot (kwota całkowita = netto + podatek oraz kontrole kwot pozycji) są zastępowane Twoimi regułami. Zanim go włączysz, odtwórz kontrole, na których polegasz, jako reguły.

Link na karcie otwiera listę reguł typu dokumentu, w której tworzysz, aktywujesz, edytujesz, testujesz i usuwasz reguły.

{% hint style="info" %}
Aby skopiować regułę zamiast budować ją od nowa, postępuj zgodnie z [Duplikowanie niestandardowej reguły walidacji](duplicate-a-custom-validation-rule.md).
{% endhint %}

[Niestandardowe reguły walidacji](custom-validation-rules.md) opisują cały przebieg pracy: włączanie, listę reguł, trzy poziomy (pole nagłówka, wiersz tabeli, cała tabela), sprawdzenia (Wymagane, Formuła, Wzorzec, Zakres, Porównanie pól, Dozwolone wartości, Lista wartości), krok warunku [Warunki reguły (Stosuje się, gdy)](rule-conditions-applies-when.md), testowanie reguły na dokumencie, [Dzienniki](custom-validation-rules.md) wykonania, gotowe przepisy i rozwiązywanie problemów.

## Pola i wymagane informacje

Link **Pola** na karcie otwiera konfigurację pól typu dokumentu: grupę, techniczną nazwę pola, etykietę wyświetlaną, wymagane, tylko do odczytu, ukryte oraz progi OCR i Match Score. Czytelna etykieta wyświetlana jest ustawieniem odrębnym od technicznej nazwy pola; jej zmiana nie tworzy nowego pola. Oznaczenie pola jako wymaganego oznacza, że wartość musi zostać podana. Nie wymyśla brakującej wartości i nie gwarantuje poprawnej ekstrakcji. Zobacz [Pola](fields/README.md) i [Dodawanie i edycja pól](fields/adding-and-editing-fields.md).

{% embed url="https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/document-types-fields-admin/v1/pl.mp4" %}
Konfigurowanie pól typu dokumentu
{% endembed %}

[Oglądaj z napisami](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/settings-assistant/document-types-fields-admin/v1/pl.html)

Zanim użyjesz zmienionej konfiguracji w środowisku produkcyjnym, przetestuj ją na reprezentatywnych dokumentach.

## Tworzenie niestandardowego typu dokumentu

1. Przewiń w dół do sekcji **Niestandardowe typy dokumentów**.
2. Kliknij **+ Nowy**.
3. Wprowadź czytelną nazwę nowego typu dokumentu. Nazwa może zawierać litery, cyfry, spacje, myślniki i podkreślenia. DocBits zamienia spacje na podkreślenia, a nazwę na wielkie litery, i nie może ona być taka sama jak istniejący typ domyślny lub niestandardowy. Nazwy nie można później zmienić.
4. Wykonaj oferowane kroki konfiguracji dla zamierzonego trybu ekstrakcji, pól, grup i ewentualnych tabel.
5. Po zakończeniu włącz **Aktywować** na nowej karcie. **Nowy typ dokumentu jest domyślnie nieaktywny** i nie przetwarza żadnych dokumentów, dopóki go nie aktywujesz.

Trenowanie modelu i konfiguracja ekstrakcji są niezależne od samego zapisania flagi pola wymaganego.

## Usuwanie niestandardowego typu dokumentu

Usunąć można tylko niestandardowe typy dokumentów. Typy domyślne nie mają ikony kosza.

1. Na karcie typu niestandardowego kliknij ikonę kosza.
2. Potwierdź okno **Jesteś pewien? Potwierdź swój wybór!** przyciskiem **Usuwać**. **Anulować** pozostawia typ bez zmian. W interfejsie nie ma cofania.

<figure><img src="../../../../.gitbook/assets/doctypes-delete-dialog-20261207-pl.png" alt="Okno potwierdzenia Jesteś pewien? Potwierdź swój wybór! z przyciskami Anulować i Usuwać nad stroną Typy dokumentów"><figcaption><p>Usunięcie typu niestandardowego wymaga potwierdzenia. Anulować pozostawia typ bez zmian.</p></figcaption></figure>

Usunięcie powoduje usunięcie typu wraz z jego grupami pól, polami, regułami walidacji pól, tabelami i kolumnami tabel. Nie sprawdza, czy istnieją dokumenty tego typu, a istniejące dokumenty nie są zmieniane ani usuwane. Jeśli chcesz tylko zatrzymać przetwarzanie, zamiast usuwać typ, dezaktywuj go, ponieważ dezaktywacja zachowuje całą konfigurację (zobacz [Aktywacja lub dezaktywacja typu dokumentu](activation.md)).

{% hint style="info" %}
Szczegółowe instrukcje konfiguracji znajdziesz w [Konfiguracja typu dokumentu](../../../setup/document-types/).
{% endhint %}
