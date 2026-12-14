# Agenci

[12 przykładów współpracy kilku agentów](multi-agent-use-cases.md)

[Jak zlecić zadanie kilku agentom](multi-agent.md)

Agent to specjalista ze stałymi instrukcjami i stałymi bazami wiedzy. Wybierasz go w **Czacie**, a ten sam agent może działać w automatyzacji. Company Brain ma wbudowanych agentów, szablony branżowe dodają po trzech kolejnych, a własnych możesz tworzyć samodzielnie.

## Lista agentów

Otwórz **Company Brain** → **Agenty**. Karty **Wszystko**, **Oznaczone gwiazdką**, **Ostatni** i **Przestrzeń robocza** filtrują listę. Karty są pogrupowane:

* **Wbudowany:** agenci dostarczani z Company Brain: **Standard**, **Thorough**, **Wiki Questioner** i **DocBits Data Analyst**. [Wybór odpowiedniego agenta](choose-the-right-agent.md) wyjaśnia, czym się różnią.
* **Stworzone przeze mnie:** Twoi własni agenci.
* **Przestrzeń robocza · Inni członkowie:** agenci Twoich współpracowników i szablonów branżowych.

<figure><img src="../../.gitbook/assets/cb-agents-pl.png" alt="Karta Agenty z przyciskami Utwórz agenta i Utwórz za pomocą asystenta, filtrami Wszystko, Oznaczone gwiazdką, Ostatni i Przestrzeń robocza oraz kartami wbudowanych agentów"><figcaption><p>Lista agentów z agentami wbudowanymi.</p></figcaption></figure>

Każda karta pokazuje nazwę, krótki opis, informację, kto może korzystać z agenta (na przykład **Organisation-wide**), oraz ikony tego, czego agent może używać, na przykład baz wiedzy.

## Opisz agenta jednym zdaniem

1. Wybierz **Utwórz za pomocą asystenta**.
2. Napisz, komu agent służy i co ma robić. Pole przyjmuje do 2000 znaków. Podpowiedź na ekranie podaje przykład: agent pomocy technicznej, który odpowiada na pytania dotyczące produktu, korzystając z naszej bazy wiedzy, podaje źródła i potwierdza brakujące informacje.
3. Wybierz **Kontynuuj z asystentem**. Asystent wybiera zasoby i tworzy agenta. Wybierz **Skonfiguruj ręcznie**, aby wypełnić wszystko samodzielnie.

<figure><img src="../../.gitbook/assets/cb-agent-describe-pl.png" alt="Okno Opisz swojego agenta z polem Opis zadania i przyciskami Skonfiguruj ręcznie i Kontynuuj z asystentem"><figcaption><p>Okno „Opisz swojego agenta”.</p></figcaption></figure>

Sprawdź wynik, zanim na nim polegasz. Otwórz nowego agenta i zobacz, jakie bazy wiedzy i instrukcje wybrał asystent. Zmień to, co nie pasuje.

## Utwórz agenta ręcznie

Wybierz **Utwórz agenta**. Edytor ma następujące sekcje:

| Sekcja | Co ustawiasz |
| --- | --- |
| **Basic Info** | **Running Mode** (**Standard** lub **Thorough**), **Agent Type** (wzorzec, który wypełnia instrukcje, listę narzędzi i zalecane bazy wiedzy), **Name**, **Description** i **Long-term Memory**. |
| **Prompts** | Instrukcje agenta. |
| **Conversation** | Sposób prowadzenia rozmowy przez agenta. |
| **Question suggestions** | Proponowane pytania na początek czatu. |
| **Knowledge Base** | Z których baz wiedzy agent czyta. |
| **Tools** | Z których narzędzi agent może korzystać. |

Napisz instrukcje tak, aby agent podawał źródło każdej wartości i odpowiadał „nie ma w dokumentach”, gdy wartości brakuje. Agenci szablonów branżowych stosują te zasady i mogą służyć za wzór.

## Kilku agentów dzieli zadanie

W jednym zadaniu możesz wskazać kilku agentów i ich zlecenia. Asystent DocBits przekazuje każdą część wskazanemu agentowi, a agenci pracują na własnych modelach i własnych bazach wiedzy. Na przykład: „Zapytaj agenta Clause lookup o okres wypowiedzenia umowy X, a agenta Contract parties o wszystkie strony tej umowy. Następnie podsumuj obie odpowiedzi w jednej, ze źródłami.”

Działa to w czacie i w automatyzacji. W automatyzacji nie wybierzesz agenta w polu. Zamiast tego podajesz agentów w treści zadania. Zobacz [Automatyzacje](automations.md).

<!-- Belegstand: Delegation an benannte Agenten ist im Code und in den Oberflächentexten belegt (agent.ts: "To delegate work, name the agents and their assignments in the task", "Delegated agents use their own models", "Delegated task"). Ein Lauf mit zusammengeführter Antwort ist im Browser noch nicht abgenommen (Gate G3 der Video-Skripte). Vor dem Veröffentlichen von Beispielantworten prüfen. -->

## Kto może korzystać z agenta

Przy ustawieniu **Organisation-wide** agent jest widoczny dla wszystkich w organizacji. W sub-organizacji widzisz agentów tej sub-organizacji. Zobacz [Administracja](administration.md#sub-organizacje).

## Wskazówki

* Nadaj agentowi czytelną nazwę i opis, który mówi, do jakich dokumentów służy. Współpracownicy wybierają na podstawie opisu.
* Jeden agent, jedno zadanie. Zamiast dodawać drugie zadanie pierwszemu agentowi, utwórz drugiego.
* Zacznij od **Standard**. Przełącz na **Thorough**, gdy odpowiedzi wymagają porównań między dokumentami.
