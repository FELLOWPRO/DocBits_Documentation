# Włączanie i kontrolowanie wyszukiwania internetowego

> W Ustawienia, Organizacja, Funkcje zobaczysz status. Tak oznacza, że organizacja pozwala na tę funkcję. Przy Nie sprawdź warunki. Jeszcze niedostępne oznacza, że nie możesz teraz włączyć tej funkcji. W naszym środowisku testowym były włączone własne modele i usługi MCP. Wyszukiwanie webowe, zewnętrzne źródła danych, środowisko kodu i kanały nie były jeszcze dostępne. Sam przełącznik na ekranie nie dowodzi działającego połączenia. [Administracja](administration.md)

Dzięki wyszukiwaniu internetowemu Company Brain może sprawdzać **informacje publiczne w internecie**. Jako administrator włączasz je **dla organizacji**. Jest **domyślnie wyłączone**. Jak zadawać pytania i czytać wyniki, użytkownicy znajdą w [Korzystanie z wyszukiwania internetowego w asystencie](web-search-use.md).

{% hint style="warning" %}
Wyszukiwanie internetowe to funkcja **best effort** (bez gwarancji wyniku). Wyniki to odnośniki z krótkim fragmentem tekstu z publicznych stron internetowych. Nie są zweryfikowane i nie zastępują sprawdzenia w urzędowym rejestrze.
{% endhint %}

{% hint style="info" %}
Opisane tu zachowanie zmierzyliśmy na naszej instalacji testowej DocBits Local 28 listopada 2026 r. To, jak niezawodnie wyszukiwanie internetowe działa w Twoim środowisku, nie jest objęte tą stroną.
{% endhint %}

## Włączanie wyszukiwania internetowego

1. Otwórz **Company Brain** → **Ustawienia** i wybierz kartę **Organisation**. Tę kartę widzą tylko administratorzy.
2. Przewiń do **Functions**.
3. Włącz **Web search**.

Ustawienie dotyczy całej organizacji. Jeśli wyszukiwanie internetowe jest wyłączone, asystent informuje użytkownika, że administrator może je włączyć w **Functions**.

Komunikat na ekranie brzmi: „The assistant may search the internet. Search queries leave DocBits.” Włączaj wyszukiwanie internetowe tylko wtedy, gdy jest to dozwolone w Twojej firmie.

## Wyszukiwanie bez potwierdzenia

W **Functions** jest drugi przełącznik, **Web search without confirmation**. Wymaga on włączonego wyszukiwania internetowego i jest domyślnie wyłączony.

* **Wyłączony (domyślnie):** przed każdym wyszukiwaniem asystent pokazuje użytkownikowi tekst wyszukiwania i prosi o potwierdzenie (**Send** lub **Don't send**). Nic nie opuszcza DocBits, dopóki użytkownik nie potwierdzi.
* **Włączony:** tekst wyszukiwania pochodzący z pytania użytkownika jest wysyłany bez pytania. Według komunikatu na ekranie teksty wyszukiwania, które asystent sformułował sam, są nadal zawsze potwierdzane.

## Ochrona danych

* **Brak długich liczb w tekście wyszukiwania.** Asystent nie może wpisywać do tekstu wyszukiwania dłuższych ciągów liczb, takich jak numery faktur, numery kont czy IBAN-y. Tekst wyszukiwania jest sprawdzany przed wysłaniem. Jeśli zawiera znaki lub liczby, które nie są wysyłane ze względów ochrony danych, wyszukiwanie nie jest wysyłane, a użytkownik widzi komunikat.
* **Teksty wyszukiwania nie są rejestrowane.**
* **Wyniki z internetu to niezweryfikowane treści internetowe** ze źródłem. Asystent podaje źródło; użytkownik decyduje, czy mu zaufać.

## Dostawca i best effort

Domyślnie wyszukiwanie internetowe działa **przez DocBits**. Nie potrzebujesz klucza ani konta u dostawcy wyszukiwania.

* Wyszukiwanie przechodzi przez DocBits **bez klucza**. Jest oznaczone jako **Best effort**: przy zautomatyzowanych zapytaniach może być blokowane lub niedokładne, a wtedy wyszukiwanie nie zwraca wyniku albo zwraca słaby.
* Wynik składa się z **odnośnika i krótkiego fragmentu tekstu**, a nie z tekstu strony.
* Dostawcy nie można zmienić na ekranie. Użycie własnego dostawcy wyszukiwania z własnym kluczem jest **planowane**, ale **jeszcze niedostępne** w interfejsie.

## Ograniczenia

* **Najwyżej 3 wyszukiwania na pytanie.** Odrzucone wyszukiwania (**Don't send**) nie wliczają się do tych 3, do 10 odrzuceń.
* Wyszukiwanie internetowe działa w trybie Smart Reasoning i jest wyłączone w Quick Answer. Zobacz [Wybór odpowiedniego agenta](choose-the-right-agent.md).
* Wyszukiwanie internetowe **nie jest sprawdzeniem w rejestrze** i **nie udziela porad prawnych**.

## Komunikaty, które mogą zobaczyć użytkownicy

| Komunikat | Co oznacza | Co możesz zrobić |
| --- | --- | --- |
| Web search is not switched on for your organisation. An administrator can switch it on under Functions. | Przełącznik jest wyłączony. | Włącz **Web search** w **Functions**, jeśli Twoja firma na to pozwala. |
| The search text contains characters or numbers that are not sent for data protection reasons. | Tekst wyszukiwania zawierał długi ciąg liczb lub inne znaki. | Użytkownik powinien zapytać bez tej liczby. |
| The web search was not sent because it was not confirmed. | Użytkownik wybrał **Don't send** albo nie potwierdził. | Nic; użytkownik pyta ponownie. |
| Web search is not available right now. / The web search did not deliver a result. Please try again later. | Usługa wyszukiwania nie odpowiedziała lub nic nie zwróciła. Może się to zdarzyć przy wyszukiwaniu best effort. | Użytkownik próbuje ponownie później. |
| Too many web searches in a short time. | Liczba wyszukiwań jest ograniczona. | Użytkownik czeka chwilę. |
| Web search is not allowed for this account. | Konto nie może z niego korzystać. | Sprawdź uprawnienia konta. |

Zobacz też: [Korzystanie z wyszukiwania internetowego w asystencie](web-search-use.md), [Zadania i gdzie je znaleźć](tasks-and-where-to-find-them.md) oraz [Co potrafi, a czego nie](what-it-can-and-cannot-do.md).
