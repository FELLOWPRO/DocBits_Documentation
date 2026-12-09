# Zaplanuj integrację API DocBits

Ten plan pomaga integratorowi systemów połączyć system klienta z DocBits. Obejmuje dane dostawców i zamówień zakupu trafiające do DocBits oraz przetworzone dokumenty i dane wychodzące. Korzystaj z [instrukcji API krok po kroku](import-and-export.md), aby poznać operacje, przykłady i środki ostrożności.

![Plan integracji DocBits od konfiguracji do monitorowania](../../.gitbook/assets/api-integration-overview-pl.png)

| Etap | Odpowiedzialny | Rezultat |
| --- | --- | --- |
| 1. Uzgodnij zakres | Klient, administrator DocBits i integrator | Zatwierdzone środowiska, organizacja, zbiory danych, typy dokumentów, mapowanie i odpowiedzialność. |
| 2. Połącz | Administrator i integrator | Działające testowe dane uwierzytelniające i udana kontrola połączenia tylko do odczytu. |
| 3. Załaduj dostawców | Integrator i właściciel systemu źródłowego | Zmapowany plik dostawców, udany import i zweryfikowane rekordy dostawców. |
| 4. Załaduj zamówienia zakupu | Integrator i właściciel systemu źródłowego | Zmapowane nagłówki i pozycje, powiązani dostawcy i zweryfikowane rekordy. |
| 5. Prześlij dokumenty, jeśli potrzebne | Integrator | Identyfikatory dokumentów testowych i sprawdzony status przetwarzania. |
| 6. Dostarcz dane i pliki dokumentów ze statusem finished | Administrator i integrator | Uzgodnione powiadomienie, pobieranie i przesyłanie do miejsca docelowego z zapisanymi wynikami. |
| 7. Testuj i obsługuj | Klient i integrator | Zaakceptowane dowody testów, harmonogram, monitorowanie i odpowiedzialność za odzyskiwanie. |

## 1. Uzgodnij zakres i przekazanie

Klient odpowiada za systemy źródłowe i docelowe oraz ich mapowania. Integrator implementuje żądania, transformacje, ponawianie i monitorowanie. Uzgodnij pomoc DocBits i odpowiedzialność przed wdrożeniem.

Administrator DocBits zapewnia:

- Bazowe adresy API i adresy Swagger dla testów i produkcji oraz identyfikatory zamierzonej organizacji i opcjonalnej podorganizacji.
- Dedykowany klucz API z wymaganymi uprawnieniami, przekazany zatwierdzonym bezpiecznym kanałem, oraz osobę odpowiedzialną za rotację i unieważnianie.
- Typy dokumentów, zbiory dostawców i zamówień zakupu, definicje pól i relację identyfikatorów dostawców w obu zbiorach.
- Uzgodniony wyzwalacz powiadomienia, payload, uwierzytelnianie odbiornika i kontrakt odpowiedzi; przy pobieraniu plików akceptowany token i wybór nazwy pliku.
- Kontakt do wsparcia, ograniczenia środowiska i oczekiwaną obsługę błędów.

Integrator zapisuje mapowanie i weryfikuje założenia na reprezentatywnych danych testowych. Skorzystaj z [listy kontrolnej konfiguracji](import-and-export.md#lista-kontrolna-administratora-i-integratora).

## 2. Połącz i sprawdź Swagger

Otwórz adres Swagger dla wybranego środowiska, autoryzuj za pomocą `X-API-KEY` i wykonaj żądanie tylko do odczytu, aby wyświetlić typy dokumentów. Potwierdź zakres organizacji i uprawnienia przed jakimkolwiek zapisem. Zobacz [przykłady połączenia i operacji](import-and-export.md#zanim-zaczniesz).

## 3. Zmapuj i załaduj dostawców

Uzgodnij stabilne identyfikatory dostawców i klientów, a następnie zmapuj pola źródłowe do kolumn CSV DocBits. Zaimportuj małą partię dostawców, sprawdź odpowiedź i odczytaj rekordy kontrolnie. Potwierdź, które zmiany źródłowe wymagają aktualizacji i jak obsługiwać usuniętych dostawców. Zobacz [mapowanie i import dostawców](import-and-export.md#import-wyślij-dane-dostawców-i-zamówień-zakupu).

## 4. Zmapuj i załaduj zamówienia zakupu

Po zweryfikowaniu dostawców zmapuj każdy nagłówek i pozycję zamówienia, w tym stabilne identyfikatory zamówienia i pozycji, odwołanie do dostawcy, ilości, jednostki i ceny. Powtarzaj wartości nagłówka dla wielu pozycji. Przetestuj zamówienie z dwiema pozycjami i sprawdź obie pozycje oraz relację dostawcy w DocBits. Uzgodnij początkowe ładowanie, aktualizacje przyrostowe i obsługę usuniętych lub zamkniętych pozycji. Zobacz [pełny przykład i uzgadnianie](import-and-export.md#zaprojektuj-przepływ-dostawców-i-zamówień).

## 5. Prześlij dokumenty, jeśli wymagane

Jeśli integracja klienta dostarcza dokumenty do DocBits, prześlij plik testowy i zapisz zwrócony identyfikator dokumentu. Niezależnie sprawdź status przetwarzania i błędy. Zobacz [przesyłanie i status](import-and-export.md#prześlij-dokument-i-sprawdź-jego-status).

## 6. Pobierz i dostarcz dane oraz pliki dokumentów

Uzgodnij, czy integracja otrzymuje skonfigurowany webhook eksportu z danymi dokumentu, czy osobno skonfigurowane powiadomienie o statusie finished z identyfikatorem. Kontrakty i momenty wykonania różnią się. Zbuduj odbiornik, pobierz wymagane dane i plik tam, gdzie to potrzebne, zmapuj je do miejsca docelowego i zapisz każdy wynik według identyfikatora dokumentu. Zobacz [webhook i pobieranie](import-and-export.md#eksport-odbierz-powiadomienie-i-pobierz-dokument).

## 7. Testuj, planuj i monitoruj

Przetestuj zwykłe i powtórzone powiadomienia, brak dostępu, nieprawidłowy CSV, aktualizacje i błędy systemów docelowych. Porównaj rekordy źródłowe, wyniki DocBits i rekordy docelowe; zapisuj identyfikatory, błędy i działania naprawcze bez logowania sekretów. Przed produkcją uzgodnij harmonogramy importu, odpowiedzialność za alerty, uzgadnianie danych, bezpieczne ponawianie i odzyskiwanie pominiętych prac. Zobacz [odczyt kontrolny](import-and-export.md#odczytaj-i-uzgodnij-dane) i [rozwiązywanie problemów](import-and-export.md#rozwiązywanie-problemów).
