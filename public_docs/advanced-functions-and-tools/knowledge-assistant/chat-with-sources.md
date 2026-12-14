# Czat ze źródłami

[Który agent odpowiada na moje pytanie?](choose-the-right-agent.md)

W **Czacie** zadajesz pytanie własnymi słowami, a Company Brain odpowiada na podstawie dokumentów z Twoich baz wiedzy. Każda odpowiedź pochodząca z dokumentu pokazuje odwołanie do źródła. Jedno kliknięcie otwiera dokument obok odpowiedzi.

{% hint style="info" %}
Wszystkie przykłady na tej stronie wykorzystują **wymyślone dane demonstracyjne**: fikcyjne firmy, numery dokumentów i wartości.
{% endhint %}

## Zadaj pytanie

1. Otwórz **Company Brain** → **Czat**.
2. Wybierz agenta przyciskiem pod polem wprowadzania. Domyślnie jest to **Standard**.
3. Wpisz pytanie w pole **Zadaj pytanie lub opisz zadanie...** i wyślij je.

<figure><img src="../../.gitbook/assets/cb-agent-picker-pl.png" alt="Pole wprowadzania czatu z otwartym wyborem agenta: wbudowani agenci Standard, Thorough, Pytania do wiki i Analityk danych DocBits, a pod nimi agenci niestandardowi"><figcaption><p>Wybór agenta pod polem wprowadzania. Najpierw wbudowani agenci, potem Twoi agenci niestandardowi.</p></figcaption></figure>

Pod polem wprowadzania znajdziesz też:

* **Spinacz:** załącza plik do pytania.
* **@:** wybiera jedną lub kilka baz wiedzy dla tego pytania. Pojawiają się jako znaczniki nad polem wprowadzania. Bez wyboru obowiązują ustawienia wybranego agenta.
* **Model:** pokazuje model używany przez agenta, na przykład **DocBits Fast**.

Bądź precyzyjny. Podaj numer dokumentu, jeśli go masz. Jeśli zapytasz o numer, który nie istnieje, asystent odpowie „nie ma w dokumentach” zamiast podać wartość podobnego numeru.

## Standard czy Thorough

| Tryb | Co robi | Do czego |
| --- | --- | --- |
| **Standard** | Szybka odpowiedź z Twoich dokumentów. | Pojedyncze wartości i jasne pytania. |
| **Thorough** | Szuka w kilku krokach i sprawdza źródła. | Porównania, sprzeczności i pytania wymagające kilku dokumentów. |

Pozostali wbudowani agenci i agenci szablonów branżowych są opisani w [Wybór odpowiedniego agenta](choose-the-right-agent.md) i [Agenci](agents.md).

## Czytanie odpowiedzi i otwieranie źródła

Odpowiedź pokazuje, ilu wywołań narzędzi potrzebował agent i ile to trwało, na przykład „2 wywołania narzędzia · 5s”. Tekst wskazuje dokument i miejsce, w którym znajduje się wartość. Pod nim znacznik źródła zawiera nazwę pliku.

<figure><img src="../../.gitbook/assets/cb-chat-answer-pl.png" alt="Odpowiedź na czacie o masie brutto przesyłki ze znacznikiem źródła pod tekstem i wybraną bazą wiedzy nad pytaniem"><figcaption><p>Odpowiedź ze znacznikiem źródła. Baza wiedzy pytania jest widoczna nad nim.</p></figcaption></figure>

Kliknij znacznik źródła. Podgląd otwiera się po prawej stronie i pokazuje dokument ze stroną, na której znaleziono odpowiedź. Jak zachowuje się każdy typ pliku w podglądzie, opisuje [Zadania i gdzie je znaleźć](tasks-and-where-to-find-them.md#zadawanie-pytania-i-otwieranie-zrodla).

* Jeśli wartości brakuje w Twoich dokumentach, odpowiedź brzmi „nie ma w dokumentach”. Odwołania do źródeł obok niej wymieniają dokumenty, które agent sprawdził. Nie są dowodem wartości.
* Jeśli dokument istnieje w dwóch wersjach, odpowiedź podaje nowszą wartość i wskazuje wersję, którą zastąpiła.
* Jeśli dwa dokumenty są ze sobą sprzeczne, odpowiedź podaje obie wartości wraz ze źródłami.

## Historia czatów

Lista po lewej stronie przechowuje Twoje rozmowy. **Nowy czat** otwiera pustą rozmowę, a **Szukaj czatów** pomaga znaleźć wcześniejszą. Otwórz rozmowę, aby ponownie przeczytać odpowiedzi i źródła. Ustawienia **Chat history** i **Memory** w **Ustawieniach** określają, co jest przechowywane.

## Poproś asystenta o zmianę

Asystent potrafi też działać, nie tylko odpowiadać: utworzyć agenta, skonfigurować automatyzację, wypełnić formularz. Zanim cokolwiek zmieni, pyta Cię o zgodę, chyba że wybierzesz inny poziom dostępu. Zobacz [Zatwierdzenia i poziomy dostępu](approvals.md).

## Ograniczenia

* Odpowiedź jest narzędziem badawczym. Przed działaniem otwórz źródło wartości.
* Agent odpowiada tylko z baz wiedzy, z których może korzystać. Pytanie o temat, którego w nich nie ma, kończy się odpowiedzią „nie ma w dokumentach”.
* Sumy i filtry obejmujące wiele dokumentów („wszystkie otwarte faktury powyżej 10 000 EUR”) pochodzą z pulpitu DocBits, a nie z Czatu.

Zobacz [Co potrafi, a czego nie](what-it-can-and-cannot-do.md) i [Rozwiązywanie problemów](troubleshooting.md).
