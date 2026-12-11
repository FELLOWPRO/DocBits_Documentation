# Konfiguracja czasu przetwarzania faktur

Dzięki funkcji **Invoice processing times** Company Brain może wyjaśnić dla pojedynczej faktury, na co poszedł czas przetwarzania: odbiór, utworzenie w systemie, ekstrakcja, walidacja, zatwierdzenie, eksport i płatność, każdy etap z liczbą dni. Ta strona jest przeznaczona dla **administratorów**. Przykłady pytań dla użytkowników znajdziesz w [Wyjaśnienie czasu przetwarzania faktur na czacie](invoice-processing-times.md).

Funkcja jest przełącznikiem **dla organizacji** i jest **domyślnie wyłączona**.

{% hint style="info" %}
Opisane tu zachowanie zmierzyliśmy na naszej instalacji testowej DocBits Local 28 listopada 2026 r. To, jak funkcja zachowuje się z Twoimi fakturami i w Twoim środowisku, nie jest objęte tą stroną.
{% endhint %}

## Włączanie

1. Otwórz **Company Brain** → **Ustawienia** i wybierz kartę **Organisation**. Tę kartę widzą tylko administratorzy.
2. Przewiń do **Functions**.
3. Włącz **Invoice processing times**.

Ustawienie dotyczy całej organizacji. W interfejsie niemieckim przełącznik nazywa się **Rechnungs-Durchlaufzeiten**.

## Warunki wstępne

* **W DocBits istnieją dane faktur i historia.** Asystent oblicza czasy na podstawie historii dokumentu, danych faktury i czasu importu. Etapy, dla których DocBits nie ma wpisu, są pokazywane jako „not recorded”. Może to dotyczyć zatwierdzenia, eksportu i płatności dla niektórych faktur.
* **Dla warunków umownych: umowy w bazie wiedzy.** Warunek, taki jak termin płatności z umowy ramowej, jest **odczytywany przez asystenta z umów** w bazie wiedzy. Nie jest zapisany jako pole strukturalne. Dla faktur bez umowy asystent odpowiada „no structured contract” i pracuje wyłącznie na danych faktury. Jeśli Twoi użytkownicy chcą porównywać terminy płatności z ERP z warunkami umownymi, najpierw prześlij umowy do bazy wiedzy. Zobacz [Zadania i gdzie je znaleźć](tasks-and-where-to-find-them.md).

## Kto widzi które faktury

Funkcja podlega **widokowi sub-organizacji użytkownika, który zadaje pytanie**. Faktury innych sub-organizacji nie są znajdowane: asystent odpowiada „no invoice found” i nie podaje, czy faktura istnieje. Użytkownik, który zgłasza „no invoice found” dla istniejącej faktury, często pracuje więc w innej sub-organizacji.

## Co sprawdzić po włączeniu

1. Zapytaj o **jedną znaną fakturę** po numerze faktury lub identyfikatorze dokumentu w **Chat** z agentem **Smart Reasoning**.
2. Porównaj każdy etap i jego dni z historią faktury w DocBits.
3. Sprawdź fakturę bez umowy: powinieneś zobaczyć „no structured contract”.
4. Sprawdź fakturę z umową: jeśli warunek umowny i termin płatności z ERP się różnią, asystent wskazuje sprzeczność.
5. Sprawdź jako użytkownik **innej sub-organizacji**, że faktura nie jest znajdowana.

## Ochrona danych

* Asystent pracuje na danych faktur i historii **Twojej organizacji** oraz tylko dla faktur, które może widzieć pytający użytkownik.
* Warunki umowne są odczytywane z umów w bazie wiedzy. Zanim umieścisz w niej umowy, sprawdź, kto może otworzyć tę bazę wiedzy.

## Ograniczenia tego etapu

* **Bez kwot.** Funkcja wyjaśnia czasy, a nie sumy. Brakuje kwoty skonta; przekroczony termin skonta można rozpoznać tylko po dniach.
* **Jedna faktura na pytanie.** Analiza wielu faktur jest planowana i **niedostępna**.
* **Etapy niezarejestrowane** są pokazywane jako „not recorded”.
* **Osoba zatwierdzająca nie jest oceniana.**
* **Dni kalendarzowe**, zaokrąglone: 8,83 dnia zatwierdzania jest podawane jako 9 dni.

Zobacz też: [Wyjaśnienie czasu przetwarzania faktur na czacie](invoice-processing-times.md), [Zadania i gdzie je znaleźć](tasks-and-where-to-find-them.md) oraz [Co potrafi, a czego nie](what-it-can-and-cannot-do.md).
