# Podtypy dokumentów

Podtypy dokumentów to wyspecjalizowane wersje typu dokumentu. Pod głównym typem dokumentu **Faktura** mogą na przykład istnieć podtypy takie jak *Faktura standardowa*, *Faktura pro forma* i *Faktura korygująca*, każdy z nieco innymi wymaganiami dotyczącymi danych lub zasadami przetwarzania.

## Dlaczego podtypy są przydatne

* **Specyficzne wymagania przetwarzania** — różne odmiany tego samego typu dokumentu często wymagają innych pól, procesów zatwierdzania lub reguł walidacji.
* **Dopasowanie do organizacji** — podtypy pozwalają dostosować przetwarzanie dokumentów do własnych procesów zamiast polegać na ogólnej konfiguracji.
* **Przejrzysta struktura** — użytkownicy mogą przechodzić między odmianami typu dokumentu i widzą tylko informacje należące do tej, nad którą pracują.
* **Spójność i dokładność** — ustandaryzowane podtypy rejestrują te same informacje w tej samej strukturze dla każdego dokumentu danej odmiany.
* **Wydajne przetwarzanie** — gotowe szablony i przepływy pracy dla podtypu zmniejszają nakład pracy ręcznej i liczbę błędów.

## Otwieranie podtypów typu dokumentu

1. Przejdź do **Ustawienia → Przetwarzanie dokumentów → Typy dokumentów**.
2. Na karcie typu dokumentu wybierz **Podtypy dokumentów**.

<figure><img src="../../../../.gitbook/assets/doctypes-activation-20261207-pl.png" alt="Strona ustawień Typy dokumentów z kartą Faktura i jej wierszem akcji zawierającym Układy, Pola, Tabele, Zasady walidacji, Zasady transformacji, Skrypty, Szkolenie modelowe, E-dokument, Podtypy dokumentów i Dzienniki"><figcaption><p>Podtypy dokumentów to jedna z akcji na każdej karcie typu dokumentu.</p></figcaption></figure>

Strona zawiera listę podtypów tego typu dokumentu wraz z ich **Nazwą** i dostępnymi dla każdego **Akcjami**.

<figure><img src="../../../../.gitbook/assets/subtypes-list-20261207-pl.png" alt="Strona Podtypy dokumentów typu Faktura z przyciskiem Nowy i kolumnami Nazwa i Akcje; lista jest pusta i pokazuje komunikat Nie znaleziono żadnego rekordu"><figcaption><p>Podtypy wybranego typu dokumentu; typ dokumentu bez podtypów pokazuje pustą listę.</p></figcaption></figure>

## Akcje dla podtypu

Każdy wiersz oferuje następujące akcje:

* **Pola** — skonfiguruj, które pola danych należą do podtypu i jak się nimi zarządza.
* **Kreator układów** — otwórz układ tego podtypu i zmień rozmieszczenie pól.
* **Skrypty** — dołącz lub edytuj skrypty uruchamiane podczas przetwarzania dokumentu tego podtypu.
* **Kopia** — zduplikuj podtyp jako punkt wyjścia dla nowego.
* **Redagować** — zmień **Tytuł** podtypu. **Nazwa** jest wyświetlana, ale nie można jej zmienić.
* **Usuwać** — usuń podtyp, gdy nie jest już potrzebny.

## Dodawanie podtypu

Twórz podtyp tylko wtedy, gdy odmiana wymaga własnych pól, układu lub skryptów. Jeśli różnice są niewielkie, łatwiej utrzymywać jeden typ dokumentu. Używaj jasnych, spójnych nazw, aby inni administratorzy mogli odróżnić podtypy.

1. Wybierz **Nowy** nad tabelą.
2. Wprowadź **Nazwę**. Może zawierać litery, cyfry, myślniki i podkreślenia, a DocBits zapisuje ją wielkimi literami. Musi być unikalna w obrębie typu dokumentu i nie można jej później zmienić.
3. Wprowadź **Tytuł** podtypu. Oba pola są wymagane.
4. Wybierz **Zapisz**, aby utworzyć podtyp, lub **Anuluj**, aby wyjść bez tworzenia.

<figure><img src="../../../../.gitbook/assets/subtypes-create-dialog-20261207-pl.png" alt="Okno Utwórz nowy typ dokumentu podrzędnego z polami Nazwa i Tytuł, wskazówką, że nazwa może zawierać tylko znaki i podkreślenia, oraz przyciskami Anulować i Zapisz"><figcaption><p>Nowy podtyp tworzy się w oknie Utwórz nowy typ dokumentu podrzędnego.</p></figcaption></figure>

Po zapisaniu nowy podtyp pojawia się na liście. Jego pola, układ i skrypty nie są ustawiane w oknie **Nowy**; otwórz menu **Akcje** wiersza i postępuj zgodnie z [Konfigurowanie podtypów](configure-subtypes.md). Informacje o kopiowaniu lub usuwaniu podtypu znajdziesz w [Używanie akcji](using-actions.md).
