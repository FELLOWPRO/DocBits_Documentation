# Szablony branżowe

**Czy możemy obiecać klientowi naprawę w piątek?** Maszyna stoi. Według kopii wykazu części na dostawę trzeba czekać trzy dni, a według oryginału aż osiemnaście. Zanim serwis potwierdzi termin, dział zakupów musi wyjaśnić tę różnicę.

## Od pierwszego pytania do cotygodniowej kontroli

1. **Zbierz dokumenty.** [Utwórz bazę wiedzy](../set-up-a-knowledge-base.md) dla projektu, nadaj jej nazwę i w sekcji **Advanced** wybierz typ **Oparte na dokumentach**. Dodaj obie wersje wykazu części, plany konserwacji i raporty serwisowe. Poczekaj na zakończenie przetwarzania.
2. **Porównaj wersje.** Na [czacie](../chat-with-sources.md) wybierz bazę i zapytaj „Jakie terminy dostawy części ET-2607-2048 podano w obu wykazach? Wskaż oba źródła”. Wyszukiwarka znajduje odpowiednie fragmenty, a model wykorzystuje je do przygotowania odpowiedzi. Tak działa **RAG**. Otwórz oba źródła i sprawdź numer części, datę i wersję dokumentu.
3. **Ustal, o którą maszynę chodzi.** **Wiki** porządkuje informacje na powiązanych stronach. [Graf wiedzy](../knowledge-graph.md) może połączyć część z wykazu z maszyną wymienioną w planie konserwacji. Włącz tę funkcję osobno i sprawdź powiązanie w dokumentach źródłowych.
4. **Powtórz porównanie.** Połącz [własnego agenta](../agents.md) z bazą i podaj mu instrukcję „Porównaj terminy dostaw według numeru części, wskaż źródła i zaznacz brakujące dane”. Następnym razem wybierz tego agenta na czacie i wpisz numer kolejnej części.
5. **Zaplanuj kontrolę.** Chcesz co tydzień sprawdzać, które umowy serwisowe wkrótce wygasną? Dodaj umowy do bazy. Przetestuj [automatyzację](../automations.md) przy wstrzymanym harmonogramie na przykładach ze znanymi datami. Sprawdź wyniki w historii przed włączeniem harmonogramu.

[Wypróbuj Company Brain na trzech przykładowych dokumentach dotyczących certyfikatów pompy](../README.md)

## Wybierz szablon i obejrzyj film

Szablon branżowy daje punkt wyjścia: trzy bazy wiedzy i trzech agentów dopasowanych do typowych zadań w Twojej branży. Administrator włącza go jednym kliknięciem w **Company Brain** → **Ustawienia** → **Organisation** → **Szablony branżowe**. Następnie przesyłasz swoje dokumenty i zaczynasz zadawać pytania. Zobacz [Zadania i gdzie je znaleźć](../tasks-and-where-to-find-them.md#wlaczanie-szablonu-branzowego-administrator).

<!-- VIDEO: rag/industry-templates/v1/en.mp4 noch nicht veröffentlicht -->

{% hint style="info" %}
Wszystkie przykłady na stronach branżowych wykorzystują **wymyślone dane demonstracyjne**: 30 krótkich, czytelnych, fikcyjnych dokumentów na branżę. Firmy, numery dokumentów, kwoty i wartości są zmyślone. Każda strona podaje też, czego nie testowaliśmy.
{% endhint %}

<figure><img src="../../../.gitbook/assets/cb-templates-pl.png" alt="Sekcja Szablony branżowe z dziewięcioma kartami szablonów, każda z trzema agentami i trzema bazami wiedzy"><figcaption><p>Dziewięć szablonów branżowych w Company Brain, Ustawienia, Organisation.</p></figcaption></figure>

| Branża | Typowe dokumenty | Film po polsku |
| --- | --- | --- |
| [Budownictwo, budynki i energia](construction.md) | Umowy budowlane, zlecenia zmian, dzienniki budowy, świadectwa energetyczne | [Jaka kara za dzień roboczy wynika z umowy?](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/pl/e10ff3cdb4afba12/index.html?v=company-brain-construction) |
| [Handel i hurt](trade.md) | Umowy dostaw, karty artykułów, reklamacje, certyfikaty dostawców | [Skąd różnica 390 sztuk przy dziesięciu kartonach?](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/pl/e10ff3cdb4afba12/index.html?v=company-brain-trade) |
| [Żywność i napoje](food.md) | Certyfikaty dostawców, specyfikacje, zapisy CCP, przyjęcia towaru | [Który wynik audytu jest ważny, 97,5% czy 78,6%?](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/pl/e10ff3cdb4afba12/index.html?v=company-brain-food) |
| [Transport, cło i części lotnicze](transport.md) | Listy przewozowe, zgłoszenia celne, świadectwa dopuszczenia | [Co wynika z adnotacji o szkodzie?](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/pl/e10ff3cdb4afba12/index.html?v=company-brain-transport) |
| [Budowa maszyn i instalacji](mechanical-engineering.md) | Plany konserwacji, listy części zamiennych, umowy z dostawcami | [Część dotrze za trzy czy za osiemnaście dni?](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/pl/e10ff3cdb4afba12/index.html?v=company-brain-mechanical-engineering) |
| [Elektrotechnika i towary przemysłowe](electrical.md) | Świadectwa badań, warunki gwarancji, raporty serwisowe | [Skąd dwa wyniki dla tego samego numeru wytopu?](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/pl/e10ff3cdb4afba12/index.html?v=company-brain-electrical) |
| [Prawo i umowy](legal-and-contracts.md) | Umowy i aneksy, wypowiedzenia, wzory umów, polityki | [Kiedy pole z datą zakończenia powinno pozostać puste?](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/pl/e10ff3cdb4afba12/index.html?v=company-brain-legal-and-contracts) |
| [Chemia](chemicals.md) | Karty charakterystyki, certyfikaty partii, protokoły kontroli, specyfikacje | [Skąd dwie wartości zawartości wody w jednej partii?](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/pl/e10ff3cdb4afba12/index.html?v=company-brain-chemicals) |
| [Nauki przyrodnicze](life-sciences.md) | Raporty z audytów, umowy jakościowe, fragmenty wytycznych, dokumenty dostawców | [Czy raport nadal jest ważny?](https://docbits-videos.fra1.cdn.digitaloceanspaces.com/training/library/v3/pl/e10ff3cdb4afba12/index.html?v=company-brain-life-sciences) |

## Co mają wspólnego wszystkie szablony

* **Wyłączone, dopóki ich nie włączysz.** Kartę **Organisation** z sekcją **Szablony branżowe** widzą tylko administratorzy. Wyłączenie szablonu usuwa agentów; bazy wiedzy i dokumenty zostają, a ponowne włączenie nie tworzy duplikatów.
* **Odpowiedzi z dowodami.** Każda odpowiedź wskazuje swój dokument, a podgląd pokazuje fragment. Jeśli brakuje informacji, odpowiedź brzmi „nie ma w dokumentach”.
* **Twoje własne dokumenty.** Szablony mają puste bazy wiedzy. Nic nie jest wypełnione za Ciebie.
* **Przegląd tygodniowy.** Jeden asystent na szablon może zestawić, co wkrótce wygaśnie. Jest domyślnie wyłączony i dostarcza wynik do historii asystenta, a nie e-mailem. Zobacz [Zadania i gdzie je znaleźć](../tasks-and-where-to-find-them.md#przeglad-tygodniowy-automations).

## Zaplanuj pilotaż

Aby sprawdzić, jak dobrze szablon działa u Ciebie, załaduj od 30 do 50 własnych dokumentów dla jednego procesu, w którym brakujący lub błędny zapis kosztuje pieniądze, termin lub audyt. Zadaj dziesięć pytań, na które znasz odpowiedzi, i dwa o informacje, które nie istnieją. Następnie porównaj, ile czasu zajmuje uzyskanie odpowiedzi z dowodem i ile odpowiedzi potwierdzasz po otwarciu źródła.
