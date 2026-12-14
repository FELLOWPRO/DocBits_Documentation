# Wybór odpowiedniego agenta

W **Czacie** pod polem wprowadzania wybierasz **agenta**. Agent decyduje, jak zostanie udzielona odpowiedź na Twoje pytanie: po jednym szybkim zajrzeniu do dokumentów albo w kilku krokach z użyciem narzędzi. Ta strona wyjaśnia pięciu wbudowanych agentów i to, kiedy którego użyć. Na końcu opisano agentów szablonów branżowych.

{% hint style="info" %}
Asystentów szablonów branżowych przetestowaliśmy szczegółowo. Pięciu wbudowanych agentów nie testowaliśmy systematycznie. Poniższe opisy wynikają z tego, jak są skonfigurowani. Niezależnie od używanego agenta sprawdzaj odpowiedź ze źródłem.
{% endhint %}

## Pięciu wbudowanych agentów

| Agent | Do czego | Jak działa | Szybkość i koszt (orientacyjnie) | Wymaga | Ograniczenia |
| --- | --- | --- | --- | --- | --- |
| **Quick Answer** (domyślny) | Pytanie o jeden lub kilka dokumentów: wartość, klauzula, data. | Wyszukuje najlepsze fragmenty w Twoich bazach wiedzy i odpowiada na ich podstawie w jednym przebiegu. Najpierw przeformułowuje pytanie, aby znaleźć więcej. | Zwykle najszybszy agent. | Dokumenty w bazie wiedzy. | Jeden przebieg: nie planuje i nie porównuje krok po kroku. Otwórz źródło, aby sprawdzić wartość. |
| **Smart Reasoning** | Pytanie wymagające kilku kroków: porównanie dokumentów, rozwinięcie pierwszego wyniku, przeczytanie dokumentu w całości. | Pracuje w pętli: myśli, szuka, czyta dokumenty i powtarza, aż będzie mógł odpowiedzieć. Potrafi też zajrzeć do grafu wiedzy i zadać Ci pytanie. | Zazwyczaj wolniejszy niż Quick Answer, ponieważ pracuje w kilku krokach i wywołuje model więcej niż raz. | Dokumenty w bazie wiedzy. | Może trwać dłużej i wykonać więcej kroków, niż wymaga pytanie. Do prostego wyszukania użyj Quick Answer. |
| **Wiki Questioner** | Pytania do bazy wiedzy z **Wiki**: wygenerowanymi, powiązanymi stronami podsumowań Twoich dokumentów. | Przeszukuje i czyta strony Wiki oraz podąża za odnośnikami. Dla dokładnych cytatów otwiera oryginalny dokument. | Wieloetapowy, jak Smart Reasoning. | Baza wiedzy z indeksowaniem „Wiki”. | W bazie wiedzy bez Wiki nie ma czego przeszukiwać, tak jak w szablonach branżowych. |
| **DocBits Data Analyst** | Liczby z arkusza: sumy, średnie, udziały, liczność w dokumencie **CSV lub Excel**. | Odczytuje strukturę tabeli, a następnie liczy za pomocą zapytań SQL tylko do odczytu zamiast szacować. Podaje założenia i sprawdza, czy sumy się zgadzają. | Wieloetapowy; obliczenie wykonuje zapytanie, a nie model. | Dokument CSV lub Excel w bazie wiedzy. | Działa tylko na plikach CSV i Excel. Nie zastępuje pulpitu DocBits. |
| **Knowledge Graph Expert** | Pytania o **powiązania między dokumentami**: jakie umowy ma dana strona, kto jest poręczycielem, które spółki zależne są zaangażowane. | Wyszukuje podmiot w grafie wiedzy, a następnie sprawdza każdą nazwę, numer i datę we fragmentach źródłowych. Jeśli graf nic nie zwróci, przechodzi do wyszukiwania tekstowego. | Wieloetapowy. | Baza wiedzy z **grafem wiedzy**. | Jest tak dobry, jak graf. Bez grafu to wyszukiwanie tekstowe. Nie udziela porad prawnych. |

## Którego agenta wybrać?

1. **Czy pytasz o wartość, klauzulę lub datę w swoich dokumentach?** Użyj **Quick Answer**.
2. **Czy odpowiedź wymaga kilku kroków, na przykład porównania dwóch wersji lub podążenia za odwołaniem?** Użyj **Smart Reasoning** albo asystenta z szablonu branżowego.
3. **Czy dane to tabela CSV lub Excel i potrzebujesz wyliczonych liczb?** Użyj **DocBits Data Analyst**.
4. **Czy Twoja baza wiedzy ma Wiki i chcesz uzyskać przegląd lub powiązane tło?** Użyj **Wiki Questioner**.
5. **Czy pytasz, jak osoby, firmy i umowy są powiązane w różnych dokumentach, a baza wiedzy ma graf wiedzy?** Użyj **Knowledge Graph Expert**.

Jeśli nie masz pewności, zacznij od **Quick Answer** lub asystenta ze swojego szablonu i otwórz źródło.

## Asystenci szablonów branżowych

**Custom Agents** na liście to asystenci Twoich szablonów branżowych (zobacz [Szablony branżowe](industry-templates/README.md)). Są przygotowani na dokumenty jednej branży: każdy ma stałe instrukcje i pracuje z bazami wiedzy swojego szablonu. Wszyscy działają w kilku krokach i korzystają z wyszukiwania, czytania dokumentów i wyświetlania listy dokumentów; niektórzy potrafią też zadać Ci pytanie.

Gdy wybierzesz jednego z nich, jego bazy wiedzy pojawią się jako znaczniki nad polem wprowadzania. Do pytań o dokumenty Twojej branży wybierz odpowiedniego asystenta zamiast wbudowanego agenta.

## Wybór baz wiedzy

Wbudowani agenci są skonfigurowani tak, aby przeszukiwać wszystkie bazy wiedzy, które możesz czytać. Znaczniki nad polem wprowadzania pokazują, które bazy wiedzy są używane; możesz usunąć jedną, klikając jej **×**, aby zawęzić wyszukiwanie. Mniej, ale lepiej dopasowanych baz wiedzy daje dokładniejsze odpowiedzi.

## Wiki i graf wiedzy: czego się spodziewać

Dwaj wyspecjalizowani agenci pomagają tylko w bazach wiedzy z odpowiednim indeksem. Osiem z dziewięciu szablonów branżowych korzysta ze standardowego wyszukiwania dokumentów („RAG Search”) i nie ma ani Wiki, ani grafu wiedzy. Szablon **Legal and contracts** buduje graf wiedzy w swojej bazie wiedzy **Contracts and amendments** (zobacz [Legal and contracts](industry-templates/legal-and-contracts.md)). Opcja Wiki i ustawienie grafu wiedzy są dostępne w ustawieniach bazy wiedzy, a obaj agenci pojawiają się na liście agentów. Wiki i graf wiedzy przetestowaliśmy na osobnych demonstracyjnych bazach wiedzy, nie od początku do końca na szablonach branżowych.
## Co jest włączone w Twoim środowisku?

W Ustawienia, Organizacja, Funkcje zobaczysz status. Tak oznacza, że organizacja pozwala na tę funkcję. Przy Nie sprawdź warunki. Jeszcze niedostępne oznacza, że nie możesz teraz włączyć tej funkcji.

W naszym środowisku testowym były włączone własne modele i usługi MCP. Wyszukiwanie webowe, zewnętrzne źródła danych, środowisko kodu i kanały nie były jeszcze dostępne. Sam przełącznik na ekranie nie dowodzi działającego połączenia.

[Administracja](administration.md) · [Jak zlecić zadanie kilku agentom](multi-agent.md)

## Jak rozpoznać agenta na liście

Kieruj się **nazwą**; jest taka sama na liście i pod polem wprowadzania. Ikony pomagają tylko trochę: Wiki Questioner, DocBits Data Analyst i Knowledge Graph Expert mają małą ilustrację (książki, wykres słupkowy, sieć). Quick Answer i Smart Reasoning mają zwykły symbol. Custom agents z szablonów branżowych pokazują kolorowy kafelek z pierwszą literą nazwy.

Zobacz też: [Zadania i gdzie je znaleźć](tasks-and-where-to-find-them.md#zadawanie-pytania-i-otwieranie-zrodla) oraz [Co potrafi, a czego nie](what-it-can-and-cannot-do.md).
