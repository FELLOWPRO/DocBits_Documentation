# Konfiguracja uzgadniania jednostek miary

Dzięki funkcji **Unit of measure reconcile** Company Brain może wyjaśnić dla pojedynczej faktury, dlaczego ilość, jednostka lub cena nie zgadzają się z zamówieniem zakupu, przyjęciem towaru lub konosamentem. Porównuje cztery dokumenty wiersz po wierszu, przelicza je na jednostkę bazową i podaje przelicznik wraz ze źródłem. Ta strona jest przeznaczona dla **administratorów**. Przykłady pytań dla użytkowników znajdziesz w [Wyjaśnienie różnic jednostek miary na czacie](uom-reconcile.md).

Funkcja jest przełącznikiem **dla organizacji** i jest **domyślnie wyłączona**. Tylko czyta; nie zmienia dokumentów, jednostek ani przeliczników.

{% hint style="info" %}
To, jak funkcja zachowuje się z Twoimi dokumentami i w Twoim środowisku, nie jest objęte tą stroną. Przykłady na stronie dla użytkowników to wymyślone dokumenty demonstracyjne, których wartości przeliczono ponownie w automatycznych testach funkcji.
{% endhint %}

## Włączanie

1. Otwórz **Company Brain** → **Ustawienia** i wybierz kartę **Organisation**. Tę kartę widzą tylko administratorzy.
2. Przewiń do **Functions**.
3. Włącz **Unit of measure reconcile**.

Ustawienie dotyczy całej organizacji. W interfejsie niemieckim przełącznik nazywa się **Mengeneinheiten-Abgleich**.

## Warunki wstępne

Asystent może porównać tylko to, co istnieje w DocBits.

* **Faktura.** Faktura jest w DocBits z wyodrębnioną tabelą pozycji (numer pozycji, ilość, jednostka, cena jednostkowa, kwota netto).
* **Zamówienie zakupu.** Zamówienie zakupu jest dostępne w DocBits, na przykład dzięki synchronizacji z ERP lub importowi. Faktura musi podawać numer zamówienia zakupu albo musi go zawierać faktura w ERP.
* **Przyjęcie towaru i konosament.** Przyjęcia towaru i dane konosamentu są dostępne w DocBits, na przykład dzięki synchronizacji z ERP lub importowi. Bez przyjęcia towaru asystent pokazuje lukę i pracuje na jednostce bazowej z kartoteki materiałowej, jeśli taka istnieje.
* **Kartoteka materiałowa z jednostką bazową i przelicznikiem.** Pozycja zamówienia zakupu zawiera jednostkę bazową i przelicznik artykułu. To najbardziej zaufane źródło przelicznika. Bez niego asystent wyprowadza przelicznik z dostawy lub używa standardowej tabeli dla masy i objętości.
* **Tolerancje w typie dokumentu INVOICE.** Jeśli chcesz mieć własne tolerancje dla ilości i ceny jednostkowej, skonfiguruj je w ustawieniach dopasowania zamówienia zakupu (PO match) typu dokumentu **INVOICE** i tam aktywuj tolerancję. Bez skonfigurowanej tolerancji obowiązuje standard.

## Co sprawdzić przed włączeniem i po nim

1. **Jakość danych podstawowych.** Brakujący przelicznik prowadzi do komunikatu **„factor not determinable”**, a przelicznik wyprowadzony wyłącznie z przyjęcia towaru do **„not verifiable”**. Sprawdź jednostkę bazową i przelicznik dla artykułów, o które pytają Twoi użytkownicy. Przelicznik sprzeczny ze standardową tabelą (na przykład 1 gal = 4,54609 l) jest zgłaszany jako **konflikt przelicznika** (factor conflict) i nic nie jest z nim porównywane.
2. **Tolerancje.** Sprawdź, jakie tolerancje obowiązują w Twojej organizacji. Asystent odczytuje je tak jak dopasowanie zamówienia zakupu: tolerancja artykułu, następnie ustawienie typu dokumentu INVOICE (tylko jeśli tolerancja jest tam aktywowana), a dla sumy tolerancja sumy typu dokumentu lub ustawienia zaokrąglania. Jeśli żadne z nich nie jest skonfigurowane, obowiązuje **standard** 0,1 procent dla ilości i ceny jednostkowej oraz 2,00 dla sumy. Odpowiedź oznacza to jako **„Standard”**.
3. **Test na jednej znanej fakturze.** Zapytaj w **Chat** z agentem **Smart Reasoning** o fakturę, której zamówienie zakupu, przyjęcie towaru i konosament znasz. Porównaj ilość, jednostkę, przelicznik i jego źródło z dokumentami w DocBits.
4. **Test zgodnej faktury.** Faktura bez różnic nie może pokazywać odchylenia.
5. **Test jako użytkownik innej sub-organizacji.** Faktura nie może zostać znaleziona.

## Kto widzi które faktury

Funkcja podlega **widokowi sub-organizacji użytkownika, który zadaje pytanie**. Faktury innych sub-organizacji nie są znajdowane: asystent odpowiada, że nie znalazł faktury, i nie podaje, czy faktura istnieje. Zamówienia zakupu, przyjęcia towaru i konosamenty są odczytywane w obrębie organizacji i sub-organizacji faktury. Użytkownik, który zgłasza „no invoice found” dla istniejącej faktury, często pracuje więc w innej sub-organizacji.

## Ochrona danych

* Asystent pracuje na danych **Twojej organizacji** i tylko dla faktur, które może widzieć pytający użytkownik.
* Funkcja **tylko czyta**. Nic nie zapisuje w DocBits ani w Twoim ERP.
* Tekst z dokumentów jest ograniczany do **kodów**, na przykład numerów pozycji, jednostek i numerów dokumentów. Tekst swobodny, taki jak opisy, uwagi i nazwy, nie jest przekazywany.
* Odpowiedź podaje identyfikatory dokumentów jako źródła. Kto widzi odpowiedź, widzi te identyfikatory.

## Ograniczenia tego etapu

* **Jedna faktura na pytanie.** Analiza wielu faktur nie istnieje.
* **Tylko faktury.** Dla innych typów dokumentów, na przykład dokumentów dostawy, funkcja nie znajduje punktu wyjścia.
* **Najwyżej 50 pozycji faktury i 5 zamówień zakupu na pytanie.** Odpowiedź pokazuje, co pominięto („gaps”).
* **Dostawy częściowe, faktury częściowe i noty kredytowe** nie są oceniane jako odchylenie. Pozycje z ujemną ilością lub kwotą nie są porównywane.
* **Waluta.** Jeśli waluta faktury różni się od waluty zamówienia zakupu lub jest nieznana, cena i suma nie są porównywalne.
* **Niejednoznaczne liczby**, takie jak „12,500”, nie są zgadywane ani porównywane.
* **Brak utrzymywania przeliczników.** Funkcja nie zmienia przeliczników, jednostek ani tolerancji. Propozycje poprawek nie należą do tej funkcji.
* **Przyczyna dopasowania** pochodzi z dziennika dopasowania zamówienia zakupu. Jeśli DocBits nic nie zapisał dla pozycji, odpowiedź podaje „not logged”.

Zobacz też: [Wyjaśnienie różnic jednostek miary na czacie](uom-reconcile.md), [Zadania i gdzie je znaleźć](tasks-and-where-to-find-them.md) oraz [Co potrafi, a czego nie](what-it-can-and-cannot-do.md).
