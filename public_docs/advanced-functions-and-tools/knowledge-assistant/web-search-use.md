# Korzystanie z wyszukiwania internetowego w asystencie

> W Ustawienia, Organizacja, Funkcje zobaczysz status. Tak oznacza, że organizacja pozwala na tę funkcję. Przy Nie sprawdź warunki. Jeszcze niedostępne oznacza, że nie możesz teraz włączyć tej funkcji. W naszym środowisku testowym były włączone własne modele i usługi MCP. Wyszukiwanie webowe, zewnętrzne źródła danych, środowisko kodu i kanały nie były jeszcze dostępne. Sam przełącznik na ekranie nie dowodzi działającego połączenia. [Administracja](administration.md)

Dzięki wyszukiwaniu internetowemu Company Brain może oprócz Twoich dokumentów sprawdzać **informacje publiczne w internecie**, na przykład aktualny adres firmy lub aktualną stopę bazową. Administrator włącza je dla organizacji. Jest **domyślnie wyłączone**. Ta strona jest przeznaczona dla **użytkowników**; administratorzy znajdą ustawienia w [Włączanie i kontrolowanie wyszukiwania internetowego](web-search-admin.md).

{% hint style="warning" %}
Wyszukiwanie internetowe to funkcja **best effort** (bez gwarancji wyniku). Wyniki to odnośniki z krótkim fragmentem tekstu z publicznych stron internetowych. Nie są zweryfikowane i nie zastępują sprawdzenia w urzędowym rejestrze. Sprawdź każdą wartość na stronie, do której prowadzi wynik.
{% endhint %}

{% hint style="info" %}
Przykłady na tej stronie są ogólne. Opisane tu zachowanie zmierzyliśmy na naszej instalacji testowej DocBits Local 28 listopada 2026 r. To, jak niezawodnie wyszukiwanie internetowe działa przy Twoich pytaniach i w Twoim środowisku, nie jest objęte tą stroną.
{% endhint %}

## Jak wygląda wyszukiwanie

1. Zadajesz w **Chat** pytanie wymagające informacji publicznych, na przykład: „Jaki jest adres rejestrowy tego dostawcy?”
2. Asystent proponuje tekst wyszukiwania. Jeśli administrator nie włączył **Web search without confirmation**, widzisz tekst z pytaniem „This search text will be sent to the web search:” i wybierasz **Send** lub **Don't send**. Nic nie opuszcza DocBits, dopóki nie potwierdzisz.
3. Asystent otrzymuje wyniki i odpowiada, podając użyte źródła. Wyniki z internetu to odnośniki do stron publicznych.

Ekran informuje, że wyszukiwanie internetowe działa w trybie Smart Reasoning i jest wyłączone w Quick Answer. Zobacz [Wybór odpowiedniego agenta](choose-the-right-agent.md).

Jeśli administrator włączył **Web search without confirmation**, tekst wyszukiwania pochodzący z Twojego pytania jest wysyłany bez pytania. Według komunikatu na ekranie teksty wyszukiwania, które asystent sformułował sam, są nadal zawsze potwierdzane.

## O co możesz zapytać

* **Sprawdzenie dostawcy:** nazwa firmy i adres dostawcy, które chcesz porównać z danymi na fakturze.
* **Aktualne stopy referencyjne:** na przykład aktualna stopa bazowa, gdy sprawdzasz klauzulę o odsetkach za zwłokę w swojej umowie.

W obu przypadkach wynik z internetu jest **wskazówką**. Porównaj go z oryginalnym źródłem, zanim go użyjesz.

## Źródła

Wynik składa się z **odnośnika i krótkiego fragmentu tekstu**, a nie z tekstu strony. Asystent podaje źródło, z którego skorzystał. Wartości takie jak stopa procentowa czy kurs wymiany nie zawsze są więc częścią fragmentu. Jeśli wartości brakuje, asystent o tym informuje; otwórz stronę z odnośnika i przeczytaj wartość tam.

Wyniki z internetu to **niezweryfikowane treści internetowe**. To, czy zaufasz źródłu, jest Twoją decyzją.

## Ograniczenia best effort

* Wyszukiwanie przechodzi przez DocBits **bez klucza** i jest oznaczone jako **Best effort**: przy zautomatyzowanych zapytaniach może być blokowane lub niedokładne, a wtedy wyszukiwanie nie zwraca wyniku albo zwraca słaby.
* Wyszukiwanie może nie zwrócić wyniku, zwrócić stary lub błędny. Strony mogą blokować zautomatyzowane zapytania.
* **Najwyżej 3 wyszukiwania na pytanie.** Odrzucone wyszukiwania (**Don't send**) nie wliczają się do tych 3, do 10 odrzuceń.

## Co nie działa

* Wyszukiwanie internetowe **nie jest sprawdzeniem w rejestrze**. Do sprawdzenia rejestru handlowego, numeru podatkowego lub numeru VAT UE użyj urzędowego rejestru.
* Wyszukiwanie internetowe **nie udziela porad prawnych** i nie podejmuje decyzji o zatwierdzeniu ani płatności.
* Asystent nie czyta całych stron internetowych; pracuje z odnośnikami i krótkimi fragmentami.
* **Brak długich liczb w tekście wyszukiwania.** Asystent nie może wpisywać do tekstu wyszukiwania dłuższych ciągów liczb, takich jak numery faktur, numery kont czy IBAN-y. Zapytaj bez liczby, na przykład tylko z nazwą firmy.

## Komunikaty, które możesz zobaczyć

| Komunikat | Co oznacza | Co zrobić |
| --- | --- | --- |
| Web search is not switched on for your organisation. An administrator can switch it on under Functions. | Przełącznik jest wyłączony. | Zapytaj administratora. |
| The search text contains characters or numbers that are not sent for data protection reasons. | Tekst wyszukiwania zawierał długi ciąg liczb lub inne znaki. | Zapytaj bez liczby, na przykład tylko z nazwą firmy. |
| The web search was not sent because it was not confirmed. | Wybrano **Don't send** albo nie potwierdzono. | Zapytaj ponownie i potwierdź tekst wyszukiwania. |
| Web search is not available right now. / The web search did not deliver a result. Please try again later. | Usługa wyszukiwania nie odpowiedziała lub nic nie zwróciła. Może się to zdarzyć przy wyszukiwaniu best effort. | Spróbuj ponownie później lub sprawdź wartość bezpośrednio na stronie internetowej. |
| Too many web searches in a short time. | Liczba wyszukiwań jest ograniczona. | Poczekaj chwilę. |
| Web search is not allowed for this account. | Twoje konto nie może z niego korzystać. | Zapytaj administratora. |

Zobacz też: [Włączanie i kontrolowanie wyszukiwania internetowego](web-search-admin.md), [Zadania i gdzie je znaleźć](tasks-and-where-to-find-them.md), [Wybór odpowiedniego agenta](choose-the-right-agent.md) oraz [Co potrafi, a czego nie](what-it-can-and-cannot-do.md).
