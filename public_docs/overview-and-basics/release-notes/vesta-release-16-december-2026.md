# VESTA · Wydanie grudniowe V2612 (Planowane)

> **W środowisku testowym od 8 grudnia 2026 r. Wdrożenie produkcyjne zaplanowano na środę 16 grudnia 2026 r.**

Opis dotyczy środowiska testowego z 11 grudnia. Dostępność zależy od ostatecznej wersji, włączonych modułów i uprawnień użytkownika.

## Nowe funkcje

### Company Brain

Zadawaj pytania dotyczące dokumentów organizacji i otwieraj wskazane fragmenty, aby sprawdzić odpowiedzi. Porównaj na przykład kartę produktu z certyfikatami dostawcy, aby ustalić, który certyfikat wygaśnie najwcześniej, a który nie ma daty ważności.

Administratorzy mogą włączyć Company Brain w sekcji **Ustawienia → Moduły → Integracja dokumentów**. Zespoły mogą porządkować dokumenty w bazach wiedzy, udostępniać źródła i korzystać z agentów przy powtarzających się pytaniach.

[Company Brain](../../advanced-functions-and-tools/knowledge-assistant/README.md)

* **Touchless Intelligence.** Sprawdź, dlaczego dokument wymagał ręcznej interwencji. Filtruj według dostawcy, okresu lub typu dokumentu i otwieraj dokumenty w panelu bocznym.
* **Przepływy pracy.** Wyszukuj dzienniki według identyfikatora dokumentu, otwieraj je w osobnym oknie i dodawaj notatki do kart przepływu.
* **Zamówienia i e-faktury.** Porównuj plik PDF z danymi zamówienia w sąsiednim panelu. Reguły i skrypty mogą też sprawdzać oryginalną treść faktury elektronicznej.

## Ulepszenia

Edytor układu pozwala cofać, ponawiać i przeglądać zmiany przed zapisaniem. Dane wyeksportowane z pulpitu mają format liczb i dat programu Excel, co ułatwia obliczenia oraz sortowanie.

## Wydajność

Aplikacja pobiera dane subskrypcji raz na sesję, a saldo dopiero wtedy, gdy jest potrzebne. Przy zapisie dokumentu DocBits usuwa tylko odpowiednie wpisy z pamięci podręcznej i nie przetwarza dwukrotnie odczytanych wartości.

W teście z syntetycznym dokumentem o rozmiarze 10,02 MB czas przygotowania danych skrócił się **o 54,8%**. Łączna oszczędność czasu zależy od rozmiaru dokumentu, reguł i obciążenia systemu.

## Poprawione błędy

* Na fakturach CII dopłaty do ceny są uwzględniane w dopłatach do pozycji oraz w ich sumie w nagłówku.
* Ustawienie podziału według kodu kreskowego lub QR pozostaje zapisane po odświeżeniu strony. Podczas przewijania listy w filtrze osób przypisanych widok nie wraca na początek.
* Ponowny import dużego zamówienia zachowuje jego pozycje. Po osiągnięciu limitu zagnieżdżenia przepływu pracy wyświetlana jest przyczyna zatrzymania.

## Wydanie w liczbach

Od 17 listopada do 11 grudnia historie wersji objęły 1 804 żądania scalenia, w tym 53 z pakietu Company Brain. Liczba definicji testów w 16 repozytoriach usług wzrosła netto o 12 864. Zarejestrowano 1 855 nowych identyfikatorów przypadków testowych i co najmniej 486 712 automatycznych wykonań testów w środowisku testowym, wliczając powtórzenia na różnych wersjach.

[Informacje o wydaniu](README.md) · [VESTA · Wydanie listopadowe V2611](vesta-hotfix-18-november-2026.md)
