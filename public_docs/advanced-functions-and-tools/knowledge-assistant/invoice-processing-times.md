# Wyjaśnienie czasu przetwarzania faktur na czacie

Jeśli faktura została opłacona z opóźnieniem, Company Brain może Ci powiedzieć, **na co poszedł czas**. Pytasz o pojedynczą fakturę, a asystent wyjaśnia czas przetwarzania krok po kroku, z liczbą dni dla każdego etapu. Odpowiedź buduje na podstawie historii dokumentu, danych faktury i czasu importu.

{% hint style="info" %}
Ta funkcja jest opcjonalna i **domyślnie wyłączona**. Administrator włącza ją dla organizacji (zobacz [Konfiguracja czasu przetwarzania faktur](invoice-processing-times-setup.md)). Jeśli asystent nie podaje osi czasu, zapytaj administratora, czy **Invoice processing times** jest włączone.
{% endhint %}

{% hint style="info" %}
Przykłady na tej stronie wykorzystują **wymyślone faktury demonstracyjne**. Opisane tu zachowanie zmierzyliśmy na naszej instalacji testowej DocBits Local 28 listopada 2026 r. To, jak funkcja zachowuje się z Twoimi fakturami i w Twoim środowisku, nie jest objęte tą stroną.
{% endhint %}

## Co otrzymujesz

Dla jednej faktury asystent wyjaśnia czas przetwarzania w następujących etapach, każdy z liczbą dni:

1. **Odbiór** (Receipt): źródło i znacznik czasu, w którym faktura dotarła.
2. **Utworzenie w systemie**
3. **Ekstrakcja**
4. **Walidacja**
5. **Zatwierdzenie**
6. **Eksport**
7. **Płatność**

Jeśli umowa zawiera termin płatności (na przykład w umowie ramowej), asystent porównuje go z terminem płatności z Twojego ERP i wskazuje sprzeczność, jeśli taka istnieje. Zobacz [Warunki umowne](#warunki-umowne).

## Jak zadać pytanie

1. Otwórz **Company Brain** → **Chat**.
2. Wybierz agenta **Smart Reasoning** pod polem wprowadzania. Zobacz [Wybór odpowiedniego agenta](choose-the-right-agent.md).
3. Zapytaj o jedną fakturę i podaj **numer faktury** lub **identyfikator dokumentu**.

Przykłady pytań:

* „Dlaczego faktura DEMO-UC1-R09 została opłacona z opóźnieniem?”
* „Na co poszedł czas przy fakturze DEMO-UC1-R09?”
* „Ile dni trwało zatwierdzenie faktury DEMO-UC1-R09?”
* „Czy termin skonta dla faktury DEMO-UC1-R09 został przekroczony?”

Asystent potrzebuje **jednej faktury**. Pytanie o wiele faktur naraz („Które faktury w tym miesiącu zapłacono z opóźnieniem?”) nie jest obsługiwane przez tę funkcję. Zobacz [Ograniczenia](#ograniczenia).

## Przykładowa odpowiedź

Wartości pochodzą z wymyślonej faktury demonstracyjnej DEMO-UC1-R09. Sformułowanie odpowiedzi różni się w zależności od przypadku; można polegać na tym, że każdy etap ma podaną liczbę dni.

> **Faktura DEMO-UC1-R09 została opłacona z 6-dniowym opóźnieniem.**
>
> * Od odbioru do płatności: łącznie **20 dni**, przy terminie płatności 14 dni netto.
> * Odbiór: 10 dni.
> * Zatwierdzenie: 9 dni.
> * Płatność: 1 dzień.

Jak to czytać: najdłuższe części to pierwsze 10 dni i 9 dni zatwierdzania. Te dwa etapy wyjaśniają większość opóźnienia. Otwórz fakturę w DocBits, aby zobaczyć historię stojącą za każdym etapem.

## Warunki umowne

Warunki z umowy, na przykład termin płatności z umowy ramowej, są **odczytywane przez asystenta z umów w bazie wiedzy**. Nie są zapisane jako pola strukturalne.

* Jeśli umowa i termin płatności z ERP **są ze sobą sprzeczne**, asystent podaje obie wartości.
* Dla faktury **bez umowy** widzisz „no structured contract”. Asystent pracuje wtedy wyłącznie na danych faktury.

## Co oznacza „not recorded”

Niektóre etapy nie są rejestrowane w systemie dla każdej faktury, na przykład zatwierdzenie, eksport lub płatność. Asystent nie zgaduje wartości dla takiego etapu. Zapisuje dla niego **„not recorded”**. Oznacza to: DocBits nie ma dla tego etapu znacznika czasu, a nie że etap nie zajął czasu.

## Dlaczego pojawia się „no invoice found”

Widzisz tylko faktury **własnego widoku**. Jeśli Twój użytkownik pracuje w sub-organizacji, faktury innych sub-organizacji **nie są znajdowane**. Asystent odpowiada wtedy „no invoice found” i nie mówi, czy faktura istnieje gdzie indziej. Jeśli spodziewasz się, że faktura istnieje, sprawdź numer faktury i zapytaj administratora, w której organizacji pracujesz.

## Ograniczenia

* **Bez kwot.** Asystent wyjaśnia czasy, a nie sumy. Na przykład brakuje kwoty skonta. Przekroczony termin skonta można rozpoznać tylko po dniach.
* **Jedna faktura na pytanie.** Analiza wielu faktur (na przykład średni czas przetwarzania na dostawcę) jeszcze nie istnieje. Jest planowana, ale niedostępna.
* **Osoba zatwierdzająca nie jest oceniana.** Widzisz, jak długo trwało zatwierdzenie, a nie kto zatwierdził.
* **Dni kalendarzowe.** Wszystkie dni to dni kalendarzowe, łącznie z weekendami i świętami.
* **Wartości zaokrąglone.** Asystent zaokrągla. Na przykład zatwierdzenie trwające 8,83 dnia jest podawane jako 9 dni.

## Komunikaty, które możesz zobaczyć

| Komunikat | Co oznacza | Co zrobić |
| --- | --- | --- |
| no invoice found | W Twoim widoku nie istnieje faktura o tym numerze lub identyfikatorze albo należy ona do innej sub-organizacji. | Sprawdź numer lub identyfikator. Zapytaj administratora, w której organizacji pracujesz. |
| not recorded (dla etapu) | DocBits nie ma dla tego etapu znacznika czasu. | Otwórz fakturę i sprawdź jej historię. |
| no structured contract | Dla tej faktury nie ma dostępnego warunku umownego. | Nie trzeba nic robić; asystent pracuje tylko na danych faktury. |

Zobacz też: [Zadania i gdzie je znaleźć](tasks-and-where-to-find-them.md), [Wybór odpowiedniego agenta](choose-the-right-agent.md) oraz [Co potrafi, a czego nie](what-it-can-and-cannot-do.md).
